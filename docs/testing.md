# Verification · 验证记录

This page separates checks against real local files from requests that were assembled offline. Run commands in a fresh clone with Python 3.9+, the skill dependencies, FFmpeg with libx264 and ffprobe.

| What was checked | Scope | What the result means |
|---|---|---|
| Local suite | 21 tests on two macOS environments | Python 3.9.6 with Pillow 11.3.0 and NumPy 1.22.0, and Python 3.11.12 with Pillow 13.0.0 and NumPy 2.4.6. |
| Art direction | 100 IDs, 200 illustrations, Chinese and English | Every entry resolves to a named style, two matching sheet positions, a five-color palette and distinct drawing and motion instructions. |
| Video API requests | 100 styles × 28 routes × 2 languages | 5,600 text request builds preserve scene, subject details and look. Sample responses exercise parsing. No generation was billed. |
| Writing integrations | 100 styles × 16 routes × 2 languages | 3,200 text request builds use placeholder model IDs. They check serialization, not code quality or live access. |
| Cast | Text across all 100 styles, image roles across routes | Nine routes accept a character image. The tests check the ordering of inputs, unsupported combinations, embedded images, redaction and reuse. |
| Local motion | 100 landscape + 100 portrait MP4s | 10,800 decoded frames with separate subjects. Distinct video signals and visible movement were checked. These are small motion studies. They do not measure similarity to hand-drawn reference art. |
| Film | B03, 72 seconds at 24 fps | 24 shots, 1,728 video frames, stereo mix, original lettering and 17 English subtitle cues. The extracted production kit was also rendered end to end at reduced resolution. |
| Luna | H01, B03, H08 and a vertical comparison | All four clips decode to 192 frames at 24 fps. The player can pause on a pose, switch styles at the same timestamp and load the selected version into the editor. |
| Website | 200 WebP previews · 210 destinations | The grid reuses the catalog thumbnails. The browser test decodes every preview, exercises the PNG fallback and opens selected Chinese and English links. The documentation check covers all style and film destinations. |
| Gallery | Repository, installed skill, portable HTML | Desktop and narrow screen layouts, all style IDs, playback, cast import and export, shot editing, duration planning, undo and two-language storyboard round trips. |

**实测边界**　已验证本机渲染、抽帧、合片、字幕、剪辑时长与 100 种画风的指令构建。付费视频模型和外接编程模型仅做了离线组包及部分模拟回包测试。真实服务的可用性、账号权限、计费和跨镜画面质量仍要用具体账号和素材验证。

## Local tests

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r skills/animation-styles/requirements.txt
python3 skills/animation-styles/scripts/studio.py doctor
python3 -m unittest discover -s tests -v
python3 tools/gallery.py --check
python3 tools/catalog.py --check
python3 tools/check_docs.py
```

To exercise the browser use Node 22 or newer with Chrome or Chromium. Set `CHROME` to the browser executable if necessary. The test uses a temporary profile and temporary downloads. No cloud account is needed.

```sh
mkdir -p build
python3 tools/gallery.py --portable build/animation-styles.html
node tests/gallery.mjs build/animation-styles.html
```

## Reproduce the motion checks

Use new directories for a clean run. The clip generator keeps files that already exist.

```sh
python3 tools/gallery_clips.py --dir build/landscape
python3 tools/gallery_clips.py --dir build/portrait --variant
python3 tools/check_clips.py --dir build/landscape --alternate build/portrait --report build/frames.json
```

## Judge an actual film

```sh
python3 skills/animation-styles/scripts/studio.py review skills/animation-styles/assets/films/yesterdays-post.mp4 --film examples/lilac-orbit/film.en.json --out review.html
```

Open the report and compare the two art references with each cut. Look for swapped markings, a changing silhouette, moving shadows that contradict the lighting, missing contact, a reversed eyeline or a shift in line weight. The middle sample uses luminance change and can select a flash or a camera move. Watch the full film as well.

对照参考图看实际视频。重点检查角色识别特征、光源、材质、表演和道具位置。剪辑表的请求时长包含模型限制产生的尾帧，合片只取故事需要的部分。第一次实拍请先确认一个镜头，保留任务编号，遇到超时使用 `--resume`，避免重复付费。

[Return to the project](../README.md) · [中文说明](i18n/README.zh-CN.md) · [Film workflow](../skills/animation-styles/references/directing.md)
