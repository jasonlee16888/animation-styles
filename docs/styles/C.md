# C · 动作冒险 · Action

[全部画风 · Catalog](../catalog.md) · [在线选画风 · Open gallery](https://jasonlee16888.github.io/animation-styles/) · [离线画廊 · Offline gallery](https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.html) · [代码 · Code](../../skills/animation-styles/references/render.md) · [模型 · Video APIs](../../skills/animation-styles/references/providers.md)

[C01](#c01) · [C02](#c02) · [C03](#c03) · [C04](#c04) · [C05](#c05) · [C06](#c06) · [C07](#c07) · [C08](#c08) · [C09](#c09) · [C10](#c10)

左图展示画风，右图将同一个接信动作画成这套风格。色板依次是轮廓、暗部、主色、亮部和强调色。

The left image introduces the style. The right interprets one shared scene. Palette roles run from outline and shadow through body, light and accent. The drawing cadence is separate from the delivery frame rate.

Click an illustration to open its full source sheet. [Artwork terms](../../ARTWORK.md).

## C01

**少年热血动作 · Shōnen Impact** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#C01) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#C01)

<a href="../../skills/animation-styles/assets/art/C.png"><img alt="C01 · Study" src="../assets/tiles/C01.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/C.png"><img alt="C01 · Same story" src="../assets/tiles/C01-proof.webp" width="44%"/></a>

`#190E12`  `#61221F`  `#BD3520`  `#FFDAB1`  `#FF5B16`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 外轮廓如劈开的楔形，粗黑线随发力方向骤然收尖，近处透视大胆放大。砖红与焦黑切出深凹体积，亮面用橙白锐角划开。背景压成汇向受力点的暗红色速度束。 | Carve exaggerated foreshortening with wedge-shaped black strokes, brick red planes and sharp orange highlights. |
| 构图 · Framing | 把动作落点放在偏心透视轴上，留出能看清碰撞的一小块空白。 | Aim the force at an off-axis vanishing point. Leave the instant of contact unobstructed. |
| 动作 · Motion | 先反向蓄势，再用一张拉长的中间画突进，撞击定住两帧，碎屑沿惯性方向散落。 | Pull back in anticipation, lunge through a single smear drawing, hold the impact, then scatter debris along the force vector. |
| 编程 · Code | 以受力点为极点分布四十条长短辐射线，冲击帧曝光提高半档，镜头偏移在六帧内阻尼归零。 | Emit 40 unequal radial strokes, raise exposure half a stop at impact and damp camera offset within six frames. |
| 避免 · Avoid | 全程匀速、绵软渐变影、速度线盖住动作 | Even speed, soft gradient shadows, speed lines hiding contact |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「少年热血动作」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
外轮廓如劈开的楔形，粗黑线随发力方向骤然收尖，近处透视大胆放大。砖红与焦黑切出深凹体积，亮面用橙白锐角划开。背景压成汇向受力点的暗红色速度束。
色板按轮廓、暗部、主色、亮部、强调色排列为 #190E12 #61221F #BD3520 #FFDAB1 #FF5B16。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
把动作落点放在偏心透视轴上，留出能看清碰撞的一小块空白。
先反向蓄势，再用一张拉长的中间画突进，撞击定住两帧，碎屑沿惯性方向散落。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现全程匀速、绵软渐变影。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Shōnen Impact throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Carve exaggerated foreshortening with wedge-shaped black strokes, brick red planes and sharp orange highlights.
Palette in order of outline, shadow, body, light and accent colors #190E12 #61221F #BD3520 #FFDAB1 #FF5B16.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Aim the force at an off-axis vanishing point. Leave the instant of contact unobstructed.
Pull back in anticipation, lunge through a single smear drawing, hold the impact, then scatter debris along the force vector.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Even speed, soft gradient shadows, speed lines hiding contact.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show C01
python3 scripts/studio.py reference C01 --out C01.png
python3 scripts/studio.py reference C01 --proof --out C01-proof.png
```

## C02

**图形化 2D 动作 · Graphic 2D Action** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#C02) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#C02)

<a href="../../skills/animation-styles/assets/art/C.png"><img alt="C02 · Study" src="../assets/tiles/C02.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/C.png"><img alt="C02 · Same story" src="../assets/tiles/C02-proof.webp" width="44%"/></a>

`#0A0E25`  `#152049`  `#20397A`  `#F4B589`  `#B6263E`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 以粗细变化的深色轮廓收束紧凑造型，红色长弧贯穿深蓝直线背景。受光面和暗面干净对切，只有转折点闪出一小条冷白。极近的前景形体大幅缩短透视。 | Tapered contours and hard shadow cuts frame a crimson arc against deep blue straight lines. |
| 构图 · Framing | 用单条红弧把动作起点与收势连起来，保留深色空白。 | Connect the start and finish with one red arc against dark negative space. |
| 动作 · Motion | 蓄力时镜头压低，主动作沿弧线突然加速，接触点停两帧，跟随物越过终点再被张力带回。 | Lower the camera through anticipation, accelerate along the curve and hold contact for two frames as trailing forms overshoot and recoil. |
| 编程 · Code | 缓存末端最近6个采样点，沿样条生成渐细红弧，接触时冻结主体两帧并让次级链条继续积分。 | Spline the last six tip samples into a tapered red trail. Hold the body two frames at contact while secondary chains integrate. |
| 避免 · Avoid | 拖影糊成一片、连续镜头乱晃、无重量的回弹 | Opaque blur, constant shaking, weightless recoil |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「图形化 2D 动作」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
以粗细变化的深色轮廓收束紧凑造型，红色长弧贯穿深蓝直线背景。受光面和暗面干净对切，只有转折点闪出一小条冷白。极近的前景形体大幅缩短透视。
色板按轮廓、暗部、主色、亮部、强调色排列为 #0A0E25 #152049 #20397A #F4B589 #B6263E。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
用单条红弧把动作起点与收势连起来，保留深色空白。
蓄力时镜头压低，主动作沿弧线突然加速，接触点停两帧，跟随物越过终点再被张力带回。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现拖影糊成一片、连续镜头乱晃、无重量的回弹。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Graphic 2D Action throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Tapered contours and hard shadow cuts frame a crimson arc against deep blue straight lines.
Palette in order of outline, shadow, body, light and accent colors #0A0E25 #152049 #20397A #F4B589 #B6263E.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Connect the start and finish with one red arc against dark negative space.
Lower the camera through anticipation, accelerate along the curve and hold contact for two frames as trailing forms overshoot and recoil.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Opaque blur, constant shaking, weightless recoil.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show C02
python3 scripts/studio.py reference C02 --out C02.png
python3 scripts/studio.py reference C02 --proof --out C02-proof.png
```

## C03

**峡谷冒险 · Canyon Quest** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#C03) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#C03)

<a href="../../skills/animation-styles/assets/art/C.png"><img alt="C03 · Study" src="../assets/tiles/C03.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/C.png"><img alt="C03 · Same story" src="../assets/tiles/C03-proof.webp" width="44%"/></a>

`#092829`  `#0B5052`  `#0B969C`  `#BAE8D2`  `#DD672C`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 将外轮廓削成鲜明折角，用相邻深浅面直接交接，少画内部线。近景深翠色尖形从边缘探入，远景逐层转向明亮松石青，焦点处的一抹暖橙穿透纵深。 | Sharp emerald planes meet without interior outlines. Dark foreground wedges frame layers of distant turquoise and one ember-orange accent. |
| 构图 · Framing | 近景遮住一侧，让高处亮缝提示接下来的路径。 | Occlude one edge with a near cliff and signal the route with a bright gap above. |
| 动作 · Motion | 贴着深色前景向上穿行，遮挡掠过后露出开阔空间，主体迎风转向，轻薄部位随即向背风侧折起。 | Rise past the occlusion into open space as the subject turns and light edges fold downwind. |
| 编程 · Code | 按深度设置四档青绿色雾，近景用三角遮罩做擦镜，距镜头越近的顶点投影移动越快。 | Quantize teal depth fog to four bands. Wipe with a triangular foreground mask and scale parallax by inverse depth. |
| 避免 · Avoid | 平均分布的橙色、圆滑渐变、满幅细叶 | Orange everywhere, smooth gradients, excess foliage |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「峡谷冒险」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
将外轮廓削成鲜明折角，用相邻深浅面直接交接，少画内部线。近景深翠色尖形从边缘探入，远景逐层转向明亮松石青，焦点处的一抹暖橙穿透纵深。
色板按轮廓、暗部、主色、亮部、强调色排列为 #092829 #0B5052 #0B969C #BAE8D2 #DD672C。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
近景遮住一侧，让高处亮缝提示接下来的路径。
贴着深色前景向上穿行，遮挡掠过后露出开阔空间，主体迎风转向，轻薄部位随即向背风侧折起。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现平均分布的橙色、圆滑渐变、满幅细叶。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Canyon Quest throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Sharp emerald planes meet without interior outlines. Dark foreground wedges frame layers of distant turquoise and one ember-orange accent.
Palette in order of outline, shadow, body, light and accent colors #092829 #0B5052 #0B969C #BAE8D2 #DD672C.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Occlude one edge with a near cliff and signal the route with a bright gap above.
Rise past the occlusion into open space as the subject turns and light edges fold downwind.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Orange everywhere, smooth gradients, excess foliage.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show C03
python3 scripts/studio.py reference C03 --out C03.png
python3 scripts/studio.py reference C03 --proof --out C03-proof.png
```

## C04

**铁线重击 · Iron Stroke** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#C04) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#C04)

<a href="../../skills/animation-styles/assets/art/C.png"><img alt="C04 · Study" src="../assets/tiles/C04.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/C.png"><img alt="C04 · Same story" src="../assets/tiles/C04-proof.webp" width="44%"/></a>

`#101619`  `#293635`  `#516046`  `#D3AC82`  `#51979A`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 粗黑轮廓沿方折外形猛然转向，近处体块夸张放大，关节用少量短线指示。暗橄榄与岩青分成两块实色，受力面露出暖褐亮部，背景的粗刷远山压低对比，让动作轮廓一眼可读。 | Wrap angular, foreshortened masses in heavy black contours. Split olive and stone teal into blunt planes with warm exposed highlights. |
| 构图 · Framing | 让支撑点与主要受力点在同一画面可见。 | Hold both the planted support and the point of force in frame. |
| 动作 · Motion | 镜头贴近发力方向，重心先沉再爆发，接触时定住两帧，受力端回震，碎粒随后向外滚落。 | Lower the center of gravity, drive forward, hold contact for two frames, then recoil while debris rolls away. |
| 编程 · Code | 近景轮廓比内部线宽一倍，锁定支撑点后旋转主轴，接触时让相机沿反力方向短移再回稳。 | Double the outer line weight. Pin the support, rotate the main axis and briefly recoil the camera along the reaction force. |
| 避免 · Avoid | 无预备动作的瞬移、液态形体变形、反复大幅震屏 | Teleporting, fluid deformation, repeated heavy shake |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「铁线重击」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
粗黑轮廓沿方折外形猛然转向，近处体块夸张放大，关节用少量短线指示。暗橄榄与岩青分成两块实色，受力面露出暖褐亮部，背景的粗刷远山压低对比，让动作轮廓一眼可读。
色板按轮廓、暗部、主色、亮部、强调色排列为 #101619 #293635 #516046 #D3AC82 #51979A。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
让支撑点与主要受力点在同一画面可见。
镜头贴近发力方向，重心先沉再爆发，接触时定住两帧，受力端回震，碎粒随后向外滚落。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现液态形体变形、反复大幅震屏。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Iron Stroke throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Wrap angular, foreshortened masses in heavy black contours. Split olive and stone teal into blunt planes with warm exposed highlights.
Palette in order of outline, shadow, body, light and accent colors #101619 #293635 #516046 #D3AC82 #51979A.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Hold both the planted support and the point of force in frame.
Lower the center of gravity, drive forward, hold contact for two frames, then recoil while debris rolls away.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Teleporting, fluid deformation, repeated heavy shake.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show C04
python3 scripts/studio.py reference C04 --out C04.png
python3 scripts/studio.py reference C04 --proof --out C04-proof.png
```

## C05

**荒岭飞墨 · Dust and Ink** · 10 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#C05) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#C05)

<a href="../../skills/animation-styles/assets/art/C.png"><img alt="C05 · Study" src="../assets/tiles/C05.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/C.png"><img alt="C05 · Same story" src="../assets/tiles/C05-proof.webp" width="44%"/></a>

`#252417`  `#494B32`  `#A67D44`  `#EDCB8E`  `#BD542D`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 粗涩墨线顺着受力方向断续成笔，形体以结实的肩角和长弧构成。赭黄、橄榄绿、焦褐压在粗纸底上，侧光把明暗劈开，尘土由浓转疏，远山褪为灰青剪影。 | Draw rugged, angular forms with broken black ink strokes. Split ochre and olive planes with hard side light against distant gray-green ridges. |
| 构图 · Framing | 沿地平线压低机位，尘土上缘保持在动作下方。 | Frame low along the horizon. Keep the top of the dust below the action. |
| 动作 · Motion | 低位跟随加速，出力瞬间短停，受牵引的末端随后绷直，扬尘沿地面散开再慢慢沉降。 | Accelerate low, check the motion at impact, then let trailing edges tighten as dust fans out and settles. |
| 编程 · Code | 在墨线切向叠加固定飞白遮罩，用速度控制尘粒喷射角和初速度，落地后迅速衰减反弹。 | Erode strokes tangentially with a stable dry-brush mask. Derive dust velocity and angle from speed and damp bounces quickly. |
| 避免 · Avoid | 均匀矢量描边、光滑金属渐层、整屏无序震动 | Even outlines, metal gradients, random shaking |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「荒岭飞墨」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
粗涩墨线顺着受力方向断续成笔，形体以结实的肩角和长弧构成。赭黄、橄榄绿、焦褐压在粗纸底上，侧光把明暗劈开，尘土由浓转疏，远山褪为灰青剪影。
色板按轮廓、暗部、主色、亮部、强调色排列为 #252417 #494B32 #A67D44 #EDCB8E #BD542D。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
沿地平线压低机位，尘土上缘保持在动作下方。
低位跟随加速，出力瞬间短停，受牵引的末端随后绷直，扬尘沿地面散开再慢慢沉降。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现均匀矢量描边、光滑金属渐层、整屏无序震动。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Dust and Ink throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Draw rugged, angular forms with broken black ink strokes. Split ochre and olive planes with hard side light against distant gray-green ridges.
Palette in order of outline, shadow, body, light and accent colors #252417 #494B32 #A67D44 #EDCB8E #BD542D.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Frame low along the horizon. Keep the top of the dust below the action.
Accelerate low, check the motion at impact, then let trailing edges tighten as dust fans out and settles.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Even outlines, metal gradients, random shaking.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show C05
python3 scripts/studio.py reference C05 --out C05.png
python3 scripts/studio.py reference C05 --proof --out C05-proof.png
```

## C06

**暮影长镜 · Twilight Long Take** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#C06) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#C06)

<a href="../../skills/animation-styles/assets/art/C.png"><img alt="C06 · Study" src="../assets/tiles/C06.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/C.png"><img alt="C06 · Same story" src="../assets/tiles/C06-proof.webp" width="44%"/></a>

`#211B25`  `#3C303C`  `#695263`  `#BBA3A5`  `#C5A563`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 简练深线贴住结实的肌肉与几何转折，低饱和葡萄灰紫和暮粉把空间压暗，仅在动作支点留下干净暖光。城市远景由稀疏水平线构成，单层硬影交代朝向与接地关系。 | Trace athletic forms in lean dark lines under dusty mauve evening light. Keep a quiet horizontal skyline and hard-edged, single-tone contact shadows. |
| 构图 · Framing | 为完整动作留足横向空间，近景物体经过也能追踪主轴。 | Leave lateral room for a full gesture with the central axis visible through foreground passes. |
| 动作 · Motion | 一镜跟完整段发力、接触和回收，镜头侧移保持支点可见，重心先转，末端延迟甩出再收势。 | Follow the entire effort, contact and recovery in one lateral take, with planted supports and delayed follow-through. |
| 编程 · Code | 用连续相机曲线跟随重心，支撑点在受力期锁定世界坐标，末端轨迹以反向运动学约束。 | Follow the mass center continuously. Pin the planted point in world space and constrain extremities with inverse kinematics. |
| 避免 · Avoid | 跳切换位、脚底漂移、速度线遮挡接触点 | Jump cuts, foot sliding, concealed contact |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「暮影长镜」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
简练深线贴住结实的肌肉与几何转折，低饱和葡萄灰紫和暮粉把空间压暗，仅在动作支点留下干净暖光。城市远景由稀疏水平线构成，单层硬影交代朝向与接地关系。
色板按轮廓、暗部、主色、亮部、强调色排列为 #211B25 #3C303C #695263 #BBA3A5 #C5A563。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
为完整动作留足横向空间，近景物体经过也能追踪主轴。
一镜跟完整段发力、接触和回收，镜头侧移保持支点可见，重心先转，末端延迟甩出再收势。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现跳切换位、脚底漂移、速度线遮挡接触点。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Twilight Long Take throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Trace athletic forms in lean dark lines under dusty mauve evening light. Keep a quiet horizontal skyline and hard-edged, single-tone contact shadows.
Palette in order of outline, shadow, body, light and accent colors #211B25 #3C303C #695263 #BBA3A5 #C5A563.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Leave lateral room for a full gesture with the central axis visible through foreground passes.
Follow the entire effort, contact and recovery in one lateral take, with planted supports and delayed follow-through.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Jump cuts, foot sliding, concealed contact.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show C06
python3 scripts/studio.py reference C06 --out C06.png
python3 scripts/studio.py reference C06 --proof --out C06-proof.png
```

## C07

**寒锋吹雪 · Blizzard Blade** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#C07) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#C07)

<a href="../../skills/animation-styles/assets/art/C.png"><img alt="C07 · Study" src="../assets/tiles/C07.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/C.png"><img alt="C07 · Same story" src="../assets/tiles/C07-proof.webp" width="44%"/></a>

`#10121B`  `#262936`  `#555D71`  `#D5DBE5`  `#9BB7DD`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 锋利墨线把修长外形分成层叠的黑蓝与铅灰暗面，银白窄光只擦过迎光硬边。几层斜雪横贯纵深，风口处细笔密集，远处结构被冷雾吞没，主体剪影始终完整。 | Split long silhouettes into ink blue and lead gray, catching only hard edges with a silver glint. Veil the distance with diagonal snow. |
| 构图 · Framing | 以深色肩线或外壳切开白色风带，逆风侧留白。 | Let a dark leading edge split a white wind band. Open space on the windward side. |
| 动作 · Motion | 侧向短跟后骤停，风雪仍斜穿画面，长而轻的边缘被风扯直，转向时从根部开始反卷。 | Track sideways, brake sharply, and keep snow streaming while windblown strips reverse from root to tip. |
| 编程 · Code | 按景深分层拉伸雪粒，近层长度是远层三倍，柔性条带由根至梢逐段延时响应侧风。 | Stretch near snowflakes three times as far as distant ones. Propagate wind response along strips from root to tip. |
| 避免 · Avoid | 均匀白雾盖住主体、静止雪点、彩色魔法光轨 | White fog over the subject, static flakes, magic trails |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「寒锋吹雪」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
锋利墨线把修长外形分成层叠的黑蓝与铅灰暗面，银白窄光只擦过迎光硬边。几层斜雪横贯纵深，风口处细笔密集，远处结构被冷雾吞没，主体剪影始终完整。
色板按轮廓、暗部、主色、亮部、强调色排列为 #10121B #262936 #555D71 #D5DBE5 #9BB7DD。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
以深色肩线或外壳切开白色风带，逆风侧留白。
侧向短跟后骤停，风雪仍斜穿画面，长而轻的边缘被风扯直，转向时从根部开始反卷。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现均匀白雾盖住主体、静止雪点、彩色魔法光轨。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Blizzard Blade throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Split long silhouettes into ink blue and lead gray, catching only hard edges with a silver glint. Veil the distance with diagonal snow.
Palette in order of outline, shadow, body, light and accent colors #10121B #262936 #555D71 #D5DBE5 #9BB7DD.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Let a dark leading edge split a white wind band. Open space on the windward side.
Track sideways, brake sharply, and keep snow streaming while windblown strips reverse from root to tip.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid White fog over the subject, static flakes, magic trails.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show C07
python3 scripts/studio.py reference C07 --out C07.png
python3 scripts/studio.py reference C07 --proof --out C07-proof.png
```

## C08

**荧光锯齿 · Neon Sawtooth** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#C08) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#C08)

<a href="../../skills/animation-styles/assets/art/C.png"><img alt="C08 · Study" src="../assets/tiles/C08.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/C.png"><img alt="C08 · Same story" src="../assets/tiles/C08-proof.webp" width="44%"/></a>

`#090819`  `#492078`  `#2443FF`  `#D4FF00`  `#FF0085`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 造型由三角缺口、闪电折线与斜切平面拼成，黑边在尖角处夸张加厚。酸黄、品红与电蓝彼此紧贴，留少量纯白棱形高光，前景尖角穿出画框，背景色块向反方向倾斜。 | Assemble jagged neon planes with lightning cuts and oversized black corners. Set acid yellow against magenta and electric blue. |
| 构图 · Framing | 尖角朝运动前方汇聚，把最强撞色压在前端。 | Aim sharp corners along the motion vector. Concentrate color contrast at the leading edge. |
| 动作 · Motion | 镜头沿对角线急推急停，主体先反向收紧再猛然展开，边缘锯齿逐个弹回原位。 | Punch in diagonally, compress against the motion, then snap open as pointed edges spring back in sequence. |
| 编程 · Code | 用闭合多边形保留斜接尖角，斜接限制设为八，所有顶点绑定局部坐标，冲出后过冲百分之六。 | Use closed polygons with miter limit 8. Anchor vertices locally and allow 6% overshoot on extension. |
| 避免 · Avoid | 圆角平滑、空气透视冲淡撞色、尖角随帧乱跳 | Rounded corners, atmospheric washout, unstable vertices |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「荧光锯齿」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
造型由三角缺口、闪电折线与斜切平面拼成，黑边在尖角处夸张加厚。酸黄、品红与电蓝彼此紧贴，留少量纯白棱形高光，前景尖角穿出画框，背景色块向反方向倾斜。
色板按轮廓、暗部、主色、亮部、强调色排列为 #090819 #492078 #2443FF #D4FF00 #FF0085。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
尖角朝运动前方汇聚，把最强撞色压在前端。
镜头沿对角线急推急停，主体先反向收紧再猛然展开，边缘锯齿逐个弹回原位。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现圆角平滑、空气透视冲淡撞色、尖角随帧乱跳。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Neon Sawtooth throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Assemble jagged neon planes with lightning cuts and oversized black corners. Set acid yellow against magenta and electric blue.
Palette in order of outline, shadow, body, light and accent colors #090819 #492078 #2443FF #D4FF00 #FF0085.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Aim sharp corners along the motion vector. Concentrate color contrast at the leading edge.
Punch in diagonally, compress against the motion, then snap open as pointed edges spring back in sequence.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Rounded corners, atmospheric washout, unstable vertices.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show C08
python3 scripts/studio.py reference C08 --out C08.png
python3 scripts/studio.py reference C08 --proof --out C08-proof.png
```

## C09

**赤焰斜街 · Scarlet Crossroads** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#C09) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#C09)

<a href="../../skills/animation-styles/assets/art/C.png"><img alt="C09 · Study" src="../assets/tiles/C09.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/C.png"><img alt="C09 · Same story" src="../assets/tiles/C09-proof.webp" width="44%"/></a>

`#210E0C`  `#542019`  `#D52811`  `#FFBD67`  `#FF620F`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 刀切般的斜线把空间挤向偏置消失点，黑褐大块面压住燃橙与深红天空。主体用宽阔几何暗面和一两道薄亮边切出速度感，远景化成硬边剪影，亮区带轻微印刷颗粒。 | Converge blade-sharp diagonals at an off-center vanishing point. Cut brown-black masses across a printed vermilion sky, reserving thin orange slivers for light. |
| 构图 · Framing | 把消失点移向侧边，近景黑形只擦过边角。 | Shift the vanishing point off center. Use black foreground wipes at the edge. |
| 动作 · Motion | 镜头沿透视轴迅速后撤，近处黑形间歇遮挡视野，急转时轻薄部分继续沿原方向甩出。 | Retreat fast along the perspective axis as silhouettes interrupt the view and loose pieces swing wide on turns. |
| 编程 · Code | 把消失点移到画幅三分之一处，投影平行结构线，限制为四档亮度并用前景黑块制造遮切。 | Place the vanishing point at one third, project parallel structures, quantize to four values and mask with black slabs. |
| 避免 · Avoid | 均衡居中构图、彩虹霓虹、厚重运动模糊 | Centered symmetry, rainbow neon, heavy blur |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「赤焰斜街」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
刀切般的斜线把空间挤向偏置消失点，黑褐大块面压住燃橙与深红天空。主体用宽阔几何暗面和一两道薄亮边切出速度感，远景化成硬边剪影，亮区带轻微印刷颗粒。
色板按轮廓、暗部、主色、亮部、强调色排列为 #210E0C #542019 #D52811 #FFBD67 #FF620F。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
把消失点移向侧边，近景黑形只擦过边角。
镜头沿透视轴迅速后撤，近处黑形间歇遮挡视野，急转时轻薄部分继续沿原方向甩出。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现均衡居中构图、彩虹霓虹、厚重运动模糊。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Scarlet Crossroads throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Converge blade-sharp diagonals at an off-center vanishing point. Cut brown-black masses across a printed vermilion sky, reserving thin orange slivers for light.
Palette in order of outline, shadow, body, light and accent colors #210E0C #542019 #D52811 #FFBD67 #FF620F.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Shift the vanishing point off center. Use black foreground wipes at the edge.
Retreat fast along the perspective axis as silhouettes interrupt the view and loose pieces swing wide on turns.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Centered symmetry, rainbow neon, heavy blur.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show C09
python3 scripts/studio.py reference C09 --out C09.png
python3 scripts/studio.py reference C09 --proof --out C09-proof.png
```

## C10

**黑金跳色 · Black and Gold Punch** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#C10) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#C10)

<a href="../../skills/animation-styles/assets/art/C.png"><img alt="C10 · Study" src="../assets/tiles/C10.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/C.png"><img alt="C10 · Same story" src="../assets/tiles/C10-proof.webp" width="44%"/></a>

`#07080C`  `#17244B`  `#E92820`  `#FFF9DF`  `#FFD02C`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 用粗黑线把动态造型切成简洁的尖角与梯形，深暗部直接连成大块纯黑负形。朱红、信号黄和少量亮蓝以实色相撞，近大远小的透视把动作推出画框。 | Chunky wedges of vermilion, signal yellow and bright blue contrast with connected pools of solid black. Emphasize bold foreshortening. |
| 构图 · Framing | 让最近的部位切出画框，轮廓转折处保留一线金色。 | Crop the nearest form boldly with a narrow gold accent at the turn. |
| 动作 · Motion | 先缩紧轮廓再向镜头方向猛然展开，最近的部位夸张放大，镜头迅速退让并在动作落点刹住。 | Compress the silhouette, then thrust toward the lens with bold foreshortening. Pull back sharply and stop on the strongest pose. |
| 编程 · Code | 用透视缩放放大近端轮廓，黑色剪影下垫4至7像素外描边，色块按深度排序并关闭渐变。 | Foreshorten the near end, add a 4–7 px backing stroke to black shapes and sort flat colors by depth. |
| 避免 · Avoid | 柔软灰影、细碎网纹、漫反射泛白 | Soft gray shading, tiny screens, diffuse washout |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「黑金跳色」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
用粗黑线把动态造型切成简洁的尖角与梯形，深暗部直接连成大块纯黑负形。朱红、信号黄和少量亮蓝以实色相撞，近大远小的透视把动作推出画框。
色板按轮廓、暗部、主色、亮部、强调色排列为 #07080C #17244B #E92820 #FFF9DF #FFD02C。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
让最近的部位切出画框，轮廓转折处保留一线金色。
先缩紧轮廓再向镜头方向猛然展开，最近的部位夸张放大，镜头迅速退让并在动作落点刹住。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现柔软灰影、细碎网纹、漫反射泛白。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Black and Gold Punch throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Chunky wedges of vermilion, signal yellow and bright blue contrast with connected pools of solid black. Emphasize bold foreshortening.
Palette in order of outline, shadow, body, light and accent colors #07080C #17244B #E92820 #FFF9DF #FFD02C.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Crop the nearest form boldly with a narrow gold accent at the turn.
Compress the silhouette, then thrust toward the lens with bold foreshortening. Pull back sharply and stop on the strongest pose.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Soft gray shading, tiny screens, diffuse washout.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show C10
python3 scripts/studio.py reference C10 --out C10.png
python3 scripts/studio.py reference C10 --proof --out C10-proof.png
```

[全部画风 · Catalog](../catalog.md)
