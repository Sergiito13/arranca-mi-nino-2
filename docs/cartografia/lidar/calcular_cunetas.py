#!/usr/bin/env python3
"""Inventario de cunetas/desagues laterales parking de abajo -> Mirador del Time.

Desde las teselas LAZ PNOA 3a cobertura de esta carpeta (clases suelo=2 y
puentes=17; vehiculos=64 solo para avisar de huecos). En cada estacion cada
10 m ajusta el plano de calzada igual que calcular_peraltes.py, toma el borde
de calzada estimado a cada lado y analiza el perfil transversal LiDAR desde
ese borde hasta 4,5 m fuera: depresion junto al asfalto (cuneta), subida
pegada (muro/talud), caida fuerte (guardarrail/barranco), superficie plana
ancha (apartadero/explanada) o sin datos.

El LiDAR da geometria, no material: cuneta_hormigon solo se asigna cuando el
perfil es muy regular y con poca dispersion, y aun asi con confianza media
como maximo. Requiere numpy, scipy, laspy[lazrs]
(PYTHONPATH=$HOME/.local/lib/python3.12/site-packages si se instalo --user).
"""
import csv, glob, math, os, statistics, sys
import numpy as np
from scipy.spatial import cKDTree

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import calcular_peraltes as cp

BASE = os.path.dirname(os.path.abspath(__file__))
OUT_CSV = os.path.expanduser("~/workspace/your_files/cunetas-parking-time.csv")
OUT_CSV_REPO = os.path.join(BASE, "..", "cunetas-parking-time.csv")
OUT_MD = os.path.expanduser("~/workspace/your_files/cunetas-parking-time-resumen.md")
OUT_MD_REPO = os.path.join(BASE, "..", "cunetas-parking-time-resumen.md")
PERALTES_CSV = os.path.join(BASE, "..", "peraltes-parking-time.csv")
BAND = 5.0        # semibanda longitudinal (m)
OUT_MAX = 4.5     # perfil fuera del borde (m)
BIN = 0.5        # ancho de bin transversal (m)
LOAD_R = 15.0     # puntos a <=15 m de la ruta


def load_points(sx, sy):
    import laspy
    files = sorted(glob.glob(os.path.join(BASE, "*.laz")) +
                   glob.glob(os.path.join(BASE, "*.LAZ")))
    if not files:
        sys.exit("No hay teselas .laz en " + BASE)
    tree = cKDTree(np.column_stack([sx, sy]))
    ground, veh = [], []
    for fn in files:
        with laspy.open(fn) as r:
            for chunk in r.chunk_iterator(2_000_000):
                cls = np.asarray(chunk.classification)
                x = np.asarray(chunk.x); y = np.asarray(chunk.y)
                z = np.asarray(chunk.z)
                for target, mask in ((ground, (cls == 2) | (cls == 17)),
                                     (veh, cls == 64)):
                    if mask.sum():
                        d, _ = tree.query(np.column_stack([x[mask], y[mask]]),
                                          workers=-1)
                        ok = d <= LOAD_R
                        target.append(np.column_stack(
                            [x[mask][ok], y[mask][ok], z[mask][ok]]))
        print(os.path.basename(fn), "ok", flush=True)
    return np.vstack(ground), (np.vstack(veh) if veh else np.zeros((0, 3)))


def station_plane(pts, cx, cy, hx, hy):
    """Como cp.station_fit pero devuelve coef y bordes vmin/vmax."""
    dx, dy = pts[:, 0]-cx, pts[:, 1]-cy
    u = dx*hx + dy*hy
    v = -dx*hy + dy*hx
    m = (np.abs(u) <= BAND) & (np.abs(v) <= cp.MAX_LAT)
    u, v, z = u[m], v[m], pts[m, 2]
    if len(z) < cp.MIN_POINTS:
        return None
    core = np.abs(v) <= 3.2
    if core.sum() < cp.MIN_POINTS:
        return None
    coef, rms, _ = cp.fit_plane(u[core], v[core], z[core])
    resid = z - (coef[0]*u + coef[1]*v + coef[2])
    bins = np.arange(-cp.MAX_LAT, cp.MAX_LAT+0.5, 0.5)
    good = []
    for i in range(len(bins)-1):
        bm = (v >= bins[i]) & (v < bins[i+1])
        good.append(bm.sum() >= 12 and abs(np.median(resid[bm])) < 0.18)
    c = int(np.searchsorted(bins, 0)) - 1
    lo = c
    while lo > 0 and good[lo-1]:
        lo -= 1
    hi = c
    while hi < len(good)-1 and good[hi+1]:
        hi += 1
    vmin, vmax = float(bins[lo]), float(bins[hi+1])
    if vmax - vmin < 3.5:
        return None
    m2 = (v >= vmin+0.25) & (v <= vmax-0.25)
    if m2.sum() < cp.MIN_POINTS:
        return None
    coef, rms, _ = cp.fit_plane(u[m2], v[m2], z[m2])
    if rms > 0.20 or abs(-coef[1]*100) > 15:
        return None
    return coef, vmin, vmax, rms


def profile(pts, cx, cy, hx, hy, coef, edge, sign):
    """Perfil mediano de residuo al plano de calzada fuera del borde."""
    dx, dy = pts[:, 0]-cx, pts[:, 1]-cy
    u = dx*hx + dy*hy
    v = -dx*hy + dy*hx
    s = sign*v - edge
    m = (np.abs(u) <= BAND) & (s >= -0.25) & (s <= OUT_MAX)
    u, v, s, z = u[m], v[m], s[m], pts[m, 2]
    resid = z - (coef[0]*u + coef[1]*v + coef[2])
    nb = int(OUT_MAX/BIN)
    prof = np.full(nb, np.nan); cnt = np.zeros(nb, int); iqr = np.full(nb, np.nan)
    for i in range(nb):
        bm = (s >= i*BIN) & (s < (i+1)*BIN)
        cnt[i] = bm.sum()
        if cnt[i] >= 4:
            prof[i] = np.median(resid[bm])
            iqr[i] = np.percentile(resid[bm], 75) - np.percentile(resid[bm], 25)
    return prof, cnt, iqr, int((s >= 0).sum())


def classify(prof, cnt, iqr, edge, width, radius):
    """Devuelve tipo, ancho, profundidad, dist_eje_punto_bajo, confianza, nota."""
    centers = (np.arange(len(prof)) + 0.5) * BIN
    valid = ~np.isnan(prof)
    cov3 = valid[centers <= 3.0].mean() if (centers <= 3.0).any() else 0
    if cov3 < 0.5 or cnt.sum() < 40:
        return ("sin_datos", 0.0, 0.0, edge, "baja",
                f"cobertura perfil 0-3 m {cov3:.0%}, {cnt.sum()} puntos")
    p = prof.copy()
    # interpolar huecos cortos
    idx = np.arange(len(p))
    p = np.interp(idx, idx[valid], p[valid])
    dip_zone = (centers >= 0.25) & (centers <= 2.25)
    i_min = int(np.argmin(np.where(dip_zone, p, 9)))
    p_min, s_min = float(p[i_min]), float(centers[i_min])
    after = p[(centers > s_min) & (centers <= s_min + 2.0)]
    recovery = float(after.max() - p_min) if len(after) else 0.0
    rise_near = float(p[centers <= 1.5].max())
    fall_end = float(np.median(p[centers >= 3.5]))
    flat = 0.0
    for i in range(len(p)):
        if abs(p[i]) < 0.18:
            flat = centers[i] + BIN/2
        else:
            break
    ditch_bins = (centers >= max(0.0, s_min-0.5)) & (centers <= s_min+0.75)
    scatter = float(np.nanmedian(iqr[ditch_bins])) if np.isfinite(iqr[ditch_bins]).any() else 9.9
    nota = (f"min {p_min:+.2f} m a {s_min:.2f} m del borde; recuperacion "
            f"{recovery:.2f} m; residuo a 4 m {fall_end:+.2f} m; "
            f"dispersion IQR {scatter:.2f} m")
    curva = radius < 80
    if curva:
        nota += f"; curva cerrada R~{radius:.0f} m, la banda puede mezclar el tramo vecino"

    def conf(base):
        if curva and base == "alta":
            return "media"
        return base

    # apartadero / explanada plana ancha
    if (flat >= 2.75 and abs(fall_end) < 0.40) or (width >= 11 and flat >= 1.5):
        return ("apartadero_o_explanada", round(flat, 2), 0.0, edge,
                conf("media" if width >= 11 else "alta"),
                nota + f"; plano {flat:.1f} m fuera del borde, ancho calzada {width:.1f} m")
    # cuneta clara: depresion con recuperacion
    if -1.0 <= p_min <= -0.18 and recovery >= 0.12 and s_min <= 1.75:
        lo = i_min
        while lo > 0 and p[lo-1] < -0.09:
            lo -= 1
        hi = i_min
        while hi < len(p)-1 and p[hi+1] < -0.09:
            hi += 1
        ancho = float((hi-lo+1)*BIN)
        regular = scatter <= 0.18
        tipo = "cuneta_hormigon" if regular else "cuneta_tierra"
        base = "alta" if (p_min <= -0.30 and recovery >= 0.20) else "media"
        if tipo == "cuneta_hormigon":
            base = "media"  # el LiDAR no ve material
            nota += "; perfil regular, hormigon probable pero no confirmado"
        return (tipo, round(ancho, 2), round(-p_min, 2), round(edge+s_min, 2),
                conf(base), nota)
    # muro / talud pegado
    if rise_near >= 0.40 and p_min > -0.18:
        s_rise = float(centers[np.argmax(p > 0.30)]) if (p > 0.30).any() else 0.0
        return ("sin_cuneta_muro", 0.0, 0.0, round(edge+s_rise, 2),
                conf("alta" if rise_near >= 0.8 else "media"),
                nota + f"; el terreno sube {rise_near:+.2f} m junto al borde")
    # caida fuerte sin depresion definida
    if fall_end <= -1.0 and recovery < 0.12:
        return ("sin_cuneta_guardarrail_barranco", 0.0, round(-fall_end, 2),
                round(edge+4.0, 2), conf("media"),
                nota + "; caida continua, sin fondo de cuneta; profundidad = caida a 4 m")
    if p_min < -1.0:
        return ("sin_cuneta_guardarrail_barranco", 0.0,
                round(-fall_end if fall_end < -0.6 else -p_min, 2),
                round(edge+4.0, 2), conf("media"),
                nota + "; fondo demasiado profundo para cuneta (barranco/terraza o tramo vecino); profundidad = caida")
    # cuneta somera
    if -1.0 <= p_min <= -0.12 and recovery >= 0.08 and s_min <= 1.75:
        lo = i_min
        while lo > 0 and p[lo-1] < -0.07:
            lo -= 1
        hi = i_min
        while hi < len(p)-1 and p[hi+1] < -0.07:
            hi += 1
        return ("cuneta_tierra", round(float((hi-lo+1)*BIN), 2),
                round(-p_min, 2), round(edge+s_min, 2), conf("media"),
                nota + "; depresion somera")
    if rise_near >= 0.25:
        return ("sin_cuneta_muro", 0.0, 0.0, edge, conf("media"),
                nota + "; subida suave pegada al borde (talud/muro bajo)")
    if fall_end <= -0.60:
        return ("sin_cuneta_guardarrail_barranco", 0.0, round(-fall_end, 2),
                round(edge+4.0, 2), conf("media"),
                nota + "; caida sin fondo definido; profundidad = caida a 4 m")
    if flat >= 1.5:
        return ("apartadero_o_explanada", round(flat, 2), 0.0, edge,
                conf("media"), nota + f"; arcen/explanada plana {flat:.1f} m")
    if p_min < -0.08 and s_min <= 1.75 and recovery > 0:
        return ("cuneta_tierra", BIN*2, round(-p_min, 2),
                round(edge+s_min, 2), "baja",
                nota + "; depresion debil y ambigua")
    if fall_end <= -0.40:
        return ("sin_cuneta_guardarrail_barranco", 0.0, round(-fall_end, 2),
                round(edge+4.0, 2), "baja",
                nota + "; caida suave sin fondo; profundidad = caida a 4 m")
    return ("sin_datos", 0.0, 0.0, edge, "baja",
            nota + "; perfil ambiguo, sin depresion ni subida ni caida claras")


def main():
    ds, sx, sy, slat, slon, hx, hy, total = cp.stations()
    peraltes = {int(float(r["distancia_m"])): r
                for r in csv.DictReader(open(PERALTES_CSV))}
    pts, veh = load_points(sx, sy)
    tree = cKDTree(pts[:, :2])
    vtree = cKDTree(veh[:, :2]) if len(veh) else None
    rows = []
    for i in range(len(ds)):
        idx = tree.query_ball_point([sx[i], sy[i]], r=16)
        fit = station_plane(pts[idx], sx[i], sy[i], hx[i], hy[i]) if idx else None
        if fit:
            coef, vmin, vmax, rms = fit
            width = vmax - vmin
            fallback = False
        else:
            r = peraltes.get(int(ds[i]), {})
            width = float(r.get("ancho_calzada_m") or 7.0)
            coef = np.array([float(r.get("pendiente_longitudinal_pct") or 0)/100,
                             -float(r.get("peralte_pct") or 0)/100,
                             float(r.get("altura_eje_m") or 0)])
            vmin, vmax = -width/2, width/2
            fallback = True
        # radio de curva aprox. por cambio de rumbo +-30 m
        j0, j1 = max(0, i-3), min(len(ds)-1, i+3)
        dth = (math.atan2(hy[j1], hx[j1]) - math.atan2(hy[j0], hx[j0])
               + math.pi) % (2*math.pi) - math.pi
        radius = (ds[j1]-ds[j0])/abs(dth) if abs(dth) > 1e-4 else 1e9
        for lado, sign, edge in (("izquierda", 1, vmax), ("derecha", -1, -vmin)):
            prof, cnt, iqr, npts = profile(pts[idx], sx[i], sy[i], hx[i], hy[i],
                                           coef, edge, sign)
            tipo, ancho, prof_m, dist_eje, confianza, nota = classify(
                prof, cnt, iqr, edge, width, radius)
            if edge < 1.5 or edge > 7.0:
                confianza = "baja"
                nota += f"; borde estimado a {edge:.1f} m del eje, revisar (ruta desplazada o tramo vecino)"
            if fallback:
                confianza = "baja"
                nota += "; plano de calzada de la tabla de peraltes (sin ajuste directo)"
            if vtree is not None:
                vidx = vtree.query_ball_point([sx[i], sy[i]], r=12)
                if vidx:
                    vv = veh[vidx]
                    dx, dy = vv[:, 0]-sx[i], vv[:, 1]-sy[i]
                    u = dx*hx[i] + dy*hy[i]
                    v = -dx*hy[i] + dy*hx[i]
                    nv = int(((np.abs(u) <= BAND) &
                              (sign*v > edge-1) & (sign*v < edge+4.5)).sum())
                    if nv >= 30:
                        nota += f"; {nv} puntos de vehiculo junto al borde (posible hueco)"
            rows.append(dict(d=ds[i], lat=slat[i], lon=slon[i], lado=lado,
                             tipo=tipo, ancho=ancho, prof=prof_m,
                             dist_eje=dist_eje, confianza=confianza,
                             n=npts, nota=nota))
    cols = ["distancia_m", "lat", "lon", "lado", "tipo", "ancho_m",
            "profundidad_m", "dist_eje_punto_bajo_m", "confianza",
            "n_puntos", "nota"]
    for path in (OUT_CSV, OUT_CSV_REPO):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", newline="") as f:
            wtr = csv.writer(f)
            wtr.writerow(cols)
            for r in rows:
                wtr.writerow([f"{r['d']:.0f}", f"{r['lat']:.7f}",
                              f"{r['lon']:.7f}", r["lado"], r["tipo"],
                              f"{r['ancho']:.2f}", f"{r['prof']:.2f}",
                              f"{r['dist_eje']:.2f}", r["confianza"],
                              r["n"], r["nota"]])
    # resumen
    tipos = ["cuneta_hormigon", "cuneta_tierra", "sin_cuneta_muro",
             "sin_cuneta_guardarrail_barranco", "apartadero_o_explanada",
             "sin_datos"]
    lines = ["# Cunetas y desagues laterales parking de abajo → Mirador del Time (LiDAR PNOA 3ª cobertura)\n"]
    lines.append(f"Estaciones cada 10 m: {len(ds)} ({total:.0f} m), dos lados por "
                 f"estacion, {len(rows)} filas. Lado en sentido subida.\n")
    lines.append("## Conteo por tipo y lado\n")
    lines.append("| Tipo | Izquierda | Derecha | Total | % filas |")
    lines.append("|---|---:|---:|---:|---:|")
    for t in tipos:
        iz = sum(1 for r in rows if r["tipo"] == t and r["lado"] == "izquierda")
        de = sum(1 for r in rows if r["tipo"] == t and r["lado"] == "derecha")
        lines.append(f"| {t} | {iz} | {de} | {iz+de} | {100*(iz+de)/len(rows):.1f} % |")
    lines.append("")
    for lado in ("izquierda", "derecha"):
        sub = [r for r in rows if r["lado"] == lado]
        cun = [r for r in sub if r["tipo"].startswith("cuneta")]
        lines.append(f"- {lado}: cuneta en {len(cun)} de {len(sub)} estaciones "
                     f"({100*len(cun)/len(sub):.1f} % del tramo, "
                     f"~{len(cun)*10} m).")
    cun = [r for r in rows if r["tipo"].startswith("cuneta")]
    if cun:
        profs = [r["prof"] for r in cun]
        anchos = [r["ancho"] for r in cun]
        lines.append(f"\n## Cunetas detectadas\n")
        lines.append(f"- Profundidad: mediana {statistics.median(profs):.2f} m, "
                     f"media {statistics.mean(profs):.2f} m, "
                     f"maxima {max(profs):.2f} m.")
        lines.append(f"- Ancho: mediana {statistics.median(anchos):.2f} m, "
                     f"media {statistics.mean(anchos):.2f} m, "
                     f"maximo {max(anchos):.2f} m.")
        lines.append("\nMas profundas:\n")
        lines.append("| Distancia m | Lado | Tipo | Profundidad m | Ancho m | Dist. eje m |")
        lines.append("|---:|---|---|---:|---:|---:|")
        for r in sorted(cun, key=lambda r: -r["prof"])[:10]:
            lines.append(f"| {r['d']:.0f} | {r['lado']} | {r['tipo']} | "
                         f"{r['prof']:.2f} | {r['ancho']:.2f} | {r['dist_eje']:.2f} |")
    conf = {c: sum(1 for r in rows if r["confianza"] == c)
            for c in ("alta", "media", "baja")}
    lines.append(f"\nConfianza: alta {conf['alta']}, media {conf['media']}, "
                 f"baja {conf['baja']} de {len(rows)} filas.")
    lines.append("""
## Metodo

Clases suelo (2) y puentes (17) de las 7 teselas PNOA 2023 CANAR NPC02 ya
descargadas. En cada estacion se ajusta el plano de calzada como en
calcular_peraltes.py (banda longitudinal ±5 m, ancho por bins contiguos con
residuo mediano <0,18 m) y se toma el borde estimado de cada lado. El perfil
transversal es la mediana del residuo al plano de calzada extrapolado, en
bins de 0,25 m desde el borde hasta 4,5 m fuera. Cuneta = depresion de al
menos 0,18 m junto al asfalto con recuperacion de al menos 0,12 m despues
del fondo (somera: 0,12/0,08 m). Muro/talud = el terreno sube pegado al
borde sin depresion previa. Guardarrail/barranco = caida continua sin fondo
definido (la profundidad en esas filas es la caida a 4 m, no una cuneta).
Apartadero/explanada = superficie plana ancha fuera del borde o calzada muy
ancha. Ancho de cuneta = extension contigua con residuo < -0,09 m;
profundidad = fondo respecto al plano de calzada en el borde.

## Limitaciones honestas

- El LiDAR da geometria, no material: cuneta_hormigon es solo «perfil muy
  regular y poca dispersion», con confianza media como maximo. Una cuneta
  de tierra limpia puede parecer hormigon y al reves si hay hierba o
  sedimento. Hay que confirmar el material con las fotos.
- El borde de calzada es estimado y la ruta OSM puede ir desplazada ~1 m
  del eje real: dist_eje_punto_bajo_m hereda ese error.
- Vegetacion baja clasificada como suelo, coches aparcados (clase 64,
  descartados, pueden dejar huecos junto al borde; se avisa en la nota) y
  curvas cerradas (la banda longitudinal mezcla el tramo vecino; confianza
  rebajada y nota) pueden falsear perfiles sueltos.
- Una cuneta tapada por vegetacion o llena de sedimento puede no verse
  como depresion; y una rodera o un arcen de tierra rebajado puede parecer
  cuneta somera. Las filas de confianza baja son para revisar con foto.
- El guardarrail en si no se detecta: sin_cuneta_guardarrail_barranco
  significa «cae sin fondo», haya o no guardarrail.
""")
    texto = "\n".join(lines) + "\n"
    for path in (OUT_MD, OUT_MD_REPO):
        with open(path, "w") as f:
            f.write(texto)
    from collections import Counter
    print(Counter(r["tipo"] for r in rows))
    print(f"OK {len(rows)} filas, cunetas {len(cun)}")


if __name__ == "__main__":
    main()
