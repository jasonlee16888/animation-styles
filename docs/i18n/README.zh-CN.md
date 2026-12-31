<div align="center">

[English](../../README.md) · **简体中文** · [繁體中文](../../docs/i18n/README.zh-TW.md) · [日本語](../../docs/i18n/README.ja.md) · [한국어](../../docs/i18n/README.ko.md) · [Français](../../docs/i18n/README.fr.md) · [Português (BR)](../../docs/i18n/README.pt-BR.md) · [Español](../../docs/i18n/README.es.md) · [Türkçe](../../docs/i18n/README.tr.md) · [Bahasa Indonesia](../../docs/i18n/README.id.md) · [Deutsch](../../docs/i18n/README.de.md)

# 百变动画屋 · Anime Studio

**带上自己的角色，从 100 种画风里选一种，用代码或视频模型做一部动画短片。**

[**在线选画风**](https://jasonlee16888.github.io/animation-styles/) · [浏览 100 种画风](../../docs/catalog.md) · [下载离线画廊](https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.html) · [安装 Skill](https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.zip) · [下载 1080p 样片](https://github.com/jasonlee16888/animation-styles/releases/latest/download/yesterdays-post-1080p.mp4)

**[▶ 日语对白 · 8 s](https://jasonlee16888.github.io/animation-styles/#dub-ja) · [试听 108 个音色](https://jasonlee16888.github.io/animation-styles/#voices) · [纯旁白](https://jasonlee16888.github.io/animation-styles/#dub-story)**

</div>

| [▶ 寄往昨天 · 72 s](https://jasonlee16888.github.io/animation-styles/#film) | [▶ 过云桥 · 9 s](https://raw.githubusercontent.com/jasonlee16888/animation-styles/main/docs/assets/cloud-bridge.mp4) |
| :---: | :---: |
| [![寄往昨天](../../docs/assets/yesterdays-post.gif)](https://jasonlee16888.github.io/animation-styles/#film) | [![过云桥](../../docs/assets/cloud-bridge.gif)](https://raw.githubusercontent.com/jasonlee16888/animation-styles/main/docs/assets/cloud-bridge.mp4) |
| [B03 · 淡紫星航](../../docs/styles/B.md#b03) | [H01 · 层叠纸艺](../../docs/styles/H.md#h01) |
| [分镜与工程](../../examples/lilac-orbit/README.md) · [ZIP](https://github.com/jasonlee16888/animation-styles/releases/latest/download/lilac-orbit-source.zip) · [SRT](../../examples/lilac-orbit/zh.srt) | [动画源码](../../examples/paper_flight.py) |

邮差林遥收到一封自己写的信。再过四分钟，她才会写下第一个字。另一部短片里，一只纸鹤扇动层层裁开的飞羽，穿过山谷和云桥。

## 做第一部短片

只想挑画风，可以下载离线画廊，用浏览器打开。点击「看样片」，再选「载入 24 镜分镜」，就能逐镜改写剧情。要让编程助手制作成片，运行下方安装命令，或解压安装包，将完整的 `animation-styles` 文件夹放入助手的技能目录。

```sh
npx skills add jasonlee16888/animation-styles --skill animation-styles
```

> 用百变动画屋的 H01 层叠纸艺，写代码做一部 8 秒动画。白猫小满左耳尖有块黑斑，额头戴铜框护目镜，穿蓝雨靴。她勾起枯叶，放走一艘搁浅的小纸船，三只湿透的瓢虫趁机上船。让纸纹、投影和角色标记贯穿全片。交付 MP4 和可编辑源码。

## 让角色开口说话 · v1.2.0

**[试听 108 个音色](https://jasonlee16888.github.io/animation-styles/#voices)** · [中文对白](https://jasonlee16888.github.io/animation-styles/#dub-zh) · [日语对白](https://jasonlee16888.github.io/animation-styles/#dub-ja) · [英语对白](https://jasonlee16888.github.io/animation-styles/#dub-en) · [纯旁白](https://jasonlee16888.github.io/animation-styles/#dub-story)

在同一秒切换小满和点点的三种语言，或听纯旁白。点「编辑这版分镜」，改台词、声音和翻译字幕。只有画内说话的角色做口型。画外对白、内心独白和旁白都不会让画面里的人跟着念。

画廊可试听 100 个中文、5 个日语、3 个英语音色。给每个角色绑定一个声音，换画风也能保留。用本地模型合成、导入录音，或选用 23 个云端配音接口之一。网页负责试听和导出，合成在本机或授权的服务上完成。云端需要密钥，可能收费。

[配音与口型指南](../../skills/animation-styles/references/voices.md) · [配音接口](../../skills/animation-styles/references/speech-providers.md) · [下载三语对比片](https://github.com/jasonlee16888/animation-styles/releases/latest/download/luna-voices.mp4)

## 同一个动作，换种画法

同样是信使迎风接住一封信，换成纸雕、黏土、水墨，动作和质感有什么变化？点开任一张图，查看线条、光色、构图、动态、绘制方法和提示词。每种画风有两张参考原画，共 200 张。

| [A01](../../docs/styles/A.md#a01) | [B03](../../docs/styles/B.md#b03) | [C02](../../docs/styles/C.md#c02) | [D04](../../docs/styles/D.md#d04) | [E01](../../docs/styles/E.md#e01) |
| :---: | :---: | :---: | :---: | :---: |
| [![手绘动画电影](../../docs/assets/tiles/A01-proof.webp)](../../docs/styles/A.md#a01) | [![淡紫星航](../../docs/assets/tiles/B03-proof.webp)](../../docs/styles/B.md#b03) | [![图形化 2D 动作](../../docs/assets/tiles/C02-proof.webp)](../../docs/styles/C.md#c02) | [![群青潮汐](../../docs/assets/tiles/D04-proof.webp)](../../docs/styles/D.md#d04) | [![干墨版画](../../docs/assets/tiles/E01-proof.webp)](../../docs/styles/E.md#e01) |
| 手绘动画电影 | 淡紫星航 | 图形化 2D 动作 | 群青潮汐 | 干墨版画 |

| [F04](../../docs/styles/F.md#f04) | [G05](../../docs/styles/G.md#g05) | [H01](../../docs/styles/H.md#h01) | [H04](../../docs/styles/H.md#h04) | [I09](../../docs/styles/I.md#i09) |
| :---: | :---: | :---: | :---: | :---: |
| [![扁平几何](../../docs/assets/tiles/F04-proof.webp)](../../docs/styles/F.md#f04) | [![铜印圆舞](../../docs/assets/tiles/G05-proof.webp)](../../docs/styles/G.md#g05) | [![层叠纸艺](../../docs/assets/tiles/H01-proof.webp)](../../docs/styles/H.md#h01) | [![黏土浅浮雕](../../docs/assets/tiles/H04-proof.webp)](../../docs/styles/H.md#h04) | [![水墨写意](../../docs/assets/tiles/I09-proof.webp)](../../docs/styles/I.md#i09) |
| 扁平几何 | 铜印圆舞 | 层叠纸艺 | 黏土浅浮雕 | 水墨写意 |

**[浏览 100 种画风 →](../../docs/catalog.md)** · [下载离线画廊 · HTML](https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.html)

## 换画风，保留自己的角色

角色卡最多保存 3 位角色。可以写名字和外形，也能放入自己的 PNG 或 JPEG。分镜 JSON 只保存文字，角色卡会保留原图。9 个视频接口支持直接传入角色图片。用角色图指定长相，用画风图说明笔触和材质，用首帧确定开场构图。

试用小满的角色卡和三镜故事 · [cast.zh.json](../../skills/animation-styles/examples/luna/cast.zh.json) · [film.zh.json](../../skills/animation-styles/examples/luna/film.zh.json) · [B03 × 24](../../examples/lilac-orbit/film.zh.json)

在画廊点「看样片 → 同一角色，三种画风」，暂停后切换画风，比较同一时刻的角色。这里展示的是三段用代码渲染的样片。点「载入 3 镜分镜」后可以改角色，再让助手修改绘制代码，或生成新的视频模型请求。

| H01 · 层叠纸艺 | B03 · 淡紫星航 | H08 · 像素网格 |
| :---: | :---: | :---: |
| [![层叠纸艺](../../skills/animation-styles/assets/films/luna-H01.jpg)](https://jasonlee16888.github.io/animation-styles/#luna-H01) | [![淡紫星航](../../skills/animation-styles/assets/films/luna-B03.jpg)](https://jasonlee16888.github.io/animation-styles/#luna-B03) | [![像素网格](../../skills/animation-styles/assets/films/luna-H08.jpg)](https://jasonlee16888.github.io/animation-styles/#luna-H08) |

[▶ 三版同步对照 · 8 s](https://raw.githubusercontent.com/jasonlee16888/animation-styles/main/docs/assets/luna/luna-comparison.mp4) · [渲染这个示例](../../skills/animation-styles/examples/luna/README.md)

## 两种成片方式

**[代码动画](../../skills/animation-styles/references/render.md)**

让编程助手根据故事编写 Python、Canvas、Remotion、Blender 等场景。也能选用 16 个写作与编程接口起草代码或分镜。运行前先审阅源码。内置矢量动效适合预演动作和构图，精细成片要为角色和场景单独制作。

**[视频模型](../../skills/animation-styles/references/providers.md)**

已适配可灵、HappyWan、通义万相、Seedance、Vidu、Veo、海螺等共 28 个视频接口，含同一服务的不同版本。先预览请求，确认图像用途、时长和费用，再逐镜提交。

> 《寄往昨天》有 24 镜，成片 72 秒。以 HappyWan 规划，每镜按可用时长补足，共请求 80 秒，重拍另计。画廊会同时显示两个数字，实际收费看服务商。

## 在本机试用

Python 3.9 及以上版本可离线预览文字请求。要渲染、处理图片或逐镜验片，请在虚拟环境中安装 `requirements.txt`，并确保可运行带 libx264 的 FFmpeg 和 ffprobe。

以下命令只在本机运行。线上生成要配置密钥并明确加上 `--submit`，可能产生费用。接口已做离线请求和模拟响应测试，尚未逐个付费实测。成片仍需对照原画检查开头、动作峰值、切点前后与片尾。

```sh
git clone https://github.com/jasonlee16888/animation-styles.git
cd animation-styles/skills/animation-styles
python3 scripts/studio.py doctor
python3 scripts/studio.py voices
python3 scripts/studio.py dub --film examples/luna/dialogue.ja.json --line 1
python3 scripts/style.py show B03
python3 scripts/studio.py brief --film examples/luna/film.zh.json --engine Remotion --width 1920 --fps 24
python3 scripts/studio.py prepare --film examples/luna/film.zh.json --provider kling-omni --out luna-shots
python3 scripts/studio.py video --shot luna-shots/001.json --provider kling-omni
python3 scripts/studio.py video B03 "守塔人接住一颗坠落的小星星" --provider happywan
```

## 制作指南

[Skill 说明](../../skills/animation-styles/SKILL.md) · [自定义角色](../../skills/animation-styles/references/characters.md) · [分镜与验片](../../skills/animation-styles/references/directing.md) · [代码动画](../../skills/animation-styles/references/render.md) · [模型与配置](../../skills/animation-styles/references/providers.md) · [验证记录](../../docs/testing.md)

代码、文档和提示词采用 MIT 许可。原画与示范音视频单独授权。用自己的素材独立创作的成片可以商用，也请遵守所用模型和素材的条款。

[MIT](../../LICENSE) · [Artwork / 图稿与示范影片](../../ARTWORK.md) · [GitHub Releases](https://github.com/jasonlee16888/animation-styles/releases) · [Issues](https://github.com/jasonlee16888/animation-styles/issues)
