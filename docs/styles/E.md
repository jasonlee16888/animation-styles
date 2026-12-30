# E · 漫画印刷 · Print & ink

[全部画风 · Catalog](../catalog.md) · [在线选画风 · Open gallery](https://jasonlee16888.github.io/animation-styles/) · [离线画廊 · Offline gallery](https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.html) · [代码 · Code](../../skills/animation-styles/references/render.md) · [模型 · Video APIs](../../skills/animation-styles/references/providers.md)

[E01](#e01) · [E02](#e02) · [E03](#e03) · [E04](#e04) · [E05](#e05) · [E06](#e06) · [E07](#e07) · [E08](#e08) · [E09](#e09) · [E10](#e10)

左图展示画风，右图将同一个接信动作画成这套风格。色板依次是轮廓、暗部、主色、亮部和强调色。

The left image introduces the style. The right interprets one shared scene. Palette roles run from outline and shadow through body, light and accent. The drawing cadence is separate from the delivery frame rate.

Click an illustration to open its full source sheet. [Artwork terms](../../ARTWORK.md).

## E01

**干墨版画 · Dry-Ink Print** · 10 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#E01) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#E01)

<a href="../../skills/animation-styles/assets/art/E.png"><img alt="E01 · Study" src="../assets/tiles/E01.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/E.png"><img alt="E01 · Same story" src="../assets/tiles/E01-proof.webp" width="44%"/></a>

`#191C24`  `#22315C`  `#354F8B`  `#F1D8AB`  `#D87954`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 宽笔蘸干墨劈出锐利外形，受力面布满顺结构刮开的白色细槽，边缘留下木纤维般的毛刺。深群青压住鲑红与暖纸白，前后两层弧形墨浪相互咬合，亮暗全靠刀痕疏密连接。 | Cut bold ultramarine silhouettes into a salmon wash on warm paper. Add pale grooves along each form. |
| 构图 · Framing | 刻痕顺着大形转折，保留几道未着墨的纸白。 | Carve along the form and leave several clear slivers of exposed paper. |
| 动作 · Motion | 镜头沿主笔方向横扫，大形体迎着画面转折，边缘短墨屑被甩出，末尾留一拍完整剪影。 | Sweep with the broadest brushstroke as shapes turn into the movement, flinging dry ink flecks before settling into a held silhouette. |
| 编程 · Code | 以方向噪声裁去粗笔边缘，白槽长度取笔宽的一至三倍，双色印版固定错开一像素模拟套印。 | Erode strokes with directional noise. Cut gaps one to three brush widths long and offset the two plates by one fixed pixel. |
| 避免 · Avoid | 灰度柔化刀口、均匀喷点、线槽方向脱离结构 | Blurred cuts, regular spray, grooves ignoring form |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「干墨版画」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
宽笔蘸干墨劈出锐利外形，受力面布满顺结构刮开的白色细槽，边缘留下木纤维般的毛刺。深群青压住鲑红与暖纸白，前后两层弧形墨浪相互咬合，亮暗全靠刀痕疏密连接。
色板按轮廓、暗部、主色、亮部、强调色排列为 #191C24 #22315C #354F8B #F1D8AB #D87954。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
刻痕顺着大形转折，保留几道未着墨的纸白。
镜头沿主笔方向横扫，大形体迎着画面转折，边缘短墨屑被甩出，末尾留一拍完整剪影。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现灰度柔化刀口、均匀喷点、线槽方向脱离结构。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Dry-Ink Print throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Cut bold ultramarine silhouettes into a salmon wash on warm paper. Add pale grooves along each form.
Palette in order of outline, shadow, body, light and accent colors #191C24 #22315C #354F8B #F1D8AB #D87954.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Carve along the form and leave several clear slivers of exposed paper.
Sweep with the broadest brushstroke as shapes turn into the movement, flinging dry ink flecks before settling into a held silhouette.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Blurred cuts, regular spray, grooves ignoring form.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show E01
python3 scripts/studio.py reference E01 --out E01.png
python3 scripts/studio.py reference E01 --proof --out E01-proof.png
```

## E02

**锦墨剧光 · Brocade Hatching** · 10 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#E02) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#E02)

<a href="../../skills/animation-styles/assets/art/E.png"><img alt="E02 · Study" src="../assets/tiles/E02.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/E.png"><img alt="E02 · Same story" src="../assets/tiles/E02-proof.webp" width="44%"/></a>

`#1D101C`  `#622047`  `#B36139`  `#E9B459`  `#33966B`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 用浓黑转折线雕出夸大的骨点和体块，内侧成排斜线顺着隆起处弯曲，凹面叠第二层交叉线。紫红暗面托住古铜亮面和翡翠色点缀，戏剧性的高侧光把主体从压暗的背景中挑出。 | Sculpt exaggerated forms in dense curved hatching, antique bronze light and wine-purple shade. |
| 构图 · Framing | 让扭转的大形占满画面中部，亮面留出呼吸。 | Frame a twisting central mass with open areas on the light side. |
| 动作 · Motion | 镜头从低处缓缓抬升，主体以强烈扭转进入定姿，宽松边缘在停顿后依次落下，金光最后闪过。 | Tilt up from below into a theatrical twist. Hold the pose as loose folds settle in sequence and a final gold glint crosses the crest. |
| 编程 · Code | 用局部切线方向排列等距笔划，暗部间距由六像素收至两像素，最深一档增加六十度交叉纹。 | Lay equidistant tangent strokes. Compress spacing from 6 to 2 px in shadow and cross the deepest tone at 60 degrees. |
| 避免 · Avoid | 排线铺平体积、亮面过密、姿态缺少扭转 | Flat hatching, crowded highlights, stiff poses |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「锦墨剧光」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
用浓黑转折线雕出夸大的骨点和体块，内侧成排斜线顺着隆起处弯曲，凹面叠第二层交叉线。紫红暗面托住古铜亮面和翡翠色点缀，戏剧性的高侧光把主体从压暗的背景中挑出。
色板按轮廓、暗部、主色、亮部、强调色排列为 #1D101C #622047 #B36139 #E9B459 #33966B。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
让扭转的大形占满画面中部，亮面留出呼吸。
镜头从低处缓缓抬升，主体以强烈扭转进入定姿，宽松边缘在停顿后依次落下，金光最后闪过。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现排线铺平体积、亮面过密、姿态缺少扭转。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Brocade Hatching throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Sculpt exaggerated forms in dense curved hatching, antique bronze light and wine-purple shade.
Palette in order of outline, shadow, body, light and accent colors #1D101C #622047 #B36139 #E9B459 #33966B.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Frame a twisting central mass with open areas on the light side.
Tilt up from below into a theatrical twist. Hold the pose as loose folds settle in sequence and a final gold glint crosses the crest.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Flat hatching, crowded highlights, stiff poses.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show E02
python3 scripts/studio.py reference E02 --out E02.png
python3 scripts/studio.py reference E02 --proof --out E02-proof.png
```

## E03

**炉火铜刻 · Furnace Engraving** · 10 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#E03) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#E03)

<a href="../../skills/animation-styles/assets/art/E.png"><img alt="E03 · Study" src="../assets/tiles/E03.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/E.png"><img alt="E03 · Same story" src="../assets/tiles/E03-proof.webp" width="44%"/></a>

`#251311`  `#663020`  `#BC4D21`  `#FFCC6B`  `#F03519`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 黑褐外轮廓像刻刀压进纸面，内部用顺着体积弯曲的细密排线塑造明暗。铁锈红与橙金从深褐暗场中跳出，亮面留下粗纸颗粒，远处用疏线交代层次。 | Dark engraved contours enclose curved hatching on rough stock. Rust and copper flare into honey gold along lit edges. |
| 构图 · Framing | 低位暖光沿形体边缘爬升，最暗面保留交叉线。 | Let low warm light climb the rim while crosshatching remains inside shadow. |
| 动作 · Motion | 低角度缓慢推进，重心在落稳时沉一下，光源微颤让亮边变宽变窄，细屑沿上升气流打旋。 | Push in low as weight settles, rim light flickers and tiny flecks spiral up on warm air. |
| 编程 · Code | 沿物体局部坐标铺两组相差55度的排线，暗面缩小线距，受光边缘以低频噪声改变宽度。 | Cross two object-space hatch sets at 55 degrees. Tighten dark spacing and vary the rim width with slow noise. |
| 避免 · Avoid | 排线贴屏游动、塑料镜面、蓝紫补光 | Sliding hatch, plastic gloss, violet fill |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「炉火铜刻」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
黑褐外轮廓像刻刀压进纸面，内部用顺着体积弯曲的细密排线塑造明暗。铁锈红与橙金从深褐暗场中跳出，亮面留下粗纸颗粒，远处用疏线交代层次。
色板按轮廓、暗部、主色、亮部、强调色排列为 #251311 #663020 #BC4D21 #FFCC6B #F03519。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
低位暖光沿形体边缘爬升，最暗面保留交叉线。
低角度缓慢推进，重心在落稳时沉一下，光源微颤让亮边变宽变窄，细屑沿上升气流打旋。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现排线贴屏游动、塑料镜面、蓝紫补光。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Furnace Engraving throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Dark engraved contours enclose curved hatching on rough stock. Rust and copper flare into honey gold along lit edges.
Palette in order of outline, shadow, body, light and accent colors #251311 #663020 #BC4D21 #FFCC6B #F03519.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Let low warm light climb the rim while crosshatching remains inside shadow.
Push in low as weight settles, rim light flickers and tiny flecks spiral up on warm air.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Sliding hatch, plastic gloss, violet fill.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show E03
python3 scripts/studio.py reference E03 --out E03.png
python3 scripts/studio.py reference E03 --proof --out E03-proof.png
```

## E04

**雨巷跳墨 · Rain Ink** · 10 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#E04) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#E04)

<a href="../../skills/animation-styles/assets/art/E.png"><img alt="E04 · Study" src="../assets/tiles/E04.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/E.png"><img alt="E04 · Same story" src="../assets/tiles/E04-proof.webp" width="44%"/></a>

`#292022`  `#584038`  `#98624F`  `#F2CD9E`  `#C25C39`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 略带起伏的细墨线沿着结构反复试探，阴影密铺斜向网点与短排线。湿润赭橙、烟紫和旧木褐被傍晚暖光串起，雨后的亮面碎成短横纹，近景边缘偶尔留出飞白。 | Draw wavering ink contours and slanted halftone shadows in wet ochre, smoky plum and old timber. Break reflected light into short horizontal marks. |
| 构图 · Framing | 用前景较粗的笔线围住一小处落雨反光。 | Contain a small patch of rain reflections with heavier foreground strokes. |
| 动作 · Motion | 镜头沿街轻轻倒退，动作保持松弛，线条按慢节拍换笔，雨滴在接触处激起一圈短暂的波纹。 | Track backward gently as the ink changes on held exposures and shallow ripples answer each raindrop. |
| 编程 · Code | 预绘三组偏移不超过一像素的轮廓，每三帧轮换，网点锁在局部坐标并以双倍采样缩小。 | Rotate three contour drawings every three frames within a 1 px offset. Lock dots locally and downsample from double size. |
| 避免 · Avoid | 轮廓逐帧剧烈跳动、网纹摩尔纹、光洁数字渐层 | Boiling contours, moiré, smooth digital gradients |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「雨巷跳墨」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
略带起伏的细墨线沿着结构反复试探，阴影密铺斜向网点与短排线。湿润赭橙、烟紫和旧木褐被傍晚暖光串起，雨后的亮面碎成短横纹，近景边缘偶尔留出飞白。
色板按轮廓、暗部、主色、亮部、强调色排列为 #292022 #584038 #98624F #F2CD9E #C25C39。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
用前景较粗的笔线围住一小处落雨反光。
镜头沿街轻轻倒退，动作保持松弛，线条按慢节拍换笔，雨滴在接触处激起一圈短暂的波纹。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现轮廓逐帧剧烈跳动、网纹摩尔纹、光洁数字渐层。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Rain Ink throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Draw wavering ink contours and slanted halftone shadows in wet ochre, smoky plum and old timber. Break reflected light into short horizontal marks.
Palette in order of outline, shadow, body, light and accent colors #292022 #584038 #98624F #F2CD9E #C25C39.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Contain a small patch of rain reflections with heavier foreground strokes.
Track backward gently as the ink changes on held exposures and shallow ripples answer each raindrop.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Boiling contours, moiré, smooth digital gradients.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show E04
python3 scripts/studio.py reference E04 --out E04.png
python3 scripts/studio.py reference E04 --proof --out E04-proof.png
```

## E05

**海盐套印 · Saltwater Print** · 10 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#E05) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#E05)

<a href="../../skills/animation-styles/assets/art/E.png"><img alt="E05 · Study" src="../assets/tiles/E05.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/E.png"><img alt="E05 · Same story" src="../assets/tiles/E05-proof.webp" width="44%"/></a>

`#171A20`  `#203949`  `#347CAB`  `#F5EDE0`  `#ECB44F`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 粗细起伏的黑色笔锋给硬朗外形压边，主色用印刷蓝分两档铺开，亮部用纸白刮出飞溅般的碎线。中间调露出细小网点，近景夸张放大，远处线条迅速变细。 | Brushy black contours define bold blocks of process blue in exaggerated perspective. Tiny halftones give way to scraped paper white. |
| 构图 · Framing | 斜向运动劈开蓝色大面，破碎白点只出现在受力侧。 | Split a large blue plane on a diagonal with white flecks only on the force side. |
| 动作 · Motion | 从近处斜切跟随主动作，遇到冲击短振一次，白色碎点沿切线甩出后受重力牵引落下。 | Follow diagonally, jolt once at impact and let white flecks fly tangentially before falling away. |
| 编程 · Code | 中间调叠加45度细网点，亮部用固定种子的细长笔刷擦除蓝色，按速度切线发射白色粒子。 | Screen midtones at 45 degrees, cut blue with seeded scratches and launch white spray tangentially under gravity. |
| 避免 · Avoid | 整幅色版抖动、雾化高光、三维塑胶质感 | Shaking plates, hazy highlights, plastic relief |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「海盐套印」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
粗细起伏的黑色笔锋给硬朗外形压边，主色用印刷蓝分两档铺开，亮部用纸白刮出飞溅般的碎线。中间调露出细小网点，近景夸张放大，远处线条迅速变细。
色板按轮廓、暗部、主色、亮部、强调色排列为 #171A20 #203949 #347CAB #F5EDE0 #ECB44F。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
斜向运动劈开蓝色大面，破碎白点只出现在受力侧。
从近处斜切跟随主动作，遇到冲击短振一次，白色碎点沿切线甩出后受重力牵引落下。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现整幅色版抖动、雾化高光、三维塑胶质感。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Saltwater Print throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Brushy black contours define bold blocks of process blue in exaggerated perspective. Tiny halftones give way to scraped paper white.
Palette in order of outline, shadow, body, light and accent colors #171A20 #203949 #347CAB #F5EDE0 #ECB44F.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Split a large blue plane on a diagonal with white flecks only on the force side.
Follow diagonally, jolt once at impact and let white flecks fly tangentially before falling away.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Shaking plates, hazy highlights, plastic relief.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show E05
python3 scripts/studio.py reference E05 --out E05.png
python3 scripts/studio.py reference E05 --proof --out E05-proof.png
```

## E06

**果园旧墨 · Orchard Ink** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#E06) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#E06)

<a href="../../skills/animation-styles/assets/art/E.png"><img alt="E06 · Study" src="../assets/tiles/E06.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/E.png"><img alt="E06 · Same story" src="../assets/tiles/E06-proof.webp" width="44%"/></a>

`#45342A`  `#72503C`  `#A98A56`  `#EDD8AB`  `#879065`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 细褐墨线时断时续，面部或焦点处少用笔，近景草木与粗糙表面则密铺短线。旧纸底透出微黄，橄榄绿和砖褐色平缓过渡，树影一块块落在柔亮的中景。 | Broken sepia lines gather into fine foreground marks over aged cream paper. Olive and brick pigment soften toward the distance. |
| 构图 · Framing | 让枝叶的空隙形成小块亮斑，背景简化为暖灰绿色。 | Let gaps in foliage form a few bright patches against warm gray-green. |
| 动作 · Motion | 镜头慢推到细小动作上，停一拍再松开。近处枝叶轻摇，片状阴影顺着主体表面缓慢挪动。 | Ease in on a small gesture, pause and release while leaf shaped shadows move over the lit midground. |
| 编程 · Code | 用固定纹理打断不足10%的细线，近景增加短划密度，斑影遮罩按两组低频正弦波偏移。 | Break fewer than 10% of thin strokes using a fixed texture. Increase near hatching and offset shade with two low sine waves. |
| 避免 · Avoid | 统一数码线宽、饱和翠绿、强烈虚化光斑 | Uniform digital lines, emerald saturation, bokeh |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「果园旧墨」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
细褐墨线时断时续，面部或焦点处少用笔，近景草木与粗糙表面则密铺短线。旧纸底透出微黄，橄榄绿和砖褐色平缓过渡，树影一块块落在柔亮的中景。
色板按轮廓、暗部、主色、亮部、强调色排列为 #45342A #72503C #A98A56 #EDD8AB #879065。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
让枝叶的空隙形成小块亮斑，背景简化为暖灰绿色。
镜头慢推到细小动作上，停一拍再松开。近处枝叶轻摇，片状阴影顺着主体表面缓慢挪动。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现统一数码线宽、饱和翠绿、强烈虚化光斑。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Orchard Ink throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Broken sepia lines gather into fine foreground marks over aged cream paper. Olive and brick pigment soften toward the distance.
Palette in order of outline, shadow, body, light and accent colors #45342A #72503C #A98A56 #EDD8AB #879065.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Let gaps in foliage form a few bright patches against warm gray-green.
Ease in on a small gesture, pause and release while leaf shaped shadows move over the lit midground.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Uniform digital lines, emerald saturation, bokeh.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show E06
python3 scripts/studio.py reference E06 --out E06.png
python3 scripts/studio.py reference E06 --proof --out E06-proof.png
```

## E07

**写实青年漫 · Seinen Realism** · 10 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#E07) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#E07)

<a href="../../skills/animation-styles/assets/art/E.png"><img alt="E07 · Study" src="../assets/tiles/E07.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/E.png"><img alt="E07 · Same story" src="../assets/tiles/E07-proof.webp" width="44%"/></a>

`#111416`  `#343532`  `#777369`  `#D4C9B1`  `#A7B65B`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 按真实比例塑造骨架与结构，细碎铅线顺着表面起伏，暗处笔痕交错。灰绿与炭黑大面积吞没背景，单侧冷白光只切亮几块转折面，粗糙处散光，湿润处留极细亮点。 | Model believable proportions in charcoal and muted olive. Let a narrow sidelight reveal crosshatched planes and tiny wet highlights. |
| 构图 · Framing | 用长焦压紧前后空间，保留结构转折的细小不对称。 | Compress depth with a long lens and retain slight asymmetry in structural turns. |
| 动作 · Motion | 固定长焦观察重心缓慢偏移，近处遮挡物轻晃，短促动作结束后保留一次细小的回颤。 | Hold a long lens through a slow weight shift, catching a faint tremor after each abrupt movement. |
| 编程 · Code | 将阴影量化为四档灰阶，以表面方向控制两组细排线的疏密，镜面亮点限制在亮度最高的百分之二。 | Quantize shadow to four values. Direct hatch density by surface orientation and reserve speculars for the brightest 2%. |
| 避免 · Avoid | 夸大的五官、金属般通体高光、鲜艳霓虹背景 | Exaggerated features, metallic shine, neon scenery |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「写实青年漫」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
按真实比例塑造骨架与结构，细碎铅线顺着表面起伏，暗处笔痕交错。灰绿与炭黑大面积吞没背景，单侧冷白光只切亮几块转折面，粗糙处散光，湿润处留极细亮点。
色板按轮廓、暗部、主色、亮部、强调色排列为 #111416 #343532 #777369 #D4C9B1 #A7B65B。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
用长焦压紧前后空间，保留结构转折的细小不对称。
固定长焦观察重心缓慢偏移，近处遮挡物轻晃，短促动作结束后保留一次细小的回颤。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现夸大的五官、金属般通体高光、鲜艳霓虹背景。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Seinen Realism throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Model believable proportions in charcoal and muted olive. Let a narrow sidelight reveal crosshatched planes and tiny wet highlights.
Palette in order of outline, shadow, body, light and accent colors #111416 #343532 #777369 #D4C9B1 #A7B65B.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Compress depth with a long lens and retain slight asymmetry in structural turns.
Hold a long lens through a slow weight shift, catching a faint tremor after each abrupt movement.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Exaggerated features, metallic shine, neon scenery.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show E07
python3 scripts/studio.py reference E07 --out E07.png
python3 scripts/studio.py reference E07 --proof --out E07-proof.png
```

## E08

**珊瑚墨塑 · Coral Comic Relief** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#E08) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#E08)

<a href="../../skills/animation-styles/assets/art/E.png"><img alt="E08 · Study" src="../assets/tiles/E08.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/E.png"><img alt="E08 · Same story" src="../assets/tiles/E08-proof.webp" width="44%"/></a>

`#241A2B`  `#653956`  `#BF6276`  `#FDB568`  `#267562`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 先以结实体块建立透视，再用松紧有别的手绘墨线挑出转折。珊瑚红环境光包住紫色暗部，青绿色小面形成对照，受压处留稀疏网点和短排线，近景轮廓粗于内部结构线。 | Wrap solid three-dimensional forms in varied ink contours and sparse surface hatching. Set coral bounce light against plum and teal planes. |
| 构图 · Framing | 在珊瑚色体块边缘嵌入极细的冷色面，注意前后遮挡。 | Fit a narrow cool plane along a coral volume and preserve overlap order. |
| 动作 · Motion | 镜头绕行时保持体块透视稳定，主体迅速拧转再停稳，软质边缘带出反向弧线，排线贴面移动。 | Orbit through a quick twist as flexible edges trail in a countercurve and the ink stays anchored. |
| 编程 · Code | 以深度和法线差提取轮廓，外线三像素内线一像素，网点采样模型局部坐标，漫反射分为三档。 | Detect depth and normal breaks. Draw 3 px outer and 1 px inner strokes with local dots and three diffuse tones. |
| 避免 · Avoid | 网点随屏幕漂移、三维高光过圆、视角变化时线宽骤变 | Drifting dots, spherical highlights, popping line weights |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「珊瑚墨塑」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
先以结实体块建立透视，再用松紧有别的手绘墨线挑出转折。珊瑚红环境光包住紫色暗部，青绿色小面形成对照，受压处留稀疏网点和短排线，近景轮廓粗于内部结构线。
色板按轮廓、暗部、主色、亮部、强调色排列为 #241A2B #653956 #BF6276 #FDB568 #267562。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
在珊瑚色体块边缘嵌入极细的冷色面，注意前后遮挡。
镜头绕行时保持体块透视稳定，主体迅速拧转再停稳，软质边缘带出反向弧线，排线贴面移动。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现网点随屏幕漂移、三维高光过圆、视角变化时线宽骤变。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Coral Comic Relief throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Wrap solid three-dimensional forms in varied ink contours and sparse surface hatching. Set coral bounce light against plum and teal planes.
Palette in order of outline, shadow, body, light and accent colors #241A2B #653956 #BF6276 #FDB568 #267562.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Fit a narrow cool plane along a coral volume and preserve overlap order.
Orbit through a quick twist as flexible edges trail in a countercurve and the ink stays anchored.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Drifting dots, spherical highlights, popping line weights.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show E08
python3 scripts/studio.py reference E08 --out E08.png
python3 scripts/studio.py reference E08 --proof --out E08-proof.png
```

## E09

**钴蓝橘尘 · Cobalt Pastel** · 10 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#E09) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#E09)

<a href="../../skills/animation-styles/assets/art/E.png"><img alt="E09 · Study" src="../assets/tiles/E09.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/E.png"><img alt="E09 · Same story" src="../assets/tiles/E09-proof.webp" width="44%"/></a>

`#101536`  `#192C82`  `#2457DB`  `#FFC182`  `#F47736`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 侧锋粉彩在粗纸上擦出成束的斜向纹路，轮廓边缘微微破碎，主形仍由几块完整剪影撑起。钴蓝阴影覆盖大半画幅，橘色逆光刻出窄亮面，远景只留横向扫过的粉末痕迹。 | Use dry cobalt pastel on toothy paper, with thin orange rim light defining broad blue silhouettes. |
| 构图 · Framing | 蓝底留出未上色的孔隙，橘色粉屑沿运动反向拖开。 | Leave gaps in the cobalt ground and drag orange grains against motion. |
| 动作 · Motion | 镜头与主体并行移动，发力前停顿半拍，动作加速时粉屑向后脱落，慢慢散入深蓝底色。 | Track parallel, pause before acceleration, and shed irregular flecks of pigment into the wake as the subject gathers speed. |
| 编程 · Code | 用固定纸纹乘入笔刷透明度，沿速度反向拉出十二至三十像素的干擦痕，保留四分之一底色孔隙。 | Multiply opacity by fixed paper grain. Pull 12–30 px dry marks opposite velocity and preserve a quarter of the ground. |
| 避免 · Avoid | 笔触像数码喷雾、纸纹逐帧闪烁、橙蓝混成灰泥 | Airbrushed dust, flashing grain, muddy orange and blue |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「钴蓝橘尘」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
侧锋粉彩在粗纸上擦出成束的斜向纹路，轮廓边缘微微破碎，主形仍由几块完整剪影撑起。钴蓝阴影覆盖大半画幅，橘色逆光刻出窄亮面，远景只留横向扫过的粉末痕迹。
色板按轮廓、暗部、主色、亮部、强调色排列为 #101536 #192C82 #2457DB #FFC182 #F47736。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
蓝底留出未上色的孔隙，橘色粉屑沿运动反向拖开。
镜头与主体并行移动，发力前停顿半拍，动作加速时粉屑向后脱落，慢慢散入深蓝底色。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现笔触像数码喷雾、纸纹逐帧闪烁、橙蓝混成灰泥。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Cobalt Pastel throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Use dry cobalt pastel on toothy paper, with thin orange rim light defining broad blue silhouettes.
Palette in order of outline, shadow, body, light and accent colors #101536 #192C82 #2457DB #FFC182 #F47736.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Leave gaps in the cobalt ground and drag orange grains against motion.
Track parallel, pause before acceleration, and shed irregular flecks of pigment into the wake as the subject gathers speed.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Airbrushed dust, flashing grain, muddy orange and blue.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show E09
python3 scripts/studio.py reference E09 --out E09.png
python3 scripts/studio.py reference E09 --proof --out E09-proof.png
```

## E10

**蓝晒显影 · Cyanotype** · 10 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#E10) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#E10)

<a href="../../skills/animation-styles/assets/art/E.png"><img alt="E10 · Study" src="../assets/tiles/E10.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/E.png"><img alt="E10 · Same story" src="../assets/tiles/E10-proof.webp" width="44%"/></a>

`#051B41`  `#093A77`  `#195DA1`  `#EFF6EE`  `#7CCDE2`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 深普蓝感光纸上显出象牙白的植物负形，叶脉和细根透出冷青半影。重叠处蓝色由浅入深，纸纤维穿过柔软的曝光边缘，手刷感光液留下参差的靛蓝边界。 | Print ivory botanical silhouettes on deep Prussian-blue cyanotype paper. Fine veins and roots carry cyan half-tones. Soft exposure edges reveal paper fibers and uneven brush marks from the sensitizer. |
| 构图 · Framing | 以平视纸面的俯拍安排负形，让细纹最后显影。 | Use a square-on overhead view and let the finest veins develop last. |
| 动作 · Motion | 垂直俯看纸面，水痕从一角向外推开，蓝色随湿润前沿慢慢加深，叶脉最后显清。 | Look straight down as a wet front advances from one corner, deepening the blue and revealing the finest veins last. |
| 编程 · Code | 用多层透明度遮罩控制接触印相的深浅，以带低频扰动的距离场推进显影，纸纹固定不动。 | Layer opacity masks for contact density. Advance a slowly perturbed distance field over fixed paper grain. |
| 避免 · Avoid | 彩色花瓣、硬黑描边、发光霓虹边缘 | Colored petals, hard black outlines, neon edges |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「蓝晒显影」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
深普蓝感光纸上显出象牙白的植物负形，叶脉和细根透出冷青半影。重叠处蓝色由浅入深，纸纤维穿过柔软的曝光边缘，手刷感光液留下参差的靛蓝边界。
色板按轮廓、暗部、主色、亮部、强调色排列为 #051B41 #093A77 #195DA1 #EFF6EE #7CCDE2。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
以平视纸面的俯拍安排负形，让细纹最后显影。
垂直俯看纸面，水痕从一角向外推开，蓝色随湿润前沿慢慢加深，叶脉最后显清。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现彩色花瓣、硬黑描边、发光霓虹边缘。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Cyanotype throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Print ivory botanical silhouettes on deep Prussian-blue cyanotype paper. Fine veins and roots carry cyan half-tones. Soft exposure edges reveal paper fibers and uneven brush marks from the sensitizer.
Palette in order of outline, shadow, body, light and accent colors #051B41 #093A77 #195DA1 #EFF6EE #7CCDE2.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Use a square-on overhead view and let the finest veins develop last.
Look straight down as a wet front advances from one corner, deepening the blue and revealing the finest veins last.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Colored petals, hard black outlines, neon edges.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show E10
python3 scripts/studio.py reference E10 --out E10.png
python3 scripts/studio.py reference E10 --proof --out E10-proof.png
```

[全部画风 · Catalog](../catalog.md)
