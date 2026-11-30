# Blender Explainer Build

## Build the scene from ready-made assets

- Start from the reference video the user shared and copy its beat structure in your own wording, then list each beat as a shot before you build anything.

- Audit the reference video frame by frame before you build, because narration alone hides visual hooks.

- List each visual hook you see in the frames beside its beat and check the build plan carries it, because a hook missing from the plan stays missing from the render.

- Prefer ready-made CC0 models for animals, trees and fences over modelling characters from primitives, and check the licence of every asset before you use it in a video that will publish.

- Model every character, animal and hero object you build yourself — never assemble one from raw primitives. A body of scaled spheres, cones and cylinders stuck together reads as a blobby toy at close-up range and fails the still gate. Build with parametric lofting along a spine, extruded profiles, layered curved ribbons and bevelled edited mesh instead, the way the Ayam v2 hen is built (`ayam_v2_builder.py`, kept as a permanent library asset: one lofted body, one S-curve neck-head loft, an extruded serrated comb, ribbon tail feathers, toed clawed feet, and head, wing and tail pivots for animation). Primitives are allowed only as starting stock you then edit, for minor parts whose shape genuinely is that primitive (eyes, eggs), or for non-hero background dressing. Judge every self-built character from a close-up still at the gate before it enters a scene.

- Credit a CC-BY asset in the video description when you publish with it, and keep the licence note beside the asset file.

- Start from the shared common.py foundation that made guardrail work for the house, the mannequin character, materials and strata, and do not rebuild those from plain bpy calls alone, because a build that starts from scratch re-learns the defects the shared foundation already fixed.

- Write a measurable craft spec for every beat in the production brief before you build, naming the close-up share, the subject height in frame, the character pose for that beat and the set contents for that location, because a brief that only says follow the skill lets the producing agent pass its own quality.

- Match the measured reference rhythm (2026-11-30, from the 46-shot HOWCOME Yakhchal teardown): hard cuts at 0.35 to 0.55 shots per second with a median shot of 1.5 to 3.0 seconds and no shot over 6.5 seconds, a static or barely drifting camera inside each shot, deep focus with the background kept sharp, one large subject per shot, and an articulated protagonist acting in every beat. Do NOT use shallow DOF (f/2.0 to 2.8) or an always-moving camera as defaults, because the reference uses neither and they make the set read as a miniature. Shot types are spread roughly evenly (top-down, cross-section with colored arrows, wide establishing, medium character action, prop-score close-ups); the old 60 percent close-up rule is withdrawn. Numbers and the full spec live in explainer-3d `references/howcome-yakhchal-spec.md`.

- Judge environmental richness from the still image itself, not from the absence of geometry defects, because a frame that is correct but empty fails the standard.

- Leave no more than 40 percent of a yard frame as flat empty ground, and fill it with a fence, vegetation and plausible work props for the scene, because an empty yard reads as uninteresting even when every technical check passes.

- Give cut soil a textured named strata finish with dark topsoil, orange-brown clay, golden sand and blue-grey loam plus embedded stones and roots on the cut face, because a single plain cream soil wall is a defect.

- Grade to the genteng and kandang level with raised saturation and contrast, a clear directional sun shadow and saturated character accents, and use tighter framing with a large single subject instead of a distant wide (a static camera is fine, cut instead of drifting), because a pale flat palette reads as unfinished. Target the reference palette: saturated warm sand against deep blue sky with volumetric clouds by day, readable blue-violet dusk at night.

- Scatter detail such as grass tufts and plants across the yard, and keep scatter out of close-up zones where chunky shapes would read badly.

- Tint pastel vertex colours darker in the material when bright daylight washes them out, and check the tint in a rendered still before you commit to a full render.

- Keep wire mesh fine and keep it clear of the house, and check the roof line in a wide still because a roof that cuts through the house is a fail.

- When a large flat plane such as wire mesh, a floor or a wall shares space with a building, render a still from the final camera on the building beat and cut the plane around the building footprint from the start, because a plane that passes through the building is a recurring defect the user has already caught twice.

- Turn off cast shadow on mesh and grid objects and test the mesh texture density in a still at render resolution before the full render, because moire and shadows from netting read as a defect in the final frames.

- Treat every user-caught recurring defect pattern as a named item on the next gate checklist, not just a note, and check it explicitly on every new build, because a general read of the lessons file does not stop a known pattern from returning.

- Stage a static animal with whole-body posing when it has no rig, and pose it so the action reads from the camera you will render.

## Build to the 80 to 90 second event hook standard

- Target 80 to 90 seconds of finished runtime with 8 to 9 escalations of different kinds, a re-hook about every 10 seconds and a mini-reveal at about 50 percent of runtime, because length without that escalation density reads as padding.

- Open frame 1 with a visible event, an action or a wrong method failing first, and put a 1 to 3 word overlay on that first frame, because a statement card as the hook loses viewers in the first seconds.

- Name the title after the visible hook event or contradiction, not after the topic alone, because the title must promise the event the viewer sees in frame 1.

- When a new script or version moves the action, recheck every affected camera from zero instead of trusting the camera inherited from the previous version, because an inherited camera does not follow action that moved.

- Hide any segment that sits between the camera and the subject during a beat, such as a front wall, a roof plane or a fence, and restore it after the beat, because an occluding segment hides the action the beat exists to show.

- Fix the light for a beat at the action location and never parent it to a character who leaves the frame, because a light that leaves with the character leaves the beat dark.

- Give every dark or night beat a fixed light source inside the frame at the action and measure the luminance of the night beat frame range, and fail the gate when the subject is unreadable in the still, because darkness must never swallow the subject.

- Make every wide background read as land with a layered fence and vegetation reaching the horizon in a green and brown palette, and keep any dark blue horizon band out of the frame, because a sea-like band makes the set read as a toy island.

- Dress every wide shot with varied trees, shrubs, stones and work props and vary the ground texture and colour across the yard, because a flat uniform ground reads as empty even when the geometry is correct.

- Apply the Release Perfect gate before any release and hold a video with any known visual defect, however small and however close the publish slot, until the defect is revised and passes review again, because the schedule moves and the quality does not.

## Animate to the HOWCOME standard (measurable gates, 2026-11-29 — LESSONS #63)

- Map every voiceover line to one visible body verb in the build brief before you build (pouring, climbing, digging, lifting, sleeping, shivering), and fail any beat whose only action is the character standing or the camera staring at a building, because a diorama beat reads dead beside HOWCOME's acting mannequin (Yakhchal teardown frames: the protagonist kneels and reaches into the ice, pours, climbs, sleeps).

- Give every hero action an anticipation of at least 3 frames before the main move and a follow-through or overshoot at the end of it, and set camera and hero-object motion to bezier ease curves, never linear interpolation, because linear motion reads robotic and a move with no anticipation reads weightless.

- Add secondary motion for every invisible process the narration names — heat, air, water, smoke shown as moving particles, arrows or flow lines inside the scene — because a process that is only narrated is invisible on screen.

- Keep idle micro-motion (breath, small sway, cloth or foliage drift) on characters and set pieces that are nominally still, and fail any span longer than 1 second in which nothing in the frame moves, because a frozen frame reads as a render error.

- Cut to a new shot every 1.5 to 3 seconds on average (median 2.2 s in the reference, 0.35 to 0.55 shots per second, at most 15 percent of shots over 4 seconds, none over 6.5 seconds) and meet the shot-type quota of at least 15 percent each for top-down, cross-section with arrows where the topic is a structure or process, wide establishing and medium character action, and never repeat the same angle and distance in two consecutive shots, because a static camera on a static subject is where viewers swipe away. Run `ref-teardown/tools/ref_compare.py` on the assembled video; any FAIL line blocks upload.
- Draw every invisible process as a large 2D-gradient arrow that moves into the cutaway shot (red for heat, blue for cold or wind) and keep one color per process for the whole video, because the reference carries its physics with arrows, not text.
- Burn captions in the measured reference style: all lowercase, white, bold geometric sans, no box, centered at about 65 percent frame height, 64 to 72 px at 1080 wide, 1 to 3 words per card with words accumulating in the same card, one fixed position for the whole video.

- Show time passing visually whenever the script crosses hours, days or seasons — keyframed sun elevation or a day-night cycle, moving shadows, or a calendar or season marker — because an unmarked jump from day to night reads as a continuity error.

- Build one repeated score prop — a visual state marker, not necessarily a number or a thermometer — and show it at least 3 times with its STATE changed as the escalation climbs (a counter dropping 20 to 19 to SAFE, a bucket filling, a water line rising, rings stacking as a well deepens, a crack spreading), because progress that reads with the sound off is a visual re-hook (the HOWCOME thermometer is only one form of it; the full rule is the prop skor gate in explainer-3d section 3A).

- Make each escalation step visually distinct — a new structure, a new material, or a shot type not yet used in the video — and fail an escalation that repeats the previous step's visual under new narration, because sameness reads as padding even when the words advance.

- Extend the pre-render still gate with one mid-motion frame per action beat, sampled near the middle of the action's frame range, plus a per-beat animation checklist (anticipation present, ease not linear, secondary motion present, idle alive, body verb matches the line map), and fail a beat whose mid-motion frame reads as a still pose, because pose stills alone cannot prove the motion is alive.

## Animate without silent drift

- Key the from state at the start of every animated segment and pin the value at each segment boundary, because sparse keyframes with bezier curves drift silently across the timeline.

- Toggle a parent and its children out of a shot with scale keys, because an animated hide in Eevee does not cascade from a parent to its children.

- Bake the size of a plane into its mesh before you scale-keyframe it, because a plane keeps its size in object scale and collapses when the scale key runs.

- Key sun elevation on the Sky Texture node itself, not on an input socket.

- Move a keyframed camera by inserting a new keyframe at the frame you want, because a direct location set is ignored at render time.

- Lock the camera for each beat in a still before you render the full clip, and render the still again after any camera move.

## Light and shade it the Blender 5.3 way

- Set the sky type to MULTIPLE_SCATTERING, because Blender 5.3 no longer offers the older sky type.

- Set the frame rate on scene render fps, and confirm it matches the voiceover timing before you render.

- Overwrite both default elements of every fresh ColorRamp, because the untouched white element at 1.0 washes out the material.

- Start the physical sky and sun at world strength 0.25 and exposure minus 1.6, and check the result in a still before you render.

- Keep the render resolution and sample count modest for a full video, and upscale after assembly when you need a sharper master.

## Render on the Mac and QC before assembly

- Render on the Mac through the SSH helper recorded in TOOLS.md, because the Mac is the established render path for Blender in this setup.

- Check AC power with pmset before every Mac stage, and start a render only while the Mac is on AC power, because one Blender render drained the battery from 100 percent to 41 percent and a render on battery can drain the machine dead.

- Run only one big render at a time on the Mac, and queue the next stage instead of starting it in parallel, because two renders competing on one 8 GB machine stall each other and the user has ordered them stopped.

- Wrap every Mac stage under caffeinate, including Blender, Remotion finishing and long encodes, because a stage launched without caffeinate let the Mac sleep mid-render once the earlier caffeinate released.

- If the Mac returns to battery power in the middle of a queue, stop the next stage and report it instead of continuing, because the AC-only rule applies to the whole queue, not just the first render.

- Prevent the Mac from sleeping while it renders with caffeinate while it is plugged in, and remember that a closed lid pauses a local render because the machine sleeps.

- Render QC stills for every beat first, fix what the stills show, and only then start the full frame render.

- Run a raycast obstruction sweep before the full render (LESSONS #70): for every camera keyframe, cast from the camera position to that beat's hero target with the depsgraph; any fence, wire, wall or post mesh crossing the sightline means the shot is reworked (move the camera inside the space, or hide that occluding segment for the beat's frame range). A still-gate pass on showcase frames does NOT clear this sweep — obstruction between showcases is exactly what it catches.

- Build wood and wall materials without Wave Texture as the primary pattern (it renders as stretched zebra stripes): use Noise Texture scaled along the grain axis with Object or Box coordinates, per-plank hue/value variation, bump 0.15–0.35, roughness at least 0.75 on natural surfaces, and a 0.005–0.02 m bevel on box edges.

- Do not let the producing agent pass its own visual quality, because self-passed craft rules are what let quality drop while every technical gate passed.

- Judge visual quality as a separate gate from freedom from defects, and pass a build only when both gates pass, because a frame can be free of defects and still not be good.

- Decide the visual quality gate from the final frames, judged by the main agent side by side with the genteng and HOWCOME standard frames, and report the result to the user with the proof frames, because a still-by-still pass cannot judge whether the assembled video looks good.

- Watch the assembled video end to end before you hand it over, because a still can look readable while the assembled video looks wrong.

- Check every wide shot for a roof attached to its walls with the ridge covered and nothing floating or protruding, because wide shots expose construction a close still hides.

- Set a watcher that checks render progress every 15 minutes and reports progress without waiting for the user to ask.

- Give every new version a distinct filename and keep the proof frames beside it so a fix is visible.

- Run the voiceover timing and the caption overlap audit from the shorts_build_qc skill before assembly, and do not ship a video that fails the overlap audit.

- Confirm the watermark, the duration and the loudness in the assembled file before you hand it over.

## Available connectors

- Tailscale for reaching the Mac over the private network.

- Use muse.connector_search to find other connectors and muse.skill_search to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with Custom Connectors and MCPs, or build a custom connector.

## Alternatives for better results

- Rebuild a weak scene with ready-made assets instead of patching primitives, because modelled detail reads better than added geometry.

- Cut the full video into beat stills first when a render is long, because a still costs seconds and a full re-render costs about an hour.

- Ask the user to confirm a full rebuild versus a polish in one line before you spend hours rendering, because a rebuild changes the whole timeline.