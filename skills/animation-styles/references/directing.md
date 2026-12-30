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

## 从成片时长规划模型请求 · Cut planning

把故事拆到每镜只有一个主要动作。`prepare` 只在本地计算时长并导出提示词。模型只接受整数秒时，程序选择可容纳当前镜头的最短时长，提示模型在原定时刻完成动作并保持末态。合片按累计帧号裁去多余尾帧。超过单次上限的长动作请在自然节点明确拆镜，写明交接姿势。

```sh
python3 scripts/studio.py prepare --film film.json --provider happywan --cast cast.json --style-ref art --out shots
python3 scripts/studio.py video --provider happywan --shot shots/001.json --cast cast.json --style-ref art
python3 scripts/studio.py captions film.json --out text.srt
python3 scripts/studio.py assemble 001.mp4 002.mp4 --film film.json --width 1280 --fps 24 --srt text.srt --out final.mp4
```

Run the final line with one actual input video per shot, in order. Include `--audio mix.wav` for a finished mix. `assemble` uses source visuals, strips source audio and trims each shot to the frame span of the director JSON. The frame rate should match the plan. Use a global `subtitles` array for exact timing in seconds, such as `[[0.2,2.9,"Look up."],[3.1,4.8,"There."]]`. Global subtitles take precedence over per-shot captions. Time intervals must be positive in length, ordered and nonoverlapping.

The plan directory contains a `timeline.json`, one reusable shot per numbered JSON and one sanitized request per `.preview.json`. Preview files omit media values. Submit a numbered shot, not its preview. A plan never starts a batch job. Review and authorize each paid take and compare its last frame to the next opening.

## 逐镜验片 · Continuity check

```sh
python3 scripts/studio.py review final.mp4 --film film.json --out review.html
python3 scripts/studio.py frame final.mp4 --at 4.25 --out pose.png
python3 scripts/studio.py frame shot01.mp4 --at last --out handoff.png
```

The report is one offline HTML file. It embeds the selected references, the palette and sampled frames of your own video. It needs a constant frame rate, FFmpeg with `-fps_mode`, Pillow and NumPy. It checks decoded frame count, duration, aspect and cut positions. ΔY is mean absolute change in sampled luminance inside that shot. A low number can indicate an intentional hold. A flash can dominate the motion sample. Check storytelling and style by eye. Export an exact pose with `frame --at`. For a reverse angle, redraw the opening view using the same design and eyeline.

报告不向网络发送图片。分享检查页等于分享其中的原画和影片截图。中间帧取镜头内部变化较大的画面，不代表自动判定了表演高潮或跨镜一致性。
