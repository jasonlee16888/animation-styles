"""Exercise the creative handoffs, real local media and provider response shapes offline."""
from contextlib import redirect_stdout
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'skills/animation-styles/scripts'))
import characters,cloud,studio,providers
from direction import film,developer_brief
from cloud import Problem
from movie import assemble,probe,captions,encode
from story import plan
from timeline import prepare,frame_spans

FILM=ROOT/'examples/lilac-orbit'
DESIGN={'style':'B03','language':'en','shots':[{'scene':'Luna reaches for the bell.','seconds':3.25},
          {'scene':'Wind catches her scarf.','seconds':2.5}]}


def cli(*argv):
    with redirect_stdout(io.StringIO()) as output:
        studio.main(list(map(str,argv)))
    return output.getvalue()


class Installation(unittest.TestCase):
    def test_doctor_offline(self):
        with patch.object(cloud,'request',side_effect=AssertionError('No network')):
            with patch.dict(os.environ,{'KLING_API_KEY':'test-private-value'}):
                raw=cli('doctor','--json')
                self.assertNotIn('test-private-value',raw)
                self.assertEqual(json.loads(raw)['missing_assets'],[])
                self.assertEqual(json.loads(raw)['character_image_routes'],9)

    def test_luna(self):
        with tempfile.TemporaryDirectory() as folder:
            for lang in ['zh','en']:
                here=ROOT/'skills/animation-styles/examples/luna'
                film_path=here/f"film.{lang}.json"
                cast_path=here/f"cast.{lang}.json"
                data=json.loads(film_path.read_text())
                self.assertEqual(characters.cues(characters.read_card(cast_path)),data['characters'])
                self.assertEqual(frame_spans(data,24),[(0,60),(60,132),(132,192)])
                cli('prepare','--film',film_path,'--cast',cast_path,'--provider','kling-omni','--out',Path(folder)/lang)
                self.assertEqual(json.loads((Path(folder)/lang/'timeline.json').read_text())['requested_seconds'],9)


class Timing(unittest.TestCase):
    def test_explicit_beats(self):
        for lang,beats in [
            ('zh',['0–0.5 秒 起跳','0.5–2 秒 腾空','2–2.5 秒 落地']),
            ('en',['0–0.5s leap','0.5–2s hang','2–2.5s land']),
            ('en',['00:00.0 leap','00:00.5 hang','settle'])]:
            shot={'scene':'leap','seconds':2.5,'beats':beats}
            data={'style':'H01','language':lang,'shots':[shot,shot]}
            self.assertEqual(film(data)[0]['timing'],'\n'.join(beats))
            text=developer_brief(data,width=1920)
            for token in ('1920×1080','[0, 60)','[60, 120)','3 帧' if lang=='zh' else '3 output frames'):
                self.assertIn(token,text)
            del shot['beats']
            self.assertIn('0–',film(data)[0]['timing'])

    def test_output_and_pose_rates(self):
        raw=cli('brief','H01','Step out','--width','1080','--ratio','9:16','--fps','25','--seconds','2.5')
        for token in ('1080×1920','25 fps','8 distinct poses','[0, 62)','elapsed time'):
            self.assertIn(token,raw)
        for option in (dict(width=521),dict(fps=0)):
            with self.assertRaises(ValueError):
                developer_brief(DESIGN,**option)


class Cast(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.work=Path(tmp.name)
        self.img=self.work/'character.png'
        Image.new('RGB',(350,333),'#723e2d').save(self.img)
        self.card=self.work/'card.json'
        cli('cast','--name','Luna','--traits','one black ear','--image',self.img,'--out',self.card)
        self.pics=characters.references(characters.read_card(self.card))

    def test_same_character_across_styles(self):
        with patch.object(cloud,'request',side_effect=AssertionError('No paid job allowed')):
            for s in studio.STYLES:
                raw=cli('brief',s['id'],'Luna opens a door','--cast',self.card,'--to','agent')
                for token in ('Luna','one black ear',s['en_look'],s['code_en']):
                    self.assertIn(token,raw)
                self.assertNotIn('base64',raw)
                self.assertNotIn(str(self.img),raw)
                raw=cli('video',s['id'],'Luna opens a door','--provider','kling-omni','--cast',self.card)
                self.assertIn('one black ear',raw)
                self.assertNotIn('iVBORw0',raw)

    def test_separate_roles(self):
        spec=film(DESIGN)[0]
        for key,r in providers.ROUTES.items():
            sec=8 if key!='hunyuan' else 5
            if not r.cast_mode:
                with self.assertRaises(ValueError):
                    providers.build(key,dict(spec,duration=sec),characters=self.pics)
                continue
            take=dict(spec,duration=sec)
            ref=self.img if r.cast_mode=='refs' else None
            url,body=providers.build(key,take,characters=self.pics,reference=ref)
            text=json.dumps(body)
            self.assertEqual(text.count('<local image>'),2 if ref else 1,key)
            self.assertNotIn(str(self.work),text)
            self.assertNotIn('iVBORw',text)
            self.assertIn('Luna',text)
            if key.startswith('kling'):
                self.assertIn('/omni-video/',url)
                self.assertEqual([v['type'] for v in body['contents']],['prompt','refer_image','refer_image'])
                self.assertIn('@image_2',text)
            if key.startswith('happywan'):
                self.assertEqual(body['parameters']['reference_task_type'],'reference')
                self.assertEqual(body['input']['media'][0]['type'],'reference_image')
            if key.startswith('seedance'):
                self.assertEqual([v['role'] for v in body['content'][1:]],['reference_image']*2)
            if key=='veo':
                self.assertEqual(body['instances'][0]['referenceImages'][0]['referenceType'],'asset')
                with self.assertRaises(ValueError):
                    providers.build(key,take,characters=self.pics*2)
            if key=='vidu-turbo':
                self.assertTrue(url.endswith('/reference2video'))
            if key=='gemini-omni':
                self.assertEqual(body['input'][0]['type'],'image')
            with self.assertRaises(ValueError):
                providers.build(key,take,first=self.img,characters=self.pics)

    def test_privacy_and_input(self):
        for forged in ['file:///private/a','https://example.invalid/client.png','data:image/jpeg;base64,AAAA']:
            with self.assertRaises(ValueError):
                characters.as_card(dict(format='animation-styles.cast.v1',characters=[dict(name='Luna',image=forged)]))
        for bad in [[dict(name='A')]*2,[dict(name=str(i)) for i in range(4)]]:
            with self.assertRaises(ValueError):characters.cast_notes(bad)
        raw=cli('brief','A01','Luna looks up','--to','python','--writer','openai','--model','offline-id','--cast',self.card)
        self.assertNotIn('iVBOR',raw)
        self.assertIn('one black ear',raw)
        with self.assertRaises(ValueError):
            cli('video','B03','Luna looks up','--cast',self.card,'--provider','runway')

    def test_prepare_and_reopen(self):
        seq=self.work/'shots'
        cli('prepare','--film',FILM/'film.zh.json','--provider','happywan','--out',seq,
            '--cast',self.card,'--style-ref','art')
        manifest=json.loads((seq/'timeline.json').read_text())
        self.assertEqual(manifest['requested_seconds'],80)
        self.assertEqual(manifest['frames'],1728)
        self.assertEqual(manifest['shots'][0]['request_seconds'],4)
        self.assertEqual(manifest['shots'][0]['tail_seconds'],.75)
        raw=cli('video','--shot',seq/'001.json','--provider','happywan','--cast',self.card,'--style-ref','art')
        self.assertEqual(json.loads(raw)['body'],json.loads((seq/'001.preview.json').read_text())['body'])
        with self.assertRaises(ValueError):cli('video','--shot',seq/'001.json','--provider','happywan')
        with self.assertRaises(ValueError):cli('video','--shot',seq/'001.json','--provider','kling-omni')
        self.assertEqual(prepare(DESIGN,'veo',self.work/'veo',characters=self.pics)['requested_seconds'],16)
        with self.assertRaises(ValueError):
            prepare(dict(DESIGN,shots=[{'seconds':31,'scene':'Test'}]),'kling',self.work/'overflow')
        self.assertFalse((self.work/'overflow').exists())


class Workflow(unittest.TestCase):
    def test_director_cut_list(self):
        for lang in ['zh','en']:
            data=json.loads((FILM/f'film.{lang}.json').read_text())
            rows=film(data)
            self.assertEqual(len(rows),24)
            self.assertEqual(sum(x['duration'] for x in rows),72)
            self.assertEqual(len(set(r['lock'] for r in rows)),1)
            self.assertIn(data['subtitles'][0][2],developer_brief(data))
            with tempfile.TemporaryDirectory() as tmp:
                tmp=Path(tmp)
                captions(data,tmp/'track.srt')
                self.assertEqual((tmp/'track.srt').read_text(),(FILM/f'{lang}.srt').read_text())
                for provider in providers.ROUTES:
                    layout=prepare(data,provider,tmp/provider)
                    self.assertEqual(layout['frames'],1728)
                    self.assertGreaterEqual(layout['requested_seconds'],72)
                    self.assertEqual(sum(t['frames'] for t in layout['shots']),1728)

    def test_edit_points(self):
        data={'style':'H01','shots':[dict(scene='Crane',seconds=.38) for _ in range(3)]}
        self.assertEqual(frame_spans(data,12),[(0,5),(5,9),(9,14)])
        with tempfile.TemporaryDirectory() as folder:
            here=Path(folder)
            src=encode(plan('a crane flies','H01',1),here/'source.mp4',224,12)
            out=assemble([src]*3,here/'cut.mp4',film_data=data,width=224,fps=12)
            self.assertEqual(int(probe(out)['streams'][0]['nb_frames']),14)
            with self.assertRaises(ValueError):
                assemble([src]*2,here/'missing.mp4',film_data=data,width=224,fps=12)
            with self.assertRaises(ValueError):
                assemble([src]*2,here/'short.mp4',film_data=DESIGN,width=224,fps=12)
            with self.assertRaises(ValueError):
                captions(dict(data,subtitles=[[0,1,'x'],[.99,1.1,'y']]),here/'bad.srt')

    def test_review(self):
        from review import review,still
        with tempfile.TemporaryDirectory() as tmp:
            tmp=Path(tmp)
            data={'style':'H01','shots':[{'seconds':.5,'scene':'<b>Bird</b>'},{'seconds':.5,'scene':'Settle'}]}
            src=encode(plan('a crane flies','H01',1),tmp/'bird.mp4',224,12)
            text=review(src,data,tmp/'review.html').read_text()
            self.assertEqual(text.count('<figure>'),6)
            self.assertEqual(text.count('data:image/png'),2)
            self.assertIn('&lt;b&gt;Bird',text)
            for i,t in enumerate(('first','last','.45')):
                with Image.open(still(src,tmp/f'pose{i}.png',t)) as im:self.assertEqual(im.size,(224,126))
            with self.assertRaises(ValueError):review(src,DESIGN,tmp/'wrong.html')
            with self.assertRaises(ValueError):still(src,tmp/'late.png','1.01')

    @patch.dict(os.environ,{'GOOGLE_CLOUD_PROJECT':'demo-project','DASHSCOPE_WORKSPACE_ID':'example'},clear=True)
    def test_offline_provider_shapes(self):
        url='https://media.example.invalid/file.mp4'
        for key,r in providers.ROUTES.items():
            uid='123'
            submitted={'id':uid}
            state={'id':uid,'status':'succeeded','output':url}
            if r.submit=='ali':
                submitted={'output':{'task_id':uid}}
                state={'output':dict(task_id=uid,task_status='SUCCEEDED',video_url=url)}
            elif key.startswith('kling'):
                submitted={'code':0,'data':dict(id=uid)}
                state={'code':0,'data':[dict(id=uid,status='succeeded',outputs=[dict(type='video',url=url)])]}
            elif key.startswith('seedance'):
                state.update(content={'video_url':url})
            elif key.startswith('minimax'):
                submitted={'task_id':uid}
                state={'task':dict(id=uid,status='completed',content=dict(url=url))}
            elif key.startswith('vidu'):
                submitted={'task_id':uid}
                state=dict(task_id=uid,state='success',creations=[dict(url=url)])
            elif key.startswith('pixverse'):
                submitted={'Resp':{'video_id':123}}
                state={'Resp':dict(video_id=123,status=1,url=url)}
            elif key=='hunyuan':
                submitted={'task_id':uid}
                state.update(task_id=uid,videos=[dict(url=url)])
            elif key=='cogvideo':
                state.update(task_status='SUCCESS',video_result=[dict(url=url)])
            elif key=='runway':
                state.update(output=[url])
            elif key=='veo':
                uid='projects/demo-project/locations/us-central1/publishers/google/models/'+r.model+'/operations/123'
                submitted={'name':uid}
                state=dict(name=uid,done=True,response=dict(videos=[dict(bytesBase64Encoded='AQ==')]))
            elif key=='gemini-omni':
                state=dict(id=uid,steps=[dict(type='model_output',content=[dict(type='video',data='AQ==')])])
            elif key in ('fal-kling','grok'):
                submitted={'request_id':uid}
                state=dict(request_id=uid,status='done',video=dict(url=url))
            elif key=='pika':
                state.update(output={'video':{'url':url}})
            elif key=='luma':
                state.update(state='completed',output=[dict(url=url)])
            elif key=='ltx':
                state.update(result=dict(video_url=url))
            self.assertEqual(cloud.identity(key,submitted),uid,key)
            self.assertTrue(cloud.query(key,uid)[0].startswith('https://'))
            expect=('base64','AQ==') if key in ('veo','gemini-omni') else ('url',url)
            self.assertEqual(cloud.evaluate(key,state,uid),expect,key)
            with self.assertRaises(Problem):cloud.evaluate(key,dict(error=True),uid)
            with self.assertRaises(Problem):cloud.check_id(key,'../bad')
        with self.assertRaises(Problem):
            cloud.evaluate('fal-kling',dict(request_id='other',status='completed'),'123')


if __name__=='__main__':
    unittest.main()
