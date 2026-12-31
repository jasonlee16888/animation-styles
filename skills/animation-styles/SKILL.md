---
name: animation-styles
description: "百变动画屋 / Anime Studio. Choose one of 100 illustrated animation styles, then make a story-specific animated film with custom code or a video model. Use for animation, multi-shot direction, custom character voices, Japanese dubbing, voice-over, mouth animation, video APIs, storyboard JSON, 动画短片、画风选择、代码动画、视频模型、分镜、全片风格一致性、角色配音、旁白、日语配音、口型同步. Includes Kling, HappyWan, Seedance, Wan, MiniMax, Veo and more."
---

# 百变动画屋 · Anime Studio

Make the requested animation. Use the user's language. Version 1.2.0 includes an offline gallery with 108 voice auditions and a three-language dialogue demo plus narration. Under Watch film / 看样片, the gallery has a 72-second B03 film and a synchronized comparison of the same white cat in H01, B03 and H08. Style is an art direction, never a script or a list of permitted subjects. When the user asks for a finished video, deliver a playable file if possible. A prompt, a reference plate or a motion test alone does not meet that request.

All commands below run from this installed skill's directory. Resolve it from this file. Save work under a new directory in the user's project. Use new filenames. Python 3.9+ runs the offline prompt and request previews with the standard library. For local frames install `requirements.txt`. Use FFmpeg with libx264 and ffprobe for video, reference export and inspection.

Check the local installation with `python3 scripts/studio.py doctor`. This runs offline. For a three-shot exercise see [Luna's film](examples/luna/film.en.json) and [小满的角色卡](examples/luna/cast.zh.json). The offline gallery can reopen a film JSON or load the current 3- or 24-shot example. The scene in [A Little Passage / 一叶归航](examples/luna/README.md) is a working, editable example of changing how a character is drawn without changing identity. For a new story, design fresh geometry and motion to match the cast card.

## 1. Understand the film

- Extract subject, action, setting, tone, duration, aspect, audience, language, constraints, references and preferred tool. Keep the user's choices. Infer unimportant details. A simple unspecified sample can be a 6-second 16:9 shot at 24 fps. A story needs enough beats to change the outcome.
- If a style was named or shown, honor it. Otherwise choose the closest one and explain why in a sentence. Offer a short list only for a selection request. Search real records using `python3 scripts/style.py list "keyword"`, inspect `python3 scripts/style.py show B03` or open `assets/gallery.html`. The gallery also exports film JSON.
- For an original subject, author it. Never replace a concept with the nearest preset, or insert a courier, train, butterfly, or catalog example by default. When the user wants the character in a specific plate, retain that design.

## 2. Define one visual language across the timeline

**The creator owns the casting decision.** Keep the requested characters when changing styles. The gallery supports up to three reusable characters with names, traits, optional images and optional voice profiles. Load a saved [cast card](references/characters.md) with `--cast cast.json` or use a textual `characters` array. Separate identity, style and opening composition. Do not introduce the subject from a style plate unless requested. For original character artwork, match face, markings, proportions and clothing before animating.

Use `references/styles.json` for the selected record. Read look, palette roles, framing, motion, negative constraints, rendering method and cadence. Inspect both illustrations when visual tools are available.

```sh
python3 scripts/studio.py reference B03 --out reference.png
python3 scripts/studio.py reference B03 --proof --out comparison.png
```

The first is a style illustration. The second shows the same letter scene across the collection. Sheets are arranged A–J, five columns by two rows per sheet in ID order. Only ever use the single relevant tile. Match line weight, silhouette, ink, surface, shadow boundary, lighting, texture size and depth cues. Use references to guide the treatment without introducing their subjects.

1. Write a short design specification with unchanging proportions, orientation, colors, clothing, props, identifiers and light direction. Use one global style ID, one anchor and one treatment. Carry it through foreground, background, titles, effects, transitions and the final frame. Change styles only when the user explicitly wants that.
2. Build the opening pose, action and result of every shot. Document physical contacts, camera direction, depth, framing and the precise pose or object position at the cut. Connect the outgoing pose to the next opening. A feature film or an action shot needs character acting and movement, not a slideshow.
3. For a full-quality shot, create an actual frame of this film first and compare it with the selected art. Match the material and mark-making as closely as the palette. For a multi-shot film, validate a wide and a close view before expanding. Respect any explicit preview checkpoint.
4. Use a director JSON with `style`, `language` (`zh` or `en` for instructions, original scene text preserved), `ratio`, `anchor`, `treatment`, `negative` and `shots`. Each shot needs `scene` and `seconds`. Optional fields include `camera`, `framing`, `physics`, `beats`, `handoff`, `negative`, `caption` and `narration`. Keep all global fields outside shots. See [director guide](references/directing.md).

## Cast the sound before animating

For spoken films read [the voice guide](references/voices.md) and [the speech adapters](references/speech-providers.md). Honor a request for silent pictures, music and effects only or subtitles only. Never turn a letter, title, existing caption or legacy `narration` field into speech automatically.

1. Write separate timing and performance directions for each speaker. Give each speaking character a stable name and one `voice`, independent of style. The optional narrator has a top-level `narrator` profile. Select an authorized voice ID per speaker. Honor the requested language even when the written brief and captions are in other languages. The gallery has 100 Mandarin, 5 Japanese and 3 English local auditions. Cloud catalogs are separate.
2. Put lines in each shot's `dialogue` array. Specify `speaker`, `text`, `kind`, `start`, `end` and optional translated `subtitle`. Time from the beginning of that shot. Use `onscreen` only when the speaker is visible. Keep their mouth readable throughout and the listener's mouth at rest. Use `offscreen` for someone outside the frame, `thought` for inner speech and `narration` with `@narrator` for the storyteller. These three never animate a mouth.
3. Preview with `python3 scripts/studio.py dub --film film.json --fps 24`. Render an authorized short audition with `--line 1 --render --out sound`. Listen for words, pronunciation and character match. Use `--submit` in place of `--render` only for authorized, potentially paid speech. For full synthesis remove `--line 1` and reuse that directory. A line that is too long needs an edit. Never cut words at a boundary. Preserve the voice lock and private cached takes.
4. For code, feed `sound/mouth.json` to the rig. The Python renderer accepts `--mouth sound/mouth.json`. Implement jaw movement with `stage.speaking.get(name, 0)` and pose with `stage.visemes.get(name, 'closed')`. Use exact character names. Inspect closures and vowel shapes against the actual recordings, and hand-time important dialogue with `visemes` as in [the Japanese example](examples/luna/dialogue.ja.json). The automatic track is an acoustic approximation.
5. For a video model, stage the mouth motion within the timed windows and audit speech timing after generation. A normal dub replaces sound and does not redraw an existing video. For close-ups that miss, revise the shot or use an approved lip-sync workflow. If the user wants native model sound instead, use `--native-audio` on a supported route and `assemble --keep-audio`. Native sound may change voices across cuts.
6. After the picture edit, run `python3 scripts/studio.py dub --film film.json --fps 24 --render --takes sound/takes --video picture.mp4 --out final`. Supply matching `--cast` or `--recordings` options throughout. Include authorized `--music` and `--effects` stems when requested. Check each spoken line, language, mouth visibility, mix, subtitles and cut before delivery. Mention AI speech when used.

## 3. Produce the film

Follow the user's route. If none is given, author and render locally when feasible. Never assume authorization to spend external credits or upload user material. Do not request secrets in chat.

### A. Original code animation

Use the current coding assistant, or one requested external writer. Prepare a complete brief and implement the story shot by shot. The brief does not render anything by itself.

```sh
python3 scripts/studio.py brief B03 "A diving bell breaks the cloud surface" --engine "Python / Pillow" --out brief.txt
python3 scripts/studio.py brief --film film.json --to agent --engine "Remotion" --out whole-film.txt
```

Build the scene in the appropriate renderer, including custom Python, Canvas, Remotion, Three.js, Blender or a tool the user named. Reuse one rig, palette and lighting system. For character action, articulate joints, solve support and follow-through, layer occlusions and stabilize features. For physical events, preserve volumes, paths, forces and timing. Never simulate the action with a pan, zoom, rubber distortion of a still or a series of swapped pictures.

For the included Python stage, author and inspect `scene.py`, then run the following with the actual style, duration and paths. `render.py` executes trusted code. Never run unreviewed downloads or generated text.

```sh
python3 scripts/render.py B03 --scene scene.py --seconds 6 --width 1280 --fps 24 --out film.mp4
```

To reproduce the included three-shot Luna film only, run `python3 scripts/render.py H01 --scene examples/luna/scene.py --seconds 8 --fps 24 --cadence 24 --width 1280 --out paper.mp4`. This example draws its own three settings. User-provided JSON guides new scenes, so implement any new character or action before rendering.

For a fast blockout only, `studio.py code` understands common bilingual motion cues and custom vector storyboards. Check its plan against the request. If a subject or action is missing, design new geometry instead. See [local rendering and writing models](references/render.md).

### B. Video models

Use `python3 scripts/studio.py providers` and [provider setup](references/providers.md). Choose a supported duration, shape and image role. Preview one complete request first. The preview is local. An appearance reference and a starting frame do different jobs. For composition or identity control, supply the actual opening image of this shot, never an unrelated catalog subject. Match every subsequent shot to that design. Text-only models may drift.

```sh
python3 scripts/studio.py video --film film.json --index 1 --provider happywan
python3 scripts/studio.py video --film film.json --index 1 --provider happywan --first opening.png --submit --out 01.mp4
python3 scripts/studio.py video --provider happywan --resume TASK_ID --out 01.mp4
```

Only perform the second command when the user has authorized that external job and material. Save the task ID immediately. If interrupted, resume or check the provider console. Never blindly resubmit. Review each shot before generating dependent shots. Normalize clips, mix only requested or authorized audio and add legible subtitles when appropriate.

For fractional cuts or a long edit, run `python3 scripts/studio.py prepare --film film.json --provider kling-omni --out shots`. This creates offline per-shot previews and a frame timeline. Check requested seconds and planned edit duration separately. Reuse the same explicit cast and style-image options for each submitted shot. Assemble with `--film film.json` to trim supported clips to the original cuts.

## 4. Check and deliver

```sh
python3 scripts/studio.py captions film.json --out film.srt
python3 scripts/studio.py assemble 01.mp4 02.mp4 --srt film.srt --width 1280 --out final.mp4
python3 scripts/studio.py inspect final.mp4
python3 scripts/studio.py review final.mp4 --film film.json --out review.html
python3 scripts/studio.py frame final.mp4 --at last --out last.png
```

Use `review` with a matching constant-frame-rate edit. It displays two reference plates and three decoded frames per shot. The interior sample uses brightness change. A bright flash or a camera move can displace the performance peak. Check the actual action as well. Use a previous frame only where the same camera setup continues.

Skip captions if there is no written track. Choose `--audio` for a replacement track or `--keep-audio` for native clip sound. The default is silent. For subtitles that must always appear, choose `--burn`. Check that the font preflight succeeds, then inspect decoded frames for missing glyphs, cropped lines and names.

Decode and watch the result. Inspect the opening, the action peak, the frames immediately before and after each cut and the ending against the same art. Check expression, limb count, hands, prop ownership, text, shadow direction, typography and camera continuity. Repair actual drift before delivery. Verify runtime, resolution, aspect ratio, frame rate and intended audio. Provide the video, useful project files, selected style ID and any remaining limitations. Distinguish local rendering, offline previews, mocked tests and paid service results.
