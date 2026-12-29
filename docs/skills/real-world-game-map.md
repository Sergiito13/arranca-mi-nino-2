# Real-World Game Map

## Pin the segment and the contract before generating

- Fix the exact segment with the user before building geometry, naming its start and end landmarks, the direction of travel and where the player spawns. A road name alone covers stretches the user may not mean, and a spawn on the wrong stretch fails the whole delivery however good the geometry is.

- Show the chosen route and spawn point on a map or elevation profile and get them confirmed before generating the scene, since moving a spawn or a segment afterwards invalidates every check built on them.

- Declare one origin, one unit and one scale factor, and write the same values into the data manifest and the scene. A manifest that states a different scale from the scene makes every coordinate in it ambiguous to whoever integrates it.

- Agree the road width in lanes and in relation to the vehicle, not only in metres. A faithful real width can still be undrivable or read as a path once the vehicle and camera are in the scene.

- Record the source and licence of each dataset, roads, elevation and buildings, only when the user or the project contract asks for it, and never add a free sources or licence register clause to a handoff prompt the user did not request. An unasked restriction narrows what the builder may use and has to be removed by hand.

## Collect reference photos the builder can actually use

- Filter street-level photos to daytime before selecting them, using the capture time in local time and a look at sample frames from each sequence. A sequence captured across dusk or at night gives reference frames where colours, walls and road furniture cannot be read, and a date filter alone does not catch that.

- Inspect a contact sheet or samples from the start, middle and end of the selected set before delivering it, and state how many frames are daytime, what spacing they cover and which stretches have gaps. Finding night frames after delivery forces the whole selection to be rebuilt.

- Keep an index with each frame's coordinates, heading and capture date beside the images, and select by distance along the route rather than by frame count, so curves and features are covered evenly.

- Agree where the set will land before a long download, in the repository, as an archive for the user to unpack, or both, and check the upload route for that many image files first. A finished archive is not the delivery the user expects when they asked for the files inside the project.

- Report progress during a long download with counts done and remaining, without waiting to be asked repeatedly. Silence during a task the user just commissioned reads as a stall.

## Pair street photos with official cartography

- Give each source the aspect it actually settles when a place must be reproduced literally. Street-level photos govern facades, signs, fences, pull-offs and road furniture, while an official orthophoto, cadastral building footprints and mapped road and feature geometry govern the plan, positions, footprints and extents, and the prompt should say which source wins where they disagree.

- Verify each cartography service and layer before naming it in a prompt, with a capabilities or sample request that returns data for the area, and record the layer name and coordinate system the builder should use. A named service that no longer answers sends the builder hunting instead of building.

- Extract the data yourself when the user assigns the extraction to you, measured extents and counts from the mapped geometry, building footprints and the orthophoto layers as files beside a short report, and state plainly what the sources do not give, such as road widths or street lamps, so the photos are asked to cover exactly that. Upload the pack where the builder works before writing a prompt that points at it.

- Follow who the user assigns the downloading to. When they want the builder to fetch everything fresh, do not mention reference material that already exists, and when they ask you to extract it, do not write a prompt that tells the builder to redo that extraction.

- Split a large place into its named functional zones before prompting a rebuild, such as a marina, an entrance roundabout, a working esplanade and an industrial edge, with the geometry and detail source for each zone. One generic description of a big site returns a generic site, and a zone the user wants kept clear for a future mission stays flat, drivable and empty of props, with the mission itself unbuilt until they approve the map.

## Write the builder handoff prompt whole

- Deliver the complete prompt with every addition integrated where it belongs whenever the user asks to add something to a prompt, never a fragment for them to paste in. A fragment forces them to reassemble the prompt and send it back for the integration they asked for.

- Carry standardised local elements as a reusable library in the prompt, road markings and traffic signs at their official sizes and colours, placed where the photos and orthophoto put them. Drawing each marking by hand returns invented variants and a heavier scene.

- Require side-by-side verification in the prompt, game captures against street photos at the same points and angles plus an overhead capture against the orthophoto, with a stretch redone when it does not match. A builder report without those comparisons does not establish that the place was reproduced.

## Verify a named feature before giving its coordinates

- Derive the coordinates of a named feature such as a bridge, junction or pull-off from a source that locates it, the photo metadata, the mapped way geometry or a pin the user confirms, and give the map link with the coordinates so the user can check the exact point.

- Label a coordinate estimated from a screenshot or memory as approximate every time it is repeated, in prompts as well as in chat. An approximate point repeated without its label becomes a false exact location the builder then trusts.

- Drop the coordinate and describe the feature by its visible landmarks and route position when the user disputes the point or the source cannot pin it. Repeating the same unverified point after a dispute costs more trust than admitting it is unlocated.

- Carry road furniture into the contract explicitly when the user names it, shoulders, pull-offs, fences, guardrails and walls in their real positions, rather than assuming a faithful road ribbon implies them.

## Generate continuous geometry, bare first

- Build the road as one continuous ribbon along a smoothed centreline and the terrain as one continuous mesh. Discrete boxes, tiles or columns for either read as loose slabs with gaps, however accurate their positions are.

- Smooth the elevation profile along the road so the surface has no steps, while keeping the real gradient that gives the route its character.

- Carve or blend the terrain down near the road and keep the road surface above the terrain along the whole route. Coarse elevation grids otherwise poke through the asphalt on slopes and bury stretches of it.

- Derive collision from the same road and terrain geometry, on the layers the project contract names, instead of approximating it with separate shapes that can drift from what is drawn.

- Deliver the bare pass first, terrain, road, spawn and markers with no scenery, and get a screenshot of it approved before adding buildings, vegetation or materials. Scenery on top of wrong geometry only makes the failure more expensive to see.

## Place the spawn from the geometry

- Put the spawn inside the road width at a named point on the centreline, never at a coordinate copied from the source data without checking it against the generated surface.

- Cast a ray down from the spawn and confirm it hits road collision at the expected height before delivery. A spawn beside or above the road drops the vehicle on the first input.

- Orient the spawn along the tangent toward the next centreline point, and check that direction against the vehicle model's forward axis in the engine. A reversed axis sends the vehicle backwards off the road while looking correct in the data.

- Place pickup, delivery and traffic markers the same way, from the generated geometry, with stable identifiers the game code can rely on.

## Verify in the engine before calling it done

- Open the scene in the exact engine version the project uses and confirm it imports and loads without format or parse errors. A scene file that exists in the repository can still be one the engine refuses to open.

- Sample collision along the full centreline, not only at the spawn, and confirm the road is under every sample and the terrain never rises above the road surface.

- Drive or simulate acceleration from the spawn and along a stretch of the route, and confirm the vehicle stays on the road, keeps contact and travels in the intended direction.

- Capture screenshots from the spawn, from a curve and from overhead, and look at them before reporting. Geometry that passes numeric checks can still look like slabs, sit in darkness or show the wrong stretch.

- Treat a commit or an upload as delivery of files, never as verification. Say a map is verified only for the checks actually run, and name them.

- Say plainly when the engine cannot be run here, label the map unverified, and ask for the specific screenshots and drive test that would verify it instead of presenting it as finished.

## Fix failures in the generator

- Reproduce a reported failure at the exact coordinates the tester gives, such as where a raycast misses or the vehicle leaves the road, before changing anything.

- Fix the generator or the data pipeline rather than hand-patching the one spot, so regenerating the map keeps the fix when the area grows.

- Rerun the full route checks after every fix, not only the failing point, since widening, smoothing or moving a spawn can break collision, orientation or terrain clearance elsewhere.

- Keep each correction scoped to the reported failure and report what changed and what was rechecked, so the tester can tell a new build from the one they already rejected.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for reading the project contract and delivering the scene and manifest to the repository.

- [GitHub Write Access Check](~/workspace/custom-connectors/custom.github_write_access_check/CONNECTOR.md) for confirming the upload route before promising delivery, since scene and image files may not travel the same way as text.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Compress the route's length while keeping its shape and gradient when the literal distance makes a dull drive, and declare the compression in the manifest so coordinates stay interpretable.

- Offer a hand-authored diorama inspired by the place when literal data keeps producing geometry the user rejects, and keep the real route data for the layout so the result still reads as that place.

- Split the work at a written map contract when another person or agent builds the game around the map, so neither side builds against unsettled assumptions.
