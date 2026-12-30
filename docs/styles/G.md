# G · 卡通喜剧 · Cartoons

[全部画风 · Catalog](../catalog.md) · [在线选画风 · Open gallery](https://jasonlee16888.github.io/animation-styles/) · [离线画廊 · Offline gallery](https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.html) · [代码 · Code](../../skills/animation-styles/references/render.md) · [模型 · Video APIs](../../skills/animation-styles/references/providers.md)

[G01](#g01) · [G02](#g02) · [G03](#g03) · [G04](#g04) · [G05](#g05) · [G06](#g06) · [G07](#g07) · [G08](#g08) · [G09](#g09) · [G10](#g10)

左图展示画风，右图将同一个接信动作画成这套风格。色板依次是轮廓、暗部、主色、亮部和强调色。

The left image introduces the style. The right interprets one shared scene. Palette roles run from outline and shadow through body, light and accent. The drawing cadence is separate from the delivery frame rate.

Click an illustration to open its full source sheet. [Artwork terms](../../ARTWORK.md).

## G01

**黑糖弹线 · Elastic Ink** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#G01) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#G01)

<a href="../../skills/animation-styles/assets/art/G.png"><img alt="G01 · Study" src="../assets/tiles/G01.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/G.png"><img alt="G01 · Same story" src="../assets/tiles/G01-proof.webp" width="44%"/></a>

`#100F20`  `#29263C`  `#F26A67`  `#FFE0BC`  `#FF9AC5`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 粗黑外轮廓在圆弧顶点膨起，到拐角突然收细，内部只用几条短线传达神态。大块乌黑与珊瑚红压在粉色底上，奶白月牙高光贴着深色外缘，周围散落两三枚手绘动作符号。 | Swell black outlines around rounded bends and taper them sharply at corners. Balance glossy dark masses with coral and pink. |
| 构图 · Framing | 把粗线留在转折外侧，弹出的符号紧靠动作末端。 | Thicken the outer bend and place brief accents at the moving tip. |
| 动作 · Motion | 先慢慢侧倾蓄力，再快速甩回正面，外缘软块惯性拉长后反弹，动作符号晚一帧跳出。 | Lean slowly, snap forward, and let loose shapes overshoot before tiny ink accents pop into view. |
| 编程 · Code | 按弧长插值笔宽，最粗处为最细处的四倍，局部轮廓使用阻尼弹簧，动作符号只保留四帧。 | Interpolate widths along arc length over a 4-to-1 range. Spring selected edges and retire marks after four frames. |
| 避免 · Avoid | 机械等宽线、阴影层数太多、装饰符号常驻 | Mechanical strokes, layered shading, permanent symbols |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「黑糖弹线」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
粗黑外轮廓在圆弧顶点膨起，到拐角突然收细，内部只用几条短线传达神态。大块乌黑与珊瑚红压在粉色底上，奶白月牙高光贴着深色外缘，周围散落两三枚手绘动作符号。
色板按轮廓、暗部、主色、亮部、强调色排列为 #100F20 #29263C #F26A67 #FFE0BC #FF9AC5。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
把粗线留在转折外侧，弹出的符号紧靠动作末端。
先慢慢侧倾蓄力，再快速甩回正面，外缘软块惯性拉长后反弹，动作符号晚一帧跳出。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现机械等宽线、阴影层数太多、装饰符号常驻。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Elastic Ink throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Swell black outlines around rounded bends and taper them sharply at corners. Balance glossy dark masses with coral and pink.
Palette in order of outline, shadow, body, light and accent colors #100F20 #29263C #F26A67 #FFE0BC #FF9AC5.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Thicken the outer bend and place brief accents at the moving tip.
Lean slowly, snap forward, and let loose shapes overshoot before tiny ink accents pop into view.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Mechanical strokes, layered shading, permanent symbols.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show G01
python3 scripts/studio.py reference G01 --out G01.png
python3 scripts/studio.py reference G01 --proof --out G01-proof.png
```

## G02

**Q 版 · Chibi Bounce** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#G02) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#G02)

<a href="../../skills/animation-styles/assets/art/G.png"><img alt="G02 · Study" src="../assets/tiles/G02.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/G.png"><img alt="G02 · Same story" src="../assets/tiles/G02-proof.webp" width="44%"/></a>

`#19202B`  `#164653`  `#257782`  `#FFE0BF`  `#FF8527`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 把主体压成上大下小的团块，主要识别特征成倍放大，末端短圆。厚实深色描边围住青蓝与奶杏色平涂，橙色表情符号或动作记号紧贴轮廓，地面只留一小块椭圆投影。 | Give the subject a top-heavy rounded silhouette with oversized signature features, bold teal outlines and tangerine accents. |
| 构图 · Framing | 压短躯干并放大头部，脚下的影子始终贴地。 | Shorten the torso and enlarge the head. Ground the shadow throughout. |
| 动作 · Motion | 起跳前向下压扁，弹起时纵向拉长，落地回弹两次，柔软末端比主体多晃一下才停。 | Squash before a jump, stretch through takeoff, then land with two diminishing bounces and a final loose wobble. |
| 编程 · Code | 二维缩放沿竖轴在零点七五到一点三之间振荡，横轴取倒数，锚点固定在接地处，投影按高度缩小。 | Oscillate vertical scale between 0.75 and 1.3 with reciprocal horizontal scale. Pin the floor pivot and shrink shadows with height. |
| 避免 · Avoid | 缩小后细节拥挤、挤压时体积漂移、投影离地弹跳 | Crowded details, changing volume, floating shadows |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「Q 版」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
把主体压成上大下小的团块，主要识别特征成倍放大，末端短圆。厚实深色描边围住青蓝与奶杏色平涂，橙色表情符号或动作记号紧贴轮廓，地面只留一小块椭圆投影。
色板按轮廓、暗部、主色、亮部、强调色排列为 #19202B #164653 #257782 #FFE0BF #FF8527。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
压短躯干并放大头部，脚下的影子始终贴地。
起跳前向下压扁，弹起时纵向拉长，落地回弹两次，柔软末端比主体多晃一下才停。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现缩小后细节拥挤、挤压时体积漂移、投影离地弹跳。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Chibi Bounce throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Give the subject a top-heavy rounded silhouette with oversized signature features, bold teal outlines and tangerine accents.
Palette in order of outline, shadow, body, light and accent colors #19202B #164653 #257782 #FFE0BF #FF8527.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Shorten the torso and enlarge the head. Ground the shadow throughout.
Squash before a jump, stretch through takeoff, then land with two diminishing bounces and a final loose wobble.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Crowded details, changing volume, floating shadows.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show G02
python3 scripts/studio.py reference G02 --out G02.png
python3 scripts/studio.py reference G02 --proof --out G02-proof.png
```

## G03

**复古棱角卡通 · Angular Retro Cartoon** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#G03) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#G03)

<a href="../../skills/animation-styles/assets/art/G.png"><img alt="G03 · Study" src="../assets/tiles/G03.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/G.png"><img alt="G03 · Same story" src="../assets/tiles/G03-proof.webp" width="44%"/></a>

`#14171A`  `#203D42`  `#D99DC7`  `#FFF1C9`  `#F65C40`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 粗黑线把外形切成楔形、椭圆和大胆的直角，细长部分与大块体积形成滑稽反差。粉丁香衬着深青与珊瑚红，背景借斜线和大小几何片交代远近，平色里只留一枚硬影。 | Build lanky wedges and bold ovals with thick black ink, lilac pink, deep teal and coral. Stage flat shapes on a skewed geometric street. |
| 构图 · Framing | 用三角形和长方形形成正反节奏，在转折处保留尖角。 | Alternate wedges with oblongs and preserve sharp corners through turns. |
| 动作 · Motion | 先反向蓄力一拍再弹出，镜头跟着横滑，柔软附属物沿弧线甩过目标位置后轻轻回正。 | Wind up for a beat, spring sideways, then let flexible details overshoot and settle. |
| 编程 · Code | 轮廓描边宽约画高的百分之零点六，用三段缓动控制预备、弹出和回稳，最大超调百分之八。 | Stroke at 0.6% of image height. Ease through anticipation, release and up to 8% overshoot. |
| 避免 · Avoid | 写实关节刻画、微妙渐变、匀速滑行动作 | Realistic joints, subtle gradients, constant sliding |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「复古棱角卡通」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
粗黑线把外形切成楔形、椭圆和大胆的直角，细长部分与大块体积形成滑稽反差。粉丁香衬着深青与珊瑚红，背景借斜线和大小几何片交代远近，平色里只留一枚硬影。
色板按轮廓、暗部、主色、亮部、强调色排列为 #14171A #203D42 #D99DC7 #FFF1C9 #F65C40。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
用三角形和长方形形成正反节奏，在转折处保留尖角。
先反向蓄力一拍再弹出，镜头跟着横滑，柔软附属物沿弧线甩过目标位置后轻轻回正。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现写实关节刻画、微妙渐变。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Angular Retro Cartoon throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Build lanky wedges and bold ovals with thick black ink, lilac pink, deep teal and coral. Stage flat shapes on a skewed geometric street.
Palette in order of outline, shadow, body, light and accent colors #14171A #203D42 #D99DC7 #FFF1C9 #F65C40.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Alternate wedges with oblongs and preserve sharp corners through turns.
Wind up for a beat, spring sideways, then let flexible details overshoot and settle.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Realistic joints, subtle gradients, constant sliding.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show G03
python3 scripts/studio.py reference G03 --out G03.png
python3 scripts/studio.py reference G03 --proof --out G03-proof.png
```

## G04

**汽水大追逐 · Soda Chase** · 18 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#G04) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#G04)

<a href="../../skills/animation-styles/assets/art/G.png"><img alt="G04 · Study" src="../assets/tiles/G04.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/G.png"><img alt="G04 · Same story" src="../assets/tiles/G04-proof.webp" width="44%"/></a>

`#171927`  `#29437E`  `#159DF2`  `#FFFDF2`  `#EE3228`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 利落黑线圈出圆眼、短弧与夸张的大末端，蓝天、番茄红和柠檬黄铺成明快平色。透视向画外倾斜，近处越界的大形与远处简化街景拉开距离，脚下只点一小片实影。 | Ring oversized cartoon shapes with crisp black lines against soda blue, tomato red and lemon yellow flats. Use skewed street perspective. |
| 构图 · Framing | 给冲刺方向留足空地，飞起的小物排成递减的圆弧。 | Leave space in front of the sprint and trail small objects in diminishing arcs. |
| 动作 · Motion | 快速侧跟中忽然急刹，重心先停，松散部分按惯性向前蹿起，落下时轻弹两次再重新加速。 | Track sideways at speed, brake suddenly, and let loose pieces leap forward and bounce twice before the next dash. |
| 编程 · Code | 每次冲刺先压缩两帧，拉伸一帧后恢复原形，接触时派生三枚递减的圆形尘团。 | Compress two frames, stretch for one and restore the contour. Spawn three shrinking dust puffs at contact. |
| 避免 · Avoid | 厚重体积阴影、匀速循环、真实摄影拖尾 | Heavy volume shadows, even loops, photographic trails |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「汽水大追逐」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
利落黑线圈出圆眼、短弧与夸张的大末端，蓝天、番茄红和柠檬黄铺成明快平色。透视向画外倾斜，近处越界的大形与远处简化街景拉开距离，脚下只点一小片实影。
色板按轮廓、暗部、主色、亮部、强调色排列为 #171927 #29437E #159DF2 #FFFDF2 #EE3228。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
给冲刺方向留足空地，飞起的小物排成递减的圆弧。
快速侧跟中忽然急刹，重心先停，松散部分按惯性向前蹿起，落下时轻弹两次再重新加速。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现厚重体积阴影、匀速循环、真实摄影拖尾。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Soda Chase throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Ring oversized cartoon shapes with crisp black lines against soda blue, tomato red and lemon yellow flats. Use skewed street perspective.
Palette in order of outline, shadow, body, light and accent colors #171927 #29437E #159DF2 #FFFDF2 #EE3228.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Leave space in front of the sprint and trail small objects in diminishing arcs.
Track sideways at speed, brake suddenly, and let loose pieces leap forward and bounce twice before the next dash.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Heavy volume shadows, even loops, photographic trails.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show G04
python3 scripts/studio.py reference G04 --out G04.png
python3 scripts/studio.py reference G04 --proof --out G04-proof.png
```

## G05

**铜印圆舞 · Brass Rubber Hose** · 10 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#G05) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#G05)

<a href="../../skills/animation-styles/assets/art/G.png"><img alt="G05 · Study" src="../assets/tiles/G05.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/G.png"><img alt="G05 · Same story" src="../assets/tiles/G05-proof.webp" width="44%"/></a>

`#292016`  `#554732`  `#A88C56`  `#F2DFAC`  `#BB5734`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 圆润黑线圈出软管式长弧和饱满圆形，暗部像单色铜版印刷。黄铜、奶油和烟褐铺在泛黄纸纹上，稀疏砖红打破单调，远景小构件用细一号的线描保留旧绘本层次。 | Loop thick umber contours around soft rubber-hose arcs and rounded shapes. Print in aged brass and cream with a touch of brick red. |
| 构图 · Framing | 用连续圆弧连接关节，让摆动末端避开身体轮廓。 | Join limbs with continuous arcs and keep swinging tips clear of the body. |
| 动作 · Motion | 固定机位配合上下起伏的弹步，弯曲处保持弧长，触地轻压再伸展，悬挂物错半拍摆动。 | Bounce through a fixed frame, preserve curve length, and let dangling pieces swing half a beat late. |
| 编程 · Code | 用等弧长采样的贝塞尔曲线生成软管，触地压缩约一成并补偿横向宽度，纸纹固定在画幅上。 | Sample Bézier tubes by arc length. Squash 10% at contact with width compensation over fixed paper. |
| 避免 · Avoid | 尖锐折角、僵硬机械关节、密集胶片划痕 | Sharp corners, mechanical joints, dense scratches |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「铜印圆舞」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
圆润黑线圈出软管式长弧和饱满圆形，暗部像单色铜版印刷。黄铜、奶油和烟褐铺在泛黄纸纹上，稀疏砖红打破单调，远景小构件用细一号的线描保留旧绘本层次。
色板按轮廓、暗部、主色、亮部、强调色排列为 #292016 #554732 #A88C56 #F2DFAC #BB5734。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
用连续圆弧连接关节，让摆动末端避开身体轮廓。
固定机位配合上下起伏的弹步，弯曲处保持弧长，触地轻压再伸展，悬挂物错半拍摆动。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现尖锐折角、僵硬机械关节、密集胶片划痕。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Brass Rubber Hose throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Loop thick umber contours around soft rubber-hose arcs and rounded shapes. Print in aged brass and cream with a touch of brick red.
Palette in order of outline, shadow, body, light and accent colors #292016 #554732 #A88C56 #F2DFAC #BB5734.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Join limbs with continuous arcs and keep swinging tips clear of the body.
Bounce through a fixed frame, preserve curve length, and let dangling pieces swing half a beat late.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Sharp corners, mechanical joints, dense scratches.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show G05
python3 scripts/studio.py reference G05 --out G05.png
python3 scripts/studio.py reference G05 --proof --out G05-proof.png
```

## G06

**童谣圆月 · Lullaby Moon** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#G06) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#G06)

<a href="../../skills/animation-styles/assets/art/G.png"><img alt="G06 · Study" src="../assets/tiles/G06.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/G.png"><img alt="G06 · Same story" src="../assets/tiles/G06-proof.webp" width="44%"/></a>

`#352927`  `#504548`  `#77816A`  `#D9B98A`  `#E5A953`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 圆头棕线包住梨形和豆形的小体块，四肢短圆，表情靠少数点与弧完成。鼠尾草绿和褪色蓝灰铺出柔暗环境，微小杏黄光源照亮附近一圈，背景像丝网印过的哑光色纸。 | Enclose pear and bean shapes in rounded brown lines. Lay muted sage and faded blue on matte paper, with a tiny apricot glow nearby. |
| 构图 · Framing | 用两个大小相应的圆形构成主物与背景的呼应。 | Echo the principal shape with a second softer circle in the distance. |
| 动作 · Motion | 固定镜头配一个慢悠悠的弧线动作，停下来听一拍，柔软小物随呼吸起落，幅度逐渐收小。 | Keep the camera still, swing through a leisurely arc, pause and let soft details rise and fall with breathing. |
| 编程 · Code | 描边端点与接缝都设为圆形，每秒采样十二个姿态，局部暖光用两层半透明圆盘铺开。 | Round caps and joins. Sample 12 poses per second and layer two translucent discs for warm light. |
| 避免 · Avoid | 尖锐折角、纯黑重影、耀眼冷白光 | Hard points, black ghosting, cold white glare |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「童谣圆月」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
圆头棕线包住梨形和豆形的小体块，四肢短圆，表情靠少数点与弧完成。鼠尾草绿和褪色蓝灰铺出柔暗环境，微小杏黄光源照亮附近一圈，背景像丝网印过的哑光色纸。
色板按轮廓、暗部、主色、亮部、强调色排列为 #352927 #504548 #77816A #D9B98A #E5A953。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
用两个大小相应的圆形构成主物与背景的呼应。
固定镜头配一个慢悠悠的弧线动作，停下来听一拍，柔软小物随呼吸起落，幅度逐渐收小。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现尖锐折角、纯黑重影、耀眼冷白光。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Lullaby Moon throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Enclose pear and bean shapes in rounded brown lines. Lay muted sage and faded blue on matte paper, with a tiny apricot glow nearby.
Palette in order of outline, shadow, body, light and accent colors #352927 #504548 #77816A #D9B98A #E5A953.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Echo the principal shape with a second softer circle in the distance.
Keep the camera still, swing through a leisurely arc, pause and let soft details rise and fall with breathing.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Hard points, black ghosting, cold white glare.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show G06
python3 scripts/studio.py reference G06 --out G06.png
python3 scripts/studio.py reference G06 --proof --out G06-proof.png
```

## G07

**碧湾晴橘 · Tangerine Bay** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#G07) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#G07)

<a href="../../skills/animation-styles/assets/art/G.png"><img alt="G07 · Study" src="../assets/tiles/G07.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/G.png"><img alt="G07 · Same story" src="../assets/tiles/G07-proof.webp" width="44%"/></a>

`#272332`  `#155D60`  `#009A9F`  `#FFE8BB`  `#FF8814`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 深色弹性轮廓包住清晰流线，亮青绿与橙黄在正午光下鲜明相撞。反光处留利落的白色短笔，远景用蓝天和暖白几何建筑拉开透视，阴影整齐收在下侧。 | Supple dark contours enclose vivid turquoise and tangerine under high noon light. Crisp white dashes pick out curves against warm pale architecture. |
| 构图 · Framing | 让亮橘动作点沿海蓝色斜面前进，视野始终开阔。 | Guide an orange accent along a sea-blue diagonal in an open view. |
| 动作 · Motion | 沿前进方向低位跟拍，近景向两侧迅速划开，主体顺着路面轻微颠簸，亮斑依次跳过弧形边缘。 | Track low and forward, opening the foreground rapidly as small jolts send highlights skipping over edges. |
| 编程 · Code | 把近景投影到单点透视地面，沿运动距离周期性加入轻微升降，在曲面法线朝光时绘短白弧。 | Project the foreground onto a one-point ground plane. Vary height with traveled distance and add brief white arcs facing the light. |
| 避免 · Avoid | 灰雾褪色、黄昏长影、全局镜面反射 | Gray haze, dusk shadows, global reflections |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「碧湾晴橘」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
深色弹性轮廓包住清晰流线，亮青绿与橙黄在正午光下鲜明相撞。反光处留利落的白色短笔，远景用蓝天和暖白几何建筑拉开透视，阴影整齐收在下侧。
色板按轮廓、暗部、主色、亮部、强调色排列为 #272332 #155D60 #009A9F #FFE8BB #FF8814。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
让亮橘动作点沿海蓝色斜面前进，视野始终开阔。
沿前进方向低位跟拍，近景向两侧迅速划开，主体顺着路面轻微颠簸，亮斑依次跳过弧形边缘。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现灰雾褪色、黄昏长影、全局镜面反射。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Tangerine Bay throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Supple dark contours enclose vivid turquoise and tangerine under high noon light. Crisp white dashes pick out curves against warm pale architecture.
Palette in order of outline, shadow, body, light and accent colors #272332 #155D60 #009A9F #FFE8BB #FF8814.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Guide an orange accent along a sea-blue diagonal in an open view.
Track low and forward, opening the foreground rapidly as small jolts send highlights skipping over edges.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Gray haze, dusk shadows, global reflections.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show G07
python3 scripts/studio.py reference G07 --out G07.png
python3 scripts/studio.py reference G07 --proof --out G07-proof.png
```

## G08

**琥珀灯舞 · Amber Spotlight** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#G08) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#G08)

<a href="../../skills/animation-styles/assets/art/G.png"><img alt="G08 · Study" src="../assets/tiles/G08.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/G.png"><img alt="G08 · Same story" src="../assets/tiles/G08-proof.webp" width="44%"/></a>

`#31191A`  `#653123`  `#B65322`  `#FFDA93`  `#FF922A`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 圆弧与锥形交替构成舒展轮廓，线条随亮面转成焦糖色。琥珀灯光在暗红木色空间里圈出一块舞台，近处一条橙金轮廓光勾起体积，深处细节融进棕色阴影。 | Shape curved, tapered forms with caramel contours inside a pool of amber light. Let wood-red shadows absorb the background. |
| 构图 · Framing | 让影子沿椭圆光池收拢，动作停顿在最亮处。 | Gather the shadow under an elliptical pool and pause at its brightest point. |
| 动作 · Motion | 镜头绕着光池轻轻摇移，动作到达最高点时留一拍，反光顺旋转面滑过，投影在下方收拢。 | Arc gently around the lit area, pause at the peak of the gesture, and slide a warm glint across the turning surface. |
| 编程 · Code | 用椭圆光罩叠乘木褐底色，边缘光取受光侧法线，镜头小幅绕行时同步更新接地影。 | Multiply an ellipse mask over wood brown. Select lit normals and update the contact shadow with camera orbit. |
| 避免 · Avoid | 全局橙色雾、死黑暗部、强白镜头炫光 | Orange fog, dead blacks, harsh white flare |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「琥珀灯舞」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
圆弧与锥形交替构成舒展轮廓，线条随亮面转成焦糖色。琥珀灯光在暗红木色空间里圈出一块舞台，近处一条橙金轮廓光勾起体积，深处细节融进棕色阴影。
色板按轮廓、暗部、主色、亮部、强调色排列为 #31191A #653123 #B65322 #FFDA93 #FF922A。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
让影子沿椭圆光池收拢，动作停顿在最亮处。
镜头绕着光池轻轻摇移，动作到达最高点时留一拍，反光顺旋转面滑过，投影在下方收拢。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现全局橙色雾、死黑暗部、强白镜头炫光。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Amber Spotlight throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Shape curved, tapered forms with caramel contours inside a pool of amber light. Let wood-red shadows absorb the background.
Palette in order of outline, shadow, body, light and accent colors #31191A #653123 #B65322 #FFDA93 #FF922A.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Gather the shadow under an elliptical pool and pause at its brightest point.
Arc gently around the lit area, pause at the peak of the gesture, and slide a warm glint across the turning surface.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Orange fog, dead blacks, harsh white flare.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show G08
python3 scripts/studio.py reference G08 --out G08.png
python3 scripts/studio.py reference G08 --proof --out G08-proof.png
```

## G09

**蜜桃旋粒 · Peach Swirl** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#G09) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#G09)

<a href="../../skills/animation-styles/assets/art/G.png"><img alt="G09 · Study" src="../assets/tiles/G09.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/G.png"><img alt="G09 · Same story" src="../assets/tiles/G09-proof.webp" width="44%"/></a>

`#482038`  `#8C354C`  `#DC6167`  `#FFD597`  `#FF9355`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 主形用蓬松的圆弧与连续回旋的细边相接，转折柔软饱满。绛红暗面向蜜桃橙亮面过渡，细小颗粒沿弧面由密到疏，近处的卷曲色带遮住局部边缘，远处散为浅金色尘点。 | Join plump peach curves with looping ribbons and burgundy shadows. Thin the stippling toward golden highlights. |
| 构图 · Framing | 卷曲形块围绕亮部舒展，颗粒由密到疏向外散开。 | Curl shapes around a bright center with grains thinning toward the outside. |
| 动作 · Motion | 镜头轻轻绕行，形体随上升气流舒展，卷边滞后半拍再弹开，细粒沿弯曲路径减速飘落。 | Arc around the subject as curled edges unfurl a beat late, releasing grains that spiral down at different speeds. |
| 编程 · Code | 以弧面明度控制蓝噪点覆盖率，从暗部四成降至亮部一成，色带沿样条分段延迟三帧摆动。 | Map blue-noise coverage from 40% in shade to 10% in light. Delay each spline band segment three frames. |
| 避免 · Avoid | 颗粒铺成均匀脏点、卷曲边缘僵硬、全景同步摆动 | Dirty grain, stiff curls, synchronized swaying |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「蜜桃旋粒」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
主形用蓬松的圆弧与连续回旋的细边相接，转折柔软饱满。绛红暗面向蜜桃橙亮面过渡，细小颗粒沿弧面由密到疏，近处的卷曲色带遮住局部边缘，远处散为浅金色尘点。
色板按轮廓、暗部、主色、亮部、强调色排列为 #482038 #8C354C #DC6167 #FFD597 #FF9355。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
卷曲形块围绕亮部舒展，颗粒由密到疏向外散开。
镜头轻轻绕行，形体随上升气流舒展，卷边滞后半拍再弹开，细粒沿弯曲路径减速飘落。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现颗粒铺成均匀脏点、卷曲边缘僵硬、全景同步摆动。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Peach Swirl throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Join plump peach curves with looping ribbons and burgundy shadows. Thin the stippling toward golden highlights.
Palette in order of outline, shadow, body, light and accent colors #482038 #8C354C #DC6167 #FFD597 #FF9355.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Curl shapes around a bright center with grains thinning toward the outside.
Arc around the subject as curled edges unfurl a beat late, releasing grains that spiral down at different speeds.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Dirty grain, stiff curls, synchronized swaying.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show G09
python3 scripts/studio.py reference G09 --out G09.png
python3 scripts/studio.py reference G09 --proof --out G09-proof.png
```

## G10

**果冻气泡 · Jelly Bubbles** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#G10) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#G10)

<a href="../../skills/animation-styles/assets/art/G.png"><img alt="G10 · Study" src="../assets/tiles/G10.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/G.png"><img alt="G10 · Same story" src="../assets/tiles/G10-proof.webp" width="44%"/></a>

`#344871`  `#717FC6`  `#86DDF4`  `#FFFAFC`  `#FF91C2`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 圆鼓鼓的玩具外形像半透明软糖，浅水蓝和棉花粉在厚边堆出浓色，中心透出变形的背景。弧面留两枚大小不一的白亮斑，细泡藏在内部，地面托着淡紫软影。 | Round translucent toy forms resemble soft jelly. Pale aqua and cotton-candy pink deepen along thick rims. Give each dome a refracted center, tiny trapped bubbles, two white glints and a lavender contact shadow. |
| 构图 · Framing | 保留透过主体的浅色影像，亮边跟随厚度转折。 | Preserve a pale transmitted shape with edges that track changing thickness. |
| 动作 · Motion | 跟住一次短促弹跳，落地时底面先压平，顶部晚半拍回弹，内部小泡轻轻上浮再稳住。 | Follow a short hop. Flatten the base on contact, let the top rebound a beat later, and let the inner bubbles rise. |
| 编程 · Code | 依据厚度调节透光率，法线偏移背景采样，保持体积的弹簧形变带动内泡做滞后运动。 | Vary transmission by thickness, offset background samples by normals and lag inner bubbles behind volume-preserving deformation. |
| 避免 · Avoid | 尖锐玻璃切面、浑浊不透明胶体、回弹时体积骤变 | Glass facets, muddy opacity, changing volume |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「果冻气泡」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
圆鼓鼓的玩具外形像半透明软糖，浅水蓝和棉花粉在厚边堆出浓色，中心透出变形的背景。弧面留两枚大小不一的白亮斑，细泡藏在内部，地面托着淡紫软影。
色板按轮廓、暗部、主色、亮部、强调色排列为 #344871 #717FC6 #86DDF4 #FFFAFC #FF91C2。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
保留透过主体的浅色影像，亮边跟随厚度转折。
跟住一次短促弹跳，落地时底面先压平，顶部晚半拍回弹，内部小泡轻轻上浮再稳住。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现尖锐玻璃切面、浑浊不透明胶体、回弹时体积骤变。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Jelly Bubbles throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Round translucent toy forms resemble soft jelly. Pale aqua and cotton-candy pink deepen along thick rims. Give each dome a refracted center, tiny trapped bubbles, two white glints and a lavender contact shadow.
Palette in order of outline, shadow, body, light and accent colors #344871 #717FC6 #86DDF4 #FFFAFC #FF91C2.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Preserve a pale transmitted shape with edges that track changing thickness.
Follow a short hop. Flatten the base on contact, let the top rebound a beat later, and let the inner bubbles rise.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Glass facets, muddy opacity, changing volume.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show G10
python3 scripts/studio.py reference G10 --out G10.png
python3 scripts/studio.py reference G10 --proof --out G10-proof.png
```

[全部画风 · Catalog](../catalog.md)
