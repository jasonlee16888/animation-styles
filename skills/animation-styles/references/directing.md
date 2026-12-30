# 从故事到成片 · Directing a film

Pick one style, define recurring design details, then change the action in each shot. Give the audience something to anticipate, a choice or change, and a visible result. A shot is one continuous camera setup. A new time or place usually calls for a cut.

下面的例子让一枚蓝色信标在两个镜头中经过同一扇舷窗。每镜开头、动作和结尾都可单独调整，整片的角色与画风共用一份设定。

```json
{
  "style": "B03",
  "language": "zh",
  "ratio": "16:9",
  "anchor": "同一枚蓝绿色六边信标，左上角有一道缺口，中央橘灯每秒亮一次。",
  "treatment": "左上方淡紫色月光，右下方暖色仪表反光。金属只用亮暗两层。",
  "negative": "额外的信标、塑料般的高光",
  "shots": [
    {
      "seconds": 5,
      "scene": "漂浮的信标从舷窗左侧旋转进入驾驶舱。",
      "framing": "近处窗框斜穿左上角，月球固定在右上方。",
      "camera": "贴着舷窗向右跟随，慢慢滚转三度。",
      "physics": "信标绕重心匀速转动，缺口始终在同一边。",
      "beats": ["舱内灯灭", "信标穿过窗框，橙光照亮玻璃", "信标接近右边缘"],
      "handoff": "信标滑到右侧，缺口朝上。"
    },
    {
      "seconds": 5,
      "scene": "信标落入甲板右侧的凹槽，两根金属锁臂夹紧它。",
      "camera": "在同一轴线切到凹槽特写，入锁时轻震一下。",
      "beats": ["橙光扫过凹槽", "锁臂依次合拢", "远处航道灯逐个亮起"],
      "caption": "航线恢复。"
    }
  ]
}
```

```sh
python3 scripts/studio.py brief --film film.json --to video --out shots
python3 scripts/studio.py brief --film film.json --to agent --engine "HTML Canvas"
python3 scripts/studio.py video --shot shots/001.json --provider kling
```

One shot exports one JSON file. Multiple shots export `001.json`, `002.json` and so on into a **new** directory. `--index` is one-based. Scene text is kept in its original language. `language` sets the language of additional direction. Specify `physics` as an empty string to disable the automatic movement cues. Use short explicit `beats` if pacing matters. A handoff is copied into the following opening. `caption` and `narration` are metadata for SRT export, never a request for speech.

## Visual review

| Inspect | Failure to catch | Repair |
|---|---|---|
| First frame and first motion | Stock subject leaked into the story | Use an original opening frame and a style-only reference |
| Action apex | Sliding joints, extra fingers, disappearing props | Lock contacts, separate the near and far limbs, simplify the action |
| A cut and its reverse | Swapped left and right, costume or hue shifts | Carry a pose, prop map and the same light direction through the cut |
| Quiet shot | Textures shimmer, shadow shapes crawl | Bind texture coordinates locally, keep seeds constant |
| Titles and final frame | Incompatible lettering or unreadable captions | Borrow stroke weight and colors from the art, test at phone size |

对有连续人物的多镜头片子，先做本片的角色正侧面、关键物件和主要光源小样。不要拿风格原画直接当成故事的第一帧。风格参考和起始画面承担不同用途。在原画与成片之间逐镜对照轮廓、明暗分界、线条粗细、材质尺度、受力和屏幕方向。只重复一段形容词无法保证模型跨镜一致。
