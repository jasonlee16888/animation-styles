# F · 平面设计 · Graphic design

[全部画风 · Catalog](../catalog.md) · [在线选画风 · Open gallery](https://jasonlee16888.github.io/animation-styles/) · [离线画廊 · Offline gallery](https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.html) · [代码 · Code](../../skills/animation-styles/references/render.md) · [模型 · Video APIs](../../skills/animation-styles/references/providers.md)

[F01](#f01) · [F02](#f02) · [F03](#f03) · [F04](#f04) · [F05](#f05) · [F06](#f06) · [F07](#f07) · [F08](#f08) · [F09](#f09) · [F10](#f10)

左图展示画风，右图将同一个接信动作画成这套风格。色板依次是轮廓、暗部、主色、亮部和强调色。

The left image introduces the style. The right interprets one shared scene. Palette roles run from outline and shadow through body, light and accent. The drawing cadence is separate from the delivery frame rate.

Click an illustration to open its full source sheet. [Artwork terms](../../ARTWORK.md).

## F01

**独立动画 · Independent Animation** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#F01) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#F01)

<a href="../../skills/animation-styles/assets/art/F.png"><img alt="F01 · Study" src="../assets/tiles/F01.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/F.png"><img alt="F01 · Same story" src="../assets/tiles/F01-proof.webp" width="44%"/></a>

`#090D26`  `#171F55`  `#A54D34`  `#FFEDC8`  `#F5B542`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 用连续而大胆的曲线裁出饱满剪影，轮廓相接处借负形分清结构，仅在焦点落几笔细线。靛蓝与赤陶色成大块对照，奶油白弧面切开深色背景，一点金黄引导视线。 | Cut generous curves into indigo and terracotta silhouettes, with cream negative space and one small gold accent. |
| 构图 · Framing | 让主体与背景互相切出负形，用一小点金色引导视线。 | Interlock figure and ground with a tiny gold cue for the eye. |
| 动作 · Motion | 让镜头静止，主体沿一条长弧缓缓转动，次要形体稍晚滑过，利用剪影开合完成转场。 | Keep the camera still while forms pivot in long arcs, allowing delayed overlapping shapes to reveal the next scene. |
| 编程 · Code | 以三次贝塞尔闭合路径绘制色面，使用奇偶填充挖空负形，金色区域控制在画面百分之三以内。 | Close cubic Béziers with even-odd fill. Keep gold under 3% of the image. |
| 避免 · Avoid | 轮廓处处描黑、写实环境反射、填满负空间 | Black contour everywhere, realistic reflections, filled gaps |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「独立动画」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
用连续而大胆的曲线裁出饱满剪影，轮廓相接处借负形分清结构，仅在焦点落几笔细线。靛蓝与赤陶色成大块对照，奶油白弧面切开深色背景，一点金黄引导视线。
色板按轮廓、暗部、主色、亮部、强调色排列为 #090D26 #171F55 #A54D34 #FFEDC8 #F5B542。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
让主体与背景互相切出负形，用一小点金色引导视线。
让镜头静止，主体沿一条长弧缓缓转动，次要形体稍晚滑过，利用剪影开合完成转场。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现轮廓处处描黑、写实环境反射、填满负空间。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Independent Animation throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Cut generous curves into indigo and terracotta silhouettes, with cream negative space and one small gold accent.
Palette in order of outline, shadow, body, light and accent colors #090D26 #171F55 #A54D34 #FFEDC8 #F5B542.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Interlock figure and ground with a tiny gold cue for the eye.
Keep the camera still while forms pivot in long arcs, allowing delayed overlapping shapes to reveal the next scene.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Black contour everywhere, realistic reflections, filled gaps.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show F01
python3 scripts/studio.py reference F01 --out F01.png
python3 scripts/studio.py reference F01 --proof --out F01-proof.png
```

## F02

**蓝调切片 · Blue Cutouts** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#F02) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#F02)

<a href="../../skills/animation-styles/assets/art/F.png"><img alt="F02 · Study" src="../assets/tiles/F02.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/F.png"><img alt="F02 · Same story" src="../assets/tiles/F02-proof.webp" width="44%"/></a>

`#171333`  `#28226C`  `#3656C6`  `#B4D1FF`  `#FFDC59`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 以几档群青平涂切分空间，清晰的弧与斜线贯穿前后。主体外缘只留极细深紫描线，受光面直接换成浅蓝，最靠近视线焦点的一小块柠黄跳出冷色背景。 | Cut broad arcs and diagonals from four clean shades of ultramarine. Reserve lemon yellow for a small focal accent. |
| 构图 · Framing | 用大弧线隔开近远层，黄色只标记动作前端。 | Separate depth planes with broad arcs. Mark the leading edge in yellow. |
| 动作 · Motion | 做匀速横移，近景弧线快速掠过，远处色块慢半拍滑入，主体转向时让黄色重音划出短弧。 | Track sideways as foreground curves overtake distant blocks and the accent traces a supple arc. |
| 编程 · Code | 将画面量化为四档蓝紫和一个黄色色槽，黄色面积控制在12%以内，按深度驱动三层位移。 | Use four blue-violet levels and one yellow slot covering at most 12%. Offset three layers by depth. |
| 避免 · Avoid | 写实纹理、软渐变阴影、强调色到处散落 | Realistic texture, soft gradients, scattered accents |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「蓝调切片」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
以几档群青平涂切分空间，清晰的弧与斜线贯穿前后。主体外缘只留极细深紫描线，受光面直接换成浅蓝，最靠近视线焦点的一小块柠黄跳出冷色背景。
色板按轮廓、暗部、主色、亮部、强调色排列为 #171333 #28226C #3656C6 #B4D1FF #FFDC59。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
用大弧线隔开近远层，黄色只标记动作前端。
做匀速横移，近景弧线快速掠过，远处色块慢半拍滑入，主体转向时让黄色重音划出短弧。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现写实纹理、软渐变阴影、强调色到处散落。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Blue Cutouts throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Cut broad arcs and diagonals from four clean shades of ultramarine. Reserve lemon yellow for a small focal accent.
Palette in order of outline, shadow, body, light and accent colors #171333 #28226C #3656C6 #B4D1FF #FFDC59.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Separate depth planes with broad arcs. Mark the leading edge in yellow.
Track sideways as foreground curves overtake distant blocks and the accent traces a supple arc.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Realistic texture, soft gradients, scattered accents.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show F02
python3 scripts/studio.py reference F02 --out F02.png
python3 scripts/studio.py reference F02 --proof --out F02-proof.png
```

## F03

**清爽阳光矢量 · Sunny Vector** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#F03) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#F03)

<a href="../../skills/animation-styles/assets/art/F.png"><img alt="F03 · Study" src="../assets/tiles/F03.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/F.png"><img alt="F03 · Same story" src="../assets/tiles/F03-proof.webp" width="44%"/></a>

`#29475C`  `#3B80A7`  `#39B7F2`  `#FCFAED`  `#FFDF36`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 用等宽蓝灰细线和少量圆弧构造简洁外形，薄荷绿、天蓝与亮黄之间留出纯白呼吸区。明亮日光下暗面轻而薄，背景以水平直线和几个缩小的几何体交代开阔距离。 | Use uniform blue-gray contours and rounded vector curves. Separate mint, sky blue and lemon yellow with generous white under clear daylight. |
| 构图 · Framing | 清空主动作弧线周围的背景，留出小形散开的地方。 | Clear a corridor around the main arc with space for fragments. |
| 动作 · Motion | 横向构图跟随一段清楚的抛物线，在最高点轻缓放慢，零散小形随后分离，沿各自弧线落下。 | Follow a clean parabolic arc side-on, ease near its apex, and let smaller forms peel away on independent paths. |
| 编程 · Code | 使用圆角矢量路径和等宽细描边，以二次函数计算重力轨迹，给散点分配略有差别的初速度。 | Draw rounded vectors with thin uniform strokes. Integrate quadratic gravity with slightly varied release velocities. |
| 避免 · Avoid | 强烈黑边、复杂表面噪点、大片暗色投影 | Heavy black edges, surface noise, broad dark shadows |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「清爽阳光矢量」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
用等宽蓝灰细线和少量圆弧构造简洁外形，薄荷绿、天蓝与亮黄之间留出纯白呼吸区。明亮日光下暗面轻而薄，背景以水平直线和几个缩小的几何体交代开阔距离。
色板按轮廓、暗部、主色、亮部、强调色排列为 #29475C #3B80A7 #39B7F2 #FCFAED #FFDF36。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
清空主动作弧线周围的背景，留出小形散开的地方。
横向构图跟随一段清楚的抛物线，在最高点轻缓放慢，零散小形随后分离，沿各自弧线落下。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现强烈黑边、复杂表面噪点、大片暗色投影。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Sunny Vector throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Use uniform blue-gray contours and rounded vector curves. Separate mint, sky blue and lemon yellow with generous white under clear daylight.
Palette in order of outline, shadow, body, light and accent colors #29475C #3B80A7 #39B7F2 #FCFAED #FFDF36.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Clear a corridor around the main arc with space for fragments.
Follow a clean parabolic arc side-on, ease near its apex, and let smaller forms peel away on independent paths.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Heavy black edges, surface noise, broad dark shadows.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show F03
python3 scripts/studio.py reference F03 --out F03.png
python3 scripts/studio.py reference F03 --proof --out F03-proof.png
```

## F04

**扁平几何 · Flat Geometry** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#F04) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#F04)

<a href="../../skills/animation-styles/assets/art/F.png"><img alt="F04 · Study" src="../assets/tiles/F04.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/F.png"><img alt="F04 · Same story" src="../assets/tiles/F04-proof.webp" width="44%"/></a>

`#080B31`  `#101975`  `#303CDA`  `#E6EDFF`  `#FFDD48`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 长三角与锐利斜切面拼出夸张修长的剪影，以钴蓝和蓝紫分出空间，不画圆润体积渐变。几笔白线挑亮折痕，小片明黄点在转角，地面反射切成碎色几何片。 | Long cobalt triangles and violet facets form a sharply elongated silhouette. White crease lines and small yellow corners catch the eye. |
| 构图 · Framing | 同一条斜线贯穿剪影和投影，折角保持利落。 | Carry one diagonal through silhouette and reflection with crisp turns. |
| 动作 · Motion | 镜头沿对角线平移，主体以明确的折点换向，附属结构绕支点扇形打开，地面反光同步掠过。 | Slide diagonally through a crisp turn as hinged shapes fan open and angular reflections sweep below. |
| 编程 · Code | 用共享顶点三角网格拼接色面，绕锚点分段旋转，镜像层按斜向四边形裁切并错开2至5像素。 | Share triangle vertices. Rotate around anchors and clip reflected planes to slanted quads offset by 2–5 px. |
| 避免 · Avoid | 柔软圆角、平滑金属渐变、杂乱曲线装饰 | Rounded corners, chrome gradients, decorative curves |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「扁平几何」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
长三角与锐利斜切面拼出夸张修长的剪影，以钴蓝和蓝紫分出空间，不画圆润体积渐变。几笔白线挑亮折痕，小片明黄点在转角，地面反射切成碎色几何片。
色板按轮廓、暗部、主色、亮部、强调色排列为 #080B31 #101975 #303CDA #E6EDFF #FFDD48。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
同一条斜线贯穿剪影和投影，折角保持利落。
镜头沿对角线平移，主体以明确的折点换向，附属结构绕支点扇形打开，地面反光同步掠过。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现柔软圆角、平滑金属渐变、杂乱曲线装饰。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Flat Geometry throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Long cobalt triangles and violet facets form a sharply elongated silhouette. White crease lines and small yellow corners catch the eye.
Palette in order of outline, shadow, body, light and accent colors #080B31 #101975 #303CDA #E6EDFF #FFDD48.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Carry one diagonal through silhouette and reflection with crisp turns.
Slide diagonally through a crisp turn as hinged shapes fan open and angular reflections sweep below.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Rounded corners, chrome gradients, decorative curves.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show F04
python3 scripts/studio.py reference F04 --out F04.png
python3 scripts/studio.py reference F04 --proof --out F04-proof.png
```

## F05

**霜蓝红线 · Frost and Red Thread** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#F05) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#F05)

<a href="../../skills/animation-styles/assets/art/F.png"><img alt="F05 · Study" src="../assets/tiles/F05.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/F.png"><img alt="F05 · Same story" src="../assets/tiles/F05-proof.webp" width="44%"/></a>

`#0B163D`  `#243769`  `#9DAACC`  `#F3F5FF`  `#D91E3A`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 利落长线与大块留白切开画面，尖细轮廓在明暗交界处隐去。深靛和霜白各占一侧，浅蓝灰仅用于细部转折。一条纤细猩红线穿行于前后层之间，交叉处以遮挡交代距离。 | Split the frame into frost white and midnight blue, reserving pale gray for subtle changes of plane. Thread a taut crimson stroke through overlapping shapes. |
| 构图 · Framing | 保留一条红色连续线，让它在前后景间被自然遮住。 | Preserve one red thread, naturally occluded as it changes depth. |
| 动作 · Motion | 镜头匀速侧移，红线绷紧后轻颤，借它扫过画面的时机交换明暗区，让下一组轮廓显现。 | Slide sideways as the line quivers and wipes the silhouettes into reversed values. |
| 编程 · Code | 按明度阈值切分两块底色，红线用两像素样条绘制，依据深度拆为前后两段并用裁剪路径显隐。 | Threshold into two fields. Draw a 2 px spline split into front and back segments with clip paths. |
| 避免 · Avoid | 红色面积过大、灰阶层次繁杂、线条穿透实体 | Too much red, many grays, lines through solid objects |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「霜蓝红线」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
利落长线与大块留白切开画面，尖细轮廓在明暗交界处隐去。深靛和霜白各占一侧，浅蓝灰仅用于细部转折。一条纤细猩红线穿行于前后层之间，交叉处以遮挡交代距离。
色板按轮廓、暗部、主色、亮部、强调色排列为 #0B163D #243769 #9DAACC #F3F5FF #D91E3A。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
保留一条红色连续线，让它在前后景间被自然遮住。
镜头匀速侧移，红线绷紧后轻颤，借它扫过画面的时机交换明暗区，让下一组轮廓显现。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现红色面积过大、灰阶层次繁杂、线条穿透实体。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Frost and Red Thread throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Split the frame into frost white and midnight blue, reserving pale gray for subtle changes of plane. Thread a taut crimson stroke through overlapping shapes.
Palette in order of outline, shadow, body, light and accent colors #0B163D #243769 #9DAACC #F3F5FF #D91E3A.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Preserve one red thread, naturally occluded as it changes depth.
Slide sideways as the line quivers and wipes the silhouettes into reversed values.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Too much red, many grays, lines through solid objects.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show F05
python3 scripts/studio.py reference F05 --out F05.png
python3 scripts/studio.py reference F05 --proof --out F05-proof.png
```

## F06

**晴糖波普 · Candy Pop** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#F06) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#F06)

<a href="../../skills/animation-styles/assets/art/F.png"><img alt="F06 · Study" src="../assets/tiles/F06.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/F.png"><img alt="F06 · Same story" src="../assets/tiles/F06-proof.webp" width="44%"/></a>

`#141447`  `#2636A0`  `#2676E9`  `#FFED76`  `#FF529B`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 细而有弹性的蓝黑线包住流畅弧面，轮廓内以两档蓝色分出体积，折角处点亮几块白色短斑。高纯度粉红底上叠一块明黄色圆形，大轮廓打破圆周，留出干净的呼吸空间。 | Shape buoyant cobalt curves with fine navy outlines and short white gleams. Set a partially obscured lemon-yellow disc against hot pink. |
| 构图 · Framing | 用一个偏移的圆形托住剪影，贴近主体处尽量干净。 | Support the silhouette with a single offset circle. Keep its immediate surround clear. |
| 动作 · Motion | 镜头跟节拍轻轻推拉，主形向一侧倾摆，外缘弧线稍晚弹回，背后圆形只作小幅反向移动。 | Pulse the camera with the beat, letting flexible contours rebound as the disc drifts slightly against the motion. |
| 编程 · Code | 主体弧线用圆接笔划绘制，背景圆半径取画高四成，按主形位移的负零点一五倍做反向视差。 | Use round joins. Set the backing circle radius to 40% of image height and offset it by −0.15 times subject travel. |
| 避免 · Avoid | 背景塞满贴纸、脏灰阴影、描边粗细突跳 | Sticker clutter, muddy shadow, line-weight jumps |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「晴糖波普」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
细而有弹性的蓝黑线包住流畅弧面，轮廓内以两档蓝色分出体积，折角处点亮几块白色短斑。高纯度粉红底上叠一块明黄色圆形，大轮廓打破圆周，留出干净的呼吸空间。
色板按轮廓、暗部、主色、亮部、强调色排列为 #141447 #2636A0 #2676E9 #FFED76 #FF529B。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
用一个偏移的圆形托住剪影，贴近主体处尽量干净。
镜头跟节拍轻轻推拉，主形向一侧倾摆，外缘弧线稍晚弹回，背后圆形只作小幅反向移动。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现背景塞满贴纸、脏灰阴影、描边粗细突跳。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Candy Pop throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Shape buoyant cobalt curves with fine navy outlines and short white gleams. Set a partially obscured lemon-yellow disc against hot pink.
Palette in order of outline, shadow, body, light and accent colors #141447 #2636A0 #2676E9 #FFED76 #FF529B.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Support the silhouette with a single offset circle. Keep its immediate surround clear.
Pulse the camera with the beat, letting flexible contours rebound as the disc drifts slightly against the motion.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Sticker clutter, muddy shadow, line-weight jumps.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show F06
python3 scripts/studio.py reference F06 --out F06.png
python3 scripts/studio.py reference F06 --proof --out F06-proof.png
```

## F07

**波普艺术动漫 · Pop Anime** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#F07) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#F07)

<a href="../../skills/animation-styles/assets/art/F.png"><img alt="F07 · Study" src="../assets/tiles/F07.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/F.png"><img alt="F07 · Same story" src="../assets/tiles/F07-proof.webp" width="44%"/></a>

`#100D23`  `#44228B`  `#1744ED`  `#FFDF99`  `#FF008E`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 粗黑主线勾出飞扬的尖束与大开口弧形，内部以蓝紫硬边阴影和白色锐光分面。艳粉背景切入青蓝放射条，密集网点只铺在局部暗面，柠黄小星形沿动作方向集中迸开。 | Ink spiky silhouettes and open curves over electric blue cel shadows. Add cyan rays, selective halftone dots and lemon stars on hot pink. |
| 构图 · Framing | 把放射中心锁在动作焦点，保留一个清楚的剪影边缘。 | Lock the burst center to the action with a clean silhouette edge. |
| 动作 · Motion | 镜头跟着重拍快速推近，主体向上甩动，末端拖出一拍弧线，放射条在动作顶点突然铺开又收回。 | Punch in on the beat, trailing the upward snap before the rays retract. |
| 编程 · Code | 放射条按焦点极角等分十六束，网点用八像素周期并做两倍超采样，重拍后五帧缩回装饰层。 | Space 16 rays radially. Supersample an 8 px dot screen twice and retract accents over five frames. |
| 避免 · Avoid | 背景放射中心偏离动作、网点摩尔纹、持续高频闪屏 | Off-center bursts, moiré, persistent flashing |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「波普艺术动漫」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
粗黑主线勾出飞扬的尖束与大开口弧形，内部以蓝紫硬边阴影和白色锐光分面。艳粉背景切入青蓝放射条，密集网点只铺在局部暗面，柠黄小星形沿动作方向集中迸开。
色板按轮廓、暗部、主色、亮部、强调色排列为 #100D23 #44228B #1744ED #FFDF99 #FF008E。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
把放射中心锁在动作焦点，保留一个清楚的剪影边缘。
镜头跟着重拍快速推近，主体向上甩动，末端拖出一拍弧线，放射条在动作顶点突然铺开又收回。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现网点摩尔纹、持续高频闪屏。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Pop Anime throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Ink spiky silhouettes and open curves over electric blue cel shadows. Add cyan rays, selective halftone dots and lemon stars on hot pink.
Palette in order of outline, shadow, body, light and accent colors #100D23 #44228B #1744ED #FFDF99 #FF008E.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Lock the burst center to the action with a clean silhouette edge.
Punch in on the beat, trailing the upward snap before the rays retract.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Off-center bursts, moiré, persistent flashing.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show F07
python3 scripts/studio.py reference F07 --out F07.png
python3 scripts/studio.py reference F07 --proof --out F07-proof.png
```

## F08

**硫黄裂影 · Sulfur Silhouette** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#F08) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#F08)

<a href="../../skills/animation-styles/assets/art/F.png"><img alt="F08 · Study" src="../assets/tiles/F08.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/F.png"><img alt="F08 · Same story" src="../assets/tiles/F08-proof.webp" width="44%"/></a>

`#110F0A`  `#292011`  `#F6CE05`  `#FFE842`  `#FFB300`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 以硫黄亮底托起炭黑块面，轮廓像硬笔劈出的锯齿，受光处凿出狭长三角和细小裂口。把纵深压到两层，斜切的黑影跨过画框，留出一大块刺眼的负形。 | Carve angular black silhouettes into a sulfur-yellow field. Cut thin wedges of light through solid shadows, leaving broad areas of empty yellow. |
| 构图 · Framing | 用锯齿形负空间切开黑影，亮色保留平整。 | Score the black silhouette with jagged negative spaces. Leave the yellow flat. |
| 动作 · Motion | 低角度短促推进，在轮廓绷紧时停两拍，边缘的碎屑顺着冲势飞开，稍迟才落下。 | Punch in from below, hold the strongest shape for two beats, and let tiny fragments fall behind it. |
| 编程 · Code | 先把亮度量化为两档，在暗面边界沿切线减去细三角，裂口宽度控制在画高的千分之三内。 | Use two values. Cut fine tangent triangles from dark contours under 0.3% of frame height. |
| 避免 · Avoid | 中灰渐变、柔光描边、满屏杂点 | Mid-gray gradients, glow, dense speckles |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「硫黄裂影」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
以硫黄亮底托起炭黑块面，轮廓像硬笔劈出的锯齿，受光处凿出狭长三角和细小裂口。把纵深压到两层，斜切的黑影跨过画框，留出一大块刺眼的负形。
色板按轮廓、暗部、主色、亮部、强调色排列为 #110F0A #292011 #F6CE05 #FFE842 #FFB300。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
用锯齿形负空间切开黑影，亮色保留平整。
低角度短促推进，在轮廓绷紧时停两拍，边缘的碎屑顺着冲势飞开，稍迟才落下。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现中灰渐变、柔光描边、满屏杂点。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Sulfur Silhouette throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Carve angular black silhouettes into a sulfur-yellow field. Cut thin wedges of light through solid shadows, leaving broad areas of empty yellow.
Palette in order of outline, shadow, body, light and accent colors #110F0A #292011 #F6CE05 #FFE842 #FFB300.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Score the black silhouette with jagged negative spaces. Leave the yellow flat.
Punch in from below, hold the strongest shape for two beats, and let tiny fragments fall behind it.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Mid-gray gradients, glow, dense speckles.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show F08
python3 scripts/studio.py reference F08 --out F08.png
python3 scripts/studio.py reference F08 --proof --out F08-proof.png
```

## F09

**薄荷拍点 · Mint Halftone** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#F09) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#F09)

<a href="../../skills/animation-styles/assets/art/F.png"><img alt="F09 · Study" src="../assets/tiles/F09.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/F.png"><img alt="F09 · Same story" src="../assets/tiles/F09-proof.webp" width="44%"/></a>

`#A55231`  `#D98B4A`  `#BBDCA9`  `#FFF4CA`  `#8CDDF1`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 用细橘线一气勾勒舒展姿态，薄荷绿与淡柠黄平涂成柔亮的大色面。天蓝背景印着整齐白网点，几条横向结构线锚定空间，明暗只靠局部色块重叠区分。 | Tangerine hairlines outline mint and lemon shapes against a dotted sky-blue field. Overlapping fills mark depth. |
| 构图 · Framing | 用薄荷和淡黄的交界托住身体倾斜方向。 | Align the mint and pale-yellow seam with the lean of the body. |
| 动作 · Motion | 让重心连续左右切换，肢体或附属形状沿圆弧依次展开，转折处轻轻压低，下一拍顺势弹起。 | Shift weight rhythmically from side to side, unfurling in successive arcs with a soft dip before each rebound. |
| 编程 · Code | 在背景坐标中按8像素间距绘白点，抗锯齿过滤边缘。运动用相差四分之一拍的曲线逐节传递。 | Anchor 8 px white dots to the background and filter their edges. Offset connected movements by a quarter beat. |
| 避免 · Avoid | 黑色粗边、深色投影、闪烁摩尔纹 | Thick black borders, dark shadows, shimmering dots |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「薄荷拍点」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
用细橘线一气勾勒舒展姿态，薄荷绿与淡柠黄平涂成柔亮的大色面。天蓝背景印着整齐白网点，几条横向结构线锚定空间，明暗只靠局部色块重叠区分。
色板按轮廓、暗部、主色、亮部、强调色排列为 #A55231 #D98B4A #BBDCA9 #FFF4CA #8CDDF1。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
用薄荷和淡黄的交界托住身体倾斜方向。
让重心连续左右切换，肢体或附属形状沿圆弧依次展开，转折处轻轻压低，下一拍顺势弹起。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现黑色粗边、深色投影、闪烁摩尔纹。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Mint Halftone throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Tangerine hairlines outline mint and lemon shapes against a dotted sky-blue field. Overlapping fills mark depth.
Palette in order of outline, shadow, body, light and accent colors #A55231 #D98B4A #BBDCA9 #FFF4CA #8CDDF1.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Align the mint and pale-yellow seam with the lean of the body.
Shift weight rhythmically from side to side, unfurling in successive arcs with a soft dip before each rebound.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Thick black borders, dark shadows, shimmering dots.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show F09
python3 scripts/studio.py reference F09 --out F09.png
python3 scripts/studio.py reference F09 --proof --out F09-proof.png
```

## F10

**经纬光网 · Phosphor Grid** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#F10) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#F10)

<a href="../../skills/animation-styles/assets/art/F.png"><img alt="F10 · Study" src="../assets/tiles/F10.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/F.png"><img alt="F10 · Same story" src="../assets/tiles/F10-proof.webp" width="44%"/></a>

`#020907`  `#063527`  `#09B875`  `#CAFFE5`  `#54FFAA`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 黑底上以翡翠绿单线描出经纬交叉的曲面，轮廓转折处微微加亮。示波器般的细白绿线芯外罩一圈柔光，暗处隐约可见坐标刻度，线网随纵深收密而亮度渐弱。 | Trace curved wireframe surfaces in emerald green on black. Each filament has a pale mint core and a soft phosphor halo. Use dim graticule marks and closely spaced, faint lines in the distance. |
| 构图 · Framing | 让明亮经纬线弯过体积，暗处只剩轮廓。 | Bend bright meridians around volumes. Reduce the shadow side to an outline. |
| 动作 · Motion | 镜头平行掠过线网，一束脉冲沿曲面传递，波峰越过后只剩一段迅速衰减的磷光尾迹。 | Glide parallel to the grid while a pulse travels along its curvature, leaving a short, rapidly fading phosphor trail. |
| 编程 · Code | 以参数曲面绘制两组等值线，透视线距不足两像素时逐步淡出，余辉缓冲每帧指数衰减。 | Draw two parametric isoline families. Fade spacing below 2 px and decay a phosphor history buffer exponentially. |
| 避免 · Avoid | 多色霓虹、实心塑料表面、远处线网摩尔纹 | Rainbow neon, solid plastic, distant line aliasing |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「经纬光网」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
黑底上以翡翠绿单线描出经纬交叉的曲面，轮廓转折处微微加亮。示波器般的细白绿线芯外罩一圈柔光，暗处隐约可见坐标刻度，线网随纵深收密而亮度渐弱。
色板按轮廓、暗部、主色、亮部、强调色排列为 #020907 #063527 #09B875 #CAFFE5 #54FFAA。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
让明亮经纬线弯过体积，暗处只剩轮廓。
镜头平行掠过线网，一束脉冲沿曲面传递，波峰越过后只剩一段迅速衰减的磷光尾迹。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现多色霓虹、实心塑料表面、远处线网摩尔纹。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Phosphor Grid throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Trace curved wireframe surfaces in emerald green on black. Each filament has a pale mint core and a soft phosphor halo. Use dim graticule marks and closely spaced, faint lines in the distance.
Palette in order of outline, shadow, body, light and accent colors #020907 #063527 #09B875 #CAFFE5 #54FFAA.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Bend bright meridians around volumes. Reduce the shadow side to an outline.
Glide parallel to the grid while a pulse travels along its curvature, leaving a short, rapidly fading phosphor trail.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Rainbow neon, solid plastic, distant line aliasing.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show F10
python3 scripts/studio.py reference F10 --out F10.png
python3 scripts/studio.py reference F10 --proof --out F10-proof.png
```

[全部画风 · Catalog](../catalog.md)
