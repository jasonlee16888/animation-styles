# 寄往昨天 · Yesterday’s Post

[观看短片 · 72 s](../../skills/animation-styles/assets/films/yesterdays-post.mp4) · [中文字幕](zh.srt) · [English subtitles](en.srt) · [Python](orbit.py)

![B03 · Lilac Orbit](../../skills/animation-styles/assets/films/yesterdays-post.jpg)

午夜前，邮差林遥收到一封来自明天的信。四分钟后，她得亲手把它寄出去。

An airborne postal courier receives a letter signed in her own name. It won't be written for another four minutes.

## 制作方法 · Production

- **B03 淡紫星航 · Lilac Orbit**. Deep plum inks, warm gold accents, lavender enamel, local cel shadows. Keep the courier's goggles, orange scarf, leather gloves, brass battery and the direction of travel across cuts.
- **72 s · 24 shots · 24 fps**. Original AI-assisted cels, Python animation and compositing. The code projects the folded envelope and metal gates, attaches the scarf, times the poses and simulates contact with the rescue net. This is limited animation with held drawings and moving layers.
- **Audio**. Original instrumental score and effects made with Sound and mixed for this cut. No narration. Lettering is rendered in the frame. The English subtitle track also translates the two letters. Select English in the gallery before opening the video.
- The rendered film, illustrations and score have [separate terms](../../ARTWORK.md). Source code is [MIT](../../LICENSE).

The renderer needs the production artwork. The public video is already rendered. For the editable scene, put `orbit.py` next to `原画/` and `混音.flac` in the production kit, or use the bundled `工程/orbit.py`. The main skill runs independently of this kit.

```sh
python3 -m pip install "Pillow>=9.1" "numpy>=1.21"
python3 工程/orbit.py --proof --width 640
python3 工程/orbit.py --width 1280 --jobs 2 --out film.mp4
```

Use Python 3.9 or newer and FFmpeg with libx264. The renderer tries macOS system fonts, Noto CJK on Linux and Windows system fonts. Override fonts with `FILM_FONT_TEXT`, `FILM_FONT_TITLE`, `FILM_FONT_SERIF`, `FILM_FONT_NUM` and `FILM_FONT_ITAL`. Set these to font file paths on the rendering machine. No fonts are bundled.

指定 `--clean` 可以隐藏叙事字幕，信中原文和片名仍保留。`--silent` 跳过混音。`--shots 13 14 15` 单独渲染起跳、腾空和接通三个镜头，输出在 `renders/`。全部镜头完成后，可加 `--join-only --out film.mp4` 合并。请使用独立工程目录，渲染器会更新同名中间文件和指定的输出。
