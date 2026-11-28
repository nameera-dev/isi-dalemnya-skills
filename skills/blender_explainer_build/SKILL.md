# Blender Explainer Build

## Build the scene from ready-made assets

- Start from the reference video the user shared and copy its beat structure in your own wording, then list each beat as a shot before you build anything.

- Audit the reference video frame by frame before you build, because narration alone hides visual hooks.

- List each visual hook you see in the frames beside its beat and check the build plan carries it, because a hook missing from the plan stays missing from the render.

- Prefer ready-made CC0 models for animals, trees and fences over modelling characters from primitives, and check the licence of every asset before you use it in a video that will publish.

- Credit a CC-BY asset in the video description when you publish with it, and keep the licence note beside the asset file.

- Start from the shared common.py foundation that made guardrail work for the house, the mannequin character, materials and strata, and do not rebuild those from plain bpy calls alone, because a build that starts from scratch re-learns the defects the shared foundation already fixed.

- Write a measurable craft spec for every beat in the production brief before you build, naming the close-up share, the subject height in frame, the character pose for that beat and the set contents for that location, because a brief that only says follow the skill lets the producing agent pass its own quality.

- Keep action beats at least 60 percent close-up or macro with DOF f/2.0 to 2.8, keep the camera moving, and keep an articulated protagonist acting in every beat, because a distant wide camera makes the set read as a miniature and a building-only beat is wasted scope.

- Judge environmental richness from the still image itself, not from the absence of geometry defects, because a frame that is correct but empty fails the standard.

- Leave no more than 40 percent of a yard frame as flat empty ground, and fill it with a fence, vegetation and plausible work props for the scene, because an empty yard reads as uninteresting even when every technical check passes.

- Give cut soil a textured named strata finish with dark topsoil, orange-brown clay, golden sand and blue-grey loam plus embedded stones and roots on the cut face, because a single plain cream soil wall is a defect.

- Grade to the genteng and kandang level with raised saturation and contrast, a clear directional sun shadow and saturated character accents, and use a tighter moving camera with a push-in instead of a static wide, because a pale flat palette reads as unfinished.

- Scatter detail such as grass tufts and plants across the yard, and keep scatter out of close-up zones where chunky shapes would read badly.

- Tint pastel vertex colours darker in the material when bright daylight washes them out, and check the tint in a rendered still before you commit to a full render.

- Keep wire mesh fine and keep it clear of the house, and check the roof line in a wide still because a roof that cuts through the house is a fail.

- When a large flat plane such as wire mesh, a floor or a wall shares space with a building, render a still from the final camera on the building beat and cut the plane around the building footprint from the start, because a plane that passes through the building is a recurring defect the user has already caught twice.

- Turn off cast shadow on mesh and grid objects and test the mesh texture density in a still at render resolution before the full render, because moire and shadows from netting read as a defect in the final frames.

- Treat every user-caught recurring defect pattern as a named item on the next gate checklist, not just a note, and check it explicitly on every new build, because a general read of the lessons file does not stop a known pattern from returning.

- Stage a static animal with whole-body posing when it has no rig, and pose it so the action reads from the camera you will render.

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
