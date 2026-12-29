# Strada-Literal Map

Build a real place in Godot to Strada quality: one continuous drivable road,
literal at 1:1, realistic low poly, verified capture against real photo.

## Declare before building

- Fix the segment, spawn, direction, time of day, sun angle and colour, sky,
  fog, exposure, palette and hero camera before any geometry.
- One origin, one unit (metre), scale 1:1 written in the manifest and the scene.
- Realistic low poly: real proportions, flat facets, vivid natural colours,
  warm light, soft shadows, stylized materials, no photorealism, no chibi.

## References govern, not memory

- Official cartography governs the plan: orthophoto, elevation model,
  cadastral footprints, mapped road geometry.
- Daytime street photos govern facades, signs, fences, pull-offs, walls,
  guardrails and road furniture. Filter to daytime and inspect samples.
- Index every photo with coordinates, heading and date; select by distance
  along the route so curves and features are covered evenly.
- Where sources disagree: orthophoto wins the plan, photo wins the detail,
  and the conflict is reported, never silently invented over.

## Build by systems, continuous geometry

- Order: terrain, sky/light, road ribbon, walls and guardrails, buildings,
  vegetation, signs and markings, props, audio, polish.
- Terrain is one continuous mesh from real elevation. The road is one
  continuous ribbon along a smoothed centreline with real width, shoulders,
  narrowings and pull-offs where they really are. No loose tiles or boxes.
- Road markings and traffic signs come from a reusable standardised library
  at official sizes and colours, placed where the photos put them.
- Potholes, patches, cracks and edge wear where the photos show them.
- Merge meshes by material, simple collisions, LOD by distance, measured FPS
  and triangle counts before and after optimisation.

## Critic loop, capture against photo

- Fixed cameras at named points of the segment. Capture the game and place
  each shot above the real photo of the same point and angle, plus one
  overhead capture against the orthophoto.
- A separate critic pass lists everything that looks fake as MAJOR or minor:
  flat light, grey shadows, one uniform green, repeated textures, floating
  or sunk objects, grid placement, empty foreground, wrong widths, missing
  furniture, horizon that does not match.
- Fix every MAJOR, re-capture, repeat. Maximum two fix rounds per system
  before changing approach. Stop at zero MAJOR or six rounds.
- Nothing is done because it is committed. Done means capture compared and
  the full segment driven without clipping, with numbers reported.

## Strada systems

- Vehicle physics at 120 Hz, separate from render, per-vehicle 111-parameter
  sheet at real measures. Heavy, clumsy where the real vehicle is.
- Tyres with pressure, heat, abrasion and fatigue; damage that changes grip
  and steering; punctures from kerb strikes and cuts that leak under load.
- Weather tied to places on the road, not a timer. No rain in tunnels.
- Engine sound synthesized live from rpm, throttle and gear; tyres, wind,
  rain and crashes synthesized the same way.
- Cameras: chase, wide, hood, bumper, driver; look left, right, behind.
  Indicators and full vehicle controls, wheel, mouse steering, arrow keys.
- Automatic tests for physics and measurable driving of the whole segment.

## Approval gate

- The segment is approved by Sergio driving it and seeing the comparisons.
- No map expansion, missions or new zones before that approval.
