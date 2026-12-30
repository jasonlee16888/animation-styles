"""Creative and API contract tests, entirely offline. Never charge a provider."""
from contextlib import redirect_stderr,redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
SKILL=ROOT/'skills/animation-styles'
sys.path.insert(0,str(SKILL/'scripts'))
from PIL import Image
import cloud, writer, studio
from style import STYLES, find, one, compose
from direction import shot, film, developer_brief
from providers import ROUTES, build
from writer import WRITERS
from story import cues, plan, validate
from movie import encode, probe, assemble, captions
from media import check_url, Problem

DESIGN={'style':'B03','language':'en','ratio':'16:9','anchor':'oxidized brass clasp',
        'treatment':'one hard shadow','shots':[
    {'scene':'A brass turtle opens a seed vault','seconds':5,'handoff':'one green seed visible','caption':'Look.'},
    {'scene':'A fern unfolds in its palm','seconds':5,'beats':['Lift','Spiral','Open'],'caption':'A new day.'}]}


class Catalog(unittest.TestCase):
    def test_art(self):
        self.assertEqual([s['id'] for s in STYLES],[g+str(i).zfill(2) for g in 'ABCDEFGHIJ' for i in range(1,11)])
        for k in 'title name look en_look avoid avoid_en code code_en motion motion_en'.split():
            self.assertEqual(len({s[k] for s in STYLES}),100,k)
        for g in 'ABCDEFGHIJ':
            self.assertEqual(len(find(g)),10)
            for part in ['art','proofs']:
                with Image.open(SKILL/'assets'/part/(g+'.png')) as im:
                    self.assertEqual(im.size,(1983,793))
                    im.verify()
        for i,s in enumerate(STYLES):
            for key in [s['id'],str(i+1),s['name'],s['title']]:
                self.assertEqual(one(key),s)
            self.assertEqual(len(s['palette']),5)
            self.assertTrue(all(re.fullmatch('#[A-F0-9a-f]{6}',v) for v in s['palette']))

    def test_bilingual_cues(self):
        for row in STYLES:
            a,b=(cues(row[k]) for k in ('demo','demo_en'))
            for d in (a,b): d.pop('scene')
            self.assertEqual(a,b,row['id'])
        with self.assertRaises(ValueError):plan('a Möbius strip turns inside out')
        self.assertEqual(plan('a fox jumps || a crane flies','H01',6)['shots'][1]['seconds'],3)

    def test_continuity(self):
        first,last=film(DESIGN)
        self.assertEqual(first['lock'],last['lock'])
        self.assertIn('one green seed visible',last['prompt'])
        for s in [first,last]:
            self.assertIn('oxidized brass clasp',s['prompt'])
            self.assertIn('one hard shadow',s['prompt'])
        self.assertIn('draw(stage, t)',developer_brief(DESIGN,'python'))
        for k,v in [('style','J01'),('anchor','wrong'),('ratio','1:1'),('palette',['bad']),('language','zh')]:
            with self.assertRaises(ValueError):
                film(dict(DESIGN,shots=[dict(DESIGN['shots'][0],**{k:v})]))
        with self.assertRaises(ValueError):shot(one('B03'),'a bird',beats=[])
        self.assertNotIn('wave travels',shot(one('I09'),'a fish swims',lang='en',physics='')['prompt'])
        self.assertIn('Pedals',compose(one('H01'),'a bicycle',language='en')['prompt'])

    @patch.dict(os.environ,{'STUDIO_CHAT_BASE':'http://127.0.0.1:1234/v1'},clear=True)
    def test_all_creative_routes(self):
        for s in STYLES:
            for lang,story in [('zh','一座玻璃城堡从海底渐渐升出水面'),('en','A glass castle rises out of the sea.')]:
                direction=dict(style=s['id'],language=lang,ratio='16:9',anchor='gold circle',shots=[{'scene':story,'seconds':6}])
                brief=developer_brief(direction,'python')
                self.assertIn(s['code' if lang=='zh' else 'code_en'],brief)
                self.assertNotIn(s['demo' if lang=='zh' else 'demo_en'],brief)
                for key in WRITERS:
                    url,headers,body=writer.payload(key,'model-id',brief)
                    self.assertFalse(headers)
                    self.assertIn(story,json.dumps(body,ensure_ascii=False))
                for key,r in ROUTES.items():
                    sec=min(r.durations,key=lambda t:abs(t-6))
                    row=shot(s,story,sec,lang=lang,anchor='gold circle')
                    url,body=build(key,row)
                    text=json.dumps(body,ensure_ascii=False)
                    for term in (story,'gold circle',s['look' if lang=='zh' else 'en_look']):
                        self.assertIn(term,text,(s['id'],key,lang))
                    self.assertTrue(url.startswith('https://'))

    def test_style_conflicts(self):
        a=plan("a fox jumps",'A03')
        a['shots'][0]['style']='F07'
        with self.assertRaises(ValueError): validate(a)
        a['allow_style_changes']=True
        self.assertEqual(validate(a),a)
        with self.assertRaises(ValueError): writer.check_draft(json.dumps(a),'story',dict(DESIGN,style='A03'))
        with self.assertRaises(ValueError): writer.check_draft(json.dumps(dict(DESIGN,ratio='1:1')),'film',DESIGN)
        self.assertEqual(json.loads(writer.check_draft(json.dumps(DESIGN),'film',DESIGN)),DESIGN)
        with self.assertRaises(ValueError): writer.check_draft('print(1)','python',DESIGN)

    def test_offline(self):
        with patch('cloud.request',side_effect=AssertionError('network')),patch('writer.request',side_effect=AssertionError('network')):
            for cmd in [['video','A01','robot','--provider','happywan'],['brief','A01','tree','--to','python','--writer','openai','--model','demo']]:
                out=StringIO()
                with redirect_stdout(out):studio.main(cmd)
                self.assertIs(json.loads(out.getvalue())['preview'],True)
                with redirect_stderr(StringIO()),self.assertRaises(SystemExit):studio.main(cmd+['--sub'])
        for invalid in ('http://example.invalid','https://user:password@example.invalid','https://127.0.0.1','https://[::1]','https://127.0.0.1:8000/'):
            with self.assertRaises(Problem):check_url(invalid)
        with self.assertRaises(ValueError):build('kling',film(DESIGN)[0],reference='https://example.invalid/x.png')
        with self.assertRaises(ValueError):build('happywan',dict(film(DESIGN)[0],duration=80))
        with self.assertRaises(ValueError):build('runway',dict(film(DESIGN)[0],ratio='3:7'))
        self.assertNotIn('private',str(build('kling',film(DESIGN)[0],first='https://example.invalid/private.png')))

    def test_media(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp=Path(tmp)
            tile=studio.reference(one('H01'),tmp/'detail.png',True)
            with Image.open(tile) as im:self.assertEqual(im.size,(391,390))
            self.assertIn('<local image>',str(build('happywan',film(DESIGN)[0],reference=tile)))
            with self.assertRaises(FileExistsError):studio.dump({},tile)
            clips=[]
            for i,a in enumerate([plan('a fox jumps in a forest','H08',.5), plan('a boat sails on the sea','A03',.5,'9:16')]):
                clips.append(encode(a,tmp/f'{i}.mp4',160,24))
                self.assertEqual(int(probe(clips[-1])['streams'][0]['nb_frames']),12)
            srt=tmp/'film.srt'
            captions({'shots':[dict(v,seconds=.5) for v in DESIGN['shots']]},srt)
            self.assertIn('00:00:00,500 --> 00:00:01,000',srt.read_text())
            merged=assemble(clips,tmp/'both.mp4',srt=srt,width=320)
            streams=probe(merged)['streams']
            self.assertEqual([v['codec_type'] for v in streams],['video','subtitle'])
            self.assertEqual(int(streams[0]['nb_frames']),24)
            with self.assertRaises(FileExistsError):assemble(clips,merged)
            with patch.dict(os.environ,{'RUNWAYML_API_SECRET':'test-only'}), \
                 patch('cloud.request',return_value={'status':'SUCCEEDED','output':['https://test.invalid/a.mp4']}) as req, \
                 patch('cloud.download',side_effect=lambda url,f:f.write(clips[0].read_bytes())),redirect_stderr(StringIO()):
                cloud.generate('runway',tmp/'copy.mp4',task='one')
                self.assertEqual(req.call_count,1)
                self.assertIsNone(req.call_args[0][2])
                self.assertNotIn('test-only',req.call_args[0][0])
                self.assertEqual(probe(tmp/'copy.mp4')['streams'][0]['codec_name'],'h264')


if __name__=='__main__':unittest.main()
