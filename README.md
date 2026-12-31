<div align="center">

**English** · [简体中文](docs/i18n/README.zh-CN.md) · [繁體中文](docs/i18n/README.zh-TW.md) · [日本語](docs/i18n/README.ja.md) · [한국어](docs/i18n/README.ko.md) · [Français](docs/i18n/README.fr.md) · [Português (BR)](docs/i18n/README.pt-BR.md) · [Español](docs/i18n/README.es.md) · [Türkçe](docs/i18n/README.tr.md) · [Bahasa Indonesia](docs/i18n/README.id.md) · [Deutsch](docs/i18n/README.de.md)

# 百变动画屋 · Anime Studio

**Bring your own cast. Choose from 100 illustrated styles and direct a short film in code or with a video model.**

用自己的角色、100 种画风和一份分镜，创作一部画风连贯的动画短片。

[**Open the gallery**](https://jasonlee16888.github.io/animation-styles/?lang=en) · [Browse 100 styles](docs/catalog.md) · [Offline gallery](https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.html) · [Install the skill](https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.zip) · [Download 1080p](https://github.com/jasonlee16888/animation-styles/releases/latest/download/yesterdays-post-1080p.mp4)

**[▶ Japanese · 8 s](https://jasonlee16888.github.io/animation-styles/?lang=en#dub-ja) · [Audition 108 voices](https://jasonlee16888.github.io/animation-styles/?lang=en#voices) · [Narration](https://jasonlee16888.github.io/animation-styles/?lang=en#dub-story)**

</div>

| [▶ Yesterday’s Post · 72 s](https://jasonlee16888.github.io/animation-styles/?lang=en#film) | [▶ Across the Clouds · 9 s](https://raw.githubusercontent.com/jasonlee16888/animation-styles/main/docs/assets/cloud-bridge.mp4) |
| :---: | :---: |
| [![Yesterday’s Post](docs/assets/yesterdays-post.gif)](https://jasonlee16888.github.io/animation-styles/?lang=en#film) | [![Across the Clouds](docs/assets/cloud-bridge.gif)](https://raw.githubusercontent.com/jasonlee16888/animation-styles/main/docs/assets/cloud-bridge.mp4) |
| [B03 · Lilac Orbit](docs/styles/B.md#b03) | [H01 · Layered Papercut](docs/styles/H.md#h01) |
| [Storyboards and project](examples/lilac-orbit/README.md) · [ZIP](https://github.com/jasonlee16888/animation-styles/releases/latest/download/lilac-orbit-source.zip) · [SRT](examples/lilac-orbit/en.srt) | [Scene code](examples/paper_flight.py) |

A courier gets a letter in her own handwriting. She still has four minutes before she writes it. In a second film, a paper crane crosses a mountain pass on hinged wings.

## Make a first film

Open the offline gallery in a browser, or install the skill and ask your coding assistant for a finished film. For a manual install, unzip the package and keep the entire `animation-styles` directory together.

```sh
npx skills add jasonlee16888/animation-styles --skill animation-styles
```

> Use animation-styles to code an 8-second H01 paper animation. Luna, a white cat with a black tip on her left ear, brass goggles and blue boots, frees a paper boat. Three wet ladybugs climb aboard. Keep the paper fibers, cast shadows and character markings consistent. Deliver an MP4 and editable source.

## Give each character a voice · v1.2.0

**[Audition 108 voices](https://jasonlee16888.github.io/animation-styles/?lang=en#voices)** · [Mandarin](https://jasonlee16888.github.io/animation-styles/?lang=en#dub-zh) · [Japanese](https://jasonlee16888.github.io/animation-styles/?lang=en#dub-ja) · [English](https://jasonlee16888.github.io/animation-styles/?lang=en#dub-en) · [Narration](https://jasonlee16888.github.io/animation-styles/?lang=en#dub-story)

Play the same eight seconds with Mandarin, Japanese or English dialogue, then try Mandarin narration. Use **Edit this dub** to change a line or cast a new voice. Only the visible speaker moves their mouth. A separate caption can translate the dialogue.

The gallery includes 100 Mandarin, 5 Japanese and 3 English voice samples. Keep each character’s voice across all 100 styles. Render locally, use authorized recordings or choose one of 23 cloud adapters. The gallery previews audio and exports the plan. Cloud generation requires credentials and may incur charges.

[Dubbing guide](skills/animation-styles/references/voices.md) · [Speech APIs](skills/animation-styles/references/speech-providers.md) · [Download the three dubs](https://github.com/jasonlee16888/animation-styles/releases/latest/download/luna-voices.mp4)

## Compare one scene in different styles

How would the same courier catch a windblown letter in paper, clay or ink? Open any image to see the linework, lighting, camera movement, palette and prompts. Each style has two illustrations, 200 in all.

| [A01](docs/styles/A.md#a01) | [B03](docs/styles/B.md#b03) | [C02](docs/styles/C.md#c02) | [D04](docs/styles/D.md#d04) | [E01](docs/styles/E.md#e01) |
| :---: | :---: | :---: | :---: | :---: |
| [![Hand-Painted Cinema](docs/assets/tiles/A01-proof.webp)](docs/styles/A.md#a01) | [![Lilac Orbit](docs/assets/tiles/B03-proof.webp)](docs/styles/B.md#b03) | [![Graphic 2D Action](docs/assets/tiles/C02-proof.webp)](docs/styles/C.md#c02) | [![Ultramarine Tide](docs/assets/tiles/D04-proof.webp)](docs/styles/D.md#d04) | [![Dry-Ink Print](docs/assets/tiles/E01-proof.webp)](docs/styles/E.md#e01) |
| Hand-Painted Cinema | Lilac Orbit | Graphic 2D Action | Ultramarine Tide | Dry-Ink Print |

| [F04](docs/styles/F.md#f04) | [G05](docs/styles/G.md#g05) | [H01](docs/styles/H.md#h01) | [H04](docs/styles/H.md#h04) | [I09](docs/styles/I.md#i09) |
| :---: | :---: | :---: | :---: | :---: |
| [![Flat Geometry](docs/assets/tiles/F04-proof.webp)](docs/styles/F.md#f04) | [![Brass Rubber Hose](docs/assets/tiles/G05-proof.webp)](docs/styles/G.md#g05) | [![Layered Papercut](docs/assets/tiles/H01-proof.webp)](docs/styles/H.md#h01) | [![Clay Bas-Relief](docs/assets/tiles/H04-proof.webp)](docs/styles/H.md#h04) | [![Expressive Ink](docs/assets/tiles/I09-proof.webp)](docs/styles/I.md#i09) |
| Flat Geometry | Brass Rubber Hose | Layered Papercut | Clay Bas-Relief | Expressive Ink |

**[Browse 100 styles →](docs/catalog.md)** · [Offline gallery · HTML](https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.html)

## Keep your characters when the style changes

Save up to three characters on a local card with names, identifying details and optional PNG or JPEG images. A film JSON contains text only. The cast card keeps the original images. Nine video routes support character pictures. An opening frame sets composition and a separate style image guides the treatment.

Try Luna’s cast card and three-shot story · [cast.en.json](skills/animation-styles/examples/luna/cast.en.json) · [film.en.json](skills/animation-styles/examples/luna/film.en.json) · [B03 × 24](examples/lilac-orbit/film.en.json)

Pause on a gesture and change styles in the gallery under **Watch film → One cat, three styles**. These are three locally rendered takes. Load the three shots, change the cast and adapt the scene code or send a new video request.

| H01 · Layered Papercut | B03 · Lilac Orbit | H08 · Pixel Grid |
| :---: | :---: | :---: |
| [![Layered Papercut](skills/animation-styles/assets/films/luna-H01.jpg)](https://jasonlee16888.github.io/animation-styles/?lang=en#luna-H01) | [![Lilac Orbit](skills/animation-styles/assets/films/luna-B03.jpg)](https://jasonlee16888.github.io/animation-styles/?lang=en#luna-B03) | [![Pixel Grid](skills/animation-styles/assets/films/luna-H08.jpg)](https://jasonlee16888.github.io/animation-styles/?lang=en#luna-H08) |

[▶ Compare all three · 8 s](https://raw.githubusercontent.com/jasonlee16888/animation-styles/main/docs/assets/luna/luna-comparison.mp4) · [Render this example](skills/animation-styles/examples/luna/README.md)

## Two ways to make the film

**[Code](skills/animation-styles/references/render.md)**

Your coding assistant can build a new scene in Python, Canvas, Remotion, Blender or another renderer. Sixteen optional integrations can draft code or shot lists. Review generated source before running it. The built-in vector planner is for testing motion and composition.

**[Video API](skills/animation-styles/references/providers.md)**

Choose from 28 API routes including Kling, HappyWan, Wan, Seedance, Vidu, Veo and MiniMax. Some are different versions of the same service. Preview the shot, check the input roles and authorize one take at a time.

> The 72-second sample spans 24 shots. With HappyWan, their supported lengths add up to 80 requested seconds before retakes. The editor shows both totals. Check the actual price with your provider.

## Try it locally

Python 3.9+ can preview text requests offline. For local animation and frame review, install `requirements.txt` in a virtual environment and put FFmpeg with libx264 and ffprobe on PATH.

These commands do not submit a job. Live generation needs credentials and explicit `--submit` and may cost money. Offline tests and simulated responses do not verify a paid account. Check real frames at the opening, action peaks, cuts and ending for visual drift.

```sh
git clone https://github.com/jasonlee16888/animation-styles.git
cd animation-styles/skills/animation-styles
python3 scripts/studio.py doctor
python3 scripts/studio.py voices
python3 scripts/studio.py dub --film examples/luna/dialogue.ja.json --line 1
python3 scripts/style.py show B03
python3 scripts/studio.py brief --film examples/luna/film.en.json --engine Remotion --width 1920 --fps 24
python3 scripts/studio.py prepare --film examples/luna/film.en.json --provider kling-omni --out luna-shots
python3 scripts/studio.py video --shot luna-shots/001.json --provider kling-omni
python3 scripts/studio.py video B03 "A lighthouse keeper catches a falling star" --provider happywan
```

## Production guides

[Skill](skills/animation-styles/SKILL.md) · [Cast](skills/animation-styles/references/characters.md) · [Shot editor](skills/animation-styles/references/directing.md) · [Code](skills/animation-styles/references/render.md) · [API setup](skills/animation-styles/references/providers.md) · [Tests](docs/testing.md)

MIT covers the code, documentation and prompts. Illustrations and demonstration media have separate terms. Independently made films may be used commercially under the terms of your tools and inputs.

[MIT](LICENSE) · [Artwork / 图稿与示范影片](ARTWORK.md) · [GitHub Releases](https://github.com/jasonlee16888/animation-styles/releases) · [Issues](https://github.com/jasonlee16888/animation-styles/issues)
