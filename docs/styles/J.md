# J · 光色氛围 · Light & color

[全部画风 · Catalog](../catalog.md) · [在线选画风 · Open gallery](https://jasonlee16888.github.io/animation-styles/) · [离线画廊 · Offline gallery](https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.html) · [代码 · Code](../../skills/animation-styles/references/render.md) · [模型 · Video APIs](../../skills/animation-styles/references/providers.md)

[J01](#j01) · [J02](#j02) · [J03](#j03) · [J04](#j04) · [J05](#j05) · [J06](#j06) · [J07](#j07) · [J08](#j08) · [J09](#j09) · [J10](#j10)

左图展示画风，右图将同一个接信动作画成这套风格。色板依次是轮廓、暗部、主色、亮部和强调色。

The left image introduces the style. The right interprets one shared scene. Palette roles run from outline and shadow through body, light and accent. The drawing cadence is separate from the delivery frame rate.

Click an illustration to open its full source sheet. [Artwork terms](../../ARTWORK.md).

## J01

**苔雨微灯 · Moss and Lamplight** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#J01) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#J01)

<a href="../../skills/animation-styles/assets/art/J.png"><img alt="J01 · Study" src="../assets/tiles/J01.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/J.png"><img alt="J01 · Same story" src="../assets/tiles/J01-proof.webp" width="44%"/></a>

`#242D26`  `#47523D`  `#788052`  `#D5C996`  `#F2AC4A`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 主体以低反差的深茶线和两档橄榄绿塑形，背景用层叠的短笔画出湿润表面。灰绿深处藏一处琥珀色亮点，在近处断续倒映，远景被细密透明的雨幕压淡。 | Tea brown lines and two olive shadow levels sit against damp, stippled greenery. A single amber glow breaks across wet surfaces. |
| 构图 · Framing | 把一盏暖灯的倒影切成数段，细雨只在亮处清晰。 | Break one warm reflection into small segments. Reveal rain clearly only in lit areas. |
| 动作 · Motion | 固定视点，雨丝在近处稍快，细小涟漪依次切断倒影。主体缓慢移动时带落几滴积水。 | Hold the camera still as staggered raindrops interrupt reflections and collected water slips from moving edges. |
| 编程 · Code | 把反射层垂直翻转并做1至3像素横向扰动，随机生成衰减圆环遮断高光，雨丝分三档速度。 | Flip the reflected layer vertically, displace it 1–3 px sideways and interrupt glints with fading rings under three rain speeds. |
| 避免 · Avoid | 青蓝滤镜、镜面地坪、暴雨白幕 | Cyan filter, mirror floor, white rain curtain |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「苔雨微灯」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
主体以低反差的深茶线和两档橄榄绿塑形，背景用层叠的短笔画出湿润表面。灰绿深处藏一处琥珀色亮点，在近处断续倒映，远景被细密透明的雨幕压淡。
色板按轮廓、暗部、主色、亮部、强调色排列为 #242D26 #47523D #788052 #D5C996 #F2AC4A。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
把一盏暖灯的倒影切成数段，细雨只在亮处清晰。
固定视点，雨丝在近处稍快，细小涟漪依次切断倒影。主体缓慢移动时带落几滴积水。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现青蓝滤镜、镜面地坪、暴雨白幕。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Moss and Lamplight throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Tea brown lines and two olive shadow levels sit against damp, stippled greenery. A single amber glow breaks across wet surfaces.
Palette in order of outline, shadow, body, light and accent colors #242D26 #47523D #788052 #D5C996 #F2AC4A.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Break one warm reflection into small segments. Reveal rain clearly only in lit areas.
Hold the camera still as staggered raindrops interrupt reflections and collected water slips from moving edges.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Cyan filter, mirror floor, white rain curtain.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show J01
python3 scripts/studio.py reference J01 --out J01.png
python3 scripts/studio.py reference J01 --proof --out J01-proof.png
```

## J02

**奶霜浅碧 · Cream and Seafoam** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#J02) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#J02)

<a href="../../skills/animation-styles/assets/art/J.png"><img alt="J02 · Study" src="../assets/tiles/J02.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/J.png"><img alt="J02 · Same story" src="../assets/tiles/J02-proof.webp" width="44%"/></a>

`#5C4D47`  `#927A6F`  `#94B8AE`  `#FFE4CB`  `#D99682`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 用淡赭细线描出柔和圆弧，阴影混入少量粉灰，奶油色天光照在粉质的浅松石绿上。纹理像干纸吸收的薄颜料，远景逐渐融进杏色空气，近处仍有纤细边缘。 | Pale sepia curves soften into chalky turquoise and cream daylight. Thin pigment reveals the paper fibers against an apricot haze in the distance. |
| 构图 · Framing | 用中间调分开浅碧和杏白，距离越远边界越轻。 | Separate seafoam and cream with a midtone. Soften boundaries with distance. |
| 动作 · Motion | 视点沿弧线缓慢滑行，细小物件先轻颤再随风移动，远处成片的光纹以更慢的速度展开。 | Glide in a gentle arc, following tiny tremors that grow into a broader ripple of light. |
| 编程 · Code | 按景深将颜色缓慢混向杏白，保留近处细线。叠加透明度约6%的固定纤维纹，分两档驱动微风。 | Tint toward warm cream by depth. Add 6% fixed fiber grain and two levels of breeze motion. |
| 避免 · Avoid | 糖果高饱和、纯白过曝、重黑外框 | Candy saturation, white clipping, black borders |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「奶霜浅碧」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
用淡赭细线描出柔和圆弧，阴影混入少量粉灰，奶油色天光照在粉质的浅松石绿上。纹理像干纸吸收的薄颜料，远景逐渐融进杏色空气，近处仍有纤细边缘。
色板按轮廓、暗部、主色、亮部、强调色排列为 #5C4D47 #927A6F #94B8AE #FFE4CB #D99682。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
用中间调分开浅碧和杏白，距离越远边界越轻。
视点沿弧线缓慢滑行，细小物件先轻颤再随风移动，远处成片的光纹以更慢的速度展开。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现糖果高饱和、纯白过曝、重黑外框。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Cream and Seafoam throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Pale sepia curves soften into chalky turquoise and cream daylight. Thin pigment reveals the paper fibers against an apricot haze in the distance.
Palette in order of outline, shadow, body, light and accent colors #5C4D47 #927A6F #94B8AE #FFE4CB #D99682.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Separate seafoam and cream with a midtone. Soften boundaries with distance.
Glide in a gentle arc, following tiny tremors that grow into a broader ripple of light.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Candy saturation, white clipping, black borders.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show J02
python3 scripts/studio.py reference J02 --out J02.png
python3 scripts/studio.py reference J02 --proof --out J02-proof.png
```

## J03

**柠光留白 · Lemon Daylight** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#J03) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#J03)

<a href="../../skills/animation-styles/assets/art/J.png"><img alt="J03 · Study" src="../assets/tiles/J03.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/J.png"><img alt="J03 · Same story" src="../assets/tiles/J03-proof.webp" width="44%"/></a>

`#593B2D`  `#965A39`  `#C36840`  `#FFF0CE`  `#EDBD36`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 赭色细线贴合松弛的圆角造型，明亮浅蓝与米黄平铺成开阔背景。大范围柔光几乎消除投影，仅接触处留淡淡的暖灰，空白处让一小点柠檬黄引导视线。 | Warm fine contours and softly rounded fills rest against airy pale blue and cream. Diffuse daylight leaves only a faint contact shadow. |
| 构图 · Framing | 保留大块浅背景，唯一的黄色重音跨过空白。 | Leave a pale open field for a single yellow accent to cross. |
| 动作 · Motion | 机位平稳，让视觉重音沿抛物线短暂离开主体，在最高处减速，落回接触点时伴随一次柔和缓冲。 | Keep the frame steady while a lemon accent arcs upward, slows and lands with a soft yielding motion. |
| 编程 · Code | 取消方向性投影，接触处绘制8%透明度暖灰椭圆，用重力公式采样黄色重音的升降轨迹。 | Disable directional shadows. Draw an 8% warm-gray contact ellipse and use gravity for the yellow accent's path. |
| 避免 · Avoid | 锐利地面影子、耀斑泛白、脏灰暗角 | Hard shadows, blown flare, dirty vignette |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「柠光留白」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
赭色细线贴合松弛的圆角造型，明亮浅蓝与米黄平铺成开阔背景。大范围柔光几乎消除投影，仅接触处留淡淡的暖灰，空白处让一小点柠檬黄引导视线。
色板按轮廓、暗部、主色、亮部、强调色排列为 #593B2D #965A39 #C36840 #FFF0CE #EDBD36。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
保留大块浅背景，唯一的黄色重音跨过空白。
机位平稳，让视觉重音沿抛物线短暂离开主体，在最高处减速，落回接触点时伴随一次柔和缓冲。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现锐利地面影子、耀斑泛白、脏灰暗角。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Lemon Daylight throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Warm fine contours and softly rounded fills rest against airy pale blue and cream. Diffuse daylight leaves only a faint contact shadow.
Palette in order of outline, shadow, body, light and accent colors #593B2D #965A39 #C36840 #FFF0CE #EDBD36.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Leave a pale open field for a single yellow accent to cross.
Keep the frame steady while a lemon accent arcs upward, slows and lands with a soft yielding motion.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Hard shadows, blown flare, dirty vignette.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show J03
python3 scripts/studio.py reference J03 --out J03.png
python3 scripts/studio.py reference J03 --proof --out J03-proof.png
```

## J04

**蜜铜余晖 · Honey Afterglow** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#J04) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#J04)

<a href="../../skills/animation-styles/assets/art/J.png"><img alt="J04 · Study" src="../assets/tiles/J04.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/J.png"><img alt="J04 · Same story" src="../assets/tiles/J04-proof.webp" width="44%"/></a>

`#512B25`  `#8F4323`  `#D7882F`  `#FFE194`  `#EF5321`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 柔韧的褐色轮廓承托圆润形体，赭黄底上密铺橘红碎笔。低角度金光沿边缘积成亮线，地面被交错的长影分割。远处压缩成层层暖色横带，近景笔触清晰可辨。 | Supple brown contours sit among broken vermilion marks and honey ochre bands. Low sunlight draws thin gold rims and long dappled shadows. |
| 构图 · Framing | 侧光隔着近景缝隙落在曲面上，用长影提示深度。 | Filter sidelight through gaps onto curved surfaces. Use long shadows for depth. |
| 动作 · Motion | 镜头平稳前行，前景从边角轻扫而过。斑驳的亮点顺着表面移动，零星薄片在风中翻面下落。 | Advance steadily as patches of light slide over surfaces and thin flecks tumble past. |
| 编程 · Code | 以分层噪声阈值生成疏密不一的光斑，沿地面斜向拉长3倍，亮边取侧光方向的轮廓差集。 | Threshold layered noise into light patches, stretch them threefold along the ground and subtract offset silhouettes for rims. |
| 避免 · Avoid | 均匀橙色蒙版、正午短影、过度镜头炫光 | Orange veil, short noon shadows, excessive flare |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「蜜铜余晖」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
柔韧的褐色轮廓承托圆润形体，赭黄底上密铺橘红碎笔。低角度金光沿边缘积成亮线，地面被交错的长影分割。远处压缩成层层暖色横带，近景笔触清晰可辨。
色板按轮廓、暗部、主色、亮部、强调色排列为 #512B25 #8F4323 #D7882F #FFE194 #EF5321。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
侧光隔着近景缝隙落在曲面上，用长影提示深度。
镜头平稳前行，前景从边角轻扫而过。斑驳的亮点顺着表面移动，零星薄片在风中翻面下落。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现均匀橙色蒙版、正午短影、过度镜头炫光。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Honey Afterglow throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Supple brown contours sit among broken vermilion marks and honey ochre bands. Low sunlight draws thin gold rims and long dappled shadows.
Palette in order of outline, shadow, body, light and accent colors #512B25 #8F4323 #D7882F #FFE194 #EF5321.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Filter sidelight through gaps onto curved surfaces. Use long shadows for depth.
Advance steadily as patches of light slide over surfaces and thin flecks tumble past.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Orange veil, short noon shadows, excessive flare.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show J04
python3 scripts/studio.py reference J04 --out J04.png
python3 scripts/studio.py reference J04 --proof --out J04-proof.png
```

## J05

**暮紫长影 · Violet Shadows** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#J05) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#J05)

<a href="../../skills/animation-styles/assets/art/J.png"><img alt="J05 · Study" src="../assets/tiles/J05.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/J.png"><img alt="J05 · Same story" src="../assets/tiles/J05-proof.webp" width="44%"/></a>

`#392335`  `#754255`  `#AD6879`  `#F3B8AB`  `#FFD093`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 棕紫细线在轮廓转角处自然加重，背光面铺暗莓红，脸部或主体迎光一侧留出桃金色细边。粉紫天幕下，水平延伸的远景带着薄薄的干笔划痕，投影拉得很长。 | Plum ink thickens at corners against a dusty pink horizon. Long berry shadows break into dry strokes, edged with peach gold. |
| 构图 · Framing | 把侧向长影和主体同时收入画面，让紫色暗面保持层次。 | Frame the long side shadow with its source. Keep several values within violet shade. |
| 动作 · Motion | 镜头与主体保持平行，慢慢靠近。持续的侧风先拂动轻薄边缘，再推动较重的附属物，投影同步横移。 | Ease closer in profile as a crosswind lifts the lightest details first and heavier ones follow. |
| 编程 · Code | 用偏移轮廓差集做2像素暖色亮边，地面投影沿光线拉伸到物高的2.5倍，叠稀疏横向枯笔。 | Subtract offset contours for a 2 px warm edge. Stretch shadows to 2.5 times subject height and add sparse horizontal dry strokes. |
| 避免 · Avoid | 正午顶光、纯黑阴影、荧光粉雾 | Noon light, pure black shade, fluorescent mist |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「暮紫长影」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
棕紫细线在轮廓转角处自然加重，背光面铺暗莓红，脸部或主体迎光一侧留出桃金色细边。粉紫天幕下，水平延伸的远景带着薄薄的干笔划痕，投影拉得很长。
色板按轮廓、暗部、主色、亮部、强调色排列为 #392335 #754255 #AD6879 #F3B8AB #FFD093。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
把侧向长影和主体同时收入画面，让紫色暗面保持层次。
镜头与主体保持平行，慢慢靠近。持续的侧风先拂动轻薄边缘，再推动较重的附属物，投影同步横移。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现正午顶光、纯黑阴影、荧光粉雾。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Violet Shadows throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Plum ink thickens at corners against a dusty pink horizon. Long berry shadows break into dry strokes, edged with peach gold.
Palette in order of outline, shadow, body, light and accent colors #392335 #754255 #AD6879 #F3B8AB #FFD093.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Frame the long side shadow with its source. Keep several values within violet shade.
Ease closer in profile as a crosswind lifts the lightest details first and heavier ones follow.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Noon light, pure black shade, fluorescent mist.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show J05
python3 scripts/studio.py reference J05 --out J05.png
python3 scripts/studio.py reference J05 --proof --out J05-proof.png
```

## J06

**霜光序曲 · Frost Overture** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#J06) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#J06)

<a href="../../skills/animation-styles/assets/art/J.png"><img alt="J06 · Study" src="../assets/tiles/J06.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/J.png"><img alt="J06 · Same story" src="../assets/tiles/J06-proof.webp" width="44%"/></a>

`#161A3D`  `#343966`  `#5A74AB`  `#E3F4FE`  `#8BDFFC`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 用深靛钢笔线勾出修长剪影，褶皱切成利落的三角暗面。一束冰蓝侧光穿过有笔触的薄雾，扫亮近处的边缘。远处弧形结构隐入蓝灰，留下大块安静的暗场。 | Elongated ink silhouettes stand out against a painterly indigo background. A diagonal shaft of ice blue catches crisp folded shadows. |
| 构图 · Framing | 用一道斜光划分舞台，让动作顶点停留在光束中。 | Split the stage with a diagonal beam. Place the apex inside the shaft. |
| 动作 · Motion | 镜头沿光束缓缓升高，主体在最高点稍停，飘动物先越过重心再轻轻回落，尘粒逆光可见。 | Crane upward into that light, holding the apex as loose edges settle and motes drift through the beam. |
| 编程 · Code | 用梯形遮罩叠加两层低频噪声，光束边缘羽化画宽的3%，交叠处加一条窄冷色轮廓光。 | Layer two slow noise fields inside a trapezoid. Feather by 3% of image width and add a narrow cool rim at overlaps. |
| 避免 · Avoid | 全场泛白、多色舞台灯、油亮塑胶反光 | White washout, mixed stage colors, oily glare |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「霜光序曲」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
用深靛钢笔线勾出修长剪影，褶皱切成利落的三角暗面。一束冰蓝侧光穿过有笔触的薄雾，扫亮近处的边缘。远处弧形结构隐入蓝灰，留下大块安静的暗场。
色板按轮廓、暗部、主色、亮部、强调色排列为 #161A3D #343966 #5A74AB #E3F4FE #8BDFFC。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
用一道斜光划分舞台，让动作顶点停留在光束中。
镜头沿光束缓缓升高，主体在最高点稍停，飘动物先越过重心再轻轻回落，尘粒逆光可见。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现全场泛白、多色舞台灯、油亮塑胶反光。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Frost Overture throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Elongated ink silhouettes stand out against a painterly indigo background. A diagonal shaft of ice blue catches crisp folded shadows.
Palette in order of outline, shadow, body, light and accent colors #161A3D #343966 #5A74AB #E3F4FE #8BDFFC.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Split the stage with a diagonal beam. Place the apex inside the shaft.
Crane upward into that light, holding the apex as loose edges settle and motes drift through the beam.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid White washout, mixed stage colors, oily glare.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show J06
python3 scripts/studio.py reference J06 --out J06.png
python3 scripts/studio.py reference J06 --proof --out J06-proof.png
```

## J07

**流火描金 · Ember Gold** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#J07) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#J07)

<a href="../../skills/animation-styles/assets/art/J.png"><img alt="J07 · Study" src="../assets/tiles/J07.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/J.png"><img alt="J07 · Same story" src="../assets/tiles/J07-proof.webp" width="44%"/></a>

`#150C1B`  `#452138`  `#BB4632`  `#FFF2BC`  `#FF881B`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 以细密深色线条收拢稳定的主体，外围生长出疏密相间的发光曲线。橘红光带内芯近白，边缘渐沉为紫褐，面向光源的轮廓染上金色反光，背光处保留整块深暗剪影。 | Draw a crisp dark subject surrounded by curling amber filaments with near-white cores. Set gold reflections against deep plum shadows. |
| 构图 · Framing | 亮芯绕过受光侧，火星散开后仍看得清主体外形。 | Wrap the lit side with a bright core. Keep the silhouette legible as sparks disperse. |
| 动作 · Motion | 镜头轻推，光带贴着形体卷起，细小余烬脱离主流后先上浮再熄灭，反光随距离衰减。 | Push in slowly as embers peel away, rise at different speeds and fade into plum shadows. |
| 编程 · Code | 沿曲线分别绘制一层实心亮芯和两层加色光晕，模糊半径取六与二十像素，粒子寿命随机分布。 | Draw a solid spline core and two additive halos with 6 and 20 px blur. Vary ember lifetimes independently. |
| 避免 · Avoid | 白光抹平轮廓、粒子齐速飞散、受光面与光源脱节 | Clipped outlines, identical particles, detached lighting |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「流火描金」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
以细密深色线条收拢稳定的主体，外围生长出疏密相间的发光曲线。橘红光带内芯近白，边缘渐沉为紫褐，面向光源的轮廓染上金色反光，背光处保留整块深暗剪影。
色板按轮廓、暗部、主色、亮部、强调色排列为 #150C1B #452138 #BB4632 #FFF2BC #FF881B。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
亮芯绕过受光侧，火星散开后仍看得清主体外形。
镜头轻推，光带贴着形体卷起，细小余烬脱离主流后先上浮再熄灭，反光随距离衰减。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现白光抹平轮廓、粒子齐速飞散、受光面与光源脱节。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Ember Gold throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Draw a crisp dark subject surrounded by curling amber filaments with near-white cores. Set gold reflections against deep plum shadows.
Palette in order of outline, shadow, body, light and accent colors #150C1B #452138 #BB4632 #FFF2BC #FF881B.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Wrap the lit side with a bright core. Keep the silhouette legible as sparks disperse.
Push in slowly as embers peel away, rise at different speeds and fade into plum shadows.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Clipped outlines, identical particles, detached lighting.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show J07
python3 scripts/studio.py reference J07 --out J07.png
python3 scripts/studio.py reference J07 --proof --out J07-proof.png
```

## J08

**烛火木厅 · Candlelit Timber** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#J08) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#J08)

<a href="../../skills/animation-styles/assets/art/J.png"><img alt="J08 · Study" src="../assets/tiles/J08.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/J.png"><img alt="J08 · Same story" src="../assets/tiles/J08-proof.webp" width="44%"/></a>

`#291B17`  `#563121`  `#A9532B`  `#FFCB79`  `#FF8C25`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 赭色细线围住宽松轮廓与折角，木褐梁柱在画面里层层遮挡。单一火光把受光面切成蜜橙、陶红和深棕三阶，黄白色只留在火芯与最近的边缘，粗木细节隐入后方暗处。 | Outline angular folds and overlapping timber planes in ochre. Use three bands of cel shading in honey, terracotta and dark brown under a single yellow-white flame. |
| 构图 · Framing | 画面只设一处暖光中心，让相邻木褐色面接住投影。 | Set a single warm center and catch its shadow on neighboring brown planes. |
| 动作 · Motion | 镜头贴近光源缓慢探入，火苗随行进偏向一侧，近墙投影向反方向拉长，停步后火苗才回正。 | Follow the light inward as it leans, lengthens nearby shadows and steadies after the motion stops. |
| 编程 · Code | 以光源距离和朝向划分三档明暗，火芯叠加两种低频扰动，遮挡边界由点光源向外投射。 | Quantize in three bands by distance and orientation. Layer two slow perturbations in the flame and extrude occluders from the point source. |
| 避免 · Avoid | 多方向白光、规律正弦闪烁、全画面橙色泛光 | Mixed white lights, regular flicker, global orange bloom |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「烛火木厅」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
赭色细线围住宽松轮廓与折角，木褐梁柱在画面里层层遮挡。单一火光把受光面切成蜜橙、陶红和深棕三阶，黄白色只留在火芯与最近的边缘，粗木细节隐入后方暗处。
色板按轮廓、暗部、主色、亮部、强调色排列为 #291B17 #563121 #A9532B #FFCB79 #FF8C25。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
画面只设一处暖光中心，让相邻木褐色面接住投影。
镜头贴近光源缓慢探入，火苗随行进偏向一侧，近墙投影向反方向拉长，停步后火苗才回正。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现多方向白光、规律正弦闪烁、全画面橙色泛光。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Candlelit Timber throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Outline angular folds and overlapping timber planes in ochre. Use three bands of cel shading in honey, terracotta and dark brown under a single yellow-white flame.
Palette in order of outline, shadow, body, light and accent colors #291B17 #563121 #A9532B #FFCB79 #FF8C25.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Set a single warm center and catch its shadow on neighboring brown planes.
Follow the light inward as it leans, lengthens nearby shadows and steadies after the motion stops.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Mixed white lights, regular flicker, global orange bloom.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show J08
python3 scripts/studio.py reference J08 --out J08.png
python3 scripts/studio.py reference J08 --proof --out J08-proof.png
```

## J09

**棱镜水光 · Prismatic Water** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#J09) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#J09)

<a href="../../skills/animation-styles/assets/art/J.png"><img alt="J09 · Study" src="../assets/tiles/J09.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/J.png"><img alt="J09 · Same story" src="../assets/tiles/J09-proof.webp" width="44%"/></a>

`#092E4A`  `#0F6684`  `#2ECACB`  `#E5FFF8`  `#B79DFA`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 青蓝水体中，细窄的不规则焦散光网落在池底与主体曲面上。高亮交界只晕出一点粉紫虹边，深处轮廓融进蓝绿渐层，近处折射让直线轻微弯曲，保留透亮的白色光芯。 | Project fine, irregular caustic patterns onto a pool floor and curved surfaces in clear turquoise water. Bright ridges have white cores and faint lilac fringes. Distant contours soften into deep blue-green layers. |
| 构图 · Framing | 用焦散光纹标出水下曲面转折，彩边只留在细窄亮处。 | Trace underwater curvature with caustics. Confine spectral edges to slender highlights. |
| 动作 · Motion | 镜头在水下匀速前行，波面起伏牵动池底光网聚拢又分开，悬浮微粒随水流缓慢偏转。 | Glide underwater as ripples focus and separate the light patterns. Suspended specks drift with the current into soft blue-green depths. |
| 编程 · Code | 用叠加波面法线折射光线，在接收面累计光线密度，只在高亮边缘给色通道亚像素偏移。 | Refract through combined wave normals and accumulate ray density at receivers. Apply subpixel color offsets only to bright edges. |
| 避免 · Avoid | 整幅色差重影、焦散脱离接收表面、白光铺满暗部 | Full-frame fringing, floating caustics, filled shadows |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「棱镜水光」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
青蓝水体中，细窄的不规则焦散光网落在池底与主体曲面上。高亮交界只晕出一点粉紫虹边，深处轮廓融进蓝绿渐层，近处折射让直线轻微弯曲，保留透亮的白色光芯。
色板按轮廓、暗部、主色、亮部、强调色排列为 #092E4A #0F6684 #2ECACB #E5FFF8 #B79DFA。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
用焦散光纹标出水下曲面转折，彩边只留在细窄亮处。
镜头在水下匀速前行，波面起伏牵动池底光网聚拢又分开，悬浮微粒随水流缓慢偏转。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现整幅色差重影、焦散脱离接收表面、白光铺满暗部。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Prismatic Water throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Project fine, irregular caustic patterns onto a pool floor and curved surfaces in clear turquoise water. Bright ridges have white cores and faint lilac fringes. Distant contours soften into deep blue-green layers.
Palette in order of outline, shadow, body, light and accent colors #092E4A #0F6684 #2ECACB #E5FFF8 #B79DFA.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Trace underwater curvature with caustics. Confine spectral edges to slender highlights.
Glide underwater as ripples focus and separate the light patterns. Suspended specks drift with the current into soft blue-green depths.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Full-frame fringing, floating caustics, filled shadows.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show J09
python3 scripts/studio.py reference J09 --out J09.png
python3 scripts/studio.py reference J09 --proof --out J09-proof.png
```

## J10

**极光长夜 · Aurora Night** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#J10) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#J10)

<a href="../../skills/animation-styles/assets/art/J.png"><img alt="J10 · Study" src="../assets/tiles/J10.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/J.png"><img alt="J10 · Same story" src="../assets/tiles/J10-proof.webp" width="44%"/></a>

`#090D26`  `#211D50`  `#484582`  `#D6F4FF`  `#59F4B0`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 近黑的地平轮廓压在画幅下缘，紫罗兰与靛蓝叠出漫长夜空。翠绿极光像半透明帷幕，底缘亮而薄，向上分解为柔软细丝，疏星透过光层，地表只映一层淡青冷光。 | Set a low, nearly black horizon beneath an indigo and violet sky. Translucent emerald auroras have a narrow luminous base and feathery upper filaments. Sparse stars show through, with faint cyan reflections below. |
| 构图 · Framing | 天空保留三分之二，近黑地景只接一点淡绿反光。 | Reserve two thirds for the sky with a trace of green reflected in dark ground. |
| 动作 · Motion | 固定远景让极光褶皱缓慢横移，细丝从下往上渐隐，地表反光随天幕明暗柔和起伏。 | Hold a wide view while the folds travel slowly sideways, upper filaments fade and faint cyan reflections echo the light below. |
| 编程 · Code | 沿样条曲线挤出多层半透明光带，纵向噪声拉成长丝，上缘指数淡出，地表同步低强度反光。 | Extrude translucent spline ribbons. Stretch noise vertically, fade the top exponentially and echo the light faintly on the ground. |
| 避免 · Avoid | 整屏绿色染色、星点高速划动、光幕硬边闪烁 | Green wash, racing stars, flashing hard edges |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「极光长夜」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
近黑的地平轮廓压在画幅下缘，紫罗兰与靛蓝叠出漫长夜空。翠绿极光像半透明帷幕，底缘亮而薄，向上分解为柔软细丝，疏星透过光层，地表只映一层淡青冷光。
色板按轮廓、暗部、主色、亮部、强调色排列为 #090D26 #211D50 #484582 #D6F4FF #59F4B0。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
天空保留三分之二，近黑地景只接一点淡绿反光。
固定远景让极光褶皱缓慢横移，细丝从下往上渐隐，地表反光随天幕明暗柔和起伏。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现整屏绿色染色、星点高速划动、光幕硬边闪烁。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Aurora Night throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Set a low, nearly black horizon beneath an indigo and violet sky. Translucent emerald auroras have a narrow luminous base and feathery upper filaments. Sparse stars show through, with faint cyan reflections below.
Palette in order of outline, shadow, body, light and accent colors #090D26 #211D50 #484582 #D6F4FF #59F4B0.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Reserve two thirds for the sky with a trace of green reflected in dark ground.
Hold a wide view while the folds travel slowly sideways, upper filaments fade and faint cyan reflections echo the light below.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Green wash, racing stars, flashing hard edges.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show J10
python3 scripts/studio.py reference J10 --out J10.png
python3 scripts/studio.py reference J10 --proof --out J10-proof.png
```

[全部画风 · Catalog](../catalog.md)
