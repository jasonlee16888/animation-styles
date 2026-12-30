# D · 夜色悬疑 · Noir & mystery

[全部画风 · Catalog](../catalog.md) · [在线选画风 · Open gallery](https://jasonlee16888.github.io/animation-styles/) · [离线画廊 · Offline gallery](https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.html) · [代码 · Code](../../skills/animation-styles/references/render.md) · [模型 · Video APIs](../../skills/animation-styles/references/providers.md)

[D01](#d01) · [D02](#d02) · [D03](#d03) · [D04](#d04) · [D05](#d05) · [D06](#d06) · [D07](#d07) · [D08](#d08) · [D09](#d09) · [D10](#d10)

左图展示画风，右图将同一个接信动作画成这套风格。色板依次是轮廓、暗部、主色、亮部和强调色。

The left image introduces the style. The right interprets one shared scene. Palette roles run from outline and shadow through body, light and accent. The drawing cadence is separate from the delivery frame rate.

Click an illustration to open its full source sheet. [Artwork terms](../../ARTWORK.md).

## D01

**绯蓝巷影 · Crimson Blue Alley** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#D01) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#D01)

<a href="../../skills/animation-styles/assets/art/D.png"><img alt="D01 · Study" src="../assets/tiles/D01.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/D.png"><img alt="D01 · Same story" src="../assets/tiles/D01-proof.webp" width="44%"/></a>

`#0A1220`  `#122C47`  `#274C70`  `#F4B675`  `#B74229`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 尖锐墨线收紧在转折和接触点，深海蓝将背景切成层层暗面。局部橙红硬光从侧后方撞上主体，只点亮窄小的折面。几条斜向透视线把目光引向幽暗纵深。 | Taut black contours carve deep blue planes in steep perspective. A narrow band of rust-red sidelight defines the edges. |
| 构图 · Framing | 让唯一一束锈红侧光斜穿深蓝色透视空间。 | Let a single rust-red sidelight cross the blue perspective diagonally. |
| 动作 · Motion | 贴近地面斜向跟进，主体越过明暗交界时短暂加速，让外缘拖曳的形状依次穿过暖光。 | Track low and diagonally, accelerating across the light boundary as trailing details pass through it in sequence. |
| 编程 · Code | 用世界坐标定义暖光带，按表面朝向切两档明度，移动对象与背景共享光带，交界只留1像素抗锯齿。 | Fix the warm stripe in world coordinates and use two orientation-dependent values with one pixel of edge smoothing. |
| 避免 · Avoid | 红蓝通道错位、满屏霓虹光晕、阴影失去层次 | RGB fringing, neon haze, crushed shadows |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「绯蓝巷影」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
尖锐墨线收紧在转折和接触点，深海蓝将背景切成层层暗面。局部橙红硬光从侧后方撞上主体，只点亮窄小的折面。几条斜向透视线把目光引向幽暗纵深。
色板按轮廓、暗部、主色、亮部、强调色排列为 #0A1220 #122C47 #274C70 #F4B675 #B74229。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
让唯一一束锈红侧光斜穿深蓝色透视空间。
贴近地面斜向跟进，主体越过明暗交界时短暂加速，让外缘拖曳的形状依次穿过暖光。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现红蓝通道错位、满屏霓虹光晕、阴影失去层次。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Crimson Blue Alley throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Taut black contours carve deep blue planes in steep perspective. A narrow band of rust-red sidelight defines the edges.
Palette in order of outline, shadow, body, light and accent colors #0A1220 #122C47 #274C70 #F4B675 #B74229.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Let a single rust-red sidelight cross the blue perspective diagonally.
Track low and diagonally, accelerating across the light boundary as trailing details pass through it in sequence.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid RGB fringing, neon haze, crushed shadows.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show D01
python3 scripts/studio.py reference D01 --out D01.png
python3 scripts/studio.py reference D01 --proof --out D01-proof.png
```

## D02

**朱砂夜行 · Vermilion Night** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#D02) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#D02)

<a href="../../skills/animation-styles/assets/art/D.png"><img alt="D02 · Study" src="../assets/tiles/D02.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/D.png"><img alt="D02 · Same story" src="../assets/tiles/D02-proof.webp" width="44%"/></a>

`#282731`  `#464047`  `#76675D`  `#F4D8AA`  `#DA4927`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 纤细的深褐勾线与大片留空共同塑造侧向剪影。夜景收在炭灰、烟褐和少量米黄之间，朱砂红集中成完整的大色形，逆光在发梢或上沿挑出一线淡金，背景透视安静收窄。 | Set one uninterrupted vermilion shape against charcoal, smoke-brown and muted cream. Use delicate contours and a gold rim only on upper edges. |
| 构图 · Framing | 让唯一一片朱红沿前进方向折叠，四周压低饱和度。 | Fold the single red shape along the path. Desaturate its surroundings. |
| 动作 · Motion | 平视侧跟，主体短暂回转时镜头稍慢一步，红色形块沿行进方向反向展开，再折回轮廓内。 | Track at eye level, briefly lag behind a turn, then let the trailing red shape fold back into the silhouette. |
| 编程 · Code | 用独立遮罩保留唯一高彩红色区，其余区域降饱和，按上缘法线选择性绘制细金边。 | Isolate the high-chroma red region and use upward normals to select thin golden edges. |
| 避免 · Avoid | 多色招牌抢焦、全轮廓发光、写实密集纹理 | Distracting signs, all-around glow, dense phototextures |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「朱砂夜行」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
纤细的深褐勾线与大片留空共同塑造侧向剪影。夜景收在炭灰、烟褐和少量米黄之间，朱砂红集中成完整的大色形，逆光在发梢或上沿挑出一线淡金，背景透视安静收窄。
色板按轮廓、暗部、主色、亮部、强调色排列为 #282731 #464047 #76675D #F4D8AA #DA4927。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
让唯一一片朱红沿前进方向折叠，四周压低饱和度。
平视侧跟，主体短暂回转时镜头稍慢一步，红色形块沿行进方向反向展开，再折回轮廓内。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现多色招牌抢焦、全轮廓发光、写实密集纹理。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Vermilion Night throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Set one uninterrupted vermilion shape against charcoal, smoke-brown and muted cream. Use delicate contours and a gold rim only on upper edges.
Palette in order of outline, shadow, body, light and accent colors #282731 #464047 #76675D #F4D8AA #DA4927.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Fold the single red shape along the path. Desaturate its surroundings.
Track at eye level, briefly lag behind a turn, then let the trailing red shape fold back into the silhouette.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Distracting signs, all-around glow, dense phototextures.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show D02
python3 scripts/studio.py reference D02 --out D02.png
python3 scripts/studio.py reference D02 --proof --out D02-proof.png
```

## D03

**夜巡青墨 · Teal Patrol** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#D03) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#D03)

<a href="../../skills/animation-styles/assets/art/D.png"><img alt="D03 · Study" src="../assets/tiles/D03.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/D.png"><img alt="D03 · Same story" src="../assets/tiles/D03-proof.webp" width="44%"/></a>

`#040608`  `#132027`  `#325561`  `#BCD7CE`  `#759E9D`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 纯黑几何暗面占据大半构图，冷青灰只铺在轮廓受光的转折处。线条到了暗部就消失，几道近景横梁般的黑形压住视野，浅青光锥划出唯一的视线通路。 | Large black polygons fill most of the frame. Sparse blue-green planes mark the edges touched by a pale cone of light. |
| 构图 · Framing | 以遮挡形成观察孔，让光先于物体进入画面。 | Peer through an occluding frame and let light lead the subject into view. |
| 动作 · Motion | 从遮挡后缓慢侧移，光锥先探出再带出主体轮廓，遇到阻挡时立刻截断，停顿后小角度回扫。 | Slide out from cover behind the searching light, cutting its beam sharply against obstacles before a short return sweep. |
| 编程 · Code | 根据遮挡多边形顶点做二维射线求交，裁切扇形光域，照亮部分只在三档青灰之间切换。 | Intersect rays with occluder vertices, clip the light fan and restrict lit regions to three blue-gray values. |
| 避免 · Avoid | 多彩光源、黑边发灰、光束穿透实体 | Multicolored lights, gray blacks, beams through solids |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「夜巡青墨」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
纯黑几何暗面占据大半构图，冷青灰只铺在轮廓受光的转折处。线条到了暗部就消失，几道近景横梁般的黑形压住视野，浅青光锥划出唯一的视线通路。
色板按轮廓、暗部、主色、亮部、强调色排列为 #040608 #132027 #325561 #BCD7CE #759E9D。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
以遮挡形成观察孔，让光先于物体进入画面。
从遮挡后缓慢侧移，光锥先探出再带出主体轮廓，遇到阻挡时立刻截断，停顿后小角度回扫。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现多彩光源、黑边发灰、光束穿透实体。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Teal Patrol throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Large black polygons fill most of the frame. Sparse blue-green planes mark the edges touched by a pale cone of light.
Palette in order of outline, shadow, body, light and accent colors #040608 #132027 #325561 #BCD7CE #759E9D.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Peer through an occluding frame and let light lead the subject into view.
Slide out from cover behind the searching light, cutting its beam sharply against obstacles before a short return sweep.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Multicolored lights, gray blacks, beams through solids.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show D03
python3 scripts/studio.py reference D03 --out D03.png
python3 scripts/studio.py reference D03 --proof --out D03-proof.png
```

## D04

**群青潮汐 · Ultramarine Tide** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#D04) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#D04)

<a href="../../skills/animation-styles/assets/art/D.png"><img alt="D04 · Study" src="../assets/tiles/D04.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/D.png"><img alt="D04 · Same story" src="../assets/tiles/D04-proof.webp" width="44%"/></a>

`#090D31`  `#161A50`  `#122E91`  `#A5CFFF`  `#9E3055`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 细靛线融入大面积高纯度群青，暗面仍看得出紫蓝层次。背光主体用一侧极窄的淡蓝边缘提亮，少许酒红打破通幅冷色，低处的断续亮线把空间拉宽。 | Fine indigo lines blend into saturated ultramarine and violet shadows. A pale blue rim and one wine-red accent define the silhouette. |
| 构图 · Framing | 地平线始终稳定，水平反光只在波峰处断续出现。 | Hold the horizon steady as horizontal reflections break at the wave crests. |
| 动作 · Motion | 镜头随缓慢起伏轻轻升降，远处水平线保持稳定，柔软部位迟半拍摆回，反光短线随波形时断时续。 | Bob gently against a steady horizon while broken reflections appear and disappear on each swell. |
| 编程 · Code | 用两条不同频率的正弦波控制近景起伏，按波峰斜率裁切反光段，锁定地平线的屏幕高度。 | Add two sine waves of different frequencies. Clip reflections by crest slope and lock horizon height. |
| 避免 · Avoid | 整体压黑、闪烁白噪点、强烈青橙对撞 | Crushed values, white noise, teal-orange contrast |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「群青潮汐」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
细靛线融入大面积高纯度群青，暗面仍看得出紫蓝层次。背光主体用一侧极窄的淡蓝边缘提亮，少许酒红打破通幅冷色，低处的断续亮线把空间拉宽。
色板按轮廓、暗部、主色、亮部、强调色排列为 #090D31 #161A50 #122E91 #A5CFFF #9E3055。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
地平线始终稳定，水平反光只在波峰处断续出现。
镜头随缓慢起伏轻轻升降，远处水平线保持稳定，柔软部位迟半拍摆回，反光短线随波形时断时续。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现整体压黑、闪烁白噪点、强烈青橙对撞。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Ultramarine Tide throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Fine indigo lines blend into saturated ultramarine and violet shadows. A pale blue rim and one wine-red accent define the silhouette.
Palette in order of outline, shadow, body, light and accent colors #090D31 #161A50 #122E91 #A5CFFF #9E3055.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Hold the horizon steady as horizontal reflections break at the wave crests.
Bob gently against a steady horizon while broken reflections appear and disappear on each swell.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Crushed values, white noise, teal-orange contrast.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show D04
python3 scripts/studio.py reference D04 --out D04.png
python3 scripts/studio.py reference D04 --proof --out D04-proof.png
```

## D05

**冷廊尽头 · Cold Corridor** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#D05) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#D05)

<a href="../../skills/animation-styles/assets/art/D.png"><img alt="D05 · Study" src="../assets/tiles/D05.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/D.png"><img alt="D05 · Same story" src="../assets/tiles/D05-proof.webp" width="44%"/></a>

`#1C2034`  `#35364B`  `#68718D`  `#C1C9DA`  `#9A647E`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 笔直的石板灰结构线汇向狭窄的消失点，重复亮格在深处迅速缩小。主体以冷紫细线、近乎无表情的简面和一阶硬影突出，日光灯偏白，局部暗莓色与冷背景拉开微弱反差。 | Repeat white lights and slate-gray panels along lines converging at a single vanishing point. Define a cool-violet cel silhouette with one hard shadow and a touch of muted berry. |
| 构图 · Framing | 用收敛的竖框压缩空间，把主体留在几何中轴附近。 | Compress the space with converging vertical frames near the subject's axis. |
| 动作 · Motion | 镜头沿中轴极慢前移，环境保持静止，仅在经过一道顶光时发生细微转向，影子随之缩短。 | Creep down the axis while a slight turn under a light shortens the shadow. |
| 编程 · Code | 按深度倒数布置重复灯格与竖框，镜头对准固定消失点，移动光区只改变主体一档明度。 | Space repeated lights and frames by inverse depth. Fix the vanishing point and change only one shade under light. |
| 避免 · Avoid | 高频灯光闪烁、夸张惊恐变形、广角鱼眼扭曲 | Rapid flicker, exaggerated terror, fisheye distortion |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「冷廊尽头」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
笔直的石板灰结构线汇向狭窄的消失点，重复亮格在深处迅速缩小。主体以冷紫细线、近乎无表情的简面和一阶硬影突出，日光灯偏白，局部暗莓色与冷背景拉开微弱反差。
色板按轮廓、暗部、主色、亮部、强调色排列为 #1C2034 #35364B #68718D #C1C9DA #9A647E。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
用收敛的竖框压缩空间，把主体留在几何中轴附近。
镜头沿中轴极慢前移，环境保持静止，仅在经过一道顶光时发生细微转向，影子随之缩短。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现高频灯光闪烁、夸张惊恐变形、广角鱼眼扭曲。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Cold Corridor throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Repeat white lights and slate-gray panels along lines converging at a single vanishing point. Define a cool-violet cel silhouette with one hard shadow and a touch of muted berry.
Palette in order of outline, shadow, body, light and accent colors #1C2034 #35364B #68718D #C1C9DA #9A647E.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Compress the space with converging vertical frames near the subject's axis.
Creep down the axis while a slight turn under a light shortens the shadow.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Rapid flicker, exaggerated terror, fisheye distortion.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show D05
python3 scripts/studio.py reference D05 --out D05.png
python3 scripts/studio.py reference D05 --proof --out D05-proof.png
```

## D06

**靛青回廊 · Indigo Vault** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#D06) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#D06)

<a href="../../skills/animation-styles/assets/art/D.png"><img alt="D06 · Study" src="../assets/tiles/D06.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/D.png"><img alt="D06 · Same story" src="../assets/tiles/D06-proof.webp" width="44%"/></a>

`#10172A`  `#202D45`  `#3B5E71`  `#B1CAD6`  `#D8CCB4`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 锋利靛蓝轮廓与粗糙干刷石纹交错，衣褶或硬面分出修长的深色楔形。冷青天光从高处窄缝斜落，银灰反光只挑亮少量边角，重叠的拱形和薄雾把空间推向深处。 | Contrast sharp indigo wedges with dry-brushed stone. Layer blue-gray haze between arches and let a narrow shaft of cold light catch a few silver edges. |
| 构图 · Framing | 让不同深度的暗色弧框嵌套，焦点从窄光中显现。 | Nest dark arches at different depths. Let a narrow shaft reveal the focal point. |
| 动作 · Motion | 从低处缓缓上仰，动作进入光束时短暂停留，悬垂部分绕支点轻摆，微尘在明暗交界浮现。 | Tilt upward, hold the gesture in the beam and let suspended details swing through visible dust. |
| 编程 · Code | 在多层拱形遮罩间加入递增的青灰雾，用窄锥形光体裁切尘粒，石纹沿局部表面定向铺排。 | Grade fog density across arched masks, clip dust inside a cone and orient texture along local surfaces. |
| 避免 · Avoid | 亮蓝霓虹描边、雾层抹平前后景、反光持续闪烁 | Neon contours, flattening fog, constant glitter |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「靛青回廊」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
锋利靛蓝轮廓与粗糙干刷石纹交错，衣褶或硬面分出修长的深色楔形。冷青天光从高处窄缝斜落，银灰反光只挑亮少量边角，重叠的拱形和薄雾把空间推向深处。
色板按轮廓、暗部、主色、亮部、强调色排列为 #10172A #202D45 #3B5E71 #B1CAD6 #D8CCB4。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
让不同深度的暗色弧框嵌套，焦点从窄光中显现。
从低处缓缓上仰，动作进入光束时短暂停留，悬垂部分绕支点轻摆，微尘在明暗交界浮现。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现亮蓝霓虹描边、雾层抹平前后景、反光持续闪烁。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Indigo Vault throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Contrast sharp indigo wedges with dry-brushed stone. Layer blue-gray haze between arches and let a narrow shaft of cold light catch a few silver edges.
Palette in order of outline, shadow, body, light and accent colors #10172A #202D45 #3B5E71 #B1CAD6 #D8CCB4.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Nest dark arches at different depths. Let a narrow shaft reveal the focal point.
Tilt upward, hold the gesture in the beam and let suspended details swing through visible dust.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Neon contours, flattening fog, constant glitter.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show D06
python3 scripts/studio.py reference D06 --out D06.png
python3 scripts/studio.py reference D06 --proof --out D06-proof.png
```

## D07

**旧夜探灯 · Old Searchlight** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#D07) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#D07)

<a href="../../skills/animation-styles/assets/art/D.png"><img alt="D07 · Study" src="../assets/tiles/D07.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/D.png"><img alt="D07 · Same story" src="../assets/tiles/D07-proof.webp" width="44%"/></a>

`#151A27`  `#313A49`  `#636A68`  `#EBE1C8`  `#D2BE95`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 外轮廓用宽窄不齐的炭黑粗笔，圆钝造型挤在偏暗的画面一侧。整片旧蓝灰压低反差，粗糙墙面只在一块米黄光斑里露出细节，光外的物件并进同一层夜色。 | Rough charcoal contours and blunt rounded forms recede into faded blue-gray haze. A soft patch of cream light reveals scuffed surfaces. |
| 构图 · Framing | 以一束柔光揭示局部，保持光斑外一层可见暗纹。 | Reveal one area with a soft beam. Retain faint texture beyond its edge. |
| 动作 · Motion | 短促跟拍后突然停住，照明区域随惯性多扫半拍再折返，让暗处的细微晃动晚一步显现。 | Track in short hesitant steps, letting the light overshoot each stop and drift back. |
| 编程 · Code | 以扇形距离场控制光斑，边缘加5%噪声，用同一遮罩调制背景纹理的可见度和色温。 | Drive the beam with a sector distance field, perturb its edge by 5% and reuse the mask for texture and temperature. |
| 避免 · Avoid | 纯黑压死暗部、均匀补光、锋利激光边缘 | Blocked blacks, flat fill, laser edges |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「旧夜探灯」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
外轮廓用宽窄不齐的炭黑粗笔，圆钝造型挤在偏暗的画面一侧。整片旧蓝灰压低反差，粗糙墙面只在一块米黄光斑里露出细节，光外的物件并进同一层夜色。
色板按轮廓、暗部、主色、亮部、强调色排列为 #151A27 #313A49 #636A68 #EBE1C8 #D2BE95。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
以一束柔光揭示局部，保持光斑外一层可见暗纹。
短促跟拍后突然停住，照明区域随惯性多扫半拍再折返，让暗处的细微晃动晚一步显现。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现纯黑压死暗部、均匀补光、锋利激光边缘。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Old Searchlight throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Rough charcoal contours and blunt rounded forms recede into faded blue-gray haze. A soft patch of cream light reveals scuffed surfaces.
Palette in order of outline, shadow, body, light and accent colors #151A27 #313A49 #636A68 #EBE1C8 #D2BE95.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Reveal one area with a soft beam. Retain faint texture beyond its edge.
Track in short hesitant steps, letting the light overshoot each stop and drift back.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Blocked blacks, flat fill, laser edges.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show D07
python3 scripts/studio.py reference D07 --out D07.png
python3 scripts/studio.py reference D07 --proof --out D07-proof.png
```

## D08

**夜铁沉墨 · Iron Noir** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#D08) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#D08)

<a href="../../skills/animation-styles/assets/art/D.png"><img alt="D08 · Study" src="../assets/tiles/D08.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/D.png"><img alt="D08 · Same story" src="../assets/tiles/D08-proof.webp" width="44%"/></a>

`#0C1019`  `#212E43`  `#73412F`  `#B88A66`  `#A33727`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 硬朗的折线划出紧凑结构，暗面用粗墨将多个小形连成一片，光侧只留几处短促的细笔。铁蓝夜色衬托低明度棕红，冷光从后侧勾出局部边缘，远景压成层叠屋脊般的低矮剪影。 | Merge shadow shapes into heavy ink masses, with iron blue scenery and restrained russet midtones. |
| 构图 · Framing | 让轮廓间歇没入暗面，孤立一条受光边。 | Lose parts of the contour in shadow and keep a single edge in light. |
| 动作 · Motion | 镜头低位跟移，先让轮廓隐入暗处，再用突然回转切入窄光，松散部分受惯性向外甩开。 | Track low through darkness, then catch a sudden turn in a sliver of sidelight as loose elements whip outward. |
| 编程 · Code | 将亮度低于零点二的色面合并为同一深墨色，边缘光同时受法线背向度和单侧光源方向限制。 | Merge values below 0.2 into one near-black. Gate rim lighting by both view angle and one light direction. |
| 避免 · Avoid | 黑位抬灰、满圈等宽轮廓光、透亮糖果色 | Lifted blacks, uniform outline light, candy colors |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「夜铁沉墨」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
硬朗的折线划出紧凑结构，暗面用粗墨将多个小形连成一片，光侧只留几处短促的细笔。铁蓝夜色衬托低明度棕红，冷光从后侧勾出局部边缘，远景压成层叠屋脊般的低矮剪影。
色板按轮廓、暗部、主色、亮部、强调色排列为 #0C1019 #212E43 #73412F #B88A66 #A33727。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
让轮廓间歇没入暗面，孤立一条受光边。
镜头低位跟移，先让轮廓隐入暗处，再用突然回转切入窄光，松散部分受惯性向外甩开。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现黑位抬灰、满圈等宽轮廓光、透亮糖果色。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Iron Noir throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Merge shadow shapes into heavy ink masses, with iron blue scenery and restrained russet midtones.
Palette in order of outline, shadow, body, light and accent colors #0C1019 #212E43 #73412F #B88A66 #A33727.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Lose parts of the contour in shadow and keep a single edge in light.
Track low through darkness, then catch a sudden turn in a sliver of sidelight as loose elements whip outward.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Lifted blacks, uniform outline light, candy colors.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show D08
python3 scripts/studio.py reference D08 --out D08.png
python3 scripts/studio.py reference D08 --proof --out D08-proof.png
```

## D09

**哥特恐怖 · Gothic Horror** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#D09) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#D09)

<a href="../../skills/animation-styles/assets/art/D.png"><img alt="D09 · Study" src="../assets/tiles/D09.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/D.png"><img alt="D09 · Same story" src="../assets/tiles/D09-proof.webp" width="44%"/></a>

`#080A18`  `#151939`  `#1D3492`  `#94B8F3`  `#741932`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 锋利的蓝黑笔线将轮廓拉长，密集碎笔刻出古旧石材与层叠尖拱。深蓝夜光从高处割出银白亮边，大片近黑剪影间只露少量暗酒红，垂直线汇向高处。 | Razor-sharp blue-black strokes accentuate eroded pointed arches. Cold silver rims and restrained burgundy break deep shadow. |
| 构图 · Framing | 用高耸的三角负形把视线带到极窄的冷光处。 | Lead the eye through tall pointed gaps to a sliver of cold light. |
| 动作 · Motion | 镜头从下方向上缓推，强风分段卷起长形边缘，短暂静止后让一道影子从高处越过光源。 | Push up from below as long edges whip in gusts, pause, then dim beneath a passing shadow. |
| 编程 · Code | 沿尖拱路径分布断裂墨线，用三层噪声表现剥蚀，法线与视线接近垂直时添加银蓝窄边。 | Break contours along pointed arches. Layer three erosion frequencies and apply silver-blue rims at grazing angles. |
| 避免 · Avoid | 明亮粉紫霓虹、均匀正面照明、平滑无纹理墙面 | Pink neon, frontal fill, smooth walls |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「哥特恐怖」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
锋利的蓝黑笔线将轮廓拉长，密集碎笔刻出古旧石材与层叠尖拱。深蓝夜光从高处割出银白亮边，大片近黑剪影间只露少量暗酒红，垂直线汇向高处。
色板按轮廓、暗部、主色、亮部、强调色排列为 #080A18 #151939 #1D3492 #94B8F3 #741932。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
用高耸的三角负形把视线带到极窄的冷光处。
镜头从下方向上缓推，强风分段卷起长形边缘，短暂静止后让一道影子从高处越过光源。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现明亮粉紫霓虹、均匀正面照明、平滑无纹理墙面。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Gothic Horror throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Razor-sharp blue-black strokes accentuate eroded pointed arches. Cold silver rims and restrained burgundy break deep shadow.
Palette in order of outline, shadow, body, light and accent colors #080A18 #151939 #1D3492 #94B8F3 #741932.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Lead the eye through tall pointed gaps to a sliver of cold light.
Push up from below as long edges whip in gusts, pause, then dim beneath a passing shadow.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Pink neon, frontal fill, smooth walls.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show D09
python3 scripts/studio.py reference D09 --out D09.png
python3 scripts/studio.py reference D09 --proof --out D09-proof.png
```

## D10

**烟灰墨城 · Soot-Wash City** · 10 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#D10) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#D10)

<a href="../../skills/animation-styles/assets/art/D.png"><img alt="D10 · Study" src="../assets/tiles/D10.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/D.png"><img alt="D10 · Same story" src="../assets/tiles/D10-proof.webp" width="44%"/></a>

`#111110`  `#393432`  `#796C61`  `#F7F6F2`  `#BCA58E`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 用大片干脆黑墨概括背光面，折角轮廓里铺一遍带暖棕的灰色水洗。天空接近纸白，细直线勾出的建筑透视切入留白，地面以断续竖笔拖出潮湿反光。 | Cut heavy black silhouettes into a paper-white skyline. Warm gray washes fill angular folds and broken vertical strokes suggest wet pavement. |
| 构图 · Framing | 前景保留一块完全不透光的形状，与远处纸白呼应。 | Balance an opaque black foreground mass against a distant paper-white gap. |
| 动作 · Motion | 从低机位沿透视线慢慢靠近，前景黑影偶尔擦过画面。停下时松动边缘仍被横风吹起。 | Creep forward from below as dark foreground shapes pass and a crosswind catches loose edges. |
| 编程 · Code | 将亮度分成黑、灰洗、纸白三档，中间档用分形噪声调节墨量，反射沿竖轴分段采样。 | Group tones into black, wash and paper. Modulate only the wash with fractal noise and segment vertical reflections. |
| 避免 · Avoid | 全灰无黑白、彩色霓虹、均匀铅笔涂抹 | All-gray values, colorful neon, uniform scribbles |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「烟灰墨城」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
用大片干脆黑墨概括背光面，折角轮廓里铺一遍带暖棕的灰色水洗。天空接近纸白，细直线勾出的建筑透视切入留白，地面以断续竖笔拖出潮湿反光。
色板按轮廓、暗部、主色、亮部、强调色排列为 #111110 #393432 #796C61 #F7F6F2 #BCA58E。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
前景保留一块完全不透光的形状，与远处纸白呼应。
从低机位沿透视线慢慢靠近，前景黑影偶尔擦过画面。停下时松动边缘仍被横风吹起。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现全灰无黑白、彩色霓虹、均匀铅笔涂抹。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Soot-Wash City throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Cut heavy black silhouettes into a paper-white skyline. Warm gray washes fill angular folds and broken vertical strokes suggest wet pavement.
Palette in order of outline, shadow, body, light and accent colors #111110 #393432 #796C61 #F7F6F2 #BCA58E.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Balance an opaque black foreground mass against a distant paper-white gap.
Creep forward from below as dark foreground shapes pass and a crosswind catches loose edges.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid All-gray values, colorful neon, uniform scribbles.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show D10
python3 scripts/studio.py reference D10 --out D10.png
python3 scripts/studio.py reference D10 --proof --out D10-proof.png
```

[全部画风 · Catalog](../catalog.md)
