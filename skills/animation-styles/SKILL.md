---
name: animation-styles
description: "百变动画屋 / Anime Studio. Choose one of 100 illustrated animation styles, then make a story-specific animated film with custom code or a video model. Use for animation, consistent multi-shot art direction, prompt design, video APIs, storyboard JSON, 动画短片、画风选择、代码动画、视频模型、分镜、全片风格一致性. Includes Kling, HappyWan, Seedance, Wan, MiniMax, Veo and more."
---

# 百变动画屋 · Anime Studio

Make the requested animation. Use the user's language. The gallery runs entirely offline. Under Watch film / 看样片, the gallery has a 72-second B03 film and a synchronized comparison of the same white cat in H01, B03 and H08. Style is an art direction, never a script or a list of permitted subjects. When the user asks for a finished video, deliver a playable file if possible. A prompt, a reference plate or a motion test alone does not meet that request.

All commands below run from this installed skill's directory. Resolve it from this file. Save work under a new directory in the user's project. Use new filenames. Python 3.9+ runs the offline prompt and request previews with the standard library. For local frames install `requirements.txt`. Use FFmpeg with libx264 and ffprobe for video, reference export and inspection.

Check the local installation with `python3 scripts/studio.py doctor`. This runs offline. For a three-shot exercise see [Luna's film](examples/luna/film.en.json) and [小满的角色卡](examples/luna/cast.zh.json). The offline gallery can reopen a film JSON or load the current 3- or 24-shot example. The scene in [A Little Passage / 一叶归航](examples/luna/README.md) is a working, editable example of changing how a character is drawn without changing identity. For a new story, design fresh geometry and motion to match the cast card.

## 1. Understand the film

- Extract subject, action, setting, tone, duration, aspect, audience, language, constraints, references and preferred tool. Keep the user's choices. Infer unimportant details. A simple unspecified sample can be a 6-second 16:9 shot at 24 fps. A story needs enough beats to change the outcome.
- If a style was named or shown, honor it. Otherwise choose the closest one and explain why in a sentence. Offer a short list only for a selection request. Search real records using `python3 scripts/style.py list "keyword"`, inspect `python3 scripts/style.py show B03` or open `assets/gallery.html`. The gallery also exports film JSON.
- For an original subject, author it. Never replace a concept with the nearest preset, or insert a courier, train, butterfly, or catalog example by default. When the user wants the character in a specific plate, retain that design.

## 2. Define one visual language across the timeline

**The creator owns the casting decision.** Keep the requested characters when changing styles. The gallery supports up to three reusable characters with names, traits and optional images. Load a saved [cast card](references/characters.md) with `--cast cast.json` or use a textual `characters` array. Separate identity, style and opening composition. Do not introduce the subject from a style plate unless requested. For original character artwork, match face, markings, proportions and clothing before animating.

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

Skip captions if there is no written track. The assembler discards source audio unless a replacement track is provided via `--audio`. For subtitles that must always appear, choose `--burn` with a font supporting the script.

Decode and watch the result. Inspect the opening, the action peak, the frames immediately before and after each cut and the ending against the same art. Check expression, limb count, hands, prop ownership, text, shadow direction, typography and camera continuity. Repair actual drift before delivery. Verify runtime, resolution, aspect ratio, frame rate and intended audio. Provide the video, useful project files, selected style ID and any remaining limitations. Distinguish local rendering, offline previews, mocked tests and paid service results.
