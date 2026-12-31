# 一叶归航 · A Little Passage

一片枯叶挡住了一艘纸船。白猫小满揭开叶片，三只浑身湿透的瓢虫得以登船。三段影片使用同一套造型和动作，改变场景、材质、光线和绘制节奏。每段 8 秒，192 帧，没有对白和音乐。

A white cat frees a paper boat so three rain-soaked ladybugs can climb aboard. The films share a rig, a three-shot edit and the same identifying details. Each has its own set, surface treatment and lighting.

| H01 · 层叠纸艺 | B03 · 淡紫星航 | H08 · 像素网格 |
|:---:|:---:|:---:|
| [![Layered Papercut](../../assets/films/luna-H01.jpg)](https://raw.githubusercontent.com/jasonlee16888/animation-styles/main/skills/animation-styles/assets/films/luna-H01.mp4) | [![Lilac Orbit](../../assets/films/luna-B03.jpg)](https://raw.githubusercontent.com/jasonlee16888/animation-styles/main/skills/animation-styles/assets/films/luna-B03.mp4) | [![Pixel Grid](../../assets/films/luna-H08.jpg)](https://raw.githubusercontent.com/jasonlee16888/animation-styles/main/skills/animation-styles/assets/films/luna-H08.mp4) |
| Raised paper and cast shadows | Orbital transit and plum ink | Fixed grid and color clusters |

[三版同步对照 · All three together](https://raw.githubusercontent.com/jasonlee16888/animation-styles/main/docs/assets/luna/luna-comparison.mp4) · [源码 · Source](scene.py) · [角色卡](cast.zh.json) · [Cast](cast.en.json) · [分镜](film.zh.json) · [Shots](film.en.json)

## 在画廊中比较

打开离线画廊，选择「看样片」和「同一角色，三种画风」。暂停在小满抬爪的时刻，切换三个按钮，观察左耳的黑斑、铜框护目镜、蓝靴和船上的星星。点「载入 3 镜分镜」即可保留正在看的画风和小满的文字设定。编辑角色后，记得同步修改镜头里提及的名字和动作。保存分镜与角色卡后再关闭画廊。

## Render the example

Run these commands from the installed skill directory with Pillow, NumPy and FFmpeg available. They reproduce the three silent examples locally.

```sh
python3 scripts/render.py H01 --scene examples/luna/scene.py --seconds 8 --fps 24 --cadence 24 --width 1280 --out paper.mp4
python3 scripts/render.py B03 --scene examples/luna/scene.py --seconds 8 --fps 24 --cadence 24 --width 1280 --out orbit.mp4
python3 scripts/render.py H08 --scene examples/luna/scene.py --seconds 8 --fps 24 --cadence 8 --width 1280 --out pixels.mp4
```

| Time | What to check |
|---|---|
| 0–2.5s | Boots stop one at a time. The head follows the sound. The black tip stays on Luna’s anatomical left. |
| 2.5–5.5s | The near paw lifts the stem. The leaf tip follows with a delay. The hull floats away after it clears the leaf. |
| 5.5–8s | Three insects board separately. Each landing displaces the hull and water. |

## Make it your own

The sample renderer contains original geometry for this cat in these three settings. The card and film file are directions for a new production. Editing JSON changes the brief and API requests. To change what a local scene draws, give the new brief and art to a coding agent and adapt the scene functions before rendering. Use the whole catalog for new productions.

```sh
python3 scripts/studio.py brief --film examples/luna/film.en.json --to agent --engine "Python / Pillow" --out luna.txt
python3 scripts/studio.py prepare --film examples/luna/film.zh.json --provider happywan --out takes
```

这组示例由代码绘制。修改角色卡或分镜会改变创作指令和模型请求。要让本地画面跟着变，请让编程助手按新设定修改 `scene.py` 的角色几何、动作和场景。示例脚本专门实现了这三个画风，其他 97 种同样可用于新故事的代码创作和视频接口。

[MIT for source](../../LICENSE) · [示例影片单独授权 · Media terms](../../ARTWORK.md)

## Cast the same scene · 对白和旁白

[中文对白](dialogue.zh.json) · [日本語音声と中国語字幕](dialogue.ja.json) · [English dialogue](dialogue.en.json) · [中文旁白](dialogue.story.json) · [制作与安装说明](../../references/voices.md)

The dialogue version gives Dot a foreground perch, shows Luna answering and keeps her face visible during the farewell. Five lines over three shots use two voices. The Mandarin narrator tells the same story in three lines with no visible articulation. Each file uses B03. The rig also works with H01 and H08.

```sh
python scripts/studio.py dub --film examples/luna/dialogue.zh.json --render --out voice-edit
python scripts/render.py B03 --scene examples/luna/scene.py --mouth voice-edit/mouth.json --width 1280 --fps 24 --cadence 24 --seconds 8 --out silent-picture.mp4
python scripts/studio.py dub --film examples/luna/dialogue.zh.json --render --takes voice-edit/takes --video silent-picture.mp4 --burn --out complete
```

Keep the exact names used in the example rig or adapt `voice_pose` and the alias lists for a new cast. The six mouth poses in the three dialogue scripts are timed to the example recordings. After replacing a line, remove its `visemes` for automatic estimates or time new poses against the new audio.
