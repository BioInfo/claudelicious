# Lessons ledger

One row per lesson or trap. Append when a review settles something or a render fails in a
new way, in the same session. Source is where it came from. This file is the point of the skill: it is how the next film starts higher than the last.

Sources: `prior-skill` = an earlier explainer-video skill;
`notes` = earlier review notes; `teardown` = a teardown of viral model-made explainer videos.
Film slugs (`film-a`, `film-b`, `first-film`) name the film where the lesson was learned.

## Lessons

| Lesson | Source |
|---|---|
| A flash-tier image model was good enough for plates; the pro tier is not the default | review |
| A painted plate with a slow camera move and voice over it is not an explainer; two talking scenes over a backdrop do not make one. Every line needs code-drawn action over the plate (simulation, particles, in-world type) filling 60-85% of frame | review, film-b |
| Look chosen: film A = lit 3D, shallow depth of field, haze, orange rim on navy; film B = painted editorial (watercolour, paper texture). Prompts kept as JSON sidecars beside each plate | review |
| Cinematic films drop the HUD furniture (corner crops, timecode, channel label); it reads as motion graphics, not film. Keep only the section label if anything | review, film-a |
| Judged too basic: a typographic/data scene is not a film. Do look-dev FIRST: 2 directions x 2 shots as Gemini Pro stills, pick the world, then prototype an IMAGE-LED shot (plate + motion + code overlay), never a text-only scene | review, film-a s01 |
| Spectacular over templated: research current standout Opus videos + subject explainers before each storyboard; Gemini plates OK for physical subjects; fold what we learn back into the skill after every film | review, film-b + film-a |
| Narration and music are required for explainers; without them it reads as a web page revealing itself a piece at a time | prior-skill |
| Section label lower-right | prior-skill |
| Text never jiggles: holds plus short eased moves, no slow zoom over text | prior-skill |
| Focus follows the voice: zoom or spotlight what the line names, dim and blur the rest | prior-skill |
| Show the real thing moving: click-through recordings of the real app | prior-skill |
| Cool animation like viral Claude explainers: kinetic type, counters to real numbers, self-drawing diagrams, packets on paths | prior-skill |
| Real numbers, dated, from the KIT.md truth section | prior-skill |
| Kokoro af_heart approved as the narration voice | prior-skill |
| Master every audio deliverable: strip TTS onset, 10ms/25ms fades, loudnorm I=-16 LRA=11 TP=-1.5 | notes |
| Verify audio for known artifacts by transcription, not by LUFS | notes |
| Narration high level, plain English, no stat dumps | notes |
| Real screen footage beats text cards | notes |
| Graphics must be real infographics, not words on a page | notes |
| An act that runs too long or goes silent gets tightened | notes |
| Subtitles off by default; --captions for muted autoplay | notes |
| Open mid-work, not on a title card | notes |
| Music bed about 0.15 under voice; music taste still open | notes |
| Narrate like a university professor; avoid Claudisms (staccato fragments, stat dumps) | teardown |
| Caption off the rendered audio, never the script | teardown |
| Tighten: a point that needs 10 seconds gets 10 seconds, not 30. Point lands in the first 10s; one idea per 8-15s scene; no news-recap opener; Kokoro speed 1.15-1.2; length is whatever the content needs. Spec: house-style.md "Signal density" | review |
| Treatment discipline: three candidate structures with the reason for the pick, a reason on every focus move, and a "differs from the last film" table where four of six rows must differ. The first idea for a subject is its cliché | review |
| Endings are a home run, never a cut-off: the last section wraps the thesis, builds to the final line, lands a visual climax on its last word (a bookend to frame 0), then a title end card while the music swells and resolves (`film.json "outro": N`). A hard cut on the last word read as a cut-off | review, film-a v7 |

## Traps

| Trap | Source |
|---|---|
| `"mblur": 8` turns any fast move (a 600px camera drop, a scale-in, falling cards) into 6-8 stacked ghost copies. The per-scene render does not apply it, so scene agents never see it. Fast moves become cuts or dips, or keep per-frame displacement small; the critic checks a full-size frame mid-move | critic rounds |
| Two defects no still frame shows: on-screen text that leaves before it can be read, and black frames mid-film. The critic packet now carries a text read-time table and a black-frame check, and the critic rules on every row | critic rounds |
| Scene cuts felt slow on every film, with a noticeable pause between scenes. Dead air at a cut = scene tail + next lead + the TTS's own ~0.25s clip padding at each end, minus the crossfade: 2.5+0.8+0.5-0.6 = about 3.2s. Defaults are now lead 0.35, gap 0.7, tail 0.5, crossfade 0.4, about 1.0s audible. Only the end-card scene keeps `[[tail 4.0]]`. Measure from `cues.json`, not by ear | review |
| Parallel scene agents share one scratch area: generic temp names (`p2.js`) collided between two scenes. The scene brief requires temp files under a per-scene temp dir (`films/<slug>/tmp/<scene-id>/`), and the parent greps each assembled `index.html` for other scenes' labels | scene agents |
| A scene agent ran the renderer's snapshot inside ANOTHER scene's directory to read its end frame. Read a sibling's end frame from `renders/<id>.mp4` with ffmpeg instead | scene agents |
| Kokoro misread a product name as an ordinary word. Check every brand or product name via KPipeline phonemes before voicing; respell it in `narration.txt` (split a compound into two words) and key the animation on the first word. When ASR "mishears" a word, check the phonemes first: often the transcriber was wrong and the voice was right | scene agents |
| Frame 0 of a film that opens mid-motion on real footage is a raw, unframed frame. Make any thumbnail or card from a deliberate frame (`ffmpeg -ss <end-card time> -frames:v 1`) and look at it first | review |
| The critic's freeze check was blind under film grain: `noise=allf=t` changes every pixel every frame, so freezedetect on the full frame reported 0.00s on every grained scene since grain shipped. Fixed in `lib/critic.py`: downscale to 160px + gblur before freezedetect (control: 3s still under grain, old 0 hits, new 3.0-6.0; slow pan not flagged). A zero from an instrument that cannot fail is not a pass | film-b s04 agent |
| LTX on a plate with a single accent-colour mark (one thin orange stroke) swept it into a near-full orange ring, so the 'judged good' colour was on screen before its cue. Grade the accent out of the clip (`huesaturation=saturation=-1:colors=r+y:strength=4`) and let code draw the only accent | film-b s01 |
| Gemini Pro plates: adding 'full bleed, no white border' pushed look B toward photographic; crop inside the painted border instead. A requested count of objects came back about half again too many, and the aspect came back square: never trust a count or aspect in a plate, draw counted objects in code | film-b |
| LTX i2v on painted (watercolor) plates: architecture and sky hold; abstract matter does not. Loose particles melted into a cartoon blob, and particles told to align into a line sprouted wires. Use LTX for camera and light on solid subjects; draw particle behaviour in code over the still plate | film-b |
| Music beds: the synthesized pad has 3s fades and duck_music added another 3s; the film ended on 2.5s dead air. Fades are now 0.5 in / 1.5 out | film-a critic r1 |
| Diagram scenes over a dimmed plate shrank the lead subject to 5-25% of frame; the cinematic look needs diagrams at 70-80% width with 60-150px glyphs, or they read as HUD | film-a critic r1 |
| Do not animate intermediate values the source never gave: they imply a measured time course that does not exist, a P0 even when the end value is right. Animate the build-up, print only the sourced end value | film-a critic r1 |
| One lower-third pattern (bold sans + orange italic word + mono caps over a bottom gradient) reused 8x read as template. Vary label treatment per scene: in-world callouts with leader lines, depth-placed numbers, chips | film-a critic r1 |
| Typing text under `mblur`: quantizing the length did NOT work (critic r2 still saw doubled glyphs, a re-centring line and a truncated string). What works: lay the FULL string out once, left edge fixed, and reveal it with a stepped clip-path (`inset(0 100% 0 0)` → `inset(0 0% 0 0)`, `ease: steps(N)`) on an inline-block. No glyph ever moves, so sub-frames cannot ghost. Verified on s01 v4 frames | film-a critic r2 |
| Music bed: two separate faults. (1) `music_volume` 0.16 on a −20 LUFS bed plus a ratio-8 duck measured −46 dB in narration gaps; 0.4 is the starting point. (2) `prepare_bed` loops a short bed with a crossfade, but beds end on their own fade-out plus seconds of near-silence, so a 2s crossfade left a ~5s hole at the seam (about six seconds of silence at the seam). The loop now trims to the audible body (`bed_body_end`, −40 dB) and crossfades 6s. Gate: `silencedetect=noise=-50dB:d=0.5` on the master returns nothing. Read the whole audio path before patching one function (a duplicate loop was first added in `duck_music`, then reverted) | film-a critic r2–r3 |
| A critic's fix is a hypothesis, not an order: one fix was relayed to a scene agent as written and contradicted a sourced fact in KIT. Check each relayed fix against KIT before it goes to a scene agent | film-a critic r3 |
| LTX-2.3 image-to-video via ComfyUI: 1376x768, 121f@24, 8 steps = about 3.5 min per clip; the subject's shape held across the clip | film-a look-dev |
| Motion blur: `"mblur": 4` strobes into 4 discrete ghosts on fast text moves (~50px/frame); `8` smears cleanly. Cost ~2 min render per 20s scene at 8. Keep fast text moves >=1.2s | film-a s01 |
| Check every figure in the brief against its primary source before storyboarding; a scene once credited a number to the wrong source | film-a |
| Research subagents hit the 30-turn ceiling before writing: brief them to write the report file FIRST as a skeleton and append, and cap searching at ~20 tool calls | film-b |
| `gsap.set` outside the timeline for hidden states | prior-skill |
| `fromTo` must include the visible opacity | prior-skill |
| Local woff2 fonts only; named system fonts get fetched substitutes | prior-skill |
| Zoom via scale plus counter-translate on two wrappers, measured after fonts.ready | prior-skill |
| Labels above y=993; text at least 22px | prior-skill |
| Element dropouts: HF_STATIC_DEDUP off and -w 1 | prior-skill |
| Gate: duration within 0.1s of cues.total, contact sheet at fps=9/dur, full-size frames, 1fps dropout sample, cue-timed focus check, numbers vs KIT truth, stillness PSNR >= 65dB | prior-skill |
| Verify audio per beat (volumedetect, transcribe each window) | notes |
| Never trust exit codes: a TTS tool has exited 1 on success; silent clips exit 0 | notes |
| Back up --out before a re-render | notes |
| Count-up stats: wait for the settled value before snapshotting | notes |
| Cursor dwell 800ms, centered targets, occlusion check, hover link CTAs | notes |
| Visual change every 3-5s in demos; demos crater past about 3 minutes | notes |
| Stage voiceover per beat, resumable | notes |
| Slow-motion clips stutter: a 24fps clip at `data-playback-rate` 0.4 changes frame every 2.5 output frames (3-2-3-2 cadence), and mblur does not hide it (it reads as a shuffle). Before the full render, retime each slowed clip with ffmpeg: `setpts=PTS/<rate>,minterpolate=fps=30:mi_mode=mci` (about 30s per clip), then set the tag's `data-playback-rate` to 1. New `<video>` tags should never carry a rate < 1 | review, film-a v7 |
| Kokoro misreads unusual names and abbreviations. Use the misaki inline override in narration.txt: `[word](/phonemes/)`. Check with `KPipeline(...)` → `.phonemes` before re-voicing | review, film-a v7 |
| Never give a scene element the class `stage`: the kit's token CSS styles `#root,.stage` with an opaque `background:var(--bg)`, so a `.stage` wrapper paints a navy sheet over every layer beneath it (one scene lost all its footage and overlays; the browser preview looked fine). Bisect a vanished layer with `hyperframes snapshot --at` plus `display:none` overrides, positive-controlled on a scene whose footage renders | film-a s06 rebuild |

## Legacy (do not follow)

| Superseded rule | Why |
|---|---|
| A one-shot film command and React-based long-explainer comps | Replaced by the new/voice/render/critic/assemble verbs |
| `silenceremove` caps dead air | No such pass; the lead/gap/tail layout keeps silence under about 1s |
| About 3 minutes for an explainer, as a target | Superseded by the signal-density lesson: 3 minutes is a ceiling; length is whatever the content needs |
| Narration lead 0.8s, tail 2.5s | Superseded by the cut-timing trap: lead 0.35s, tail 0.5s |
