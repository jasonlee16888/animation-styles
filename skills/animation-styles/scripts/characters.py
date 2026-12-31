"""Reusable character cards. Image data is opt-in and never resolved from paths in film JSON."""
import base64
import binascii
import json
import io
from pathlib import Path

MAX_COUNT=3
MAX_IMAGE=10*1024**2
MAX_FILE=44*1024**2


def cast_notes(characters,lang='zh'):
    """Keep style-independent identity and the on-screen action separate."""
    if not characters:
        return ''
    zh=lang=='zh'
    if not isinstance(characters,list) or len(characters)>MAX_COUNT:
        raise ValueError('Provide up to three characters in an array')
    title=('角色设定。仅在剧情需要时出场。跨镜保留身份、体态、五官、服饰标志与随身物。'
           if zh else 'Cast. Show only when called for. Keep identity, build, features, costume marks and personal props across cuts.')
    lines=[]
    seen=set()
    for i,entry in enumerate(characters,1):
        if not isinstance(entry,dict):
            raise ValueError('Each character needs a name and/or traits')
        name,traits=entry.get('name',''),entry.get('traits','')
        if not isinstance(name,str) or not isinstance(traits,str) or len(name)>64 or len(traits)>800:
            raise ValueError('Use character names of up to 64 and descriptions of up to 800 characters')
        name=name.strip() or (f'角色{i}' if zh else f'Character {i}')
        if name.casefold() in seen: raise ValueError('Give each character a distinct name')
        seen.add(name.casefold())
        lines.append(name+(' · '+traits.strip() if traits.strip() else ''))
    return '\n'.join([title]+lines)


def as_card(raw):
    """Only allow literal, verified image bytes. No URLs or file paths in a portable card."""
    if not isinstance(raw,dict) or raw.get('format')!='animation-styles.cast.v1':
        raise ValueError('Use a character card exported by Anime Studio')
    entries=raw.get('characters')
    if not entries: raise ValueError('Empty character card')
    cast_notes(entries)
    result=[]
    for entry in entries:
        item={k:entry.get(k,'').strip() for k in ('name','traits')}
        if 'voice' in entry:
            from voices import profile
            if not item['name']:raise ValueError('Name each speaking character')
            profile(entry['voice'])
            item['voice']=entry['voice']
        data=entry.get('image')
        if data:
            if not isinstance(data,str): raise ValueError('Character images must be embedded PNG or JPEG')
            prefix,_,value=data.partition(',')
            if prefix not in ('data:image/png;base64','data:image/jpeg;base64'):
                raise ValueError('Use embedded PNG or JPEG only')
            try: buf=base64.b64decode(value,validate=True)
            except (binascii.Error,ValueError):raise ValueError('Invalid image encoding') from None
            mime,_=verify_image(buf)
            if prefix!='data:'+mime+';base64':raise ValueError('Image content does not match the label')
            item['image']=buf
        if not any(item.values()):raise ValueError('Empty character entry')
        result.append(item)
    return result


def verify_image(buf):
    from PIL import Image
    if not 0<len(buf)<MAX_IMAGE:raise ValueError('Use a PNG or JPEG smaller than 10 MiB')
    try:
        with Image.open(io.BytesIO(buf)) as im:
            if im.format not in ('PNG','JPEG') or im.width*im.height>36000000 or getattr(im,'is_animated',False):
                raise ValueError('Select a single PNG or JPEG up to 36 MP')
            label=Image.MIME[im.format]
            dimensions=im.size
            im.verify()
        with Image.open(io.BytesIO(buf)) as im:im.load()
    except (OSError,Image.DecompressionBombError,SyntaxError) as exc:
        raise ValueError('Could not validate a still image') from exc
    return label,dimensions


def read_card(path):
    path=Path(path)
    if not path.is_file() or path.stat().st_size>MAX_FILE:
        raise ValueError('Choose a local character card under 44 MiB')
    return as_card(json.loads(path.read_text(encoding='utf-8')))


def cues(entries):
    return [{k:e[k] for k in ('name','traits','voice') if k in e} for e in entries]


def references(entries,lang='zh'):
    return [(e.get('name') or (f'角色{n}' if lang=='zh' else f'Character {n}'),e['image'])
            for n,e in enumerate(entries,1) if e.get('image')]


def save_card(names,traits,images,out,voices=None):
    voices=voices or []
    if len(voices)>len(names): raise ValueError('Provide at most one voice per character')
    if not 1<=len(names)<=MAX_COUNT or len(traits)>len(names) or len(images)>len(names):
        raise ValueError('Supply 1–3 names and an optional trait or image per name, in the same order')
    entries=[]
    for i,name in enumerate(names):
        e={'name':name,'traits':traits[i] if i<len(traits) else ''}
        if i<len(voices) and voices[i]:
            provider,sep,voice=voices[i].partition(':')
            if not sep:raise ValueError('Use --voice PROVIDER:VOICE_ID')
            e['voice']=dict(provider=provider,voice=voice)
        if i<len(images):
            file=Path(images[i])
            if not file.is_file() or file.stat().st_size>=MAX_IMAGE:raise ValueError('Invalid character image')
            raw=file.read_bytes()
            mime,_=verify_image(raw)
            e['image']='data:'+mime+';base64,'+base64.b64encode(raw).decode('ascii')
        entries.append(e)
    card={'format':'animation-styles.cast.v1','characters':entries}
    as_card(card)
    path=Path(out)
    if path.suffix.lower()!='.json':raise ValueError('Use a new .json file for the character card')
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('x',encoding='utf-8') as f:json.dump(card,f,ensure_ascii=False,indent=2)
    return path
