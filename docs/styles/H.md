# H · 材质造型 · Materials

[全部画风 · Catalog](../catalog.md) · [在线选画风 · Open gallery](https://jasonlee16888.github.io/animation-styles/) · [离线画廊 · Offline gallery](https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.html) · [代码 · Code](../../skills/animation-styles/references/render.md) · [模型 · Video APIs](../../skills/animation-styles/references/providers.md)

[H01](#h01) · [H02](#h02) · [H03](#h03) · [H04](#h04) · [H05](#h05) · [H06](#h06) · [H07](#h07) · [H08](#h08) · [H09](#h09) · [H10](#h10)

左图展示画风，右图将同一个接信动作画成这套风格。色板依次是轮廓、暗部、主色、亮部和强调色。

The left image introduces the style. The right interprets one shared scene. Palette roles run from outline and shadow through body, light and accent. The drawing cadence is separate from the delivery frame rate.

Click an illustration to open its full source sheet. [Artwork terms](../../ARTWORK.md).

## H01

**层叠纸艺 · Layered Papercut** · 8 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#H01) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#H01)

<a href="../../skills/animation-styles/assets/art/H.png"><img alt="H01 · Study" src="../assets/tiles/H01.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/H.png"><img alt="H01 · Same story" src="../assets/tiles/H01-proof.webp" width="44%"/></a>

`#211E20`  `#52463D`  `#99917B`  `#E9DCC2`  `#B94B2B`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 顺纸纹剪出长短错落的折角，细部由小片色纸层层覆盖。炭黑、灰绿与原纸白围出疏朗负形，朱砂色只作一处重音。斜上方柔光在每层下缘投下窄影，近处可见毛边与纤维。 | Layer angular charcoal, sage and ivory paper cutouts around a vermilion accent. Let soft oblique light reveal fibers and narrow cast shadows. |
| 构图 · Framing | 纸层边缘相互错开，在缝隙里看清投影深度。 | Stagger cut edges so the gaps reveal the depth of each cast shadow. |
| 动作 · Motion | 镜头轻斜移显出层距，纸片绕固定接点小幅转动，自由边慢半拍翘起，投影随之变宽。 | Track diagonally as hinged pieces pivot and free edges lift, widening their shadows. |
| 编程 · Code | 将纸片沿深度错开二至八个单位，固定局部纤维贴图，按层间距离等比扩大投影偏移和模糊半径。 | Separate sheets by 2–8 depth units. Fix fibers locally and scale shadow offset and softness by layer distance. |
| 避免 · Avoid | 柔软液态变形、各层阴影同宽、纸纹跟着镜头滑动 | Liquid distortion, uniform shadows, sliding paper grain |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「层叠纸艺」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
顺纸纹剪出长短错落的折角，细部由小片色纸层层覆盖。炭黑、灰绿与原纸白围出疏朗负形，朱砂色只作一处重音。斜上方柔光在每层下缘投下窄影，近处可见毛边与纤维。
色板按轮廓、暗部、主色、亮部、强调色排列为 #211E20 #52463D #99917B #E9DCC2 #B94B2B。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
纸层边缘相互错开，在缝隙里看清投影深度。
镜头轻斜移显出层距，纸片绕固定接点小幅转动，自由边慢半拍翘起，投影随之变宽。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现柔软液态变形、各层阴影同宽、纸纹跟着镜头滑动。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Layered Papercut throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Layer angular charcoal, sage and ivory paper cutouts around a vermilion accent. Let soft oblique light reveal fibers and narrow cast shadows.
Palette in order of outline, shadow, body, light and accent colors #211E20 #52463D #99917B #E9DCC2 #B94B2B.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Stagger cut edges so the gaps reveal the depth of each cast shadow.
Track diagonally as hinged pieces pivot and free edges lift, widening their shadows.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Liquid distortion, uniform shadows, sliding paper grain.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show H01
python3 scripts/studio.py reference H01 --out H01.png
python3 scripts/studio.py reference H01 --proof --out H01-proof.png
```

## H02

**莓暮纸剧场 · Berry Paper Theater** · 10 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#H02) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#H02)

<a href="../../skills/animation-styles/assets/art/H.png"><img alt="H02 · Study" src="../assets/tiles/H02.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/H.png"><img alt="H02 · Same story" src="../assets/tiles/H02-proof.webp" width="44%"/></a>

`#49233D`  `#803953`  `#BF7081`  `#F7D598`  `#F3975C`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 无描边的剪纸轮廓带着手剪的轻微钝角，莓紫和暮粉水粉保留干刷薄痕。逆光把外缘烘成蜜黄，前中后景像舞台景片层层错开，色面之间透着细窄的接触阴影。 | Cut soft-edged silhouettes from berry and dusk-pink gouache paper. Leave dry brush marks and narrow contact shadows under honey backlight. |
| 构图 · Framing | 让暗色前幕从两侧框住主物，靠层叠代替描边。 | Frame the stage with dark side curtains. Separate forms by overlap instead of contour lines. |
| 动作 · Motion | 镜头平缓横移，主体绕固定关节点轻摆，小片先跟随后拖曳，以越来越小的弧度停住。 | Slide the layered stage sideways while hinged shapes sway and small pieces trail in diminishing arcs. |
| 编程 · Code | 分层多边形使用圆钝顶点，给每层绑定固定干刷纹理，偏移两像素绘制低透明度接触影。 | Round polygon corners slightly, bind a dry-brush texture to each layer and offset faint contact shadows by 2 px. |
| 避免 · Avoid | 黑色封闭描边、硬塑料反光、整张画面拉伸 | Closed black contours, plastic glare, stretching the whole frame |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「莓暮纸剧场」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
无描边的剪纸轮廓带着手剪的轻微钝角，莓紫和暮粉水粉保留干刷薄痕。逆光把外缘烘成蜜黄，前中后景像舞台景片层层错开，色面之间透着细窄的接触阴影。
色板按轮廓、暗部、主色、亮部、强调色排列为 #49233D #803953 #BF7081 #F7D598 #F3975C。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
让暗色前幕从两侧框住主物，靠层叠代替描边。
镜头平缓横移，主体绕固定关节点轻摆，小片先跟随后拖曳，以越来越小的弧度停住。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现黑色封闭描边、硬塑料反光、整张画面拉伸。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Berry Paper Theater throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Cut soft-edged silhouettes from berry and dusk-pink gouache paper. Leave dry brush marks and narrow contact shadows under honey backlight.
Palette in order of outline, shadow, body, light and accent colors #49233D #803953 #BF7081 #F7D598 #F3975C.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Frame the stage with dark side curtains. Separate forms by overlap instead of contour lines.
Slide the layered stage sideways while hinged shapes sway and small pieces trail in diminishing arcs.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Closed black contours, plastic glare, stretching the whole frame.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show H02
python3 scripts/studio.py reference H02 --out H02.png
python3 scripts/studio.py reference H02 --proof --out H02-proof.png
```

## H03

**霜蓝裁片 · Frost Cutouts** · 10 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#H03) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#H03)

<a href="../../skills/animation-styles/assets/art/H.png"><img alt="H03 · Study" src="../assets/tiles/H03.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/H.png"><img alt="H03 · Same story" src="../assets/tiles/H03-proof.webp" width="44%"/></a>

`#252C36`  `#544052`  `#95A6BE`  `#E4ECF6`  `#C6A6AF`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 用少数长直线和圆弧裁出石墨蓝、灰紫与霜白色块，接缝干净，暗面仅压低一阶。大面积空白衬出孤立剪影，远景细枝逐层变淡，前景用几枚断续的扁形投影标示距离。 | Cut graphite blue and muted plum against a wide field of frost white. Use sparse curves, one darker value and fading distant shapes. |
| 构图 · Framing | 约半幅保留霜白负形，活动区域靠近留白边界。 | Keep half the frame frost-white with the action close to the empty edge. |
| 动作 · Motion | 固定远景留出行进空间，主体慢慢穿过留白，迎风的一侧先抬起，波动沿自由边传到末端。 | Hold a wide shot as the subject crosses the opening and a ripple travels along its free edge. |
| 编程 · Code | 远景分三层混入递增比例的霜白，留白约占画幅一半，以延迟正弦驱动自由边的少量顶点。 | Tint three depth layers increasingly white. Drive only a few free vertices with delayed sine waves. |
| 避免 · Avoid | 厚重纸边阴影、复杂五官、满幅雪粒 | Thick paper shadows, detailed faces, dense snow |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「霜蓝裁片」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
用少数长直线和圆弧裁出石墨蓝、灰紫与霜白色块，接缝干净，暗面仅压低一阶。大面积空白衬出孤立剪影，远景细枝逐层变淡，前景用几枚断续的扁形投影标示距离。
色板按轮廓、暗部、主色、亮部、强调色排列为 #252C36 #544052 #95A6BE #E4ECF6 #C6A6AF。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
约半幅保留霜白负形，活动区域靠近留白边界。
固定远景留出行进空间，主体慢慢穿过留白，迎风的一侧先抬起，波动沿自由边传到末端。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现厚重纸边阴影、复杂五官、满幅雪粒。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Frost Cutouts throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Cut graphite blue and muted plum against a wide field of frost white. Use sparse curves, one darker value and fading distant shapes.
Palette in order of outline, shadow, body, light and accent colors #252C36 #544052 #95A6BE #E4ECF6 #C6A6AF.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Keep half the frame frost-white with the action close to the empty edge.
Hold a wide shot as the subject crosses the opening and a ripple travels along its free edge.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Thick paper shadows, detailed faces, dense snow.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show H03
python3 scripts/studio.py reference H03 --out H03.png
python3 scripts/studio.py reference H03 --proof --out H03-proof.png
```

## H04

**黏土浅浮雕 · Clay Bas-Relief** · 8 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#H04) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#H04)

<a href="../../skills/animation-styles/assets/art/H.png"><img alt="H04 · Study" src="../assets/tiles/H04.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/H.png"><img alt="H04 · Same story" src="../assets/tiles/H04-proof.webp" width="44%"/></a>

`#38242A`  `#85482F`  `#C37846`  `#F2B967`  `#254C9B`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 厚实黏土块从平面中浅浅隆起，圆钝边缘留有指腹推抹的起伏，窄槽以压印划出。赤陶与土金呈哑光颗粒质感，少量钴蓝嵌片带出冷暖差，斜光使凹缝积下柔褐色阴影。 | Raise rounded terracotta relief from a flat ground. Press grooves into matte ochre clay and embed cobalt details. |
| 构图 · Framing | 把主体压在浅浮雕平面内，用侧光区别沟槽和圆边。 | Keep the subject near a shallow backing plane. Model grooves with grazing light. |
| 动作 · Motion | 镜头以小角度环绕，厚块分段缓缓转动，细小嵌片随基底稍后就位，侧光滑过起伏纹路。 | Orbit a few degrees while thick sections pivot in increments, catching raking light across fingertip impressions. |
| 编程 · Code | 用高度图挤出不超过画宽百分之三的浅浮雕，粗糙度取零点八，细噪声法线叠加沟槽环境遮蔽。 | Extrude a height map under 3% of image width. Set roughness to 0.8, add fine normal noise and darken crevices. |
| 避免 · Avoid | 釉面塑料反光、深雕穿透底板、边缘像薄纸 | Glazed plastic, cut-through geometry, paper edges |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「黏土浅浮雕」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
厚实黏土块从平面中浅浅隆起，圆钝边缘留有指腹推抹的起伏，窄槽以压印划出。赤陶与土金呈哑光颗粒质感，少量钴蓝嵌片带出冷暖差，斜光使凹缝积下柔褐色阴影。
色板按轮廓、暗部、主色、亮部、强调色排列为 #38242A #85482F #C37846 #F2B967 #254C9B。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
把主体压在浅浮雕平面内，用侧光区别沟槽和圆边。
镜头以小角度环绕，厚块分段缓缓转动，细小嵌片随基底稍后就位，侧光滑过起伏纹路。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现釉面塑料反光、深雕穿透底板、边缘像薄纸。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Clay Bas-Relief throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Raise rounded terracotta relief from a flat ground. Press grooves into matte ochre clay and embed cobalt details.
Palette in order of outline, shadow, body, light and accent colors #38242A #85482F #C37846 #F2B967 #254C9B.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Keep the subject near a shallow backing plane. Model grooves with grazing light.
Orbit a few degrees while thick sections pivot in increments, catching raking light across fingertip impressions.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Glazed plastic, cut-through geometry, paper edges.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show H04
python3 scripts/studio.py reference H04 --out H04.png
python3 scripts/studio.py reference H04 --proof --out H04-proof.png
```

## H05

**立体印刷漫画 · Printed Comic Relief** · 10 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#H05) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#H05)

<a href="../../skills/animation-styles/assets/art/H.png"><img alt="H05 · Study" src="../assets/tiles/H05.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/H.png"><img alt="H05 · Same story" src="../assets/tiles/H05-proof.webp" width="44%"/></a>

`#282020`  `#75453A`  `#BE7050`  `#FFE1AD`  `#AB3622`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 夸张体块像逐层堆起的实体模型，外形厚重，边角有小幅圆倒角。赭色亮面覆细密水平层纹，凹陷处压入黑墨排线，暖白底色衬出朱红局部，近处放大的轮廓带有印刷油墨毛边。 | Stack rounded bevels into a chunky printed maquette. Etch fine horizontal ridges across ochre planes and hatch deep recesses in black. |
| 构图 · Framing | 以厚实体和细层纹对比，凹槽沿局部曲面延伸。 | Contrast thick volumes with fine seams following the local surface. |
| 动作 · Motion | 以广角从低处推近，实体转动时逐层亮起细纹，接触瞬间停一拍，附属硬件短促回振。 | Push in low and wide as the form turns, pauses on contact and shudders briefly. |
| 编程 · Code | 按模型局部高度每隔包围盒高度的百分之一生成细层纹，法线突变处叠黑线，凹槽处增强遮蔽。 | Add contour strata every 1% of local bounding height. Ink normal breaks and strengthen cavity occlusion. |
| 避免 · Avoid | 层纹漂离曲面、橡皮材质拉伸、墨色填死凹槽 | Floating strata, rubber stretch, filled cavities |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「立体印刷漫画」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
夸张体块像逐层堆起的实体模型，外形厚重，边角有小幅圆倒角。赭色亮面覆细密水平层纹，凹陷处压入黑墨排线，暖白底色衬出朱红局部，近处放大的轮廓带有印刷油墨毛边。
色板按轮廓、暗部、主色、亮部、强调色排列为 #282020 #75453A #BE7050 #FFE1AD #AB3622。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
以厚实体和细层纹对比，凹槽沿局部曲面延伸。
以广角从低处推近，实体转动时逐层亮起细纹，接触瞬间停一拍，附属硬件短促回振。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现层纹漂离曲面、橡皮材质拉伸、墨色填死凹槽。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Printed Comic Relief throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Stack rounded bevels into a chunky printed maquette. Etch fine horizontal ridges across ochre planes and hatch deep recesses in black.
Palette in order of outline, shadow, body, light and accent colors #282020 #75453A #BE7050 #FFE1AD #AB3622.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Contrast thick volumes with fine seams following the local surface.
Push in low and wide as the form turns, pauses on contact and shudders briefly.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Floating strata, rubber stretch, filled cavities.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show H05
python3 scripts/studio.py reference H05 --out H05.png
python3 scripts/studio.py reference H05 --proof --out H05-proof.png
```

## H06

**低多边形 · Low Poly** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#H06) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#H06)

<a href="../../skills/animation-styles/assets/art/H.png"><img alt="H06 · Study" src="../assets/tiles/H06.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/H.png"><img alt="H06 · Same story" src="../assets/tiles/H06-proof.webp" width="44%"/></a>

`#231F1E`  `#51443B`  `#94744C`  `#D8B880`  `#A9B6BB`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 用大小悬殊的多边形概括体积，轮廓保留方折与斜切，关节附近增加短小切面。褐灰与土黄各面独立受光，暗处略带石质颗粒，冷灰远景随距离降低对比，突出近处沉重的实体。 | Block weighty forms with irregular flat-shaded facets, ochre rock textures and cool distant haze. |
| 构图 · Framing | 轮廓处用细密切面，大面保留稀疏的平面转折。 | Tighten facets along the silhouette and keep broad planes sparse. |
| 动作 · Motion | 低机位缓慢侧绕，重心先下沉再向前移，刚性部分整块转动，附着小件受冲击轻轻颠起。 | Orbit low as the mass dips before moving forward. Rotate rigid sections intact and let smaller attachments jolt on contact. |
| 编程 · Code | 各面使用独立法线与零点九的粗糙度，轮廓处加密三角形，远景按深度混入最多三成冷灰雾。 | Use flat normals and roughness 0.9. Concentrate triangles near contours and mix at most 30% cool fog at distance. |
| 避免 · Avoid | 平滑法线抹去切面、等大小三角网、轻飘无重力 | Smooth normals, equal triangles, weightlessness |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「低多边形」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
用大小悬殊的多边形概括体积，轮廓保留方折与斜切，关节附近增加短小切面。褐灰与土黄各面独立受光，暗处略带石质颗粒，冷灰远景随距离降低对比，突出近处沉重的实体。
色板按轮廓、暗部、主色、亮部、强调色排列为 #231F1E #51443B #94744C #D8B880 #A9B6BB。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
轮廓处用细密切面，大面保留稀疏的平面转折。
低机位缓慢侧绕，重心先下沉再向前移，刚性部分整块转动，附着小件受冲击轻轻颠起。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现平滑法线抹去切面、等大小三角网、轻飘无重力。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Low Poly throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Block weighty forms with irregular flat-shaded facets, ochre rock textures and cool distant haze.
Palette in order of outline, shadow, body, light and accent colors #231F1E #51443B #94744C #D8B880 #A9B6BB.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Tighten facets along the silhouette and keep broad planes sparse.
Orbit low as the mass dips before moving forward. Rotate rigid sections intact and let smaller attachments jolt on contact.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Smooth normals, equal triangles, weightlessness.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show H06
python3 scripts/studio.py reference H06 --out H06.png
python3 scripts/studio.py reference H06 --proof --out H06-proof.png
```

## H07

**复古多边形 3D · Retro Polygon 3D** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#H07) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#H07)

<a href="../../skills/animation-styles/assets/art/H.png"><img alt="H07 · Study" src="../assets/tiles/H07.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/H.png"><img alt="H07 · Same story" src="../assets/tiles/H07-proof.webp" width="44%"/></a>

`#0F211F`  `#25483C`  `#497550`  `#B4BC87`  `#C89536`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 棱角分明的低面数模型带着略显生硬的比例，块状轮廓内贴低分辨率手绘纹理。墨绿环境光与暗紫色面相互映照，黄铜色小块在近处发亮，后方重复的格栅和朦胧反射压出纵深。 | Build angular low-poly models with small hand-painted textures, moss-green vertex lighting and brass glints. |
| 构图 · Framing | 用略高的三分之四视角看清几何折角和贴图边缘。 | Use an elevated three-quarter view to reveal polygon corners and texel edges. |
| 动作 · Motion | 镜头固定在略高位置，主体以分段转向改变姿态，悬垂部分随后划出短弧，远处反射缓慢掠过。 | Hold a slightly elevated camera through stepped turns as hanging parts trace short pendulum arcs against receding grids of reflected light. |
| 编程 · Code | 模型使用 128×128 像素贴图并关闭双线性过滤，以顶点色烘焙环境光，远景加指数距离雾。 | Point-sample 128×128 textures. Bake ambient light into vertex colors and apply exponential distance fog. |
| 避免 · Avoid | 高清材质贴图、光滑圆角、过强顶点抖动 | HD textures, smooth bevels, severe vertex jitter |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「复古多边形 3D」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
棱角分明的低面数模型带着略显生硬的比例，块状轮廓内贴低分辨率手绘纹理。墨绿环境光与暗紫色面相互映照，黄铜色小块在近处发亮，后方重复的格栅和朦胧反射压出纵深。
色板按轮廓、暗部、主色、亮部、强调色排列为 #0F211F #25483C #497550 #B4BC87 #C89536。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
用略高的三分之四视角看清几何折角和贴图边缘。
镜头固定在略高位置，主体以分段转向改变姿态，悬垂部分随后划出短弧，远处反射缓慢掠过。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现高清材质贴图、光滑圆角、过强顶点抖动。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Retro Polygon 3D throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Build angular low-poly models with small hand-painted textures, moss-green vertex lighting and brass glints.
Palette in order of outline, shadow, body, light and accent colors #0F211F #25483C #497550 #B4BC87 #C89536.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Use an elevated three-quarter view to reveal polygon corners and texel edges.
Hold a slightly elevated camera through stepped turns as hanging parts trace short pendulum arcs against receding grids of reflected light.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid HD textures, smooth bevels, severe vertex jitter.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show H07
python3 scripts/studio.py reference H07 --out H07.png
python3 scripts/studio.py reference H07 --proof --out H07-proof.png
```

## H08

**像素网格 · Pixel Grid** · 8 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#H08) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#H08)

<a href="../../skills/animation-styles/assets/art/H.png"><img alt="H08 · Study" src="../assets/tiles/H08.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/H.png"><img alt="H08 · Same story" src="../assets/tiles/H08-proof.webp" width="44%"/></a>

`#181435`  `#393674`  `#7663AC`  `#E6D8FF`  `#F1B947`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 以清楚的阶梯状外缘构成可辨的大剪影，小块像素成簇排列，亮边只用单格断线。午夜紫过渡到淡薰衣草色，局部用棋盘抖色连接相邻明度，少量金色亮点散落在深浅不同的背景层。 | Cluster crisp pixels into stepped silhouettes with midnight violet ramps, selective checkerboard dithering and gold single-pixel glints. |
| 构图 · Framing | 剪影按整格造型，用颜色簇表达体积，亮部留单格点光。 | Build silhouettes from whole pixels, clustered shading and isolated one-cell highlights. |
| 动作 · Motion | 镜头整格平移，动作拆成几个清晰关键姿势，末梢按一格一格的节奏跟进，亮点交替闪动。 | Scroll in whole pixels through distinct key poses, delaying trailing tips by one grid step. |
| 编程 · Code | 在 320×180 的缓冲区绘制，限制 16 色，以最近邻整数倍放大，镜头位置逐帧取整。 | Draw at 320×180 with 16 fixed colors. Round the camera to the grid and upscale at integer factors with nearest sampling. |
| 避免 · Avoid | 双线性插值、亚像素抖动、孤立杂点过多 | Bilinear filtering, subpixel shimmer, stray pixels |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「像素网格」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
以清楚的阶梯状外缘构成可辨的大剪影，小块像素成簇排列，亮边只用单格断线。午夜紫过渡到淡薰衣草色，局部用棋盘抖色连接相邻明度，少量金色亮点散落在深浅不同的背景层。
色板按轮廓、暗部、主色、亮部、强调色排列为 #181435 #393674 #7663AC #E6D8FF #F1B947。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
剪影按整格造型，用颜色簇表达体积，亮部留单格点光。
镜头整格平移，动作拆成几个清晰关键姿势，末梢按一格一格的节奏跟进，亮点交替闪动。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现双线性插值、亚像素抖动、孤立杂点过多。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Pixel Grid throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Cluster crisp pixels into stepped silhouettes with midnight violet ramps, selective checkerboard dithering and gold single-pixel glints.
Palette in order of outline, shadow, body, light and accent colors #181435 #393674 #7663AC #E6D8FF #F1B947.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Build silhouettes from whole pixels, clustered shading and isolated one-cell highlights.
Scroll in whole pixels through distinct key poses, delaying trailing tips by one grid step.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Bilinear filtering, subpixel shimmer, stray pixels.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show H08
python3 scripts/studio.py reference H08 --out H08.png
python3 scripts/studio.py reference H08 --proof --out H08-proof.png
```

## H09

**金箔书页 · Gilt Manuscript** · 8 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#H09) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#H09)

<a href="../../skills/animation-styles/assets/art/H.png"><img alt="H09 · Study" src="../assets/tiles/H09.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/H.png"><img alt="H09 · Same story" src="../assets/tiles/H09-proof.webp" width="44%"/></a>

`#694020`  `#90603B`  `#CC9750`  `#F3D694`  `#6091B4`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 褐色细笔描出侧转的扁平造型与卷曲花饰，亚麻色底纸托着泥金、陶红和矿物蓝。建筑与地面向上层叠，远近保持相近清晰度，光只从碎金箔的局部斑点缓缓反出。 | Trace flattened forms and curling ornaments with a fine brown pen on linen paper. Layer gold leaf, clay red and mineral blue in vertical registers. |
| 构图 · Framing | 正投影平铺主体，让金饰沿页边逐段展开。 | Arrange the subject orthographically with gilded motifs unfolding along the margin. |
| 动作 · Motion | 沿书页纵向匀速展读，细小纹饰次第舒开，金箔高光随视角越过凸起后逐片熄灭。 | Read slowly up the page as flourishes unfurl and reflected light travels across small flakes of gold. |
| 编程 · Code | 采用正交投影，将卷草路径依弧长逐段显露，金箔蒙版内以固定噪声调节掠射高光。 | Reveal ornament by arc length in orthographic projection. Perturb grazing highlights within a fixed gold mask. |
| 避免 · Avoid | 强线性透视、整片金属镜面、随机闪烁亮点 | Deep perspective, mirror gold, random glitter |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「金箔书页」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
褐色细笔描出侧转的扁平造型与卷曲花饰，亚麻色底纸托着泥金、陶红和矿物蓝。建筑与地面向上层叠，远近保持相近清晰度，光只从碎金箔的局部斑点缓缓反出。
色板按轮廓、暗部、主色、亮部、强调色排列为 #694020 #90603B #CC9750 #F3D694 #6091B4。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
正投影平铺主体，让金饰沿页边逐段展开。
沿书页纵向匀速展读，细小纹饰次第舒开，金箔高光随视角越过凸起后逐片熄灭。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现强线性透视、整片金属镜面、随机闪烁亮点。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Gilt Manuscript throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Trace flattened forms and curling ornaments with a fine brown pen on linen paper. Layer gold leaf, clay red and mineral blue in vertical registers.
Palette in order of outline, shadow, body, light and accent colors #694020 #90603B #CC9750 #F3D694 #6091B4.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Arrange the subject orthographically with gilded motifs unfolding along the margin.
Read slowly up the page as flourishes unfurl and reflected light travels across small flakes of gold.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Deep perspective, mirror gold, random glitter.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show H09
python3 scripts/studio.py reference H09 --out H09.png
python3 scripts/studio.py reference H09 --proof --out H09-proof.png
```

## H10

**石径木偶 · Stone Path Puppets** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#H10) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#H10)

<a href="../../skills/animation-styles/assets/art/H.png"><img alt="H10 · Study" src="../assets/tiles/H10.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/H.png"><img alt="H10 · Same story" src="../assets/tiles/H10-proof.webp" width="44%"/></a>

`#2D2421`  `#59483E`  `#A36648`  `#D7C8A5`  `#863E2B`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 手刻般稍有偏斜的黑褐线围出不规则多边形，人体或物件都像从木块里削出。陶土红与石灰色带着粗纤维，阴天漫光平均落在各个切面，远景层层向上叠放。 | Uneven dark outlines carve clay red and stone gray forms into wooden facets. Fibers show through soft overcast light. |
| 构图 · Framing | 关节处保留可辨的硬接点，前后景的距离收浅。 | Leave visible hard pivots at the joints and compress the depth of the set. |
| 动作 · Motion | 以略有停格感的步调前行，每次承重先下沉再抬起。相连的部件绕接点摆动，背景分层缓慢错开。 | Move in measured stop motion increments, dipping under weight and letting hinged parts swing against stacked scenery. |
| 编程 · Code | 给轮廓顶点一次性加入2像素偏移，贴固定纸纹，每秒采样12个姿态，接点用局部旋转矩阵连接。 | Jitter vertices once by up to 2 px. Attach paper grain, sample at 12 Hz and rotate joint-local matrices. |
| 避免 · Avoid | 光滑圆角、塑胶高光、透视过深 | Smooth bevels, plastic highlights, deep perspective |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「石径木偶」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
手刻般稍有偏斜的黑褐线围出不规则多边形，人体或物件都像从木块里削出。陶土红与石灰色带着粗纤维，阴天漫光平均落在各个切面，远景层层向上叠放。
色板按轮廓、暗部、主色、亮部、强调色排列为 #2D2421 #59483E #A36648 #D7C8A5 #863E2B。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
关节处保留可辨的硬接点，前后景的距离收浅。
以略有停格感的步调前行，每次承重先下沉再抬起。相连的部件绕接点摆动，背景分层缓慢错开。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现光滑圆角、塑胶高光、透视过深。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Stone Path Puppets throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Uneven dark outlines carve clay red and stone gray forms into wooden facets. Fibers show through soft overcast light.
Palette in order of outline, shadow, body, light and accent colors #2D2421 #59483E #A36648 #D7C8A5 #863E2B.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Leave visible hard pivots at the joints and compress the depth of the set.
Move in measured stop motion increments, dipping under weight and letting hinged parts swing against stacked scenery.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Smooth bevels, plastic highlights, deep perspective.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show H10
python3 scripts/studio.py reference H10 --out H10.png
python3 scripts/studio.py reference H10 --proof --out H10-proof.png
```

[全部画风 · Catalog](../catalog.md)
