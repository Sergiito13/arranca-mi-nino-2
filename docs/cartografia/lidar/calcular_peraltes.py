#!/usr/bin/env python3
"""Peraltes reales parking de abajo -> Mirador del Time desde LiDAR PNOA 3a cobertura.

Lee las teselas LAZ de esta carpeta (clases suelo=2 y puentes=17), ajusta un
plano robusto a la calzada en estaciones cada 10 m sobre la ruta oficial y
escribe peraltes-parking-time.csv + resumen. Requiere: numpy, scipy, laspy[lazrs]
(PYTHONPATH=$HOME/.local/lib/python3.12/site-packages si se instalo con --user).
"""
import csv, glob, json, math, os, statistics, sys
import numpy as np
from scipy.spatial import cKDTree

BASE = os.path.dirname(os.path.abspath(__file__))
ROUTE = os.path.join(BASE, "..", "ruta-parking-time.json")
OUT_CSV = os.path.expanduser("~/workspace/your_files/peraltes-parking-time.csv")
OUT_CSV_REPO = os.path.join(BASE, "..", "peraltes-parking-time.csv")
OUT_MD = os.path.expanduser("~/workspace/your_files/peraltes-parking-time-resumen.md")
STEP = 10.0            # m entre estaciones
BAND = 5.0             # semibanda longitudinal del ajuste (m)
MAX_LAT = 8.0          # busqueda lateral maxima (m)
MIN_POINTS = 80

def utm(lat, lon):
    a, f, k0 = 6378137.0, 1/298.257223563, 0.9996
    e2 = f*(2-f); ep2 = e2/(1-e2)
    phi, lam, lam0 = map(math.radians, (lat, lon, -15.0))
    N = a/math.sqrt(1-e2*math.sin(phi)**2); T = math.tan(phi)**2
    C = ep2*math.cos(phi)**2; A = math.cos(phi)*(lam-lam0)
    M = a*((1-e2/4-3*e2**2/64-5*e2**3/256)*phi
           -(3*e2/8+3*e2**2/32+45*e2**3/1024)*math.sin(2*phi)
           +(15*e2**2/256+45*e2**3/1024)*math.sin(4*phi)
           -(35*e2**3/3072)*math.sin(6*phi))
    x = k0*N*(A+(1-T+C)*A**3/6+(5-18*T+T**2+72*C-58*ep2)*A**5/120)+500000
    y = k0*(M+N*math.tan(phi)*(A**2/2+(5-T+9*C+4*C**2)*A**4/24
            +(61-58*T+T**2+600*C-330*ep2)*A**6/720))
    return x, y

def stations():
    pts = json.load(open(ROUTE))["points"]
    xy = np.array([utm(p["lat"], p["lon"]) for p in pts])
    seg = np.hypot(*np.diff(xy, axis=0).T)
    dist = np.concatenate([[0], np.cumsum(seg)])
    total = dist[-1]
    ds = np.arange(0, total+1, STEP)
    sx = np.interp(ds, dist, xy[:, 0]); sy = np.interp(ds, dist, xy[:, 1])
    slat = np.interp(ds, dist, [p["lat"] for p in pts])
    slon = np.interp(ds, dist, [p["lon"] for p in pts])
    # rumbo suavizado +-30 m
    hx = np.gradient(sx); hy = np.gradient(sy)
    k = np.ones(7)/7
    hx = np.convolve(np.pad(hx, 3, mode="edge"), k, "valid")
    hy = np.convolve(np.pad(hy, 3, mode="edge"), k, "valid")
    n = np.hypot(hx, hy); hx, hy = hx/n, hy/n
    return ds, sx, sy, slat, slon, hx, hy, total

def load_points(sx, sy):
    import laspy
    files = sorted(glob.glob(os.path.join(BASE, "*.laz")) +
                   glob.glob(os.path.join(BASE, "*.LAZ")))
    if not files:
        sys.exit("No hay teselas .laz en " + BASE)
    tree = cKDTree(np.column_stack([sx, sy]))
    kept, info = [], []
    for fn in files:
        n_tot = n_keep = 0
        with laspy.open(fn) as r:
            for chunk in r.chunk_iterator(2_000_000):
                cls = np.asarray(chunk.classification)
                m = (cls == 2) | (cls == 17)
                x = np.asarray(chunk.x)[m]; y = np.asarray(chunk.y)[m]
                z = np.asarray(chunk.z)[m]
                n_tot += len(cls)
                if len(x):
                    d, _ = tree.query(np.column_stack([x, y]), workers=-1)
                    ok = d <= MAX_LAT + 2
                    kept.append(np.column_stack([x[ok], y[ok], z[ok]]))
                    n_keep += int(ok.sum())
        info.append((os.path.basename(fn), os.path.getsize(fn), n_tot, n_keep))
        print(info[-1], flush=True)
    return np.vstack(kept), info

def fit_plane(u, v, z):
    """Plano z=a*u+b*v+c con IRLS Huber; devuelve coef, rms, mascara."""
    A = np.column_stack([u, v, np.ones_like(u)])
    w = np.ones_like(z)
    coef = np.linalg.lstsq(A, z, rcond=None)[0]
    for _ in range(6):
        r = z - A @ coef
        s = 1.4826*np.median(np.abs(r-np.median(r))) + 1e-6
        w = 1/np.maximum(1, np.abs(r)/(2.5*s))
        coef = np.linalg.lstsq(A*w[:, None], z*w, rcond=None)[0]
    r = z - A @ coef
    ok = np.abs(r) < 0.30
    rms = float(np.sqrt(np.mean(r[ok]**2))) if ok.sum() else 9.9
    return coef, rms, ok

def station_fit(pts, cx, cy, hx, hy):
    dx, dy = pts[:, 0]-cx, pts[:, 1]-cy
    u = dx*hx + dy*hy            # longitudinal, sentido subida
    v = -dx*hy + dy*hx           # lateral, positivo a la izquierda
    m = (np.abs(u) <= BAND) & (np.abs(v) <= MAX_LAT)
    u, v, z = u[m], v[m], pts[m, 2]
    if len(z) < MIN_POINTS:
        return None
    # 1) ajuste inicial en el nucleo de calzada
    core = np.abs(v) <= 3.2
    if core.sum() < MIN_POINTS:
        return None
    coef, rms, _ = fit_plane(u[core], v[core], z[core])
    # 2) ancho: bins laterales contiguos desde el centro cuyo residuo
    #    mediano respecto al plano sigue la calzada (sin muros/arcones)
    resid = z - (coef[0]*u + coef[1]*v + coef[2])
    bins = np.arange(-MAX_LAT, MAX_LAT+0.5, 0.5)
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
    vmin, vmax = bins[lo], bins[hi+1]
    width = float(vmax - vmin)
    if width < 3.5:
        return None
    # 3) ajuste final dentro del ancho, retranqueado 0,25 m de cada borde
    m2 = (v >= vmin+0.25) & (v <= vmax-0.25)
    if m2.sum() < MIN_POINTS:
        return None
    coef, rms, ok = fit_plane(u[m2], v[m2], z[m2])
    return dict(height=float(coef[2]), slope=float(coef[0]*100),
                peralte=float(-coef[1]*100),  # + si cae a la izquierda
                width=width, n=int(m2.sum()), rms=rms)

def norma_peralte(ds, hx, hy, i):
    """Peralte por radio de curva (criterio tipo Norma 3.1-IC), marcado."""
    j0, j1 = max(0, i-3), min(len(ds)-1, i+3)
    a0 = math.atan2(hy[j0], hx[j0]); a1 = math.atan2(hy[j1], hx[j1])
    d = (a1-a0+math.pi) % (2*math.pi) - math.pi
    arc = ds[j1]-ds[j0]
    if abs(d) < 1e-4:
        return 0.0, float("inf")
    R = arc/abs(d)
    for lim, p in [(350, 2), (250, 3), (180, 4), (130, 5), (90, 6), (60, 7)]:
        if R >= lim:
            return (p if d > 0 else -p), R   # cae hacia el interior
    return (8 if d > 0 else -8), R

def main():
    ds, sx, sy, slat, slon, hx, hy, total = stations()
    pts, info = load_points(sx, sy)
    tree = cKDTree(pts[:, :2])
    rows = []
    for i in range(len(ds)):
        idx = tree.query_ball_point([sx[i], sy[i]], r=MAX_LAT+BAND)
        fit = station_fit(pts[idx], sx[i], sy[i], hx[i], hy[i]) if idx else None
        if fit and fit["rms"] <= 0.20 and abs(fit["peralte"]) <= 15:
            rows.append(dict(d=ds[i], lat=slat[i], lon=slon[i], h=fit["height"],
                             slope=fit["slope"], per=fit["peralte"],
                             w=fit["width"], n=fit["n"], src="lidar",
                             nota=f"rms {fit['rms']:.3f} m"))
        else:
            per, R = norma_peralte(ds, hx, hy, i)
            rows.append(dict(d=ds[i], lat=slat[i], lon=slon[i], h=None,
                             slope=None, per=float(per), w=None, n=0,
                             src="norma",
                             nota=f"sin calzada lidar valida; radio {R:.0f} m"))
    # altura/pendiente/ancho de huecos: interpolacion entre estaciones lidar
    for key in ("h", "slope", "w"):
        xs = [r["d"] for r in rows if r[key] is not None]
        ys = [r[key] for r in rows if r[key] is not None]
        for r in rows:
            if r[key] is None:
                r[key] = float(np.interp(r["d"], xs, ys))
    # suavizado del peralte lidar: mediana+media ventana 5 estaciones (50 m)
    raw = [r["per"] for r in rows]
    for i, r in enumerate(rows):
        if r["src"] == "lidar":
            win = [raw[j] for j in range(max(0, i-2), min(len(rows), i+3))
                   if rows[j]["src"] == "lidar"]
            r["per"] = float(np.mean(win))
            r["nota"] += f"; peralte bruto {raw[i]:.2f} %"
    os.makedirs(os.path.dirname(OUT_CSV), exist_ok=True)
    for path in (OUT_CSV, OUT_CSV_REPO):
        with open(path, "w", newline="") as f:
            wtr = csv.writer(f)
            wtr.writerow(["distancia_m", "lat", "lon", "altura_eje_m",
                          "pendiente_longitudinal_pct", "peralte_pct",
                          "ancho_calzada_m", "n_puntos", "fuente", "nota"])
            for r in rows:
                wtr.writerow([f"{r['d']:.0f}", f"{r['lat']:.7f}", f"{r['lon']:.7f}",
                              f"{r['h']:.2f}", f"{r['slope']:.2f}", f"{r['per']:.2f}",
                              f"{r['w']:.1f}", r["n"], r["src"], r["nota"]])
    lidar = [r for r in rows if r["src"] == "lidar"]
    pers = [r["per"] for r in lidar]
    jumps = [abs(rows[i+1]["per"]-rows[i]["per"]) for i in range(len(rows)-1)]
    top = sorted(lidar, key=lambda r: -abs(r["per"]))[:8]
    with open(OUT_MD, "w") as f:
        f.write("# Peraltes parking de abajo → Mirador del Time (LiDAR PNOA 3ª cobertura)\n\n")
        f.write("## Teselas\n\n| Fichero | MB | Puntos totales | Puntos suelo/puente junto a la ruta |\n|---|---:|---:|---:|\n")
        for name, size, n_tot, n_keep in info:
            f.write(f"| {name} | {size/1e6:.1f} | {n_tot} | {n_keep} |\n")
        f.write(f"\n## Resultado\n\n- Estaciones cada {STEP:.0f} m: {len(rows)} "
                f"({total:.0f} m de ruta)\n- Fuente lidar: {len(lidar)} "
                f"({100*len(lidar)/len(rows):.1f} %); norma: {len(rows)-len(lidar)}\n")
        f.write(f"- Peralte lidar: min {min(pers):.2f} %, max {max(pers):.2f} %, "
                f"media {statistics.mean(pers):.2f} %, media |peralte| "
                f"{statistics.mean(abs(p) for p in pers):.2f} %\n")
        f.write(f"- Altura eje: inicio {rows[0]['h']:.1f} m, final {rows[-1]['h']:.1f} m "
                f"(perfil previo: 78 → 542 m)\n")
        f.write(f"- Salto maximo de peralte entre estaciones vecinas: {max(jumps):.2f} %\n")
        f.write("\n## Peraltes mas fuertes\n\n| Distancia m | Peralte % | Ancho m | Puntos |\n|---:|---:|---:|---:|\n")
        for r in top:
            f.write(f"| {r['d']:.0f} | {r['per']:.2f} | {r['w']:.1f} | {r['n']} |\n")
        f.write("\n## Metodo y limitaciones\n\n"
                "Clases suelo (2) y puentes (17); banda longitudinal ±5 m por estacion; "
                "ancho estimado por bins laterales de 0,5 m contiguos cuyo residuo mediano "
                "al plano de calzada es <0,18 m (excluye muros y arcenes de tierra); ajuste "
                "robusto IRLS retranqueado 0,25 m de cada borde; peralte suavizado con ventana "
                "de 5 estaciones (50 m), bruto en la nota del CSV. Signo: positivo si la "
                "calzada cae hacia la izquierda en sentido subida. Huecos sin calzada valida "
                "marcados fuente=norma con peralte por radio de curva. La ruta OSM puede ir "
                "desplazada ~1 m del eje real: el ancho es aproximado y en curvas cerradas la "
                "banda puede mezclar el tramo vecino; revisar estaciones con rms alto.\n")
    print(f"OK {len(rows)} estaciones, lidar {len(lidar)}, "
          f"peralte {min(pers):.2f}..{max(pers):.2f} %")

if __name__ == "__main__":
    main()
