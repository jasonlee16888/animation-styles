# I · 纸笔绘景 · Paper & paint

[全部画风 · Catalog](../catalog.md) · [在线选画风 · Open gallery](https://jasonlee16888.github.io/animation-styles/) · [离线画廊 · Offline gallery](https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.html) · [代码 · Code](../../skills/animation-styles/references/render.md) · [模型 · Video APIs](../../skills/animation-styles/references/providers.md)

[I01](#i01) · [I02](#i02) · [I03](#i03) · [I04](#i04) · [I05](#i05) · [I06](#i06) · [I07](#i07) · [I08](#i08) · [I09](#i09) · [I10](#i10)

左图展示画风，右图将同一个接信动作画成这套风格。色板依次是轮廓、暗部、主色、亮部和强调色。

The left image introduces the style. The right interprets one shared scene. Palette roles run from outline and shadow through body, light and accent. The drawing cadence is separate from the delivery frame rate.

Click an illustration to open its full source sheet. [Artwork terms](../../ARTWORK.md).

## I01

**水粉梦境 · Gouache Reverie** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#I01) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#I01)

<a href="../../skills/animation-styles/assets/art/I.png"><img alt="I01 · Study" src="../assets/tiles/I01.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/I.png"><img alt="I01 · Same story" src="../assets/tiles/I01-proof.webp" width="44%"/></a>

`#302051`  `#58407E`  `#7563BA`  `#FFBC97`  `#F47787`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 以饱满不透明的水粉团块叠出翻卷云光，紫蓝底上铺桃红和暖金。主体边缘用同色系深笔收住，局部干刷露出底色，远处弧形结构在光中逐层融开。 | Opaque coral and honey gouache forms broad curls over a violet-blue ground. Dark local strokes shape the subject against luminous, hazy arches. |
| 构图 · Framing | 用大弧形不透明色面包围上升方向，近远笔触分出尺度。 | Wrap the upward path in opaque arcs with different brush sizes across depth. |
| 动作 · Motion | 镜头追随上扬动作缓慢旋升，轻小颗粒借气流盘旋，近景先掠过，远处云团稍后向两侧展开。 | Spiral upward with the movement, passing drifting flecks before broad clouds part more slowly. |
| 编程 · Code | 以三档尺度的笔触遮罩叠加不透明云层，旋升时按深度分配视差，局部用干刷缺口露出紫色底层。 | Layer opaque cloud masks at three scales, stagger depth parallax and uncover violet ground with dry-brush gaps. |
| 避免 · Avoid | 霓虹描边、透明薄水彩、写实镜头光斑 | Neon contours, watery washes, lens flare |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「水粉梦境」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
以饱满不透明的水粉团块叠出翻卷云光，紫蓝底上铺桃红和暖金。主体边缘用同色系深笔收住，局部干刷露出底色，远处弧形结构在光中逐层融开。
色板按轮廓、暗部、主色、亮部、强调色排列为 #302051 #58407E #7563BA #FFBC97 #F47787。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
用大弧形不透明色面包围上升方向，近远笔触分出尺度。
镜头追随上扬动作缓慢旋升，轻小颗粒借气流盘旋，近景先掠过，远处云团稍后向两侧展开。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现霓虹描边、透明薄水彩、写实镜头光斑。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Gouache Reverie throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Opaque coral and honey gouache forms broad curls over a violet-blue ground. Dark local strokes shape the subject against luminous, hazy arches.
Palette in order of outline, shadow, body, light and accent colors #302051 #58407E #7563BA #FFBC97 #F47787.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Wrap the upward path in opaque arcs with different brush sizes across depth.
Spiral upward with the movement, passing drifting flecks before broad clouds part more slowly.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Neon contours, watery washes, lens flare.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show I01
python3 scripts/studio.py reference I01 --out I01.png
python3 scripts/studio.py reference I01 --proof --out I01-proof.png
```

## I02

**水彩回忆晕染 · Watercolor Memories** · 10 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#I02) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#I02)

<a href="../../skills/animation-styles/assets/art/I.png"><img alt="I02 · Study" src="../assets/tiles/I02.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/I.png"><img alt="I02 · Same story" src="../assets/tiles/I02-proof.webp" width="44%"/></a>

`#854939`  `#B76652`  `#EBA28B`  `#FFF4E4`  `#F7CFB0`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 赭红铅线时隐时现，柔软曲面由桃粉、珊瑚与杏黄薄洗数遍，最亮处露出纸白。逆光里的边缘向湿纸洇开，近处保留水痕和少许积色，远景溶成温暖的半透明层次。 | Wash peach and apricot over faint red-pencil contours. Reserve bare paper for backlight and pool pigment around soft, damp edges. |
| 构图 · Framing | 把浅洗叠色留在阴影侧，亮部透出清楚的纸白。 | Overlap pale washes in shadow. Keep untouched paper visible inside highlights. |
| 动作 · Motion | 镜头缓缓靠近，柔软表面先拱起再回落，透射亮斑随折面移动，湿边仅在转场时扩散。 | Ease closer while pliable surfaces billow and settle, carrying translucent highlights across the folds. |
| 编程 · Code | 以固定纸纹扰动轮廓距离场，在色块边缘积一圈低透明颜料，多层薄洗用正片叠底合成。 | Displace the contour distance field with fixed paper texture. Pool translucent pigment at edges and multiply thin washes. |
| 避免 · Avoid | 粗黑外轮廓、不透明厚涂、每帧重新随机晕染 | Heavy black outlines, opaque impasto, fresh random bleeding per frame |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「水彩回忆晕染」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
赭红铅线时隐时现，柔软曲面由桃粉、珊瑚与杏黄薄洗数遍，最亮处露出纸白。逆光里的边缘向湿纸洇开，近处保留水痕和少许积色，远景溶成温暖的半透明层次。
色板按轮廓、暗部、主色、亮部、强调色排列为 #854939 #B76652 #EBA28B #FFF4E4 #F7CFB0。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
把浅洗叠色留在阴影侧，亮部透出清楚的纸白。
镜头缓缓靠近，柔软表面先拱起再回落，透射亮斑随折面移动，湿边仅在转场时扩散。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现粗黑外轮廓、不透明厚涂、每帧重新随机晕染。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Watercolor Memories throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Wash peach and apricot over faint red-pencil contours. Reserve bare paper for backlight and pool pigment around soft, damp edges.
Palette in order of outline, shadow, body, light and accent colors #854939 #B76652 #EBA28B #FFF4E4 #F7CFB0.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Overlap pale washes in shadow. Keep untouched paper visible inside highlights.
Ease closer while pliable surfaces billow and settle, carrying translucent highlights across the folds.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Heavy black outlines, opaque impasto, fresh random bleeding per frame.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show I02
python3 scripts/studio.py reference I02 --out I02.png
python3 scripts/studio.py reference I02 --proof --out I02-proof.png
```

## I03

**林间铅光 · Woodland Pencil** · 10 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#I03) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#I03)

<a href="../../skills/animation-styles/assets/art/I.png"><img alt="I03 · Study" src="../assets/tiles/I03.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/I.png"><img alt="I03 · Same story" src="../assets/tiles/I03-proof.webp" width="44%"/></a>

`#51432D`  `#776536`  `#A79C54`  `#F7E7B5`  `#DBA257`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 细铅线沿体积转折排出短而松的弧纹，淡彩只薄薄罩住纸面。黄绿、苔褐与象牙白在树影间交错，近景叶脉清楚，远处笔触缩短变浅，透过缝隙的细光斑落在圆润外形上。 | Hatch rounded volumes with loose graphite strokes under thin moss and ivory washes. Keep leafy detail sharp nearby and faint in the distance. |
| 构图 · Framing | 前景只露出几簇铅笔叶影，斑驳日光投在主体表面。 | Keep a few pencil leaves near the lens. Project dappled light onto the subject. |
| 动作 · Motion | 镜头从近景遮挡后慢慢平移出来，风先拨动高处枝叶，再让斑驳日光沿主体表面游走。 | Drift out from behind the foreground as wind bends the canopy and dappled light crosses the subject. |
| 编程 · Code | 顺表面切线铺三到八像素的短排线，用摇曳枝叶的投影遮罩调节底色，远景下调线密度。 | Lay 3–8 px tangent strokes, modulate color with swaying leaf shadows and reduce stroke density in the distance. |
| 避免 · Avoid | 浓黑封边、荧光草绿、悬浮在镜头上的光斑 | Dense black edges, fluorescent greens, floating light spots |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「林间铅光」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
细铅线沿体积转折排出短而松的弧纹，淡彩只薄薄罩住纸面。黄绿、苔褐与象牙白在树影间交错，近景叶脉清楚，远处笔触缩短变浅，透过缝隙的细光斑落在圆润外形上。
色板按轮廓、暗部、主色、亮部、强调色排列为 #51432D #776536 #A79C54 #F7E7B5 #DBA257。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
前景只露出几簇铅笔叶影，斑驳日光投在主体表面。
镜头从近景遮挡后慢慢平移出来，风先拨动高处枝叶，再让斑驳日光沿主体表面游走。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现浓黑封边、荧光草绿、悬浮在镜头上的光斑。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Woodland Pencil throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Hatch rounded volumes with loose graphite strokes under thin moss and ivory washes. Keep leafy detail sharp nearby and faint in the distance.
Palette in order of outline, shadow, body, light and accent colors #51432D #776536 #A79C54 #F7E7B5 #DBA257.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Keep a few pencil leaves near the lens. Project dappled light onto the subject.
Drift out from behind the foreground as wind bends the canopy and dappled light crosses the subject.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Dense black edges, fluorescent greens, floating light spots.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show I03
python3 scripts/studio.py reference I03 --out I03.png
python3 scripts/studio.py reference I03 --proof --out I03-proof.png
```

## I04

**留白初稿 · Open Sketch** · 10 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#I04) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#I04)

<a href="../../skills/animation-styles/assets/art/I.png"><img alt="I04 · Study" src="../assets/tiles/I04.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/I.png"><img alt="I04 · Same story" src="../assets/tiles/I04-proof.webp" width="44%"/></a>

`#654F50`  `#91787A`  `#ADA2A5`  `#FFFEF9`  `#D88057`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 象牙白纸上留下几道棕灰试探线和未闭合的外形，浅杏与灰紫薄涂标出明暗。构图重心靠近主体，环境只在接地处和地平线上铺少量透视草线，四周逐渐淡入纸白。 | Leave brown-gray searching lines open on ivory paper. Block the main volumes in pale apricot and mauve, fading sparse perspective marks into bare margins. |
| 构图 · Framing | 让构图从完成度最高的局部向纸白逐渐消散。 | Fade from the most resolved focal detail into untouched paper. |
| 动作 · Motion | 让镜头轻微仰起追随上扬的动作，末端随风偏离主弧线，再缓慢降下，背景草线稳稳留在原处。 | Tilt gently upward, follow a rising arc and let its tip drift off course before descending. |
| 编程 · Code | 主轮廓用断续路径，局部叠一条偏离一到两像素的试笔，背景透明度随距视觉中心的距离下降。 | Break the main contour intermittently. Offset select search lines 1–2 px and lower background opacity away from focus. |
| 避免 · Avoid | 填满背景、封闭粗描边、所有线条同步闪动 | Filled backdrop, closed heavy borders, synchronous shimmer |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「留白初稿」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
象牙白纸上留下几道棕灰试探线和未闭合的外形，浅杏与灰紫薄涂标出明暗。构图重心靠近主体，环境只在接地处和地平线上铺少量透视草线，四周逐渐淡入纸白。
色板按轮廓、暗部、主色、亮部、强调色排列为 #654F50 #91787A #ADA2A5 #FFFEF9 #D88057。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
让构图从完成度最高的局部向纸白逐渐消散。
让镜头轻微仰起追随上扬的动作，末端随风偏离主弧线，再缓慢降下，背景草线稳稳留在原处。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现填满背景、封闭粗描边、所有线条同步闪动。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Open Sketch throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Leave brown-gray searching lines open on ivory paper. Block the main volumes in pale apricot and mauve, fading sparse perspective marks into bare margins.
Palette in order of outline, shadow, body, light and accent colors #654F50 #91787A #ADA2A5 #FFFEF9 #D88057.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Fade from the most resolved focal detail into untouched paper.
Tilt gently upward, follow a rising arc and let its tip drift off course before descending.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Filled backdrop, closed heavy borders, synchronous shimmer.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show I04
python3 scripts/studio.py reference I04 --out I04.png
python3 scripts/studio.py reference I04 --proof --out I04-proof.png
```

## I05

**虹铅流棱 · Iridescent Pencil** · 10 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#I05) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#I05)

<a href="../../skills/animation-styles/assets/art/I.png"><img alt="I05 · Study" src="../assets/tiles/I05.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/I.png"><img alt="I05 · Same story" src="../assets/tiles/I05-proof.webp" width="44%"/></a>

`#222052`  `#443990`  `#CF609E`  `#FFF3AC`  `#67EACE`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 以密集彩铅短线沿体积走向反复塑形，隆起处像被刀面轻削，边缘透出纸齿。蓝紫暗部反入桃红，薄荷青与柠黄交替描亮转折，背景长弧笔痕围绕主形旋转，空间有雕塑般的厚度。 | Build sculpted volume from layered colored-pencil strokes, violet shadows and alternating mint and lemon rims. |
| 构图 · Framing | 以转折面为边界局部换色，留出能辨识铅笔颗粒的暗面。 | Shift hues at individual facets and keep pencil tooth visible inside the shadow. |
| 动作 · Motion | 镜头沿长弧绕过主体，起伏动作带动亮边逐面换色，细软部分在动作顶点稍停再下落。 | Follow a broad arc around the subject as highlights roll over facets and flexible details hover briefly at the crest. |
| 编程 · Code | 沿表面切线生成三组相差十五度的短笔触，按视线与法线夹角把边光从青色过渡到柠黄。 | Lay tangent stroke sets 15 degrees apart. Interpolate cyan-to-lemon rims by the view-normal angle. |
| 避免 · Avoid | 全幅彩虹渐变、荧光盖住铅笔纹、平贴式线条 | Full-frame rainbow, blown pencil grain, flat strokes |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「虹铅流棱」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
以密集彩铅短线沿体积走向反复塑形，隆起处像被刀面轻削，边缘透出纸齿。蓝紫暗部反入桃红，薄荷青与柠黄交替描亮转折，背景长弧笔痕围绕主形旋转，空间有雕塑般的厚度。
色板按轮廓、暗部、主色、亮部、强调色排列为 #222052 #443990 #CF609E #FFF3AC #67EACE。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
以转折面为边界局部换色，留出能辨识铅笔颗粒的暗面。
镜头沿长弧绕过主体，起伏动作带动亮边逐面换色，细软部分在动作顶点稍停再下落。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现全幅彩虹渐变、荧光盖住铅笔纹、平贴式线条。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Iridescent Pencil throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Build sculpted volume from layered colored-pencil strokes, violet shadows and alternating mint and lemon rims.
Palette in order of outline, shadow, body, light and accent colors #222052 #443990 #CF609E #FFF3AC #67EACE.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Shift hues at individual facets and keep pencil tooth visible inside the shadow.
Follow a broad arc around the subject as highlights roll over facets and flexible details hover briefly at the crest.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Full-frame rainbow, blown pencil grain, flat strokes.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show I05
python3 scripts/studio.py reference I05 --out I05.png
python3 scripts/studio.py reference I05 --proof --out I05-proof.png
```

## I06

**彩铅运动 · Active Colored Pencil** · 10 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#I06) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#I06)

<a href="../../skills/animation-styles/assets/art/I.png"><img alt="I06 · Study" src="../assets/tiles/I06.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/I.png"><img alt="I06 · Same story" src="../assets/tiles/I06-proof.webp" width="44%"/></a>

`#542F37`  `#964540`  `#D77946`  `#FFD29A`  `#FFAB35`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 轮廓用红褐彩铅轻轻复勾，顺着肌理叠铺有方向的短排线，纸纹在橙红暗面间透出。低角度暖光把外缘染成蜂蜜黄，远处的平行线和长投影交代运动空间。 | Rust-colored pencil contours overlap directional strokes, leaving paper grain visible in burnt orange shadows. Honey light outlines the main form. |
| 构图 · Framing | 把最重的笔压落在起跳支点，沿动作方向逐渐提笔。 | Put the heaviest pressure at takeoff and ease it along the action path. |
| 动作 · Motion | 重心向后压低再迅速向前上方释放，镜头顺势上扬。惯性带动附着物继续向前，落稳时细尘短暂扬起。 | Compress backward, spring up and forward and tilt with the release as trailing edges follow and dust rises on landing. |
| 编程 · Code | 在局部坐标铺相差20度的两组铅笔线，压力映射到透明度，落地时按法向速度发射衰减尘点。 | Cross two local pencil sets at 20 degrees. Map pressure to opacity and launch dust by landing velocity along the normal. |
| 避免 · Avoid | 光滑渐变肤色、随机线条闪烁、失重慢漂 | Smooth skin gradients, random line flicker, weightless drifting |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「彩铅运动」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
轮廓用红褐彩铅轻轻复勾，顺着肌理叠铺有方向的短排线，纸纹在橙红暗面间透出。低角度暖光把外缘染成蜂蜜黄，远处的平行线和长投影交代运动空间。
色板按轮廓、暗部、主色、亮部、强调色排列为 #542F37 #964540 #D77946 #FFD29A #FFAB35。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
把最重的笔压落在起跳支点，沿动作方向逐渐提笔。
重心向后压低再迅速向前上方释放，镜头顺势上扬。惯性带动附着物继续向前，落稳时细尘短暂扬起。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现光滑渐变肤色、随机线条闪烁、失重慢漂。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Active Colored Pencil throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Rust-colored pencil contours overlap directional strokes, leaving paper grain visible in burnt orange shadows. Honey light outlines the main form.
Palette in order of outline, shadow, body, light and accent colors #542F37 #964540 #D77946 #FFD29A #FFAB35.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Put the heaviest pressure at takeoff and ease it along the action path.
Compress backward, spring up and forward and tilt with the release as trailing edges follow and dust rises on landing.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Smooth skin gradients, random line flicker, weightless drifting.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show I06
python3 scripts/studio.py reference I06 --out I06.png
python3 scripts/studio.py reference I06 --proof --out I06-proof.png
```

## I07

**雪昼细点 · Snow Stipple** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#I07) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#I07)

<a href="../../skills/animation-styles/assets/art/I.png"><img alt="I07 · Study" src="../assets/tiles/I07.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/I.png"><img alt="I07 · Same story" src="../assets/tiles/I07-proof.webp" width="44%"/></a>

`#4B3E43`  `#756568`  `#9E8586`  `#F4F1EE`  `#DBC2B6`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 用细小粉粒堆出圆软形体，几乎看不见连续轮廓。雪白的漫射光包围烟灰背景，焦点保留一块低饱和的红褐色。远处边缘散成疏点，近处颗粒细密而温暖。 | Tiny powdery dots build soft silhouettes without continuous outlines. One muted russet shape warms an ash gray distance in diffuse snow light. |
| 构图 · Framing | 用点的疏密造型，画面最亮处保留一片未落雪的空间。 | Model volume by dot density and keep one bright patch clear of snow. |
| 动作 · Motion | 镜头长时间静止，近处大颗粒斜落得快，远处细点轻轻飘移。主体微微抬起时，附着的颗粒松散滑落。 | Hold still while large near flakes pass smaller distant specks and resting grains slip free. |
| 编程 · Code | 按明度控制蓝噪声采样密度，底层点阵固定在物体坐标中。独立的飘落层按深度改变粒径和速度。 | Map blue-noise density to value in object space. Animate a separate snowfall layer with size and speed tied to depth. |
| 避免 · Avoid | 锐利描边、全屏噪声跳闪、过密风暴 | Sharp outlines, flashing full-screen noise, blizzard density |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「雪昼细点」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
用细小粉粒堆出圆软形体，几乎看不见连续轮廓。雪白的漫射光包围烟灰背景，焦点保留一块低饱和的红褐色。远处边缘散成疏点，近处颗粒细密而温暖。
色板按轮廓、暗部、主色、亮部、强调色排列为 #4B3E43 #756568 #9E8586 #F4F1EE #DBC2B6。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
用点的疏密造型，画面最亮处保留一片未落雪的空间。
镜头长时间静止，近处大颗粒斜落得快，远处细点轻轻飘移。主体微微抬起时，附着的颗粒松散滑落。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现锐利描边、全屏噪声跳闪、过密风暴。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Snow Stipple throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Tiny powdery dots build soft silhouettes without continuous outlines. One muted russet shape warms an ash gray distance in diffuse snow light.
Palette in order of outline, shadow, body, light and accent colors #4B3E43 #756568 #9E8586 #F4F1EE #DBC2B6.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Model volume by dot density and keep one bright patch clear of snow.
Hold still while large near flakes pass smaller distant specks and resting grains slip free.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Sharp outlines, flashing full-screen noise, blizzard density.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show I07
python3 scripts/studio.py reference I07 --out I07.png
python3 scripts/studio.py reference I07 --proof --out I07-proof.png
```

## I08

**桃沙听风 · Peach Sea Breeze** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#I08) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#I08)

<a href="../../skills/animation-styles/assets/art/I.png"><img alt="I08 · Study" src="../assets/tiles/I08.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/I.png"><img alt="I08 · Same story" src="../assets/tiles/I08-proof.webp" width="44%"/></a>

`#7D4840`  `#B6725F`  `#E1A28A`  `#FFE5D0`  `#F58262`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 用极细的红棕线描出轻盈弧度，桃色与沙杏色在纸上湿润交融。逆光把外缘化成柔白，暗部仍保留温暖的透明色，远处层层淡去，只让近景露出零星干刷纹理。 | Hairline russet curves enclose translucent washes of peach and dune pink. Warm backlight softens edges into paper white. |
| 构图 · Framing | 暖色透明边层层错开，让浅色水面保持通透。 | Offset translucent warm edges in layers and let light pass through pale water. |
| 动作 · Motion | 缓慢推近，侧风掀起轻薄边角后逐渐减弱，亮部沿着曲面移过，背景起伏比主体的摆动更迟缓。 | Drift closer as a breeze lifts delicate shapes, fades away and leaves a slower undulation in the distance. |
| 编程 · Code | 同一轮廓叠加三层低透明度暖色洗染，外层边界用低频噪声偏移2像素，保留中心透纸感。 | Layer three faint warm washes. Displace the outer boundary by 2 px with low-frequency noise while preserving paper at the center. |
| 避免 · Avoid | 浓黑实线、冷青海景、乳白浓雾 | Heavy black lines, cold cyan sea, opaque fog |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「桃沙听风」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
用极细的红棕线描出轻盈弧度，桃色与沙杏色在纸上湿润交融。逆光把外缘化成柔白，暗部仍保留温暖的透明色，远处层层淡去，只让近景露出零星干刷纹理。
色板按轮廓、暗部、主色、亮部、强调色排列为 #7D4840 #B6725F #E1A28A #FFE5D0 #F58262。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
暖色透明边层层错开，让浅色水面保持通透。
缓慢推近，侧风掀起轻薄边角后逐渐减弱，亮部沿着曲面移过，背景起伏比主体的摆动更迟缓。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现浓黑实线、冷青海景、乳白浓雾。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Peach Sea Breeze throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Hairline russet curves enclose translucent washes of peach and dune pink. Warm backlight softens edges into paper white.
Palette in order of outline, shadow, body, light and accent colors #7D4840 #B6725F #E1A28A #FFE5D0 #F58262.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Offset translucent warm edges in layers and let light pass through pale water.
Drift closer as a breeze lifts delicate shapes, fades away and leaves a slower undulation in the distance.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Heavy black lines, cold cyan sea, opaque fog.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show I08
python3 scripts/studio.py reference I08 --out I08.png
python3 scripts/studio.py reference I08 --proof --out I08-proof.png
```

## I09

**水墨写意 · Expressive Ink** · 10 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#I09) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#I09)

<a href="../../skills/animation-styles/assets/art/I.png"><img alt="I09 · Study" src="../assets/tiles/I09.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/I.png"><img alt="I09 · Same story" src="../assets/tiles/I09-proof.webp" width="44%"/></a>

`#181B19`  `#46504B`  `#919D8F`  `#F6F1DF`  `#BF3829`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 暖白宣纸上只落数笔浓淡不一的墨，侧锋铺出宽阔灰面，笔尖收成枯涩细线。湿墨沿纤维生出柔边，干笔露出飞白，大片空处连起水天，仅用一抹朱砂点醒画心。 | Lay a few graded ink washes on warm white xuan paper. Broad gray brush planes taper into dry, broken lines. Let exposed fibers and feathered wet edges frame generous empty space with one cinnabar accent. |
| 构图 · Framing | 让主笔势从浓到淡跨过留白，朱砂只用在一处。 | Carry one loaded brush gesture into broad empty paper. Use one vermilion accent. |
| 动作 · Motion | 镜头从留白缓缓移向浓墨处，笔势由按到提渐渐收细，余墨沿纸纹渗开后停在干边。 | Drift from empty paper toward dark ink as brush pressure eases and moisture seeps into the fibers before reaching a dry edge. |
| 编程 · Code | 以笔压控制曲线宽度，纤维噪声裁出飞白，湿边按纸纹方向短程扩散，朱砂独立着色。 | Drive width by pressure, lift dry streaks with fiber noise, wick edges briefly along paper grain and isolate vermilion. |
| 避免 · Avoid | 满幅填色、规则高斯模糊、重复朱红印记 | Full coverage, uniform blur, repeated red seals |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「水墨写意」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
暖白宣纸上只落数笔浓淡不一的墨，侧锋铺出宽阔灰面，笔尖收成枯涩细线。湿墨沿纤维生出柔边，干笔露出飞白，大片空处连起水天，仅用一抹朱砂点醒画心。
色板按轮廓、暗部、主色、亮部、强调色排列为 #181B19 #46504B #919D8F #F6F1DF #BF3829。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
让主笔势从浓到淡跨过留白，朱砂只用在一处。
镜头从留白缓缓移向浓墨处，笔势由按到提渐渐收细，余墨沿纸纹渗开后停在干边。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现满幅填色、规则高斯模糊、重复朱红印记。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Expressive Ink throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Lay a few graded ink washes on warm white xuan paper. Broad gray brush planes taper into dry, broken lines. Let exposed fibers and feathered wet edges frame generous empty space with one cinnabar accent.
Palette in order of outline, shadow, body, light and accent colors #181B19 #46504B #919D8F #F6F1DF #BF3829.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Carry one loaded brush gesture into broad empty paper. Use one vermilion accent.
Drift from empty paper toward dark ink as brush pressure eases and moisture seeps into the fibers before reaching a dry edge.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Full coverage, uniform blur, repeated red seals.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show I09
python3 scripts/studio.py reference I09 --out I09.png
python3 scripts/studio.py reference I09 --proof --out I09-proof.png
```

## I10

**岩彩山海 · Mineral Mountains** · 10 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#I10) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#I10)

<a href="../../skills/animation-styles/assets/art/I.png"><img alt="I10 · Study" src="../assets/tiles/I10.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/I.png"><img alt="I10 · Same story" src="../assets/tiles/I10-proof.webp" width="44%"/></a>

`#132C37`  `#205269`  `#248E7A`  `#EFE0B4`  `#D6A349`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 石青与石绿矿物颜料层层积成山海，颗粒粗细随岩面转折变化。细金线沿山脊与浪尖游走，赭石薄底从色层间露出，云带隔开高低错落的峰峦，远近如竖幅长卷般展开。 | Build mountain and sea forms with granular azurite and malachite over a thin ochre ground. Trace select ridges and wave crests in fine gold. Cloud bands separate stacked peaks in a vertical scroll composition. |
| 构图 · Framing | 沿山势安排层层青绿，金线只勾受光的高曲率边缘。 | Stack mineral blues and greens along the ridge and gild only tight lit bends. |
| 动作 · Motion | 镜头依着山势逐层升高，近处云带横过岩壁，远峰缓缓露出，金线只在迎光角度微亮。 | Rise along the slopes as cloud bands cross the nearer cliffs and distant peaks emerge. Gilded contours glint only at grazing angles. |
| 编程 · Code | 分层叠绘石青石绿颗粒，纹理固定于山体局部坐标，以轮廓曲率选取薄金边并调节亮度。 | Bind mineral grain to individual landforms. Select fine gold edges by curvature and vary brightness by light angle. |
| 避免 · Avoid | 大面积金属镜面、光滑渐变山体、矿粉纹理随屏幕滑动 | Mirror metal, smooth gradient hills, screen-sliding grain |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「岩彩山海」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
石青与石绿矿物颜料层层积成山海，颗粒粗细随岩面转折变化。细金线沿山脊与浪尖游走，赭石薄底从色层间露出，云带隔开高低错落的峰峦，远近如竖幅长卷般展开。
色板按轮廓、暗部、主色、亮部、强调色排列为 #132C37 #205269 #248E7A #EFE0B4 #D6A349。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
沿山势安排层层青绿，金线只勾受光的高曲率边缘。
镜头依着山势逐层升高，近处云带横过岩壁，远峰缓缓露出，金线只在迎光角度微亮。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现大面积金属镜面、光滑渐变山体、矿粉纹理随屏幕滑动。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Mineral Mountains throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Build mountain and sea forms with granular azurite and malachite over a thin ochre ground. Trace select ridges and wave crests in fine gold. Cloud bands separate stacked peaks in a vertical scroll composition.
Palette in order of outline, shadow, body, light and accent colors #132C37 #205269 #248E7A #EFE0B4 #D6A349.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Stack mineral blues and greens along the ridge and gild only tight lit bends.
Rise along the slopes as cloud bands cross the nearer cliffs and distant peaks emerge. Gilded contours glint only at grazing angles.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Mirror metal, smooth gradient hills, screen-sliding grain.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show I10
python3 scripts/studio.py reference I10 --out I10.png
python3 scripts/studio.py reference I10 --proof --out I10-proof.png
```

[全部画风 · Catalog](../catalog.md)
