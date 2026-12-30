<div align="center">

# 百变动画屋 · Anime Studio

**100 种画风 · 200 张参考原画 · 一部短片，同一套画风**

Direct animated stories with code or a video model. Keep the art direction across every shot.

[**观看《寄往昨天》 · 72 s · B03 淡紫星航**](https://raw.githubusercontent.com/jasonlee16888/animation-styles/main/skills/animation-styles/assets/films/yesterdays-post.mp4) · [English subtitles](examples/lilac-orbit/en.srt)

[![寄往昨天 · Yesterday’s Post](skills/animation-styles/assets/films/yesterdays-post.jpg)](https://raw.githubusercontent.com/jasonlee16888/animation-styles/main/skills/animation-styles/assets/films/yesterdays-post.mp4)

[安装与使用](#使用方法) · [Quick start](#quick-start) · [Video APIs](skills/animation-styles/references/providers.md) · [Art direction](skills/animation-styles/references/directing.md)

<img src="skills/animation-styles/assets/proofs/H.png" width="100%" alt="A courier reaches for one letter in ten different materials"/>

</div>

## 使用方法

```sh
npx skills add jasonlee16888/animation-styles --skill animation-styles
```

打开安装后的 `assets/gallery.html`，在「画风原画」和「同题原画」之间切换，选定画风后写自己的故事。也可以直接对编程助手说：

> 用百变动画屋的 H01 层叠纸艺，写代码做一部 9 秒动画。丹顶鹤从竹林飞出，穿过云桥，收翅滑向山谷。保持同样的纸纹、朱红日轮和脚环。交付 MP4 和可编辑源码。

[观看《过云桥》](docs/assets/cloud-bridge.mp4) · [打开场景源码](examples/paper_flight.py) · [代码动画](skills/animation-styles/references/render.md) · [视频接口和模型配置](skills/animation-styles/references/providers.md)

## Quick start

Install the skill with the command above, or clone the repository. Open `index.html` locally to browse the illustrated catalog and export a shot list. Use the gallery to choose a style, not a subject.

```sh
git clone https://github.com/jasonlee16888/animation-styles.git
cd animation-styles/skills/animation-styles
python3 scripts/style.py show B03
python3 scripts/studio.py brief B03 "A lighthouse keeper catches a falling comet" --engine "Remotion"
python3 scripts/studio.py video B03 "A lighthouse keeper catches a falling comet" --provider happywan
```

Python 3.9+ previews all requests offline. Install `requirements.txt` and FFmpeg with ffprobe for local rendering. Use a coding agent to author a custom scene, or choose a video provider and supply your own credentials. External generation requires explicit submission and can cost money. See [the skill](skills/animation-styles/SKILL.md) and [provider setup](skills/animation-styles/references/providers.md).

The included vector motion tests check movement and framing. The art plates show the intended visual treatment. Compare actual frames at the start, across cuts and at the end.

## License

[MIT](LICENSE) covers code, documentation and prompts. [Separate terms](ARTWORK.md) apply to the illustrations and demonstration media.
