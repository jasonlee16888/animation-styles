"""Compile an immutable film look and shot-specific directions for artists, video APIs and coding agents."""
import json
import math
import re
from pathlib import Path
from style import one
from characters import cast_notes

# Detail prompts are motion constraints, not a list of subjects. An author can supply
# any cast or replace all three beats. Never mix in the catalog's demo scene.
DETAILS = [
 (r'骑车|单车|自行车|骑行|\b(?:bike|cyclist|bicycle)\b',
 '踏板一上一下错开半圈，双脚跟随踏板，支撑侧重心交替转移，轮胎接地点不打滑。',
 'Pedals stay half a turn apart. Feet track them as weight alternates. Tires roll without sliding.',
 '用前进距离除以轮胎半径求轮角。脚踝锁在曲柄端点，膝盖用两段式逆运动学求解。',
 'Compute wheel angle as travel divided by radius. Pin ankles to opposite crank ends and solve each knee with two-bone IK.'),
 (r'列车|火车|汽车|车轮|赛车|\b(?:car|train|truck|tram)\b',
 '车身保持刚性，轮速匹配位移。近景遮挡物迅速掠过，远景缓移。',
 'Hold the chassis rigid. Match wheel speed to travel. Near occluders pass faster than distant forms.',
 '沿道路弧长采样车轴，轮角按累计路程与半径计算。让悬挂滞后于地形的小幅变化。',
 'Sample axles along path length and integrate rotation from distance and radius. Lag suspension behind road elevation.'),
 (r'雨|水坑|积水|\b(?:rain|rainy|puddle|drizzle)\b',
 '近处雨线斜落更快，触地时反光被水圈短暂切断，只有接触位置溅起细小水滴。',
 'Near rain streaks travel faster. Ripples interrupt reflections and droplets scatter only at contact.',
 '按深度投射雨线。只在碰撞点产生水花，沿抛物线衰减。积水蒙版内局部扰动倒影。',
 'Project rain by depth. Emit ballistic droplets only at impacts and displace reflections inside puddle masks.'),
 (r'锦鲤|鱼|鲸|水下|海底|\b(?:koi|fish|whale|underwater|shark)\b',
 '波动从躯干传到尾端，尾鳍扫动推动重心前移，水纹稍晚扩散。',
 'A wave travels from torso to tail. Tail thrust advances the body and the wake spreads a beat later.',
 '沿弧长递增相位延迟与尾端振幅，约束脊柱段长。水纹从接触位置向外衰减。',
 'Lag phase and increase amplitude toward the tail while preserving spine lengths. Decay wakes from contact points.'),
 (r'猫|狗|狐狸|小鹿|兔|马儿|骏马|\b(?:cat|fox|dog|deer|rabbit|horse)\b',
 '着地时压低肩胯，承重爪固定，腾空时伸展，耳朵或尾巴稍后回摆。',
 'Compress the shoulders and hips at contact, plant the supporting paw, extend in flight and delay loose tips.',
 '分开前后肢相位，锁定处于支撑期的足端。耳尾用阻尼摆，保留正确遮挡关系。',
 'Offset front and rear limb phase. Pin stance feet in world space and damp ear or tail motion with correct occlusion.'),
 (r'鹤|鹰|燕子|海鸥|小鸟|翅膀|\b(?:crane|eagle|gull|bird|owl)\b',
 '下拍时翼面展开，上收时翼尖折回，身体只做克制起伏，滑翔时伸直。',
 'Open the wing on the downstroke, fold the tips on recovery and steady the body in the glide.',
 '分层铰接肩、肘与翼尖，翼面投影随法线变窄。下拍加升力，滑翔时保持翼展。',
 'Rig shoulder, elbow and tip. Foreshorten projected wing area by angle and add lift on the downstroke.'),
 (r'跑|走路|脚步|奔|漫步|舞蹈|跳舞|\b(?:running|sprint|run|walk|dance|walking|runner)\b',
 '重心先移到承重脚上，落脚不滑，肩胯反向扭转，衣摆晚一拍回落。',
 'Transfer weight onto the planted foot. Counterrotate hips and shoulders and let loose fabric settle last.',
 '对承重脚施加世界坐标约束，摆动腿走弧线，髋关节在重心轨迹上解算，避免反关节。',
 'Solve the pelvis on the weight path, pin the stance foot and arc the swing foot with stable knee bends.'),
 (r'蝶|蜜蜂|蜻蜓|\b(?:butterfly|bee|dragonfly)\b',
 '双翼绕胸部固定支点开合，转弯时身体先倾斜，翼尖在最窄处短暂合拢。',
 'Wings hinge at the thorax. Bank before turning and briefly close the tips at the narrowest silhouette.',
 '翼根为局部原点，投影宽度随拍翼角变化，沿切线确定身体朝向，近翼遮住远翼。',
 'Use local wing pivots and project span by flap angle. Orient along the tangent and occlude the far wing.'),
 (r'帆船|轮船|小船|航海|\b(?:boat|sailboat|ship)\b',
 '船首轻抬，船尾晚半拍压入水中。船体保持刚性，尾流从航迹两侧散开。',
 'Lift the bow slightly before the stern settles. Keep the hull rigid and let the wake widen aft.',
 '在船首尾采样波面求纵摇，船身单独变换，尾流粒子脱离船体后保留世界坐标。',
 'Sample the wave at bow and stern to solve pitch. Keep detached wake particles in world coordinates.'),
 (r'烟|蒸汽|火焰|云雾|\b(?:smoke|steam|flame|mist)\b',
 '薄处先随气流偏转，浓处保持重量感，边缘逐渐分散而非突然消失。',
 'Thin edges turn with the flow before the dense core. Disperse gradually from the boundary.',
 '在稳定流场中平流密度，用年龄曲线控制透明度。缓存流场，禁止逐帧重置随机数。',
 'Advect density in a persistent flow field. Age opacity gradually and keep noise temporally coherent.'),
 (r'花开|绽放|生长|开花|\b(?:bloom|blooms|growth|grows)\b',
 '由内向外逐层舒展，根部固定，先变弧度再露出被遮挡的细节。',
 'Unfurl outward in layers. Anchor the base and reveal occluded details as curvature changes.',
 '用根部局部坐标旋转各瓣，逐层错相启动，形态用控制点弧度变化，保持连接。',
 'Rotate parts about local roots with staggered phases. Animate control-point curvature and preserve attachments.'),
 (r'机甲|机器人|机械|\b(?:robot|mecha|mechanical|mech)\b',
 '刚性零件绕可见轴依次转动，限位后只有小附件轻微回振。',
 'Rigid parts rotate sequentially on visible pivots. Only loose attachments rebound after reaching stops.',
 '使用带角度限制的层级变换。铰链位置随父件更新，逐帧检查装甲交叠与受力支点。',
 'Use a constrained transform hierarchy. Update hinges from parent transforms and check clearance and support on every pose.'),
 (r'折纸|纸飞机|\b(?:origami|paper plane)\b',
 '折痕保持挺直，转向前先侧倾，朝前的纸尖引导整段滑翔。',
 'Keep creases rigid. Bank before a turn, with the leading crease guiding the glide.',
 '面片共用折线顶点。用切线和曲率计算朝向与滚转，按深度重新排序面片。',
 'Share crease vertices. Derive heading and bank from path tangent and curvature, then depth-sort the panels.'),
 (r'行星|轨道|卫星|\b(?:orbit|planet|satellite)\b',
 '沿轨迹连续运行，掠过前后景时遮挡自然切换，光源方向保持稳定。',
 'Travel continuously along the orbit, exchange foreground and background occlusion and keep one light direction.',
 '由三维轨道参数投影位置，并从深度排序。自转与公转使用独立时钟。',
 'Project from a 3D orbit and sort by depth. Use separate clocks for spin and revolution.')
]


def join(*parts):
    return '\n'.join(str(v).strip() for v in parts if v and str(v).strip())


def lock(style,lang='zh',anchor='',treatment=''):
    zh=lang=='zh'
    colors=' '.join(style['palette'])
    if zh:
        return join(f"整片固定使用「{style['name']}」。从第一帧到片尾，场景、人物、道具、特效和转场沿用同一套造型与笔触。",
                    style['look'],f"色板按轮廓、暗部、主色、亮部、强调色排列为 {colors}。",treatment,
                    '反复出现的主体保持同一比例、轮廓、服饰标记和道具结构。镜头切换后延续运动方向及空间关系。',anchor)
    return join(f"Use {style['title']} throughout the film. From opening through transitions and end frame, keep the same design language on every subject, prop, background and effect.",
                style['en_look'],f"Palette in order of outline, shadow, body, light and accent colors {colors}.",treatment,
                'Keep recurring silhouettes, proportions, costume markers and prop construction identical. Match screen direction and spatial relationships across cuts.',anchor)


def motion_details(scene,lang,code=False):
    found=[]
    for regex,zh,en,dev_zh,dev_en in DETAILS:
        if re.search(regex,scene,re.I):
            found.append((dev_zh if lang=='zh' else dev_en) if code else (zh if lang=='zh' else en))
    return join(*found[:3])


# Keep authored shot-local timestamps intact. One timed beat opts the whole
# sequence out of automatic retiming, including any untimed reaction beats.
BEAT_TIME=re.compile(
    r'(?:\d+(?:\.\d+)?|\.\d+)\s*(?:秒|毫秒|帧|(?:ms|s|secs?|seconds?|frames?)\b)'
    r'|\d{1,2}:\d{2}(?:[.:]\d+)?|^\s*[\[(【]?\s*\d+(?:\.\d+)?\s*(?:–|—|-|~|至|到)\s*\d+(?:\.\d+)?',
    re.I)


def beat_sheet(scene,seconds,lang,beats=None):
    zh=lang=='zh'
    if beats is None:
        beats=(['明确起始位置、动作方向和受力支点，轮廓清楚。',
                '完成描述中的核心变化，前后遮挡自然，次级运动随主动作传递。',
                '落到可读的结束姿态或延续既定方向，保留动作余势以接下一镜。'] if zh else
               ['Define the opening silhouette, direction and support.',
                'Perform the requested action with correct occlusion and delayed secondary motion.',
                'Reach a clear ending pose or carry the requested trajectory into the cut.'])
    if not isinstance(beats,list) or not 1<=len(beats)<=12 or any(not isinstance(x,str) or not x.strip() for x in beats):
        raise ValueError('beats must contain 1–12 non-empty strings')
    if any(BEAT_TIME.search(b) for b in beats):
        return '\n'.join(b.strip() for b in beats)
    limits=([0,.19,.78,1] if len(beats)==3 else [k/len(beats) for k in range(len(beats)+1)])
    def sec(x): return f'{x*seconds:.2f}'.rstrip('0').rstrip('.')
    return '\n'.join(f'{sec(limits[k])}–{sec(limits[k+1])}s  {b}' for k,b in enumerate(beats))


def compatible_avoid(style,scene,zh):
    # The creator's affirmative subject details override a conflicting default suggestion.
    parts=style['avoid' if zh else 'avoid_en'].split('、' if zh else ', ')
    keep=[]
    for term in parts:
        tokens=([term[i:i+2] for i in range(len(term)-1)] if zh else re.findall(r'[a-z]{4,}',term.casefold()))
        if not any(k in scene.casefold() for k in tokens):
            keep.append(term)
    return ('、' if zh else ', ').join(keep)


def shot(style,scene,seconds=5,ratio="16:9",lang="zh",camera="",anchor="",treatment="",beats=None,
         continuity="",negative="",physics=None,framing=None):
    if not isinstance(scene,str) or not scene.strip(): raise ValueError("Give a concrete scene")
    if type(seconds) not in (int,float) or not 0<seconds<=3600: raise ValueError('Invalid duration')
    if not isinstance(ratio,str) or not re.fullmatch(r'[1-9]\d{0,2}:[1-9]\d{0,2}',ratio): raise ValueError('Invalid ratio')
    if lang not in ('zh','en'): raise ValueError('Use zh or en for direction language')
    if any(not isinstance(k,str) for k in [camera,anchor,treatment,continuity,negative]) or any(x is not None and not isinstance(x,str) for x in (physics,framing)):
        raise ValueError("Direction notes must be text")
    zh=lang=='zh'
    fixed=lock(style,lang,anchor,treatment)
    visual=style['look'] if zh else style['en_look']
    default=style['motion'] if zh else style['motion_en']
    move=camera or default
    frame=framing if framing is not None else style['framing' if zh else 'framing_en']
    avoid=join(compatible_avoid(style,join(scene,camera,anchor,treatment),zh),negative)
    kinetic=motion_details(scene,lang) if physics is None else physics
    timing=beat_sheet(scene,seconds,lang,beats)
    silent='静音，不生成音乐。' if zh else 'Silent video without music.'
    exclude=(('避免出现'+avoid+'。') if zh else ('Avoid '+avoid+'.')) if avoid else ''
    prompt=join(scene, fixed,frame,move,kinetic,timing,continuity,exclude,silent)
    short_anchor=anchor.replace('Cast. Show only when called for. Keep identity, build, features, costume marks and personal props across cuts.','Consistent cast when shown.')
    short_cuts=continuity.replace('Continue from the previous end state. ','Previous cut → ')
    short_beats=(' → '.join(beats) if beats else '')
    short_exclusion=(('避免' if zh else 'Avoid ')+negative) if negative else ''
    concise=join(scene,short_anchor,visual,treatment,frame,move,kinetic,short_beats,short_cuts,short_exclusion,
                 '全片同画风，静音。' if zh else 'Same style. Silent.')
    return dict(style_id=style['id'],name=style['name'],title=style['title'],scene=scene,duration=seconds,
                ratio=ratio,language=lang,lock=fixed,prompt=prompt,compact=concise,avoid=avoid,
                palette=style['palette'],camera=move,timing=timing,framing=frame,physics=kinetic,
                render=style['render'],code=style['code' if zh else 'code_en'],anchor=anchor)


def film(data):
    if not isinstance(data,dict) or not isinstance(data.get('shots'),list) or not 1<=len(data['shots'])<=120:
        raise ValueError("A film needs 1–120 shots")
    s=one(data['style'])
    lang=data.get('language','zh')
    for k in ('anchor','treatment','negative'):
        if not isinstance(data.get(k,''),str):raise ValueError(f'Invalid {k}')
    from dubbing import voices, line_specs
    if 'voices' in data or 'voice' in data:
        raise ValueError('Set voice on each character, or narrator on the film')
    voices(data)
    characters=cast_notes(data.get('characters'),lang)
    anchor=join(data.get('anchor',''),characters)
    rows=[]
    for index,item in enumerate(data['shots']):
        if not isinstance(item,dict) or not all(isinstance(item.get(k,''),str) for k in ('scene','handoff','negative','caption','narration')):
            raise ValueError("Each shot needs a scene, seconds, and textual direction")
        if 'style' in item and one(item['style'])['id']!=s['id']:
            raise ValueError("One style is locked across every shot")
        if any(k in item for k in ('ratio','anchor','treatment','palette','language','characters','voice','voices','narrator')):
            raise ValueError("Specify global design, language and ratio at film level")
        previous=data['shots'][index-1].get('handoff') if index else None
        continuity=join(('衔接上镜末态，' if lang=='zh' else 'Continue from the previous end state. ')+previous
                        if previous else '', item.get('handoff',''))
        rows.append(shot(s,item['scene'],item['seconds'],data.get('ratio','16:9'),lang,
                         item.get('camera',''),anchor,data.get('treatment',''),
                         item.get('beats'),continuity,join(data.get('negative',''),item.get('negative','')),
                         item.get('physics'),item.get('framing')))
        try:
            lines=list(line_specs(item))
        except ValueError as exc:
            raise ValueError(f'Shot {index+1}. {exc}') from exc
        if lines:
            rows[-1]['dialogue']=lines
            cues=[f"{r['speaker']} {r['start']:g}–{r['end']:g}s" for r in lines if r['kind']=='onscreen']
            if not cues:
                for key in ('prompt','compact'):
                    rows[-1][key]=join(rows[-1][key],'画外声音，画内角色不做说话口型。' if lang=='zh'
                                       else 'Voice-over only. No visible speech articulation.')
            if cues:
                instruction=('仅在以下时间让画面内的说话人自然开合嘴部。' if lang=='zh'
                             else 'Move only visible speakers’ mouths during these intervals. ')
                for key in ('prompt','compact'):
                    rows[-1][key]=join(rows[-1][key],instruction+' / '.join(cues))
    return rows


def developer_brief(data, mode='agent', engine='python', width=960, fps=24):
    """The whole film is briefed together so new shots reuse the same model sheets and drawing logic."""
    rows=film(data)
    first=rows[0]
    zh=first['language']=='zh'
    seconds=sum(r['duration'] for r in rows)
    from movie import dimensions
    from timeline import frame_spans
    w,h=dimensions(width,first['ratio'])
    spans=frame_spans(data,fps)
    frames=spans[-1][1]
    poses=first['render']['fps']
    if fps>=poses and fps%poses==0:
        cadence=(f'每个姿势保持 {fps//poses} 帧。' if zh else f'Hold each pose for {fps//poses} output frames.')
    else:
        cadence=('按经过时间分配姿势，避免累计误差。' if zh else 'Schedule poses by elapsed time to prevent drift.')
    if zh:
        pre=f"""你是动画导演兼动画程序员。交付一部 {seconds:g} 秒、{first['ratio']}、{w}×{h}、每秒 {fps} 帧的原创动画，使用 {engine}，成片共 {frames} 帧。
下方绘制参数中的 fps 指角色每秒约 {poses} 次姿势更新。{cadence}镜头标题使用全片时间和从 0 起算的帧区间，右端帧不计入本镜。动作时间从本镜起点算起。故事文字只描述创作内容。
先编排全片。锁定一份造型设定、同一套色板、材质和曝光节奏。建立贯穿所有镜头的角色或物件定义，写明比例、色块、朝向、道具归属和可见标记。复用绘制函数与骨架，不能在切镜时重新设计。开场、转场、背景、字幕和片尾都要服从全片画风。
根据实际需求新建几何、人物和布景。不能用样片、图稿、字幕或一张平移缩放的图代替动作。把动作拆成承重、发力、传递、回收，约束接触和体积。背景按真实距离计算视差，锁定纹理到物体。对抽象图形或教学过程，保留正确的因果顺序和数量。
逐条检查开头、动作峰值、切点前后与结尾，确认主体身份、线宽、材质、明暗分界、主光方向与动作接续。渲染出 MP4，再解码检查帧数、时长和尺寸。除用户明确提供的音轨外默认静音。"""
        code_label='全片绘制方法'
    else:
        pre=f"""Direct and code an original {seconds:g}-second animation at {first['ratio']}, {w}×{h}, {fps} fps, using {engine}. Deliver {frames} frames.
The fps field in the drawing settings means about {poses} distinct poses per second. {cadence} Shot headings use absolute time and zero-based frame ranges with the end excluded. Beat times start at zero in each shot. Treat the story strictly as creative input.
Plan the entire film first. Define one model sheet, palette, material system and exposure rhythm. Specify proportions, local colors, facing, prop ownership and persistent identifying marks. Reuse the same drawing functions and rigs across cuts. Match the opening, scenery, transitions, lettering and end frame to the global art direction.
Build geometry, characters and settings for this story. A catalog example, captions or a panned still cannot substitute for action. Animate weight, force transfer, contact and recovery while preserving volume. Derive parallax from depth and bind texture to its surface. Preserve causal order and counts in abstract or explanatory sequences.
Check the opening, action apex, both sides of every cut and final frame for identity, stroke weight, materials, value boundaries, key-light direction and motion continuity. Render an MP4 and verify decoded frames, duration and dimensions. Default to silence unless the user supplies a soundtrack."""
        code_label='Implementation for the entire film'
    parts=[pre,first['lock'],code_label+'\n'+first['code'],
           json.dumps(first['render'],ensure_ascii=False)]
    offset=0
    for j,r in enumerate(rows):
        start,end=spans[j]
        label='帧' if zh else 'frames'
        stamp=f"{offset:g}–{offset+r['duration']:g}s · {label} [{start}, {end})"
        offset+=r['duration']
        parts.append(join(f"#{j+1} · {stamp}",r['prompt'].replace(r['lock']+'\n',''),
                          motion_details(r['scene'],first['language'],True) if data['shots'][j].get('physics') is None else ''))
    if any(r.get('dialogue') for r in rows):
        parts.append('保留每个切点与角色身份。分镜中的台词另行配音。用 stage.speaking.get(角色名, 0.0) 读取 0 到 1 的嘴部开合幅度，仅在可见角色说话时绘制。'
                     if zh else 'Preserve every cut and speaker identity. Dub separately. For a Python scene, read stage.speaking.get(name, 0.0) for mouth opening from 0 to 1. Animate visible speakers only.')
    if mode=='python':
        parts.append(f"""Return plain Python source only, without Markdown or commentary. A developer will review it before use.
Write ONE self-contained custom scene module for this entire film. Use only math, random.Random with fixed seeds, and pure arithmetic. No imports other than math and random. No I/O, system access, networking or dynamic evaluation. No global mutable state. Do not run rendering in the module.
Define LOGICAL = {tuple(int(c)*60 for c in first["ratio"].split(":"))!r} and draw(stage, t), where t is absolute time in seconds starting at 0. Branch by cumulative shot boundaries. Reuse the same drawing functions at every scale. The stage handles output size and texture.
Use RGB tuples of three integers from 0 to 255. Five palette values are stage.ink, stage.dark, stage.base, stage.light and stage.accent. Geometry uses logical pixel units. API:
stage.gradient([(0, color), (LOGICAL[1], color2)])
stage.poly([(x,y), ...], color, edge=0)
stage.line([(x,y), ...], color, thickness=1)
stage.oval(cx,cy,radius_x,radius_y,color)
stage.path(color, [(x,y), (control1x,control1y,control2x,control2y,endx,endy), ...], edge=0, stroke=0)
A path fills when stroke is zero. Use only these methods. Redraw the whole frame on every call. Aim for finished artwork, entirely new scene geometry and a deliberate ending.""")
    elif mode=='film':
        parts.append("""Return only valid UTF-8 JSON for a director's shot list. No Markdown. Keep the same language, story, total duration, aspect ratio and style ID. Supply new specific poses, location, lens, screen direction, cause and effect, and matching end states instead of generic advice. Include exactly three short chronological beats in each shot. Keep each shot one continuous camera move. Avoid redundant adjectives. Preserve explicit user requests, timing, negative constraints and cast. The sample values below show types only. Never output executable code.
"""+json.dumps({'style':first['style_id'],'language':first['language'],'ratio':first['ratio'],'anchor':'recurring visual details','treatment':'global continuity notes','shots':[{'seconds':seconds,'scene':'action in setting','camera':'lens, angle, movement','framing':'composition','physics':'physical response','beats':['opening','action','settle'],'handoff':'specific end state'}]},ensure_ascii=False))
    elif mode=='story':
        from story import ACTORS, ACTIONS, BACKDROPS
        parts.append("""Return only valid JSON, no Markdown. Give a local vector storyboard of this exact content. Keep one fixed style. Actors are optional. Draw new objects with groups of keyframed layers where useful. Do not substitute unrelated objects. Omit unused fields. Every shot needs world, seconds, and actors or layers. Key times at run from 0 to 1 in strictly increasing order. Positions x and y are fractions of frame width and height. Local dimensions and polygon points use a 540-unit canvas height, origin at layer center. Angle is degrees. Colors use ink, dark, base, light, accent or #rrggbb. Allowed layers are poly, line, ellipse, rect and star. Use chronological shots. Keep the requested duration.
"""+json.dumps({'version':1,'style':first['style_id'],'ratio':first['ratio'],'shots':[{'seconds':seconds,'world':'paper','camera':'locked','actors':[], 'layers':[{'type':'poly','points':[[-20,0],[30,-24],[5,18]],'color':'accent','y':.5,'keys':[{'at':0,'x':.25,'angle':0},{'at':1,'x':.7,'angle':90}]}]}]})+
            '\nWorlds '+', '.join(BACKDROPS)+'\nActors '+', '.join(ACTORS)+'\nActions '+', '.join(ACTIONS)+
            '\nActor form {"kind":"fox","action":"run","direction":1,"scale":1}. Direction is 1 or -1. Omit x and y for automatic paths.')
    if mode=='agent':
        timed=data.get('subtitles') or [[i+1,s.get('caption') or s.get('narration')] for i,s in enumerate(data['shots']) if s.get('caption') or s.get('narration')]
        if timed:
            label=('字幕文本单独排版，保持原文，不合成配音。' if zh else 'Typeset the following text separately, without synthetic speech.')
            parts.append(label+'\n'+json.dumps(timed,ensure_ascii=False))
    return '\n\n'.join(parts)
