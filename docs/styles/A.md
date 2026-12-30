# A · 手绘日常 · Everyday life

[全部画风 · Catalog](../catalog.md) · [在线选画风 · Open gallery](https://jasonlee16888.github.io/animation-styles/) · [离线画廊 · Offline gallery](https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.html) · [代码 · Code](../../skills/animation-styles/references/render.md) · [模型 · Video APIs](../../skills/animation-styles/references/providers.md)

[A01](#a01) · [A02](#a02) · [A03](#a03) · [A04](#a04) · [A05](#a05) · [A06](#a06) · [A07](#a07) · [A08](#a08) · [A09](#a09) · [A10](#a10)

左图展示画风，右图将同一个接信动作画成这套风格。色板依次是轮廓、暗部、主色、亮部和强调色。

The left image introduces the style. The right interprets one shared scene. Palette roles run from outline and shadow through body, light and accent. The drawing cadence is separate from the delivery frame rate.

Click an illustration to open its full source sheet. [Artwork terms](../../ARTWORK.md).

## A01

**手绘动画电影 · Hand-Painted Cinema** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#A01) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#A01)

<a href="../../skills/animation-styles/assets/art/A.png"><img alt="A01 · Study" src="../assets/tiles/A01.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/A.png"><img alt="A01 · Same story" src="../assets/tiles/A01-proof.webp" width="44%"/></a>

`#362529`  `#72422B`  `#C77643`  `#FFE7A1`  `#FFAC21`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 柔软的褐线保留少许手绘歪斜，圆弧与不规则小折面交替塑形。琥珀光从画面一侧漫上来，亮处线色变浅，背面透出冷青灰。背景以层层水粉笔触画出可辨的生活细节。 | Shape rounded forms with uneven brown pencil over lived-in gouache backgrounds. Amber light wraps around cool gray shadows. |
| 构图 · Framing | 用近景边缘遮住一角，让动作发生在明暗交界。 | Frame through a soft foreground edge where warm light meets shadow. |
| 动作 · Motion | 缓缓摇镜跟随重心变化，轻薄部位被气流托起再沉下，邻近表面接到的暖光随遮挡明灭。 | Pan gently with the weight shift as delicate edges lift in the air and reflected light flickers behind passing forms. |
| 编程 · Code | 用三组固定种子的低频噪声调制暖光强度，波动幅度控制在百分之八，遮挡投影用软边遮罩计算。 | Vary the warm bounce by up to 8% with three seeded slow oscillations. Soften occlusion masks. |
| 避免 · Avoid | 僵直矢量圆弧、整幅橙色滤镜、过曝光团 | Rigid arcs, an overall orange wash, blown-out halos |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「手绘动画电影」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
柔软的褐线保留少许手绘歪斜，圆弧与不规则小折面交替塑形。琥珀光从画面一侧漫上来，亮处线色变浅，背面透出冷青灰。背景以层层水粉笔触画出可辨的生活细节。
色板按轮廓、暗部、主色、亮部、强调色排列为 #362529 #72422B #C77643 #FFE7A1 #FFAC21。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
用近景边缘遮住一角，让动作发生在明暗交界。
缓缓摇镜跟随重心变化，轻薄部位被气流托起再沉下，邻近表面接到的暖光随遮挡明灭。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现僵直矢量圆弧、整幅橙色滤镜、过曝光团。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Hand-Painted Cinema throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Shape rounded forms with uneven brown pencil over lived-in gouache backgrounds. Amber light wraps around cool gray shadows.
Palette in order of outline, shadow, body, light and accent colors #362529 #72422B #C77643 #FFE7A1 #FFAC21.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Frame through a soft foreground edge where warm light meets shadow.
Pan gently with the weight shift as delicate edges lift in the air and reflected light flickers behind passing forms.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Rigid arcs, an overall orange wash, blown-out halos.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show A01
python3 scripts/studio.py reference A01 --out A01.png
python3 scripts/studio.py reference A01 --proof --out A01-proof.png
```

## A02

**现代 TV 动画 · Contemporary TV Anime** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#A02) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#A02)

<a href="../../skills/animation-styles/assets/art/A.png"><img alt="A02 · Study" src="../assets/tiles/A02.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/A.png"><img alt="A02 · Same story" src="../assets/tiles/A02-proof.webp" width="44%"/></a>

`#432A37`  `#8B5056`  `#CD8584`  `#FFF0DF`  `#21B6BD`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 细而清晰的暖褐色线贴着圆润轮廓走，内部细节用邻近色收笔。浅樱色与奶白色平涂，接触处留窄窄一层硬边阴影，小面积透明反光叠在焦点上。背景明亮，轮廓轻微失焦。 | Use fine warm contours, pale rose flats and narrow contact shadows. Keep the focal reflections crisp over softly blurred daylight. |
| 构图 · Framing | 以视线高度平拍，主体轮廓和远景之间留一条亮缝。 | Use an eye-level view with a narrow light gap behind the silhouette. |
| 动作 · Motion | 镜头平稳横移，小幅转动先于主体位移，外缘细节延迟两帧归位，焦点高光跟随视角变化。 | Track sideways as the subject shifts, letting delicate edges settle two frames later. |
| 编程 · Code | 在 1080 像素画高下用 1 至 2 像素彩线，背景单独做 3 像素高斯模糊，反光裁进局部蒙版。 | At 1080p use 1–2 px colored outlines. Blur the background by 3 px and clip glints locally. |
| 避免 · Avoid | 厚重黑线、全屏柔焦、阴影脏灰 | Heavy black borders, global blur, dirty gray shadows |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「现代 TV 动画」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
细而清晰的暖褐色线贴着圆润轮廓走，内部细节用邻近色收笔。浅樱色与奶白色平涂，接触处留窄窄一层硬边阴影，小面积透明反光叠在焦点上。背景明亮，轮廓轻微失焦。
色板按轮廓、暗部、主色、亮部、强调色排列为 #432A37 #8B5056 #CD8584 #FFF0DF #21B6BD。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
以视线高度平拍，主体轮廓和远景之间留一条亮缝。
镜头平稳横移，小幅转动先于主体位移，外缘细节延迟两帧归位，焦点高光跟随视角变化。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现厚重黑线、全屏柔焦、阴影脏灰。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Contemporary TV Anime throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Use fine warm contours, pale rose flats and narrow contact shadows. Keep the focal reflections crisp over softly blurred daylight.
Palette in order of outline, shadow, body, light and accent colors #432A37 #8B5056 #CD8584 #FFF0DF #21B6BD.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Use an eye-level view with a narrow light gap behind the silhouette.
Track sideways as the subject shifts, letting delicate edges settle two frames later.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Heavy black borders, global blur, dirty gray shadows.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show A02
python3 scripts/studio.py reference A02 --out A02.png
python3 scripts/studio.py reference A02 --proof --out A02-proof.png
```

## A03

**经典手绘卡通 · Classic Hand-Drawn Cartoon** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#A03) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#A03)

<a href="../../skills/animation-styles/assets/art/A.png"><img alt="A03 · Study" src="../assets/tiles/A03.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/A.png"><img alt="A03 · Same story" src="../assets/tiles/A03-proof.webp" width="44%"/></a>

`#202033`  `#554035`  `#C96935`  `#FFE5AD`  `#559BCD`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 手蘸墨般的线条在起落处自然变细，外形由相互呼应的大圆弧和小卷弧构成。晴空蓝与暖棕橙分出前后，亮面平涂，阴影沿形体只收一阶，背景云絮般的笔触保留透明水洗感。 | Use tapered dip-pen lines around lively nested curves. Pair warm russet cel colors with sky-blue watercolor scenery. |
| 构图 · Framing | 主体沿对角线进画，预留收势时越过目标的空间。 | Stage an entrance on a diagonal with room to overshoot the landing. |
| 动作 · Motion | 动作先有短促预备，再沿抛物线舒展开，轻软边缘先被带起又落回，收尾留一个意外的小反弹。 | Anticipate briefly, swing through a broad arc, and let soft edges fall back with a small comic rebound. |
| 编程 · Code | 用弧长重采样控制墨线粗细，主动作以每秒十二张绘制，在速度峰值补一张拉伸过渡画。 | Resample ink strokes by arc length. Draw 12 poses per second with one stretched in-between near peak speed. |
| 避免 · Avoid | 刚性直线运动、过密刻画阴影、背景与主体抢线 | Rigid linear motion, dense hatching, overpowering background lines |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「经典手绘卡通」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
手蘸墨般的线条在起落处自然变细，外形由相互呼应的大圆弧和小卷弧构成。晴空蓝与暖棕橙分出前后，亮面平涂，阴影沿形体只收一阶，背景云絮般的笔触保留透明水洗感。
色板按轮廓、暗部、主色、亮部、强调色排列为 #202033 #554035 #C96935 #FFE5AD #559BCD。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
主体沿对角线进画，预留收势时越过目标的空间。
动作先有短促预备，再沿抛物线舒展开，轻软边缘先被带起又落回，收尾留一个意外的小反弹。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现刚性直线运动、过密刻画阴影、背景与主体抢线。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Classic Hand-Drawn Cartoon throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Use tapered dip-pen lines around lively nested curves. Pair warm russet cel colors with sky-blue watercolor scenery.
Palette in order of outline, shadow, body, light and accent colors #202033 #554035 #C96935 #FFE5AD #559BCD.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Stage an entrance on a diagonal with room to overshoot the landing.
Anticipate briefly, swing through a broad arc, and let soft edges fall back with a small comic rebound.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Rigid linear motion, dense hatching, overpowering background lines.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show A03
python3 scripts/studio.py reference A03 --out A03.png
python3 scripts/studio.py reference A03 --proof --out A03-proof.png
```

## A04

**盛夏海岛 · Island Summer** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#A04) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#A04)

<a href="../../skills/animation-styles/assets/art/A.png"><img alt="A04 · Study" src="../assets/tiles/A04.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/A.png"><img alt="A04 · Same story" src="../assets/tiles/A04-proof.webp" width="44%"/></a>

`#48303A`  `#974F38`  `#E58D54`  `#FFF4D6`  `#249DEA`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 灵活的棕色描线勾出圆润夸张的形体，明亮珊瑚橙对着高纯度天蓝。正午硬光把小片阴影收在形体下方，手绘远景用淡彩细笔铺开，近处亮点清脆。 | Springy brown lines and rounded silhouettes stand out against a finely painted sky-blue distance. Coral fills and short noon shadows keep everything sunny. |
| 构图 · Framing | 地平线压在下三分之一，避开主体的面部和运动弧线。 | Keep a low horizon clear of the expression and motion arc. |
| 动作 · Motion | 动作前先反向蓄力，快速展开到夸张姿态，定住两三帧再弹回。镜头略迟一步追上，松散细节继续摇摆。 | Anticipate, snap wide, hold briefly, then bounce back as the camera catches up. |
| 编程 · Code | 用三段关键帧做反向预备、快速伸展和回弹，峰值放大8%并保持面积，阴影在下缘单独裁切。 | Key a reverse wind-up, extension and recoil. Stretch 8% at the apex with area preserved. Clip lower shadows. |
| 避免 · Avoid | 柔焦逆光、蜡质皮肤、全程匀速 | Hazy backlight, waxy skin, constant velocity |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「盛夏海岛」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
灵活的棕色描线勾出圆润夸张的形体，明亮珊瑚橙对着高纯度天蓝。正午硬光把小片阴影收在形体下方，手绘远景用淡彩细笔铺开，近处亮点清脆。
色板按轮廓、暗部、主色、亮部、强调色排列为 #48303A #974F38 #E58D54 #FFF4D6 #249DEA。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
地平线压在下三分之一，避开主体的面部和运动弧线。
动作前先反向蓄力，快速展开到夸张姿态，定住两三帧再弹回。镜头略迟一步追上，松散细节继续摇摆。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现柔焦逆光、蜡质皮肤、全程匀速。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Island Summer throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Springy brown lines and rounded silhouettes stand out against a finely painted sky-blue distance. Coral fills and short noon shadows keep everything sunny.
Palette in order of outline, shadow, body, light and accent colors #48303A #974F38 #E58D54 #FFF4D6 #249DEA.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Keep a low horizon clear of the expression and motion arc.
Anticipate, snap wide, hold briefly, then bounce back as the camera catches up.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Hazy backlight, waxy skin, constant velocity.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show A04
python3 scripts/studio.py reference A04 --out A04.png
python3 scripts/studio.py reference A04 --proof --out A04-proof.png
```

## A05

**烈日清空 · High Noon** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#A05) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#A05)

<a href="../../skills/animation-styles/assets/art/A.png"><img alt="A05 · Study" src="../assets/tiles/A05.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/A.png"><img alt="A05 · Same story" src="../assets/tiles/A05-proof.webp" width="44%"/></a>

`#232833`  `#805638`  `#239BE9`  `#FFF8DB`  `#E83617`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 高悬日光下，钴蓝天与大片奶白云切出清亮边界。用纤细且闭合的暖色线条塑造舒展外形，亮红与草绿彼此衬托，短而硬的投影紧贴下方，远处地平线仍清晰可见。 | Set crisp, warm outlines against cobalt skies and banks of cream-white cloud. Keep noon shadows short, with red and fresh green shapes in sharp focus to the horizon. |
| 构图 · Framing | 用短硬的接触影钉住运动轨迹，远处保持清晰。 | Anchor the path with short hard contact shadows. Keep distance crisp. |
| 动作 · Motion | 镜头贴近地面向后滑，主动作向画面深处或前方延展，轻薄边缘随气流掀起后落回。 | Glide backward near the ground and let loose tips lift in the slipstream. |
| 编程 · Code | 为直射光设七十五度仰角，漫反射切成两档，投影边缘至多抗锯齿一像素，保留远景线条。 | Set the sun 75 degrees above the horizon. Use two diffuse levels with at most one pixel of edge smoothing. |
| 避免 · Avoid | 黄昏长影、雾化远景、过曝白边 | Long dusk shadows, haze, white clipping |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「烈日清空」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
高悬日光下，钴蓝天与大片奶白云切出清亮边界。用纤细且闭合的暖色线条塑造舒展外形，亮红与草绿彼此衬托，短而硬的投影紧贴下方，远处地平线仍清晰可见。
色板按轮廓、暗部、主色、亮部、强调色排列为 #232833 #805638 #239BE9 #FFF8DB #E83617。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
用短硬的接触影钉住运动轨迹，远处保持清晰。
镜头贴近地面向后滑，主动作向画面深处或前方延展，轻薄边缘随气流掀起后落回。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现黄昏长影、雾化远景、过曝白边。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use High Noon throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Set crisp, warm outlines against cobalt skies and banks of cream-white cloud. Keep noon shadows short, with red and fresh green shapes in sharp focus to the horizon.
Palette in order of outline, shadow, body, light and accent colors #232833 #805638 #239BE9 #FFF8DB #E83617.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Anchor the path with short hard contact shadows. Keep distance crisp.
Glide backward near the ground and let loose tips lift in the slipstream.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Long dusk shadows, haze, white clipping.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show A05
python3 scripts/studio.py reference A05 --out A05.png
python3 scripts/studio.py reference A05 --proof --out A05-proof.png
```

## A06

**白昼线格 · Daylight Linework** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#A06) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#A06)

<a href="../../skills/animation-styles/assets/art/A.png"><img alt="A06 · Study" src="../assets/tiles/A06.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/A.png"><img alt="A06 · Same story" src="../assets/tiles/A06-proof.webp" width="44%"/></a>

`#523428`  `#965A3B`  `#C27D50`  `#FFFDF4`  `#B8D787`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 在大片纸白中用均匀的细褐线画出简洁主体，杏褐与米色单层平涂，几乎不画体积阴影。远处只靠透视收束的疏朗线格与零星浅绿建立距离，边角保持透气。 | Use fine chestnut contours on white paper with flat apricot fills and sparse leaf green. Open perspective lines suggest depth. |
| 构图 · Framing | 透视线留在两侧，中心留出大块亮面。 | Keep perspective lines at the edges and leave the center open and bright. |
| 动作 · Motion | 采用轻缓后退的平视镜头，让相邻格线从两边滑出，主体每次停顿都带一次幅度很小的弹性回落。 | Dolly back at eye level, letting the lines slip outward while the subject settles with a tiny bounce. |
| 编程 · Code | 把透视格按消失点投射，只画局部结构线。线宽随深度从2像素降至0.6像素，保留过半纸白。 | Project selected lines to a single vanishing point. Taper from 2 to 0.6 px and leave over half the paper clear. |
| 避免 · Avoid | 深色天空、厚重投影、满铺棋盘格 | Dark sky, heavy cast shadows, full checkerboard |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「白昼线格」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
在大片纸白中用均匀的细褐线画出简洁主体，杏褐与米色单层平涂，几乎不画体积阴影。远处只靠透视收束的疏朗线格与零星浅绿建立距离，边角保持透气。
色板按轮廓、暗部、主色、亮部、强调色排列为 #523428 #965A3B #C27D50 #FFFDF4 #B8D787。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
透视线留在两侧，中心留出大块亮面。
采用轻缓后退的平视镜头，让相邻格线从两边滑出，主体每次停顿都带一次幅度很小的弹性回落。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现深色天空、厚重投影、满铺棋盘格。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Daylight Linework throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Use fine chestnut contours on white paper with flat apricot fills and sparse leaf green. Open perspective lines suggest depth.
Palette in order of outline, shadow, body, light and accent colors #523428 #965A3B #C27D50 #FFFDF4 #B8D787.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Keep perspective lines at the edges and leave the center open and bright.
Dolly back at eye level, letting the lines slip outward while the subject settles with a tiny bounce.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Dark sky, heavy cast shadows, full checkerboard.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show A06
python3 scripts/studio.py reference A06 --out A06.png
python3 scripts/studio.py reference A06 --proof --out A06-proof.png
```

## A07

**低饱和剧情 · Quiet Drama** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#A07) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#A07)

<a href="../../skills/animation-styles/assets/art/A.png"><img alt="A07 · Study" src="../assets/tiles/A07.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/A.png"><img alt="A07 · Same story" src="../assets/tiles/A07-proof.webp" width="44%"/></a>

`#352F2D`  `#62544F`  `#988077`  `#CBC3B2`  `#7D8978`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 窄而平稳的灰褐线描出自然比例与少量衣褶，肤色和环境同样收敛。阴天的漫射光把灰粉、水泥褐与苔绿压在相近明度，背景保留斑驳墙皮和浅水反射，空气略显潮湿。 | Draw natural proportions in restrained gray-brown lines. Use overcast light, dusty rose, damp concrete and muted moss, preserving weathered background detail. |
| 构图 · Framing | 主物偏置一侧，静止的环境占据另一半。 | Place the subject off center and let a quiet environment fill the opposite half. |
| 动作 · Motion | 中远景先静候一个呼吸，再跟随细微转向缓移，动作结束后留出停顿，让水面余纹慢慢消失。 | Hold a medium-wide view, ease into a small turn, and linger as residual ripples fade. |
| 编程 · Code | 将背景亮度限制在中间六成范围，轮廓改用深灰褐，反射层沿水平方向做低幅度局部位移。 | Confine background values to the middle 60%. Use brown-gray contours and slight horizontal reflection displacement. |
| 避免 · Avoid | 高彩口红色、夸张表情变形、戏剧性轮廓光 | Loud reds, exaggerated distortion, theatrical rim light |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「低饱和剧情」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
窄而平稳的灰褐线描出自然比例与少量衣褶，肤色和环境同样收敛。阴天的漫射光把灰粉、水泥褐与苔绿压在相近明度，背景保留斑驳墙皮和浅水反射，空气略显潮湿。
色板按轮廓、暗部、主色、亮部、强调色排列为 #352F2D #62544F #988077 #CBC3B2 #7D8978。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
主物偏置一侧，静止的环境占据另一半。
中远景先静候一个呼吸，再跟随细微转向缓移，动作结束后留出停顿，让水面余纹慢慢消失。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现高彩口红色、夸张表情变形、戏剧性轮廓光。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Quiet Drama throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Draw natural proportions in restrained gray-brown lines. Use overcast light, dusty rose, damp concrete and muted moss, preserving weathered background detail.
Palette in order of outline, shadow, body, light and accent colors #352F2D #62544F #988077 #CBC3B2 #7D8978.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Place the subject off center and let a quiet environment fill the opposite half.
Hold a medium-wide view, ease into a small turn, and linger as residual ripples fade.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Loud reds, exaggerated distortion, theatrical rim light.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show A07
python3 scripts/studio.py reference A07 --out A07.png
python3 scripts/studio.py reference A07 --proof --out A07-proof.png
```

## A08

**Y2K 赛璐璐 · Y2K Cel** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#A08) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#A08)

<a href="../../skills/animation-styles/assets/art/A.png"><img alt="A08 · Study" src="../assets/tiles/A08.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/A.png"><img alt="A08 · Same story" src="../assets/tiles/A08-proof.webp" width="44%"/></a>

`#26323C`  `#465360`  `#799795`  `#D5E2D5`  `#EDB588`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 清瘦的深灰轮廓包住简洁的两档赛璐璐阴影，远景却用细笔密画潮湿的城市结构。低饱和青灰空气里透出淡杏天光，地面积水将高光拉成细碎的纵向亮带。 | Lean charcoal contours and two-tone cel shadows stand against finely painted damp city textures. Pale apricot glints stretch through muted blue-gray puddles. |
| 构图 · Framing | 沿景深安排三处零散反光，保持干湿地面交替。 | Space three small reflections in depth, broken by dry ground. |
| 动作 · Motion | 镜头保持在主体侧后方缓行，转向时略微停留。残水从低处滴下，细小波纹把远处的暖色倒影切开。 | Track from behind and to the side, pausing on a turn as drops break the reflections. |
| 编程 · Code | 用低频遮罩圈定积水区，局部镜像沿纵轴拉伸1.6倍，借衰减环形波扰动采样并保留干燥路面。 | Mask individual puddles, stretch mirrored patches 1.6 times vertically and disturb them with fading concentric ripples. |
| 避免 · Avoid | 赛博霓虹、厚黑漫画线、整片地面像玻璃 | Cyber neon, thick comic outlines, glassy pavement |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「Y2K 赛璐璐」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
清瘦的深灰轮廓包住简洁的两档赛璐璐阴影，远景却用细笔密画潮湿的城市结构。低饱和青灰空气里透出淡杏天光，地面积水将高光拉成细碎的纵向亮带。
色板按轮廓、暗部、主色、亮部、强调色排列为 #26323C #465360 #799795 #D5E2D5 #EDB588。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
沿景深安排三处零散反光，保持干湿地面交替。
镜头保持在主体侧后方缓行，转向时略微停留。残水从低处滴下，细小波纹把远处的暖色倒影切开。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现赛博霓虹、厚黑漫画线、整片地面像玻璃。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Y2K Cel throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Lean charcoal contours and two-tone cel shadows stand against finely painted damp city textures. Pale apricot glints stretch through muted blue-gray puddles.
Palette in order of outline, shadow, body, light and accent colors #26323C #465360 #799795 #D5E2D5 #EDB588.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Space three small reflections in depth, broken by dry ground.
Track from behind and to the side, pausing on a turn as drops break the reflections.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Cyber neon, thick comic outlines, glassy pavement.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show A08
python3 scripts/studio.py reference A08 --out A08.png
python3 scripts/studio.py reference A08 --proof --out A08-proof.png
```

## A09

**钨灯旧事 · Tungsten Memories** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#A09) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#A09)

<a href="../../skills/animation-styles/assets/art/A.png"><img alt="A09 · Study" src="../assets/tiles/A09.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/A.png"><img alt="A09 · Same story" src="../assets/tiles/A09-proof.webp" width="44%"/></a>

`#281E1B`  `#514033`  `#8F714B`  `#F2C693`  `#E49843`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 九十年代写实动画的棕色细勾线，形体遵循自然比例，面部与关节只用几处短线。钨丝灯把木褐和旧橄榄色照成浅蜜色，近处投影边缘干净，深处叠着磨旧漆面和细密灰尘。 | Use fine umber contours, natural proportions and simple cel shadows under a pool of tungsten light. Layer worn, olive-brown surfaces in the distance. |
| 构图 · Framing | 在光池中安排动作，边角留出旧物剪影。 | Isolate the action in one pool of light. Keep worn silhouettes in the corners. |
| 动作 · Motion | 中景轻移，先让视线或焦点转向动作起点，再缓慢移动重心，悬垂的边角回摆一次才静止。 | Drift laterally at eye level as weight shifts, then give hanging details one quiet return swing. |
| 编程 · Code | 背景叠固定的低对比颗粒，用径向光罩提亮局部，前景以两级明暗着色并保留棕线。 | Seed a low-contrast grain plate. Apply a radial light mask, two-tone shading and brown linework. |
| 避免 · Avoid | 夸张大眼、橙色全屏滤镜、锐利数码高光 | Oversized eyes, orange filter, sharp digital shimmer |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「钨灯旧事」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
九十年代写实动画的棕色细勾线，形体遵循自然比例，面部与关节只用几处短线。钨丝灯把木褐和旧橄榄色照成浅蜜色，近处投影边缘干净，深处叠着磨旧漆面和细密灰尘。
色板按轮廓、暗部、主色、亮部、强调色排列为 #281E1B #514033 #8F714B #F2C693 #E49843。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
在光池中安排动作，边角留出旧物剪影。
中景轻移，先让视线或焦点转向动作起点，再缓慢移动重心，悬垂的边角回摆一次才静止。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现夸张大眼、橙色全屏滤镜、锐利数码高光。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Tungsten Memories throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Use fine umber contours, natural proportions and simple cel shadows under a pool of tungsten light. Layer worn, olive-brown surfaces in the distance.
Palette in order of outline, shadow, body, light and accent colors #281E1B #514033 #8F714B #F2C693 #E49843.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Isolate the action in one pool of light. Keep worn silhouettes in the corners.
Drift laterally at eye level as weight shifts, then give hanging details one quiet return swing.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Oversized eyes, orange filter, sharp digital shimmer.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show A09
python3 scripts/studio.py reference A09 --out A09.png
python3 scripts/studio.py reference A09 --proof --out A09-proof.png
```

## A10

**寒冬都市赛璐璐 · Winter City Cels** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#A10) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#A10)

<a href="../../skills/animation-styles/assets/art/A.png"><img alt="A10 · Study" src="../assets/tiles/A10.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/A.png"><img alt="A10 · Same story" src="../assets/tiles/A10-proof.webp" width="44%"/></a>

`#19202C`  `#424E64`  `#8496AB`  `#E5EBF5`  `#A63534`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 钢蓝与雪灰铺满密集的街巷透视，细笔刻出屋檐、电线和潮湿反光。主体用略粗的深蓝线与清楚的两阶暗面，朱红只落在一个连续形块上，让冷天光轻擦外缘。 | Draw a steel-blue city in fine perspective lines with snow-gray reflections. Keep one continuous vermilion accent on a clearly shaded foreground silhouette. |
| 构图 · Framing | 用一处暖色在蓝灰街景中定位主体，前景雪片局部遮挡。 | Use one warm accent against blue-gray streets. Allow a few nearby flakes to occlude the subject. |
| 动作 · Motion | 以步行速度侧跟，积雪细粒在远处缓落，近处斜掠镜头，阵风过后柔软部分仍多摆半拍。 | Track at walking speed as near flakes race past and soft edges lag after each gust. |
| 编程 · Code | 按深度生成三层雪粒，速度比一比二比四，给地面反射加竖向短断纹，主体单独保留暖色。 | Draw three snow layers at relative speeds of 1, 2 and 4. Break reflections into short vertical strokes. |
| 避免 · Avoid | 蓝色染遍肤色、雪花同速同大、红点散布全画 | Blue skin, uniform snow, scattered red accents |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「寒冬都市赛璐璐」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
钢蓝与雪灰铺满密集的街巷透视，细笔刻出屋檐、电线和潮湿反光。主体用略粗的深蓝线与清楚的两阶暗面，朱红只落在一个连续形块上，让冷天光轻擦外缘。
色板按轮廓、暗部、主色、亮部、强调色排列为 #19202C #424E64 #8496AB #E5EBF5 #A63534。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
用一处暖色在蓝灰街景中定位主体，前景雪片局部遮挡。
以步行速度侧跟，积雪细粒在远处缓落，近处斜掠镜头，阵风过后柔软部分仍多摆半拍。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现蓝色染遍肤色、雪花同速同大、红点散布全画。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Winter City Cels throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Draw a steel-blue city in fine perspective lines with snow-gray reflections. Keep one continuous vermilion accent on a clearly shaded foreground silhouette.
Palette in order of outline, shadow, body, light and accent colors #19202C #424E64 #8496AB #E5EBF5 #A63534.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Use one warm accent against blue-gray streets. Allow a few nearby flakes to occlude the subject.
Track at walking speed as near flakes race past and soft edges lag after each gust.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Blue skin, uniform snow, scattered red accents.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show A10
python3 scripts/studio.py reference A10 --out A10.png
python3 scripts/studio.py reference A10 --proof --out A10-proof.png
```

[全部画风 · Catalog](../catalog.md)
