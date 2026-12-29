# Reference Locked Game Asset

## Treat the approved image as canonical

- Name the exact image the user approved as the canonical reference and derive every later sheet, prompt and comparison from that image. A generated variant that drifts from it resets the design the user already chose.

- Iterate style with example images until the user picks one, then stop exploring. Each new example after approval risks replacing the chosen proportions with a generic version of the subject.

- Extract the defining proportions and details from the canonical image in words, silhouette, relative sizes, materials that differ between parts, and the details the user singled out. The builder needs those named, since an image alone leaves which traits matter to guesswork.

- Translate a style label into measurable proportions before generating, such as how short and tall an extreme chibi version is and how wide its tyres are against the bodywork. A soft version that keeps near real length is not the extreme style the label promised, however it is captioned.

- Treat an art direction pivot as superseding every sheet in the old style, and state its scope in the prompt, this asset only or the whole game including traffic and earlier vehicles when their turn comes. Mixing a superseded sheet into the reference set quietly reintroduces the proportions the user just abandoned.

## Verify world scale and master dimensions before sizing anything

- Verify the current world scale from measured evidence before sizing an asset, recommending a rescale, or scaling any parameter, the route length measured in the engine against its geographic length, or the scene and manifest in the repository. Never work from remembered scale, because a rebuild can change it and every dimension, prompt and physics value built on the old scale is then wrong at once. If the scale is unverified, measure it or ask before building on it.

- Keep three numbers separate and labelled, the real dimensions, the in-game master dimensions at the verified scale, and any dimension labels printed on a generated sheet. Audit the printed labels against the master numbers, and when they disagree say in the prompt which labels are wrong and that the master numbers govern, since a builder copying the sheet labels models the wrong size confidently.

- Scale by parameter type when the world is scaled, lengths and wheelbase with the world, while mass, power, torque, gears and grip stay real so the vehicle still feels its type, and speeds and braking distances are calibrated and tested in game. At a verified 1:1 scale use the real measures throughout and say so, rather than carrying a scaling column nobody needs.

## Derive detail sheets from the canonical image

- Build a multi-view sheet and a detail sheet from the canonical image, by editing it or cropping and enlarging its regions, never by generating a fresh sheet of the same kind of subject. A newly generated detail sheet invents lights, panels and fittings that belong to a different object and misleads whoever models from it.

- Compare each derived sheet against the canonical image before showing it, checking silhouette, part shapes, colours and the details the user named. Regenerate or recrop when a panel does not match, rather than presenting it and letting the user spot the mismatch.

- Audit an exploded or multi-view sheet by counting before showing it, wheels, doors, mirrors, seats and controls against the counts the design allows, side-specific features on the correct side only, such as doors and their glazing, and chassis length and wheelbase against the canonical silhouette. Image generators duplicate parts and stretch the frame toward conventional proportions, and a sheet delivered with a known defect still visible just earns the same correction again, so regenerate until the named corrections actually hold instead of presenting it with a caveat.

- Deliver the standalone three-quarter concept, the multi-view sheet and each view as its own file in the chat by default, not only a sheet or an archive. The user forwards individual images to the builder, and a builder handed only a sheet asks for the independent concept before starting.

- Say when the open problem is fine detail rather than size. A long dimension list beyond the master numbers does not fix missing detail and can pull the builder back to reshaping a silhouette that was already approved.

- Sample colours and name materials from the canonical image when the user wants an exact match, including where wear or dirt concentrates. Colour names alone drift between builders.

- Build an interior sheet from several angles when the asset is used in first person, driver station, entry, aisle, overhead and close-ups of the fittings the user named with their exact side, such as a ticket machine on the right and a door camera screen at the far left. Specify truly transparent glass with a light tint, interior visible from outside and road visible from inside, never opaque black, and name the render order risk between overlapping panes.

## Alter a real badge subtly, never thematically

- Keep the badge recognisable through its original geometry, and change one small geometric element, an added bar, an extra small circle, a removed stroke or a shifted line. The user wants the real mark evoked with a subtle difference, not a new emblem.

- Never replace the altered element with a thematic pictogram such as local fruit, a leaf or a mascot unless the user asked for one. A themed substitution reads as a joke logo and gets rejected even when the rest of the sheet is approved.

- Preserve the badge material the user names, such as chrome metal, in every view and detail crop. A flat or coloured redraw of a metal badge is a different badge.

- Inspect the badge at detail crop size before showing the sheet and confirm the alteration is actually present and visible. An unchanged exact copy presented as altered forces the user to catch the one detail they already specified.

- Regenerate or edit the whole view when a badge must change in an existing image, and inspect it at full size for seams before showing it. A badge pasted onto a crop reads as a sticker however correct the badge itself is.

## Choose the modelling route by proof and cost, not by hope

- Rank candidate vehicles by shape when ease matters, boxy bodies with flat panels and near vertical glass first, and say plainly that realistic low poly proportions are usually easier for a scripted modelling agent than a chibi compression it must invent and keep recognisable. Curved modern bodies with wrap-around lights are where scripted modelling flattens and fails.

- Treat a coding agent assembling engine primitives or scripting a modelling tool blind as code, not modelling. Boxes with decal details and a scripted mesh with lifted stance and oversized tyres are the known failure shapes for a curved hero asset, and each retry burns heavy usage for a small polish of a bad base. When the user explicitly assigns that agent to build anyway, do not relitigate the route, and instead bind it with the phased structure-first build and its blockout gate below.

- State the expected usage cost and the failure risk before recommending any route that spends the user's tokens, credits or money, and pilot the single hardest asset first under whatever cap the user sets. One generation, judged by the user, before any batch, refinement loop or second asset.

- Stop the route after a failed pilot instead of iterating the whole set. Recommend the cheaper proof next, a free tier of a specialist image-to-3D generator, a ready-made base model the licence allows modifying, or parking the asset as provisional, and check licence, region, hardware and export format before naming any of them.

- Evaluate a generator the user brings on its claims that matter here, separate named parts, reference image support, game engine export, free tier limits and output licence, and say which claims are marketing until the pilot proves them. A tool aimed at other engines can still serve if it exports a format the project imports.

- When the user generates the pilot themselves to save tokens, guide them one screen at a time from their screenshots, name the exact next control, keep them on the free plan, and check the shown cost before they confirm generation. Review each screenshot before the step that spends anything.

- Feed the generator distinct single views of the one asset, not a multi-view sheet, when it accepts several references. A sheet of many views in one image can confuse which object and angle it is copying, and every reference must already carry the approved badge and proportions.

## Inspect the returned mesh before integration

- Open the delivered model file and report what is actually inside, named parts, whether wheels are independent with usable pivots, how many textures exist and which parts are flat colour. A good-looking render can hide fused wheels or untextured bumpers that read as straight walls in game.

- Judge the render with the user before spending on integration, and judge again in the engine with game light and camera before calling it approved. A dark viewer understates colour and lettering, and a commit only proves the file landed.

- Separate polish from reshaping in the integration prompt. Materials, decals, bumper relief, mirrors, stance and light interiors are polish an integrator can do without modelling. Body shape and a generic front or rear are not, so name them as report only rather than letting the integrator invent a fix.

## Fill the physics sheet on the same schema every time

- Reuse the established parameter schema in the same order and count for every vehicle, and verify the numbered entries match the promised count before delivering the file. A sheet that silently drops or renumbers fields cannot be applied beside the others.

- Identify the exact model, years and variant first, then mark each value as documented real, calibrated for the game, or already in the game. Never present a reasoned value as a documented specification, and say which source settled the documented ones.

- Keep behaviour true to the vehicle type whatever control scheme the user sets, arcade inputs or realistic driving, so mass, centre of gravity, traction, load and surface grip make a bus, truck, rally car and rental car feel different. Stylised proportions change the look, not which vehicle it behaves as.

- Require every new field to change behaviour with a test or measured comparison that proves the effect. A longer parameter list of decorative values does not improve the driving feel.

- Name the driving feel in plain terms beside the parameters, heavy and clumsy for a bus, with the behaviours that prove it, slow acceleration with inertia, long braking, body roll, rear wheels cutting in, overhangs invading on turns, slow steering and engine braking downhill. The feel should read in the first seconds of driving, and the acceptance drive tests those behaviours, not only that the route completes.

## Write the handoff prompt with the user's constraints intact

- Carry the user's stated limits into the prompt exactly as given, which tool or agent generates, which one tests and captures, any usage cap or effort level, and what must not be mentioned or assumed. Never replace a stated cap with an unlimited instruction, and never invent one the user did not set, including an unlimited use clause or a fallback for when usage runs out. When no cap is stated, leave it unstated or ask, because the division of labour between agents is task-scoped and can flip between one prompt and the next, from no coding agent at all to that agent building under supervision.

- Add no restriction the user did not ask for, such as free sources only or a licence register, even when it sounds like good practice. An unasked clause changes what the builder may use and the user has to spend a turn removing it.

- State the single objective and what stays untouched, other systems, sound, interface and flow, so a focused modelling task does not spread into work the user fenced off.

- List the fine detail still missing as concrete parts, lights, fittings, seams, hardware and surface wear, drawn from comparing the current model against the canonical image. Vague calls for more detail return another near miss.

- Confirm the executor, the prompt recipient and the exact image set before building anything from a short ambiguous instruction, and write the prompt for that recipient. Doing all of a list can mean a pack for the user or a prompt for their other agent, a screenshot with a short question can be headed to a plain chat asked for an opinion rather than the builder asked to execute, and the complete photo can mean one asset set or every asset together. Name the candidates in one short question instead of building the wrong deliverable, since a prompt written for an intermediary loses detail at each relay.

- Answer a question as a question first, with a recommendation and its tradeoff, and wait for the user's yes before integrating it into the prompt. A tentative suggestion phrased as a question, such as skipping intermediate captures to save tokens, is the user asking whether it is wise, not instructing the change.

- Name the reference images already passed to the builder when the user says to use those, list them in the prompt, and tell the builder to ask for any it no longer has in context instead of generating or searching for replacements. Regenerated references drift from the approved design the whole prompt exists to trace.

- Carry the user's narrowed scope into the prompt exactly, which blocks run, in which order, and which are deferred until they say so. Never reoffer deferred blocks inside the prompt or after delivering it.

- Deliver only the prompt when the user asks for only the prompt, with no extra images or commentary around it. Deliver the complete updated prompt when they ask for the whole thing or ask to add something to it, with the addition integrated where it belongs, rather than a fragment for them to paste into an earlier version.

## Build structure first, then detail, in named phases

- Structure a professional build in phases that trace the structure before adding detail, blockout at master dimensions with wheelbase, overhangs, collision and a driving test, then body shell, exterior, chassis and wheels, driver station, passenger interior, materials, and optimisation and integration. Detail never covers a structural defect, and a phase that does not match is corrected in that phase.

- Define professional or commercial level concretely when the user asks for it, exact verified measures, clean topology with no duplicated faces or inverted normals, named parts with correct pivots, coherent materials, legible lettering, complete functional interior, measured performance with levels of detail, correct collisions, working physics and green tests. The label alone lets a builder deliver an amateur model and call it finished.

- Gate the build the way the user chooses on token cost. Intermediate captures cost tokens, so when the user wants none, require a numbers-only text check after the blockout phase, box measures, wheelbase, overhangs and whether the test route completed without clipping, then stop for their approval before the remaining phases run straight through to the final result.

## Set the acceptance test before generation

- Require captures from the same angles as the reference views, placed beside the canonical image, plus close-ups of the details that were missing, unless the user has chosen the numbers-only gate to save tokens. Resemblance is judged against the image, not against the builder's description of it.

- Require one version iterated until it matches instead of variants for the user to choose between, unless the user asked for options. Variants of a wrong silhouette do not answer which detail is off.

- Judge a returned model against the canonical image and name the specific differences that remain, in the user's terms first. Confirm what improved before listing what still fails, so the next prompt targets the real gap.

- Keep sound, physics and other systems in the acceptance test only when the user put them in scope. A model that matches visually can still be rejected for work nobody asked to change.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) for delivering reference sheets and prompts into the project repository when the builder works from there.

- [GitHub Write Access Check](~/workspace/custom-connectors/custom.github_write_access_check/CONNECTOR.md) for confirming the upload route before promising image files will land in the repository.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Split generation from testing between tools or agents when usage is capped, so the expensive generator runs once on a complete specification and cheaper iteration happens elsewhere.

- Tier the assets before choosing tools. Reserve the specialist generator for hero assets that must match a sheet, use ready-made models for traffic and world props, and use local or single image generators only for simple unique props whose unseen side and lettering do not matter.

- Freeze the canonical image, sheets and measurements into the repository beside the model, so later sessions compare against the same reference instead of regenerating one.
