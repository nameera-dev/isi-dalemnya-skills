# Animated Shorts Build and QC

## Run the daily improvement loop before producing

- On every production day, before generating anything, audit the channel's own published videos first: views against the channel's norms, retention and average view duration, and comments, starting with the newest release.

- Then scan the competitor and viral channels in the niche for fresh outliers and record the ATM evidence in the story package.

- Fold what the audit and the scan prove into that day's topic, hook, title, packaging and pacing instead of producing from habit.

## Pass the research gate before you spend credits

- Record the research evidence in the story package before you generate any Flow clip.

- Use ATM proof from a comparable video that outperformed its own channel or a rising trend that fits the mocked then proven right formula.

- Run the hook through the hookscore tool in the yt-script skill and lint the title and thumbnail text as a pair before production, and rewrite or drop a weak hook instead of producing it.

## Build to the 45 to 55 second template

- Target 45 to 55 seconds of finished runtime, because the channel diagnosis showed viewers leave at 26 to 32 seconds on 67 to 71 second videos and miss the final line reveal.

- Open frame 1 with the hook as a visible statement, not a question that takes about 6 seconds to land.

- Re-hook every 10 to 12 seconds with a new concrete turn in the story, so a viewer who stays past one beat has a reason to stay for the next.

- End with a loop seam that sends the viewer back to the opening line, so the Short replays instead of ending flat.

- Favour stories with a concrete humiliation and a measurable vindication, because Kariko held 74.6 percent stayed while the channel sat at 68.4 percent.

- Cut the script to fit the template before you rebuild anything, because Shechtman cut from 205 to 148 words and reused every clip with zero new Flow credits.

## Hold the middle: retention corrections (2026-11-28, LESSONS #48)

The channel's ceiling is mid-video retention: stayed-to-watch peaked at 74.5 percent and average view duration at about 54 percent of runtime, while million-view story Shorts hold 80 percent or more stayed and 70 percent or more of runtime. Apply these corrections to every script and build from Post-it onward:

- Make the two escalations structurally different from each other — different setting, different stakes, different kind of failure — because two similar escalations in a row are where the average viewer leaves; the second escalation must not read as a repeat of the first.
- Place a mini-reveal at 45 to 55 percent of runtime: a concrete fact or reversal the viewer did not expect, separate from the final-line reveal, so the middle carries its own payoff instead of only transporting the viewer to the end.
- Vary the visual state at least every 2 seconds inside a segment (reframe, punch-in, prop or character change) even when the underlying clip is one continuous shot, because a static frame across a whole line bleeds viewers.
- Front-load the most surprising concrete detail into the first half; never save every good fact for the last third.
- Treat the companion comment's question as part of the retention system: post it within minutes of go-live and reply to every viewer comment in the first hours, because comment depth is a re-seeding signal the channel currently gets almost none of (best video to date: zero viewer comments).

## Time the voiceover before you build

- Put only the script in the AI Studio text block and put the style in the Style field, then download the WAV file immediately before you retry anything.

- Measure the finished voiceover with faster-whisper ASR and retime every shot and caption to the real sentence boundaries.

- Compare the faster-whisper transcript of the finished voiceover against the script word by word and do not mark the voiceover gate passed until the transcript matches the script, because duration compression and word timing extraction are not proof the words match.

- Trim silences longer than 0.28 seconds to 0.32 seconds and speed the audio with atempo when the voiceover runs longer than the target, then run ASR again on the processed audio and retime to the new boundaries.

- Switch to the other signed in Google profile for AI Studio generation when one profile hits its daily quota instead of stopping or waiting for the reset.

## Generate shots without baked-in defects

- Add an explicit no text, no words and no labels constraint to every Flow prompt, and add a no photorealistic people and no photorealistic hands constraint to every prompt.

- Avoid extreme close-ups of hands in any shot.

- Keep key shots on Omni 1.2 Flash and use Veo 3.1 Lite only for character-free wide shots that can carry two adjacent narration lines, and keep the clean budget near 112 credits with about 130 credits allowed including regen buffer.

- Download every clip through Flow's free 1080p upscale and run only one upscale job at a time.

- Keep Flow as the primary pipeline and treat the built-in video generator as a second lane for a full video only when it is anchored on real frames.

- Lock a character sheet before you generate any Flow clip and use it as the reference for every scene, because Flow has no memory between clips and text-only prompts re-invent characters in every scene.

- Keep every clip that shows a character in one model family for one video, because mixing Omni and Veo families was the biggest source of character drift in Shechtman and the boss hair changed from grey to brown between scenes. The only Veo exception is a character-free wide shot, which carries no character design to drift.

- Generate Flow clips in story order and use the last frame of each finished clip as the first frame or reference for the next scene, because the last frame carries the character design forward when Flow has no memory.

- For a time or place jump in Flow, anchor on the character sheet or an approved still instead of the last frame, because the last frame belongs to the old time or place.

- When you generate with the built-in video generator, build an image storyboard first and animate only approved stills.

- Make a character sheet first that fixes each character design and expressions, then make one keyframe image per shot and QC each still for character consistency and baked in text before you animate it.

- QC rendering style as part of character consistency: every keyframe must render the characters the same way (for Told You So, soft-shaded 3D stickmen inside 3D toon sets). A single flat 2D panel among 3D panels is a fail and gets regenerated, even when the design and props are right.

- Lock the limbs across every keyframe: for Told You So the standard is thin black stick arms and legs with simple black ball hands and line feet in EVERY panel. Clothing is only a torso shape and headwear, never sleeves, gloves, pants or boots. A panel with rendered arms, fingered hands or booted legs is a fail and gets regenerated.

- When you generate with the built-in video generator, anchor every clip on its own approved keyframe and never chain snapshots across clips, because chaining compounds character drift across a full video.

- Regenerate a still when a design drifts instead of regenerating a clip, because a still is far cheaper to redo than a clip.

- Judge a Ricks-like panel by its characters and its set together, because flat stickmen alone are not Ricks-like without a lit 3D toon set with warm golden window light against cool purple shadows.

## Build captions that cannot overlap

- Build word-pop captions only from faster-whisper ASR of the actual processed voiceover, never from the script word count.

- Clamp each caption event end to the next event start and enforce a minimum duration for every event.

- Run a programmatic overlap audit on the finished caption file and fail the render when any overlap exists, and do not ship a video that fails this audit.

## QC the finished video before it ships

- Check frames from every shot, not just posters, and look for photorealistic people, photorealistic hands, baked in text and name labels.

- Sample caption dense moments in frame QC, not only a few timestamps spread across the video.

- Confirm the circular logo watermark sits top right at 120 pixels and 65 percent opacity for the full duration and confirm the final line is never cut.

- Give every new version a distinct filename and keep the proof frames beside it so a fix is visible.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Regenerate a defective shot with a corrected prompt instead of patching around it in the edit, and keep the regen inside the credit buffer.

- Use the retention and audit tools in the yt-retention and yt-audit skills after publishing so the next story package starts from real performance data.
