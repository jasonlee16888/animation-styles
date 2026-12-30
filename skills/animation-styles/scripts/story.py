"""Text cues -> editable shot list. Unsupported subjects require an authored scene, never a stock replacement."""
import copy
import json
import math
import re
import zlib
from pathlib import Path

from style import one
from cast import ACTORS
from world import WATER, BACKDROPS

SUBJECTS = {
 'koi':'锦鲤 墨鲤 鲤鱼 红鲤 koi carp', 'whale':'鲸鱼 鲸 豚 whale', 'shark':'鲨鱼 鲨 shark',
 'fish':'金鱼 小鱼 鱼儿 鱼 fish goldfish', 'crane':'仙鹤 白鹤 丹顶鹤 鹤 crane heron',
 'bird':'飞鸟 小鸟 燕子 海鸥 麻雀 鸟 bird swallow seagull gull', 'owl':'猫头鹰 owl',
 'eagle':'苍鹰 雄鹰 鹰 隼 eagle hawk falcon', 'butterfly':'蝴蝶 蝶 butterfly butterflies',
 'bee':'蜜蜂 黄蜂 bee bumblebee', 'dragonfly':'蜻蜓 dragonfly', 'cat':'小猫 猫咪 猫 kitten cat',
 'fox':'狐狸 狐 fox foxes', 'rabbit':'兔子 兔 bunny rabbit hare', 'dog':'小狗 狗 犬 dog puppy corgi',
 'deer':'小鹿 梅花鹿 鹿 deer fawn', 'bear':'小熊 熊 bear', 'panda':'熊猫 panda',
 'horse':'骏马 白马 马儿 马 horse pony', 'boat':'帆船 小船 船 sailboat boat yacht',
 'ship':'轮船 汽船 渡轮 ship steamship ferry', 'submarine':'潜艇 潜水艇 submarine',
 'plane':'飞机 双翼机 plane airplane aeroplane biplane', 'paperplane':'纸飞机 paper-plane paperplane',
 'rocket':'火箭 飞船 rocket spaceship', 'ufo':'飞碟 ufo', 'balloon':'热气球 气球 balloon',
 'kite':'风筝 纸鸢 kite', 'car':'汽车 赛车 轿车 小车 跑车 car roadster', 'train':'火车 列车 高铁 电车 train tram',
 'truck':'货车 卡车 truck lorry', 'bike':'自行车 单车 骑行 骑车 bicycle bike cyclist',
 'scooter':'踏板车 电动车 scooter', 'motorbike':'摩托车 摩托 motorcycle motorbike',
 'runner':'跑者 运动员 跑步者 跑步 runner athlete jogger', 'girl':'少女 女孩 女生 女人 姑娘 女子 girl woman',
 'boy':'少年 男孩 男生 男子 男人 boy man', 'skater':'滑板 滑手 skater skateboarder skateboard',
 'ninja':'忍者 剑客 侠客 武士 ninja samurai swordsman', 'mage':'魔法师 法师 魔女 巫师 wizard witch mage',
 'knight':'骑士 knight', 'astronaut':'宇航员 航天员 astronaut cosmonaut',
 'robot':'机器人 机械人 robot android droid', 'mech':'机甲 机动战士 mech mecha', 'dancer':'舞者 舞娘 dancer',
 'traveler':'旅人 旅客 行人 信使 邮差 路人 traveler traveller courier',
 'dragon':'巨龙 飞龙 神龙 龙 dragon', 'serpent':'大蛇 蛇 serpent snake',
 'flower':'向日葵 花朵 莲花 荷花 小花 花开 花苞 花儿 flower sunflower blossom',
 'tree':'大树 古树 树木 一棵树 树 tree', 'mushroom':'蘑菇 mushroom', 'fireworks':'烟花 烟火 焰火 fireworks firework',
 'planet':'行星 星球 土星 planet saturn', 'windmill':'风车 windmill', 'lantern':'灯笼 孔明灯 天灯 lantern',
 'lighthouse':'灯塔 lighthouse', 'sun':'太阳 日轮 sun'
}
WORLDS = {
 'underwater':'海底 水下 深海 海中 海里 水里 深蓝水域 underwater ocean-floor undersea',
 'space':'太空 星际 星空 宇宙 银河 星云 星河 星球外 space cosmos galaxy nebula orbit',
 'harbor':'码头 港湾 港口 海港 harbor harbour port dock',
 'bamboo':'竹林 竹海 bamboo', 'forest':'森林 树林 林间 松林 丛林 林中 林地 forest woods woodland jungle',
 'rooftop':'屋顶 楼顶 天台 rooftop roof', 'street':'街道 街头 街角 马路 街巷 小巷 公路 车道 街 street road avenue alley highway',
 'city':'城市 都市 楼宇 摩天楼 城中 高楼 city skyline downtown metropolis',
 'desert':'沙漠 戈壁 沙丘 desert dune dunes', 'canyon':'山谷 峡谷 山涧 峭壁 canyon valley gorge',
 'garden':'庭院 花园 花田 樱花园 果园 花丛 garden orchard', 'meadow':'草地 草原 草坪 原野 田野 麦田 田间 meadow field fields prairie grassland',
 'lake':'湖 湖畔 湖面 lake pond', 'river':'河流 江面 溪流 溪畔 水面 河边 河 river stream creek',
 'sea':'海面 大海 海上 海边 海岸 海洋 海浪 海滩 海岛 海湾 海天 ocean sea coast beach shore waves',
 'snow':'雪地 雪山 雪原 冰原 雪坡 雪林 冰川 glacier snowfield tundra',
 'mountains':'群山 山间 山脉 山巅 高山 山顶 山野 山峦 mountains mountain hills peaks alpine',
 'sky':'云端 云层 云海 天空 天际 高空 天上 蓝天 夜空 云间 sky clouds cloud',
 'studio':'舞台 棚拍 展台 studio stage', 'paper':'纸上 宣纸 纸面 白纸 留白 纯色背景 paper blank white-sheet'
}
WEATHER = {'rain':'下雨 夜雨 暴雨 细雨 雨 雨天 雨夜 rain rainy drizzle downpour',
 'snow':'飘雪 下雪 风雪 暴雪 飞雪 雪花 snow snowing snowy blizzard', 'petals':'花瓣 落樱 樱吹雪 petals',
 'leaves':'树叶 飘叶 落叶 leaves foliage', 'embers':'余烬 火星 火花 sparks embers',
 'fireflies':'萤火 萤火虫 fireflies firefly', 'bubbles':'泡泡 气泡 bubbles',
 'clear':'晴天 晴朗 无雨 无雪 clear sunny'}
LIGHTS = {'night':'月光 夜晚 夜幕 深夜 黑夜 夜 夜色 星空 午夜 月下 夜空 night moonlight moonlit midnight dark',
 'sunset':'夕阳 日落 黄昏 暮色 落日 傍晚 朝霞 日出 晚霞 余晖 sunset dusk sunrise dawn twilight',
 'mist':'雾 薄雾 阴天 朦胧 mist fog misty foggy overcast', 'day':'白天 白昼 阳光 正午 晴空 白日 日光 晴天 daylight day noon sunlight sunlit sunny'}
ACTIONS = {'umbrella':'打伞 撑伞 雨伞 umbrella', 'wave':'挥手 招手 wave waves waving','dance':'跳舞 起舞 舞蹈 旋舞 dance dances dancing',
 'jump':'跳跃 跳过 跃过 跃出 跳起 跃起 跳 跳动 jump jumping jumps hop hops leaping leap leaps',
 'spout':'喷水 spout spouting sprays', 'cast':'施法 魔法光 发射魔法 cast casting spells',
 'fire':'喷火 吐火 breathes-fire fire-breathing', 'fly':'飞行 翱翔 飞越 飞过 飞向 掠过 滑翔 fly flying flies glide glides soaring soar',
 'rise':'升起 升空 升上 起飞 上升 发射 lift rise rises rising ascending launches launch lifting',
 'fall':'下降 俯冲 降落 落下 fall falls falling descends diving dive',
 'bloom':'绽放 开花 盛开 花开 bloom blooming blossoms blooms opens', 'grow':'生长 长大 grow grows growing',
 'swim':'游动 游过 游向 畅游 潜游 游泳 swim swims swimming', 'dash':'冲过 冲刺 疾驰 狂奔 飞驰 加速 dash dashes sprint sprinting races racing',
 'run':'奔跑 奔向 跑过 追逐 追赶 奔驰 跑 跑步 run running runs chase chases gallops gallop',
 'walk':'走路 行走 散步 漫步 走过 走向 步行 走 walk walking walks stroll strolls',
 'spin':'旋转 转圈 spin spins spinning twirl twirls', 'idle':'静止 原地 停下 站立 停留 等待 眨眼 站在 悬停 停在 idle waiting waits blinking blinks standing hovers hovering still',
 'drift':'漂浮 飘动 漂流 飘过 飘荡 漂泊 漂移 drift drifts floating floats float',
 'sail':'航行 扬帆 行驶 驶过 驶向 穿过 穿越 sail sails sailing cruises cruising drive drives driving crosses ride rides'}
CAMERAS = {'locked':'固定 固定机位 静止镜头 locked tripod fixed static',
 'push':'推进 推近 拉近 推镜头 push-in zoom-in dolly-in',
 'pull':'拉远 后退 拉开 退镜 pull-back pull-out zoom-out',
 'follow':'跟拍 跟随 追拍 follow follows tracking track',
 'pan':'横移 横摇 平移 pan panning'}
COLORS = {'红':'#f04b39','橙':'#ff862b','黄':'#ffcf3b','绿':'#3fa56d','蓝':'#3996f5','紫':'#a372e8',
          '粉':'#ff98be','金':'#e9b548','白':'#fff5de','黑':'#222333','银':'#b9cfd7','灰':'#969ca3'}
COLORS.update(dict(zip('red orange yellow green blue purple pink gold white black silver gray'.split(),list(COLORS.values()))))
FISH={'koi','whale','shark','fish','submarine'}
WINGS={'crane','bird','owl','eagle','butterfly','bee','dragonfly','plane','paperplane','rocket','ufo','balloon','kite','dragon','serpent','astronaut'}
WHEELS={'car','train','truck','bike','scooter','motorbike'}
HUMAN={'runner','girl','boy','ninja','mage','knight','astronaut','robot','mech','dancer','traveler','skater'}
LANDMARK={'flower','tree','mushroom','fireworks','planet','windmill','lantern','lighthouse','sun'}
EXTRA={'fireworks','planet','flower','tree','sun','windmill','mushroom','lighthouse'}
COMMANDS=tuple(ACTIONS)
TOKENS=('ink','dark','base','light','accent')


def locate(text, words):
    # Longer noun phrases mask the shorter names they contain, e.g. paper plane / plane.
    hits=[]
    for key, row in words.items():
        for word in row.split():
            if word.isascii():
                pattern=r'(?<![a-z])'+re.escape(word).replace(r'\-',r'[- ]')+r'(?:s)?(?![a-z])'
                match=re.search(pattern,text,re.I)
                if match: hits.append((match.start(),match.end(),key))
            else:
                pos=text.find(word)
                if pos>=0: hits.append((pos,pos+len(word),key))
    used=[]
    for a,b,key in sorted(hits,key=lambda t: (t[0]-t[1],t[0])):
        if not any((a<y and b>x) or key==name for x,y,name in used):
            used.append((a,b,key))
    return sorted(used)


def cue(text, words, fallback=None):
    hits=locate(text,words)
    return min(hits,key=lambda v:(v[0]-v[1],v[0]))[2] if hits else fallback


def default_world(name):
    if name in ('koi','fish','shark','submarine'): return 'underwater'
    if name in ('whale','ship','boat','lighthouse'): return 'sea'
    if name in ('planet','rocket','ufo','astronaut'): return 'space'
    if name in ('bee','dragonfly','butterfly','flower','mushroom'): return 'garden'
    if name in WINGS or name=='sun': return 'sky'
    if name in WHEELS or name in ('skater','runner'): return 'street'
    if name in HUMAN or name in ('fireworks','lantern'): return 'city'
    return 'meadow'


def default_action(name):
    if name in ('fireworks','lighthouse','windmill','tree','mushroom','sun'): return 'idle'
    if name=='flower': return 'bloom'
    if name=='planet': return 'spin'
    if name in ('balloon','lantern'): return 'rise'
    if name in FISH: return 'swim'
    if name in WINGS: return 'fly'
    if name in WHEELS or name in ('ship','boat'): return 'sail'
    if name=='dancer': return 'dance'
    if name=='mage': return 'cast'
    if name in ('robot','mech','traveler','knight'): return 'walk'
    return 'run'


def cues(text, *, subject=None, world=None, action=None, camera=None):
    if not text.strip(): raise ValueError("Describe the scene first.")
    raw=locate(text,SUBJECTS) if not subject else [(0,len(text),subject)]
    raw=[v for v in raw if not (v[2]=='tree' and text[v[1]:v[1]+1] in ('林','叶','枝','下','丛','梢','荫'))
         and not (v[2]=='horse' and text[v[1]:v[1]+1]=='路')
         and not (v[2]=='runner' and len(raw)>1 and text[v[0]:v[1]]=='跑步')]
    if len(raw)>1:
        if any(v[2] in ('bike','skater','scooter','motorbike') for v in raw):
            raw=[v for v in raw if v[2] not in ('boy','girl','runner','traveler')]
        raw.sort(key=lambda v:v[2] in EXTRA)
    if not raw:
        raise ValueError("No supported local subject. Use the skill to author a scene, supply --story / --subject, "
                         "or choose a video provider. 没有识别到内置主体，请按需求编写专属场景。")
    if len(raw)>5: raise ValueError("More than five subjects detected. Split the story into shots.")
    name=raw[0][2]
    context=re.sub(r'paper[ -]plane|star field|(?<!ocean )waves(?= on| from| at| to| in|$)',' ',text,flags=re.I)
    background=world or cue(context,WORLDS, default_world(name))
    if not world and cue(text,{'rooftop':WORLDS['rooftop']}): background='rooftop'
    if not world and 'star field' in text.lower(): background='space'
    if not world and (name in FISH or name in ("ship","boat","lighthouse")) and background=='sky': background='sea'
    shot={'scene':text,'world':background,'camera':camera or cue(text,CAMERAS,'auto'),'actors':[]}
    weather=cue(text,WEATHER)
    if weather: shot['weather']=weather
    light=cue(text,LIGHTS)
    if light: shot['light']=light
    for j,(start,end,noun) in enumerate(raw):
        stop=min([a for a,b,n in raw if a>start]+[len(text)])
        part=text[start:stop] if len(raw)>1 and not subject else text
        part=re.sub(r'(falling|drifting|floating) (leaves|petals|embers)','',part,flags=re.I)
        move=action if j==0 and action else cue(part,ACTIONS)
        if not move and j==0: move=cue(text,ACTIONS)
        if j and noun in EXTRA: move=None
        if move=='sail' and noun not in WHEELS|{'boat','ship'}: move=None
        if move=='wave' and noun not in HUMAN: move=None
        if move=='fly' and noun in FISH: move='swim'
        a={'kind':noun,'action':move or default_action(noun)}
        left=bool(re.search(r'向左|往左|右向左|右到左|leftward|\bleft\b|to the left|right to left',text,re.I))
        if left: a['direction']=-1
        prefix=text[max(0,start-14):start].lower()
        if text[start:end]=='白马': a['color']=COLORS['白']
        for word,value in COLORS.items():
            if re.search((r'\b'+word+r'\s+$') if word.isascii() else word+r'(色|色的|色的小|色小|色大|色的大|小|大)?$',prefix):
                a['color']=value
                break
        shot['actors'].append(a)
    return shot


def plan(text,style='A01',seconds=5,ratio='16:9',**choices):
    parts=[v.strip() for v in re.split(r'\s*(?:\|\||→|->|然后切到|下一镜[头]?|切镜到)\s*',text) if v.strip()]
    if not parts: raise ValueError("Missing scene")
    data={'version':1,'style':one(style)['id'],'ratio':ratio,'shots':[]}
    for part in parts:
        shot=cues(part,**choices)
        shot['seconds']=round(seconds/len(parts),6)
        data['shots'].append(shot)
    validate(data)
    return data


def number(v,lo,hi,name):
    if type(v) not in (int,float) or not lo<=v<=hi:
        raise ValueError(f"{name} must be between {lo} and {hi}")
    return v


def option(v,choices,k):
    if not isinstance(v,str) or v not in choices: raise ValueError(f"Unsupported {k}: {v!r}")


def check_paint(v):
    if not isinstance(v,str) or not (v in TOKENS or re.fullmatch(r'#[0-9A-Fa-f]{6}',v)):
        raise ValueError("Expected palette key or #rrggbb")


def check_track(item):
    if not isinstance(item.get('keys',[]),list) or len(item.get('keys',[]))>64: raise ValueError("Invalid keys")
    for frame in [item]+item.get('keys',[]):
        if not isinstance(frame,dict): raise ValueError("Keys must be objects")
        for k,low,hi in [('x',-3,4),('y',-3,4),('scale',.01,8),('angle',-3600,3600)]:
            if k in frame: number(frame[k],low,hi,k)
    last=-1
    if not isinstance(item.get('keys',[]),list) or len(item.get('keys',[]))>64: raise ValueError("Invalid keys")
    for frame in item.get('keys',[]):
        if not isinstance(frame,dict): raise ValueError("Keys must be objects")
        q=number(frame.get('at'),0,1,'at')
        if q<=last: raise ValueError("Keys must be chronological")
        last=q


def validate(data):
    if not isinstance(data,dict) or data.get('version')!=1: raise ValueError("Expected storyboard version 1")
    master=one(data.get('style','A01'))['id']
    option(data.get('ratio','16:9'), ('16:9','9:16','1:1','4:3','3:4','21:9','4:5','5:4','3:2','2:3'), 'ratio')
    shots=data.get('shots')
    if not isinstance(shots,list) or not 1<=len(shots)<=120: raise ValueError("Expected 1–120 shots")
    for s in shots:
        if not isinstance(s,dict): raise ValueError("Shot must be an object")
        if 'style' in s and one(s['style'])['id']!=master and data.get('allow_style_changes') is not True:
            raise ValueError("This storyboard locks one style for every shot. Set allow_style_changes only for an explicit comparison.")
        number(s.get('seconds'),.08,600,'seconds')
        number(s.get('seed',1),0,999999,'seed')
        if not isinstance(s.get('scene',''),str): raise ValueError("Scene must be text")
        option(s.get('world'), BACKDROPS, 'world')
        option(s.get('camera','auto'),['auto',*CAMERAS], 'camera')
        if 'light' in s: option(s['light'],LIGHTS,'light')
        if 'weather' in s: option(s['weather'],WEATHER,'weather')
        actors=s.get('actors',[])
        layers=s.get('layers',[])
        if not isinstance(actors,list) or not isinstance(layers,list) or len(actors)>16 or len(layers)>120 or not (actors or layers):
            raise ValueError("Use 1–16 actors or 1–120 custom vector layers")
        for a in actors:
            if not isinstance(a,dict): raise ValueError("Actor must be an object")
            option(a.get('kind'), ACTORS,'actor')
            option(a.get('action',default_action(a['kind'])),ACTIONS,'action')
            if a.get('direction',1) not in (-1,1): raise ValueError("direction must be 1 or -1")
            number(a.get('speed',1),.01,10,'speed')
            if 'color' in a: check_paint(a['color'])
            check_track(a)
        for layer in layers:
            if not isinstance(layer,dict): raise ValueError("Layer must be an object")
            option(layer.get('type'),('poly','line','ellipse','star','rect'),'shape')
            check_paint(layer.get('color','accent'))
            check_track(layer)
            for k in ('width','height','stroke'):
                number(layer.get(k,1),.01,3000,k)
            if layer['type'] in ('poly','line'):
                pts=layer.get('points')
                if not isinstance(pts,list) or not (3 if layer['type']=='poly' else 2)<=len(pts)<=256:
                    raise ValueError("Supply 2–256 line points or 3–256 polygon points")
                for v in pts:
                    if not isinstance(v,list) or len(v)!=2: raise ValueError("Point is [x,y]")
                    for n in v: number(n,-3000,3000,'point')
    return data


def load(path):
    return validate(json.loads(Path(path).read_text(encoding='utf-8')))
