# B · 复古幻想 · Retro fantasy

[全部画风 · Catalog](../catalog.md) · [在线选画风 · Open gallery](https://jasonlee16888.github.io/animation-styles/) · [离线画廊 · Offline gallery](https://github.com/jasonlee16888/animation-styles/releases/latest/download/animation-styles.html) · [代码 · Code](../../skills/animation-styles/references/render.md) · [模型 · Video APIs](../../skills/animation-styles/references/providers.md)

[B01](#b01) · [B02](#b02) · [B03](#b03) · [B04](#b04) · [B05](#b05) · [B06](#b06) · [B07](#b07) · [B08](#b08) · [B09](#b09) · [B10](#b10)

左图展示画风，右图将同一个接信动作画成这套风格。色板依次是轮廓、暗部、主色、亮部和强调色。

The left image introduces the style. The right interprets one shared scene. Palette roles run from outline and shadow through body, light and accent. The drawing cadence is separate from the delivery frame rate.

Click an illustration to open its full source sheet. [Artwork terms](../../ARTWORK.md).

## B01

**1990 年代复古赛璐璐 · 1990s Retro Cel** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#B01) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#B01)

<a href="../../skills/animation-styles/assets/art/B.png"><img alt="B01 · Study" src="../assets/tiles/B01.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/B.png"><img alt="B01 · Same story" src="../assets/tiles/B01-proof.webp" width="44%"/></a>

`#22172B`  `#4C3150`  `#A65D54`  `#FFD391`  `#DE3832`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 深紫褐的手描外轮廓在转折处微微积墨，造型舒展，尖梢成束。赭红固有色上压一层整块紫影，受光边落几笔蜂蜜色尖亮斑。远景以低反差水粉铺开，整幅带轻微胶片颗粒。 | Trace tapered shapes in plum ink over russet cel colors and violet shadows. Paint amber glints against soft gouache scenery. |
| 构图 · Framing | 轮廓在背光面断开，转身时才揭示第二层暗面。 | Break contours on the lit side and reveal a second shadow plane in the turn. |
| 动作 · Motion | 镜头缓慢推近，转向时短暂停格，末端分两拍追上主体，金色亮斑顺曲面掠过。 | Ease closer, hold the turn for a beat, then let loose tips follow and catch the light. |
| 编程 · Code | 按每秒 12 张更新姿态，明暗阈值设为 0.45，叠加 3% 的细粒噪声，亮斑单独绘制遮罩。 | Sample poses at 12 Hz, threshold shading at 0.45 and add 3% fine grain. Isolate glints in a mask. |
| 避免 · Avoid | 高频数字锐化、均匀黑描边、整面塑料反光 | Oversharpening, uniform black outlines, plastic gloss |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「1990 年代复古赛璐璐」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
深紫褐的手描外轮廓在转折处微微积墨，造型舒展，尖梢成束。赭红固有色上压一层整块紫影，受光边落几笔蜂蜜色尖亮斑。远景以低反差水粉铺开，整幅带轻微胶片颗粒。
色板按轮廓、暗部、主色、亮部、强调色排列为 #22172B #4C3150 #A65D54 #FFD391 #DE3832。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
轮廓在背光面断开，转身时才揭示第二层暗面。
镜头缓慢推近，转向时短暂停格，末端分两拍追上主体，金色亮斑顺曲面掠过。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现高频数字锐化、均匀黑描边、整面塑料反光。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use 1990s Retro Cel throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Trace tapered shapes in plum ink over russet cel colors and violet shadows. Paint amber glints against soft gouache scenery.
Palette in order of outline, shadow, body, light and accent colors #22172B #4C3150 #A65D54 #FFD391 #DE3832.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Break contours on the lit side and reveal a second shadow plane in the turn.
Ease closer, hold the turn for a beat, then let loose tips follow and catch the light.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Oversharpening, uniform black outlines, plastic gloss.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show B01
python3 scripts/studio.py reference B01 --out B01.png
python3 scripts/studio.py reference B01 --proof --out B01-proof.png
```

## B02

**1980 年代复古科幻 · 1980s Retro Sci-Fi** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#B02) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#B02)

<a href="../../skills/animation-styles/assets/art/B.png"><img alt="B02 · Study" src="../assets/tiles/B02.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/B.png"><img alt="B02 · Same story" src="../assets/tiles/B02-proof.webp" width="44%"/></a>

`#141633`  `#323F87`  `#536DB7`  `#E6E8FF`  `#FF794A`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 浓靛色轮廓包住修长锐利的造型，内部密布细小折线和层叠切面。深蓝暗部与淡紫反射相接，橘红细光沿横向穿过亮面，局部带喷笔光晕。远处点光分层隐入蓝黑空间。 | Ink sleek overlapping facets in deep indigo with lilac reflections and thin orange optical flares. |
| 构图 · Framing | 近景框架切开画面，亮条只扫过受光局部。 | Use a hard foreground frame and streak highlights only across lit facets. |
| 动作 · Motion | 横移镜头掠过多层前景，主体快速转向后略有回摆，长条反光随角度扫亮再迅速消失。 | Truck past layered blue lights, snap into a turn, and let the subject recoil as a horizontal gleam sweeps out of view. |
| 编程 · Code | 窄高光分别做横向二十四像素和纵向两像素模糊，三层远景以镜头速度的十分之一至一半移动。 | Blur glints 24 px horizontally and 2 px vertically. Scroll three distant planes at 10–50% of camera speed. |
| 避免 · Avoid | 彩色光污染、均一镜面材质、背景与前景同速 | Color spill, uniform chrome, identical parallax |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「1980 年代复古科幻」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
浓靛色轮廓包住修长锐利的造型，内部密布细小折线和层叠切面。深蓝暗部与淡紫反射相接，橘红细光沿横向穿过亮面，局部带喷笔光晕。远处点光分层隐入蓝黑空间。
色板按轮廓、暗部、主色、亮部、强调色排列为 #141633 #323F87 #536DB7 #E6E8FF #FF794A。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
近景框架切开画面，亮条只扫过受光局部。
横移镜头掠过多层前景，主体快速转向后略有回摆，长条反光随角度扫亮再迅速消失。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现彩色光污染、均一镜面材质、背景与前景同速。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use 1980s Retro Sci-Fi throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Ink sleek overlapping facets in deep indigo with lilac reflections and thin orange optical flares.
Palette in order of outline, shadow, body, light and accent colors #141633 #323F87 #536DB7 #E6E8FF #FF794A.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Use a hard foreground frame and streak highlights only across lit facets.
Truck past layered blue lights, snap into a turn, and let the subject recoil as a horizontal gleam sweeps out of view.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Color spill, uniform chrome, identical parallax.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show B02
python3 scripts/studio.py reference B02 --out B02.png
python3 scripts/studio.py reference B02 --proof --out B02-proof.png
```

## B03

**淡紫星航 · Lilac Orbit** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#B03) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#B03)

<a href="../../skills/animation-styles/assets/art/B.png"><img alt="B03 · Study" src="../assets/tiles/B03.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/B.png"><img alt="B03 · Same story" src="../assets/tiles/B03-proof.webp" width="44%"/></a>

`#28213E`  `#514567`  `#8970B8`  `#F6D9AE`  `#F38F47`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 深紫变宽线勾勒流线外形与紧密机械接缝，淡紫金属分成两档背光，青绿与橘黄集中在动作区域。前景斜框压出近距透视，远处星点和弧形天体透着细密彩铅颗粒。 | Ink streamlined forms and mechanical seams in plum over lavender cel planes. Place small teal and tangerine lights near the focal point. |
| 构图 · Framing | 让画面略微倾斜，留一颗远星作为稳定参照。 | Use diagonal framing for weightlessness with one distant star as an orientation reference. |
| 动作 · Motion | 镜头随主体小幅滚转，近处框架滑得快，远星几乎不动，急转后松散部件沿切线滞后一拍。 | Bank gently with the subject while close framing slips past, distant stars stay steady and loose parts lag through turns. |
| 编程 · Code | 设置近中远三组独立变换，滚转峰值约六度，边缘用深紫线，橘色局部高光随操作变化。 | Separate near, middle and far transforms. Limit roll to six degrees and time orange glints to motion. |
| 避免 · Avoid | 无处不在的霓虹、写实镀铬反光、星点同步横移 | Neon everywhere, chrome, stars moving in unison |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「淡紫星航」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
深紫变宽线勾勒流线外形与紧密机械接缝，淡紫金属分成两档背光，青绿与橘黄集中在动作区域。前景斜框压出近距透视，远处星点和弧形天体透着细密彩铅颗粒。
色板按轮廓、暗部、主色、亮部、强调色排列为 #28213E #514567 #8970B8 #F6D9AE #F38F47。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
让画面略微倾斜，留一颗远星作为稳定参照。
镜头随主体小幅滚转，近处框架滑得快，远星几乎不动，急转后松散部件沿切线滞后一拍。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现无处不在的霓虹、写实镀铬反光、星点同步横移。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Lilac Orbit throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Ink streamlined forms and mechanical seams in plum over lavender cel planes. Place small teal and tangerine lights near the focal point.
Palette in order of outline, shadow, body, light and accent colors #28213E #514567 #8970B8 #F6D9AE #F38F47.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Use diagonal framing for weightlessness with one distant star as an orientation reference.
Bank gently with the subject while close framing slips past, distant stars stay steady and loose parts lag through turns.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Neon everywhere, chrome, stars moving in unison.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show B03
python3 scripts/studio.py reference B03 --out B03.png
python3 scripts/studio.py reference B03 --proof --out B03-proof.png
```

## B04

**机甲 · Mecha** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#B04) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#B04)

<a href="../../skills/animation-styles/assets/art/B.png"><img alt="B04 · Study" src="../assets/tiles/B04.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/B.png"><img alt="B04 · Same story" src="../assets/tiles/B04-proof.webp" width="44%"/></a>

`#161622`  `#42465D`  `#9B9898`  `#EFE3D0`  `#BD302F`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 主形体由相互咬合的硬边装甲面构成，粗细两级墨线区分外壳和接缝。冷灰钢面按折角切分亮暗，骨白高光沿倒角断续出现，少量朱红色面压住视觉中心。近景遮挡制造纵深。 | Build interlocking steel plates with heavy silhouettes, fine seams and broken ivory bevel glints. Anchor the design with vermilion. |
| 构图 · Framing | 沿转轴安排榫接和空隙，近侧装甲先挡住远侧结构。 | Leave clearance at every hinge. Near armor occludes the far assembly. |
| 动作 · Motion | 镜头短距离绕行，各连接段依次转动并在限位处停住，松动附件迟两帧轻振，反光逐面跳转。 | Orbit close while joints rotate in sequence, halt at their limits, and set smaller attachments vibrating. |
| 编程 · Code | 建立父子骨架并限制各轴转角，倒角宽设为零件短边的百分之一，按法线夹角生成三档高光。 | Rig constrained parent-child joints. Bevel at 1% of the short side and quantize highlights into three bands. |
| 避免 · Avoid | 关节穿插、软胶式弯折、接缝线密度一致 | Joint intersections, rubber bends, uniform panel density |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「机甲」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
主形体由相互咬合的硬边装甲面构成，粗细两级墨线区分外壳和接缝。冷灰钢面按折角切分亮暗，骨白高光沿倒角断续出现，少量朱红色面压住视觉中心。近景遮挡制造纵深。
色板按轮廓、暗部、主色、亮部、强调色排列为 #161622 #42465D #9B9898 #EFE3D0 #BD302F。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
沿转轴安排榫接和空隙，近侧装甲先挡住远侧结构。
镜头短距离绕行，各连接段依次转动并在限位处停住，松动附件迟两帧轻振，反光逐面跳转。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现关节穿插、软胶式弯折、接缝线密度一致。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Mecha throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Build interlocking steel plates with heavy silhouettes, fine seams and broken ivory bevel glints. Anchor the design with vermilion.
Palette in order of outline, shadow, body, light and accent colors #161622 #42465D #9B9898 #EFE3D0 #BD302F.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Leave clearance at every hinge. Near armor occludes the far assembly.
Orbit close while joints rotate in sequence, halt at their limits, and set smaller attachments vibrating.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Joint intersections, rubber bends, uniform panel density.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show B04
python3 scripts/studio.py reference B04 --out B04.png
python3 scripts/studio.py reference B04 --proof --out B04-proof.png
```

## B05

**熔铜落日 · Copper Sunset** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#B05) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#B05)

<a href="../../skills/animation-styles/assets/art/B.png"><img alt="B05 · Study" src="../assets/tiles/B05.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/B.png"><img alt="B05 · Same story" src="../assets/tiles/B05-proof.webp" width="44%"/></a>

`#271417`  `#581F21`  `#A74D2A`  `#FFBC82`  `#F87B48`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 粗深棕线压住厚重楔形和分段结构，深酒红暗面与熔铜亮面分界利落。低垂夕光沿棱角勾出橙边，大片桃色天空衬出前景重量，工业远景以细直线和两层剪影收束。 | Outline heavy segmented wedges in dark umber. Divide wine-red cel shadows from molten copper planes beneath a peach sky, catching thin orange rims on bevels. |
| 构图 · Framing | 重物贴近画面下缘，低光从空隙中穿过。 | Weight the lower frame with solid forms and let low sunlight pass through gaps. |
| 动作 · Motion | 低角度缓推，重件起步慢而停顿明确，铰接小件受惯性轻颤，接触面上掠过一线余晖。 | Push in low as massive parts start slowly, stop decisively and leave hinges vibrating. |
| 编程 · Code | 用低仰角平行光生成长投影，法线与光向量点积量化为三档，转动部件加入阻尼回稳。 | Cast long shadows from a low directional light. Quantize normal-light dot products into three bands and damp rotating joints. |
| 避免 · Avoid | 漂浮轻弹、过量机械碎件、满屏镜头光晕 | Weightless bounce, excessive detail, global flare |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「熔铜落日」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
粗深棕线压住厚重楔形和分段结构，深酒红暗面与熔铜亮面分界利落。低垂夕光沿棱角勾出橙边，大片桃色天空衬出前景重量，工业远景以细直线和两层剪影收束。
色板按轮廓、暗部、主色、亮部、强调色排列为 #271417 #581F21 #A74D2A #FFBC82 #F87B48。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
重物贴近画面下缘，低光从空隙中穿过。
低角度缓推，重件起步慢而停顿明确，铰接小件受惯性轻颤，接触面上掠过一线余晖。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现漂浮轻弹、过量机械碎件、满屏镜头光晕。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Copper Sunset throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Outline heavy segmented wedges in dark umber. Divide wine-red cel shadows from molten copper planes beneath a peach sky, catching thin orange rims on bevels.
Palette in order of outline, shadow, body, light and accent colors #271417 #581F21 #A74D2A #FFBC82 #F87B48.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Weight the lower frame with solid forms and let low sunlight pass through gaps.
Push in low as massive parts start slowly, stop decisively and leave hinges vibrating.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Weightless bounce, excessive detail, global flare.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show B05
python3 scripts/studio.py reference B05 --out B05.png
python3 scripts/studio.py reference B05 --proof --out B05-proof.png
```

## B06

**赭岸青湾 · Ochre and Teal Bay** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#B06) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#B06)

<a href="../../skills/animation-styles/assets/art/B.png"><img alt="B06 · Study" src="../assets/tiles/B06.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/B.png"><img alt="B06 · Same story" src="../assets/tiles/B06-proof.webp" width="44%"/></a>

`#3C2A22`  `#75402B`  `#B8663D`  `#F0D09C`  `#116771`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 纤细暖褐描线配合朴素敦实的造型，大片赭石与沉静孔雀青隔着清楚的水平线相接。侧光切出扁长的深棕投影，远处轮廓简化，画面保留轻薄的旧胶片颗粒。 | Simple sturdy forms in warm brown ink stand between broad planes of ochre and peacock teal. Long diagonal shadows meet faint film grain. |
| 构图 · Framing | 用水平边界分开赭青，切口只留一处高亮。 | Divide ochre from teal along a horizontal seam with one bright interruption. |
| 动作 · Motion | 缓缓横摇后停在留白处，风让细小边角反复掀起，远处几条短促的亮纹以不同间隔划过青色平面。 | Pan slowly into open space while wind lifts corners and brief glints cross the teal. |
| 编程 · Code | 用水平遮罩分离赭青两大面，投影沿同一斜率投射，亮纹长度取画宽的1%至4%，逐条淡入淡出。 | Use horizontal color masks and a shared shadow slope. Stagger glints spanning 1–4% of frame width. |
| 避免 · Avoid | 重度漏光、鲜亮赛博青、过细写实背景 | Light leaks, electric cyan, over-detailed backdrops |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「赭岸青湾」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
纤细暖褐描线配合朴素敦实的造型，大片赭石与沉静孔雀青隔着清楚的水平线相接。侧光切出扁长的深棕投影，远处轮廓简化，画面保留轻薄的旧胶片颗粒。
色板按轮廓、暗部、主色、亮部、强调色排列为 #3C2A22 #75402B #B8663D #F0D09C #116771。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
用水平边界分开赭青，切口只留一处高亮。
缓缓横摇后停在留白处，风让细小边角反复掀起，远处几条短促的亮纹以不同间隔划过青色平面。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现重度漏光、鲜亮赛博青、过细写实背景。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Ochre and Teal Bay throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Simple sturdy forms in warm brown ink stand between broad planes of ochre and peacock teal. Long diagonal shadows meet faint film grain.
Palette in order of outline, shadow, body, light and accent colors #3C2A22 #75402B #B8663D #F0D09C #116771.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Divide ochre from teal along a horizontal seam with one bright interruption.
Pan slowly into open space while wind lifts corners and brief glints cross the teal.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Light leaks, electric cyan, over-detailed backdrops.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show B06
python3 scripts/studio.py reference B06 --out B06.png
python3 scripts/studio.py reference B06 --proof --out B06-proof.png
```

## B07

**秋岚套印 · Autumn Woodblock** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#B07) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#B07)

<a href="../../skills/animation-styles/assets/art/B.png"><img alt="B07 · Study" src="../assets/tiles/B07.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/B.png"><img alt="B07 · Same story" src="../assets/tiles/B07-proof.webp" width="44%"/></a>

`#292D2B`  `#485955`  `#A26346`  `#E1CCA1`  `#C98334`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 以粗细起伏的墨线围合缓慢的弧形，铁锈红、松针青和米黄分版套印，纸白从木纹缝隙间露出。远处山水化成横向雾带，前景保留细小刻痕和轻微错色的边缘。 | Print rust, pine green and parchment in separate woodcut layers. Let exposed fibers break the ink and soften distant contours into horizontal mist. |
| 构图 · Framing | 三道横向景层错开山脊，风沿画面逐层传递。 | Offset three horizontal ridgelines. Let wind travel across them in order. |
| 动作 · Motion | 镜头沿长卷方向徐徐展开，远处缓移，近景受一阵风依次弯折，再逆着风势回弹。 | Unroll the view sideways while one gust bends the foreground in sequence and releases it. |
| 编程 · Code | 各色版固定错开约一像素，以横向拉长的噪声挖掉少量颜料，远景对比随层距递减。 | Offset ink plates by a fixed pixel, erode pigment with elongated noise and reduce contrast with depth. |
| 避免 · Avoid | 镜面反射、均匀胶片噪点、逐帧随机错位 | Mirrors, uniform grain, random registration jitter |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「秋岚套印」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
以粗细起伏的墨线围合缓慢的弧形，铁锈红、松针青和米黄分版套印，纸白从木纹缝隙间露出。远处山水化成横向雾带，前景保留细小刻痕和轻微错色的边缘。
色板按轮廓、暗部、主色、亮部、强调色排列为 #292D2B #485955 #A26346 #E1CCA1 #C98334。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
三道横向景层错开山脊，风沿画面逐层传递。
镜头沿长卷方向徐徐展开，远处缓移，近景受一阵风依次弯折，再逆着风势回弹。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现镜面反射、均匀胶片噪点、逐帧随机错位。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Autumn Woodblock throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Print rust, pine green and parchment in separate woodcut layers. Let exposed fibers break the ink and soften distant contours into horizontal mist.
Palette in order of outline, shadow, body, light and accent colors #292D2B #485955 #A26346 #E1CCA1 #C98334.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Offset three horizontal ridgelines. Let wind travel across them in order.
Unroll the view sideways while one gust bends the foreground in sequence and releases it.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Mirrors, uniform grain, random registration jitter.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show B07
python3 scripts/studio.py reference B07 --out B07.png
python3 scripts/studio.py reference B07 --proof --out B07-proof.png
```

## B08

**复古卡哇伊 · Retro Kawaii** · 12 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#B08) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#B08)

<a href="../../skills/animation-styles/assets/art/B.png"><img alt="B08 · Study" src="../assets/tiles/B08.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/B.png"><img alt="B08 · Same story" src="../assets/tiles/B08-proof.webp" width="44%"/></a>

`#30324B`  `#4C5782`  `#729EAA`  `#FFE2A3`  `#E68D92`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 细褐线围出头重脚轻的圆润比例，亮部像旧糖纸般柔和，浅金与粉红落在雾蓝底色上。手绘远景留着柔软颗粒，眼睛或小型反光面以两点高光显出灵气。 | Fine brown lines wrap top-heavy rounded shapes in soft gold and candy pink against a grainy mist-blue distance. |
| 构图 · Framing | 圆润上部压过小底座，轮廓外留足弹起空间。 | Balance a rounded upper mass on a small base with room for a bounce. |
| 动作 · Motion | 先用细小停顿引出突然抬升，再让偏大的上部轻轻前倾回正，柔软边缘晚两帧落下，高光闪动一次。 | Pause, lift in surprise and tip gently forward before settling. Loose edges trail by two frames and twin glints briefly sparkle. |
| 编程 · Code | 将上部转轴设在重心下方，用阻尼振荡控制回正，附属物延后两帧，反光点只做一次短促缩放。 | Pivot below the center of mass. Dampen the return, offset accessories by two frames and pulse the catchlight once. |
| 避免 · Avoid | 玻璃娃娃质感、强烈赛博光效、机械匀速摇摆 | Glassy dolls, cyber glow, metronomic sway |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「复古卡哇伊」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
细褐线围出头重脚轻的圆润比例，亮部像旧糖纸般柔和，浅金与粉红落在雾蓝底色上。手绘远景留着柔软颗粒，眼睛或小型反光面以两点高光显出灵气。
色板按轮廓、暗部、主色、亮部、强调色排列为 #30324B #4C5782 #729EAA #FFE2A3 #E68D92。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
圆润上部压过小底座，轮廓外留足弹起空间。
先用细小停顿引出突然抬升，再让偏大的上部轻轻前倾回正，柔软边缘晚两帧落下，高光闪动一次。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现玻璃娃娃质感、强烈赛博光效、机械匀速摇摆。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Retro Kawaii throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Fine brown lines wrap top-heavy rounded shapes in soft gold and candy pink against a grainy mist-blue distance.
Palette in order of outline, shadow, body, light and accent colors #30324B #4C5782 #729EAA #FFE2A3 #E68D92.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Balance a rounded upper mass on a small base with room for a bounce.
Pause, lift in surprise and tip gently forward before settling. Loose edges trail by two frames and twin glints briefly sparkle.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Glassy dolls, cyber glow, metronomic sway.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show B08
python3 scripts/studio.py reference B08 --out B08.png
python3 scripts/studio.py reference B08 --proof --out B08-proof.png
```

## B09

**少女漫画 · Shōjo Manga** · 15 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#B09) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#B09)

<a href="../../skills/animation-styles/assets/art/B.png"><img alt="B09 · Study" src="../assets/tiles/B09.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/B.png"><img alt="B09 · Same story" src="../assets/tiles/B09-proof.webp" width="44%"/></a>

`#592337`  `#A14560`  `#E88093`  `#FFE4CE`  `#FFE485`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 发丝般的玫瑰色细线沿长弧层层卷曲，轮廓边缘留出透气的断笔。粉橘与莓红透明叠染，暗部布满细网点，珍珠白星芒聚在视觉中心，前后景以大小不同的光斑隔开。 | Curl fine rose lines through translucent peach and berry washes. Nest pearl starbursts inside halftone shadows and layered bokeh. |
| 构图 · Framing | 在视线外侧布置不对称的花形空白，最亮星芒只出现一次。 | Frame the gaze with asymmetric floral gaps. Reserve the strongest sparkle for one moment. |
| 动作 · Motion | 镜头沿弧线轻轻靠近，松散边缘随气流慢半拍起伏，星芒由近及远依次亮起再收细。 | Drift inward on an arc as fine edges flutter and glints bloom from near to far. |
| 编程 · Code | 用贝塞尔曲线生成变宽笔触，阴影区叠五像素间距的点阵，四角星按景深错开零点二秒缩放。 | Use variable-width Béziers, a 5 px dot screen inside shadows and four-point glints staggered by 0.2 seconds. |
| 避免 · Avoid | 满屏等大闪星、死黑投影、粗直轮廓 | Identical sparkles, dead-black shadows, blunt strokes |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「少女漫画」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
发丝般的玫瑰色细线沿长弧层层卷曲，轮廓边缘留出透气的断笔。粉橘与莓红透明叠染，暗部布满细网点，珍珠白星芒聚在视觉中心，前后景以大小不同的光斑隔开。
色板按轮廓、暗部、主色、亮部、强调色排列为 #592337 #A14560 #E88093 #FFE4CE #FFE485。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
在视线外侧布置不对称的花形空白，最亮星芒只出现一次。
镜头沿弧线轻轻靠近，松散边缘随气流慢半拍起伏，星芒由近及远依次亮起再收细。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现满屏等大闪星、死黑投影、粗直轮廓。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Shōjo Manga throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Curl fine rose lines through translucent peach and berry washes. Nest pearl starbursts inside halftone shadows and layered bokeh.
Palette in order of outline, shadow, body, light and accent colors #592337 #A14560 #E88093 #FFE4CE #FFE485.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Frame the gaze with asymmetric floral gaps. Reserve the strongest sparkle for one moment.
Drift inward on an arc as fine edges flutter and glints bloom from near to far.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Identical sparkles, dead-black shadows, blunt strokes.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show B09
python3 scripts/studio.py reference B09 --out B09.png
python3 scripts/studio.py reference B09 --proof --out B09-proof.png
```

## B10

**青铜星象 · Bronze Orrery** · 10 姿势/秒 · poses per second · [用这款画风创作](https://jasonlee16888.github.io/animation-styles/#B10) · [Direct a film](https://jasonlee16888.github.io/animation-styles/?lang=en#B10)

<a href="../../skills/animation-styles/assets/art/B.png"><img alt="B10 · Study" src="../assets/tiles/B10.webp" width="44%"/></a> <a href="../../skills/animation-styles/assets/proofs/B.png"><img alt="B10 · Same story" src="../assets/tiles/B10-proof.webp" width="44%"/></a>

`#131F20`  `#25453C`  `#518779`  `#E9CF91`  `#D39B42`

| | 中文 | English |
|---|---|---|
| 笔触 · Look | 以古代青铜星仪的同心圆与榫接结构组织画面，铜绿积在凹槽，凸起的金边被岁月磨亮。深褐刻线密布在弧面，星孔透出暖白微光，层叠镂空投影在暗青底上交错。 | Build nested circles and mortise joints in the style of an ancient bronze armillary sphere. Pool verdigris in engraved grooves and gild the worn edges. Tiny star apertures cast warm light through the lattice. |
| 构图 · Framing | 用偏心圆嵌套构图，让高光落在机械刻度上。 | Nest off-center circles and align the strongest glint with one marking. |
| 动作 · Motion | 贴近弧面绕行，外环先转，咬合的内环随后反向转动，停下时悬挂配重多摆一个小弧。 | Arc close to the curved surface as meshed rings counterrotate, then let a suspended weight swing once after they stop. |
| 编程 · Code | 按半径比例反向联动齿环角速度，凹处遮罩混入铜绿，凸边以掠射角叠加窄金光。 | Counterrotate meshed rings inversely to radius. Mask patina into recesses and add grazing gold glints. |
| 避免 · Avoid | 镜面铬钢、无轴心漂转、锈斑逐帧闪动 | Chrome, drifting pivots, flickering patina |

<details>
<summary>6 秒提示词 · Editable 6-second prompt</summary>

```text
[替换为你的角色、地点和关键动作]
整片固定使用「青铜星象」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。
以古代青铜星仪的同心圆与榫接结构组织画面，铜绿积在凹槽，凸起的金边被岁月磨亮。深褐刻线密布在弧面，星孔透出暖白微光，层叠镂空投影在暗青底上交错。
色板按轮廓、暗部、主色、亮部、强调色排列为 #131F20 #25453C #518779 #E9CF91 #D39B42。
反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。
用偏心圆嵌套构图，让高光落在机械刻度上。
贴近弧面绕行，外环先转，咬合的内环随后反向转动，停下时悬挂配重多摆一个小弧。
0–1.14s  明确起始位置、动作方向和受力支点，轮廓清楚。
1.14–4.68s  完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。
4.68–6s  落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。
避免出现镜面铬钢、无轴心漂转、锈斑逐帧闪动。
静音，不生成音乐。
```

```text
[Insert your character, setting and action]
Use Bronze Orrery throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.
Build nested circles and mortise joints in the style of an ancient bronze armillary sphere. Pool verdigris in engraved grooves and gild the worn edges. Tiny star apertures cast warm light through the lattice.
Palette in order of outline, shadow, body, light and accent colors #131F20 #25453C #518779 #E9CF91 #D39B42.
Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.
Nest off-center circles and align the strongest glint with one marking.
Arc close to the curved surface as meshed rings counterrotate, then let a suspended weight swing once after they stop.
0–1.14s  Define the opening silhouette, direction and support.
1.14–4.68s  Perform the requested action with correct occlusion and delayed secondary motion.
4.68–6s  Reach a clear ending pose or carry the requested trajectory into the cut.
Avoid Chrome, drifting pivots, flickering patina.
Silent video without music.
```

</details>

```sh
python3 scripts/style.py show B10
python3 scripts/studio.py reference B10 --out B10.png
python3 scripts/studio.py reference B10 --proof --out B10-proof.png
```

[全部画风 · Catalog](../catalog.md)
