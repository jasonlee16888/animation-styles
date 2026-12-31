# 自定义角色 · Your own cast

把角色身份和画风分开。角色卡描述「谁出现在故事里」，画风定义「怎样画」，每个镜头写「现在发生什么」。同一张角色卡可以跨 100 种画风使用。角色可以是人、动物、机器人，也可以是一件反复出现的道具。

## 在画廊里

1. 打开 `assets/gallery.html`，点任意画风，再点「添加角色」。最多三位。可以只写文字，或同时添加你有权使用的 PNG、JPEG。参考图尽量只画一个角色，让脸、发型、轮廓和衣服标志看得清。
2. 写下两三项能认出角色的特征。例如「小满，左耳有一块黑斑的白猫，蓝雨靴，铜护目镜从不离开额头」。画风从淡紫星航换成层叠纸艺，黑斑仍在左耳，铜边改用叠纸亮边表现。不要把特定笔触或拍摄背景写成身份特征。
3. 输入故事，每行一镜。可以写「小满踮脚把一把小伞挂上墙」「雨水沿空伞架滴入水盆」。空镜不应强行加入主角。用名字指明多人场景里谁拿着什么、谁先动。
4. 切换画风时角色与故事保持在当前页面中。**保存角色卡**会把名字、描述、角色音色及原图存入 `cast.json`。刷新前保存，下一次创作可「导入角色卡」。**分镜 JSON** 保留角色设定、声音参数、台词和时间，不内嵌照片或音频。分享前检查文件，角色卡中的图片可能包含原文件的元数据。
5. 选「代码动画」时，把角色图交给能看图的编程助手，请它先为你的角色设计同一画风的正面、侧面和关键姿态。外接写作模型只收到文字。选「视频模型」时，可单独选择是否附带画风图。不接收角色图的接口会提示改用文字设定或切换模型。

## 让同一个角色用同一种声音

点击「选择音色」试听，将声音绑在角色上。切换画风时不必重新选择。旁白在项目里单独设置。需要日语对白配中文字幕时，角色选日语音色，台词写日文，翻译字幕写中文。参阅[配音与口型](voices.md)。

Add `--voice kokoro-ja:jf_tebukuro` to the cast command to save a voice with the character. Keep all provider keys and raw voice data out of the card. A narrator belongs to the project. If the film and a separate card disagree on a voice, resolve the conflict explicitly.

## 用同一个时刻检查角色 · Compare one pose

在画廊点击「看样片」和「同一角色，三种画风」。停在约 1.65 秒，切换 H01、B03 与 H08，看耳朵标记和服饰。停在约 4.1 秒，比较爪子、叶柄和船的位置。选择「载入 3 镜分镜」会带入当前画风和文字角色卡。需要改成自己的角色时，请同步改写故事里的姓名、动作和接触点。

Under **Watch film**, select **One cat, three styles**. Pause, then switch among the three treatments. Use **Load 3 shots** for the current style and the example cast. This comparison uses three pre-rendered takes. For a new performance, have the coding agent adapt [the scene](../examples/luna/README.md) or use the exported storyboard with a compatible video model.

## Local cards

From the installed skill directory, write a compact card for one recurring character. Repeat `--name`, `--traits` and optional `--image` in matching order for up to three characters. The card stores the images themselves. Keep it in your project directory. No remote uploads occur while creating cards.

```sh
python3 scripts/studio.py cast --name Luna --traits "White cat, black left ear, brass goggles on her forehead, blue boots" --image luna.png --out cast.json
python3 scripts/studio.py brief B03 "Luna guides a cargo fleet into orbit" --cast cast.json
python3 scripts/studio.py brief H01 "Luna carries a folded umbrella through a paper forest" --cast cast.json
```

Switching styles keeps the design. Preserve the side of a mark even in reverse angles. Build a turnaround, an expression sheet and the hardest action pose before animating. Check the character's centre of mass, planted feet, grip, eyeline, visible fingers, sleeve overlap, prop handoff and recognizable silhouette at cuts. For a return to a familiar place, match the original scale, camera axis and light source.

### Send only the intended inputs

| Input | Purpose |
|---|---|
| `--anchor "..."` | One line of stable text constraints or costume notes. Available for every route. |
| `--cast cast.json` | Load a portable character card. Overrides a film's cast. Brief and external writing calls use only its text. During a video submission, included pictures go only to a supported provider. |
| `--character hero.png` | Ad hoc subject reference. Repeat up to three times instead of `--cast`, in story order. |
| `--style-ref art` or `--style-ref proof` | One cropped illustration from this style, exclusively for art direction. |
| `--reference look.png` | Your own style reference in place of a library illustration. |
| `--first opening.png` | An actual opening composition. Use instead of all reference inputs. Match its aspect to the shot. |

In a film JSON use `"characters": [{"name":"Luna","traits":"White cat with one black ear"}]`. Never put a secret, image bytes or local paths inside a public film. The CLI does not automatically open filenames found in a film. Present only the cast needed for each scene.

```sh
python3 scripts/studio.py video B03 "Luna jumps off the ramp" --cast cast.json --style-ref art --provider happywan
python3 scripts/studio.py video B03 "Luna jumps off the ramp" --character luna.png --style-ref art --provider kling-omni
python3 scripts/studio.py video H01 "Luna turns a page" --cast cast.json --seconds 8 --provider veo
python3 scripts/studio.py video H01 "Luna turns a page" --first opening.png --provider kling
```

The examples are local previews. Choose a provider from the [capability table](providers.md). A paid request needs explicit `--submit --out shot.mp4`. In a text-only workflow describe the important features in full. A character reference can improve continuity, but results still need inspection. Never upload material without the creator's authorization.
