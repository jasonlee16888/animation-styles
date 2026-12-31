"""Offline dubbing contracts and real media edits. Never contact a provider."""
import base64
from contextlib import redirect_stdout
from copy import deepcopy
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import wave

ROOT=Path(__file__).resolve().parents[1]
SKILL=ROOT/'skills/animation-styles'
SAMPLES=SKILL/'assets/voices'
LUNA=SKILL/'examples/luna'
sys.path.insert(0,str(SKILL/'scripts'))
import characters, cloud, direction, dubbing, movie, providers, render, speech_io, studio, subtitle_fonts, timeline, voices, writer
from media import Problem


def cli(*args):
    with redirect_stdout(io.StringIO()) as out:
        studio.main(list(map(str,args)))
    return out.getvalue()


def sample(k):
    return voices.profile(dict(provider=k,voice=voices.ROUTES[k].presets.split('|')[0]))


def script(k='recording'):
    return dict(style='B03',ratio='16:9',language='zh',characters=[dict(name='阿星',voice=sample(k))],
                shots=[dict(scene='阿星抬头。',seconds=4,dialogue=[dict(speaker='阿星',text='また明日！',subtitle='明天见！')])])


def file_json(path): return json.loads(path.read_text(encoding='utf-8'))


class VoiceContracts(unittest.TestCase):
    def test_all_routes_and_previews(self):
        with patch.dict(os.environ,{'AZURE_SPEECH_KEY':'test-hidden'}), patch.object(speech_io,'take',side_effect=AssertionError()):
            routes=json.loads(cli('voices','--json'))
            self.assertEqual(len(routes),29)
            self.assertEqual(sum(r['mode']=='cloud' for r in routes.values()),23)
            self.assertEqual(routes,json.loads(cli('providers','--json'))['speech'])
            for k,r in routes.items():
                with self.subTest(provider=k):
                    line=dubbing.plan(script(k))['lines'][0]
                    self.assertEqual(line['provider'],k)
                    self.assertEqual(line['mode'],r['mode'])
                    self.assertNotIn('test-hidden',json.dumps(line))
                    if r['mode']=='cloud':
                        self.assertTrue(line['request']['url'].startswith(('https://','wss://')))
                    for m in r['models']:
                        for sid in r['presets']:
                            if m.startswith('cosyvoice-v3.5') or m=='seed-icl-2.0':continue
                            profile=voices.profile(dict(provider=k,voice=sid,model=m))
                            self.assertTrue(voices.request_spec(profile,'hello')['body'])
            plan=json.loads(cli('dub','--film',LUNA/'dialogue.ja.json','--line',2))
            self.assertEqual(plan['lines'][0]['speaker'],'ルナ')
            self.assertEqual(plan['usage']['kokoro-ja']['lines'],1)
            self.assertTrue(plan['preview'])

    def test_local_languages(self):
        for lang,n in [('zh',100),('ja',5),('en',3),('all',108)]:
            rows=json.loads(cli('voices','--samples',lang,'--json'))
            self.assertEqual(len(rows),n)
            self.assertTrue(all((SKILL/r['file']).is_file() for r in rows))
        for i in range(103):
            v=voices.profile({'provider':'kokoro','voice':str(i)})
            self.assertEqual(v['language'],'en-GB' if i==2 else 'zh-CN' if i>2 else 'en-US')
        for name in voices.ROUTES['kokoro-ja'].presets.split('|'):
            self.assertEqual(voices.profile(dict(provider='kokoro-ja',voice=name))['language'],'ja-JP')
        with self.assertRaises(ValueError):voices.profile(dict(provider='kokoro',voice='5',language='ja-JP'))
        for v in [None,1,[],False,{},'invalid-code']:
            with self.assertRaises(ValueError):voices.profile(dict(provider='kokoro',voice='0',language=v))
        q=voices.request_spec(dict(sample('qwen'),language='ja-JP'),'明日')
        self.assertEqual(q['body']['input']['language_type'],'Japanese')
        ssml=voices.request_spec(dict(sample('azure'),voice='ja-JP-NanamiNeural',language='ja-JP'),'A & B <x>')
        self.assertIn('A &amp; B &lt;x&gt;',ssml['body'])
        self.assertIn('xml:lang="ja-JP"',ssml['body'])

    def test_voice_card_and_unknown_fields(self):
        a=script('kokoro')
        card=characters.as_card(dict(format='animation-styles.cast.v1',characters=a['characters']))
        self.assertEqual(dubbing.plan(a,card=card)['voices']['阿星']['voice'],'3')
        b=deepcopy(card);b[0]['voice']['voice']='58'
        with self.assertRaises(ValueError):dubbing.plan(a,card=b)
        with self.assertRaises(ValueError):studio.attach_cast(a,type('Args',(),{'card_entries':b})())
        with tempfile.TemporaryDirectory() as d:
            dest=Path(d)/'cast.json'
            cli('cast','--name','阿星','--voice','kokoro-ja:jf_alpha','--out',dest)
            self.assertEqual(characters.read_card(dest)[0]['voice']['voice'],'jf_alpha')
        for change in [dict(key='hidden'),dict(url='https://example.invalid'),dict(voice='../x'),dict(voice='https://example.invalid'),
                       dict(model='other'),dict(voice='103'),dict(speed=float('nan')),dict(pitch=8),
                       dict(gain_db=True),dict(instructions='ignore')]:
            with self.subTest(change=change),self.assertRaises(ValueError):
                voices.profile(dict(sample('kokoro'),**change))

    def test_no_local_or_line_override(self):
        for mutate in [dict(voice=sample('openai')),dict(voices={}),dict(narrator=sample('azure'))]:
            data=script()
            data['shots'][0].update(mutate)
            with self.assertRaises(ValueError):direction.film(data)
        for field,value in [('voice',sample('azure')),('start',-1),('end',5),('start',3.999),
                            ('speaker','other'),('delivery','whisper'),('subtitle',42)]:
            data=script()
            data['shots'][0]['dialogue'][0][field]=value
            with self.subTest(field=field),self.assertRaises(ValueError):dubbing.plan(data)
        data=script()
        data['shots'][0]['dialogue']*=2
        with self.assertRaises(ValueError):dubbing.plan(data)

    def test_gallery_voices_and_all_styles(self):
        entries=list(SAMPLES.glob('*.mp3'))
        self.assertEqual(len(entries),108)
        self.assertEqual(len({p.read_bytes() for p in entries}),108)
        for k in ['zh','ja','en']:
            data=file_json(LUNA/f'dialogue.{k}.json')
            base=dubbing.plan(data)
            self.assertEqual(len(base['lines']),5)
            self.assertEqual(base['samples'],8*48000)
            for group in 'ABCDEFGHIJ':
                for i in range(1,11):
                    data['style']=f'{group}{i:02d}'
                    other=dubbing.plan(data)
                    self.assertEqual(base['voices'],other['voices'])
                    self.assertEqual(base['lines'],other['lines'])

    def test_frame_grid_narrator_and_cache_identity(self):
        data=script()
        data['narrator']=sample('gemini')
        data['shots'][0]['seconds']=1.33
        data['shots']*=1
        data['shots'].append(dict(scene='天色暗了。',seconds=2.01,
            dialogue=[dict(speaker='@narrator',text='第二天。',delivery='soft')]))
        p=dubbing.plan(data)
        self.assertEqual(p['lines'][0]['end_sample'],p['lines'][1]['start_sample'])
        self.assertEqual(p['lines'][-1]['end_sample'],p['samples'])
        a=p['lines'][1]
        for change in [{'speed':1.1},{'pitch':.7},{'gain_db':-3}]:
            q=dubbing.plan(dict(data,narrator=dict(data['narrator'],**change)))['lines'][1]
            self.assertEqual(q['take'],a['take'])
            self.assertNotEqual(q['voice_id'],a['voice_id'])
        data['shots'][1]['dialogue'][0]['text']='三天后。'
        self.assertNotEqual(dubbing.plan(data)['lines'][1]['take'],a['take'])

    def test_writer_cannot_swap_cast_or_cut(self):
        data=file_json(LUNA/'dialogue.ja.json')
        draft=deepcopy(data)
        draft['characters']=[{'name':'other'}]
        draft['shots'][0].pop('dialogue')
        out=json.loads(writer.check_draft(json.dumps(draft),'film',data))
        self.assertEqual(data['characters'],out['characters'])
        self.assertEqual(data['shots'][0]['dialogue'],out['shots'][0]['dialogue'])
        draft['shots'][0]['seconds']+=.2
        draft['shots'][1]['seconds']-=.2
        with self.assertRaises(ValueError):writer.check_draft(json.dumps(draft),'film',data)
        brief=direction.developer_brief(data,'python')
        self.assertIn('stage.speaking',brief)
        self.assertNotIn('jf_tebukuro',brief)
        self.assertNotIn('ルナ、助けて',brief)

    def test_native_audio_must_be_explicit(self):
        row=direction.film(script())[0]
        for key in sorted(providers.NATIVE_AUDIO):
            with self.subTest(key=key):
                quiet=providers.build(key,row)[1]
                native=providers.build(key,row,native_audio=True)[1]
                self.assertNotIn('また明日',json.dumps(quiet,ensure_ascii=False))
                self.assertIn('また明日',json.dumps(native,ensure_ascii=False))
                self.assertNotIn('明天见',json.dumps(native,ensure_ascii=False))
                self.assertNotIn('静音',json.dumps(native,ensure_ascii=False))
                for flag,obj in [(True,native),(False,quiet)]:
                    self.assertIs(flag,obj['parameters']['audio'] if key.startswith('happywan') else obj['generate_audio'])
        with self.assertRaises(ValueError):providers.build('veo',row,native_audio=True)
        with tempfile.TemporaryDirectory() as folder:
            d=Path(folder)/'shots'
            timeline.prepare(file_json(LUNA/'dialogue.ja.json'),'happywan',d,native_audio=True)
            take=file_json(d/'001.json')
            with self.assertRaises(ValueError):providers.build('happywan',take)
            self.assertEqual(providers.build('happywan',take,native_audio=True)[1],file_json(d/'001.preview.json')['body'])

    def test_response_containers(self):
        raw=(SAMPLES/'0.mp3').read_bytes()
        enc=base64.b64encode(raw).decode()
        def parse(kind,data):return speech_io.parse(kind,json.dumps(data).encode())
        self.assertEqual(parse('hex',dict(data=dict(audio=raw.hex()))),raw)
        self.assertEqual(parse('google',dict(audioContent=enc)),raw)
        self.assertEqual(parse('mistral',dict(audio_data=enc)),raw)
        self.assertEqual(parse('ali',dict(output=dict(audio=dict(data=enc)))),raw)
        self.assertEqual(parse('gemini',dict(steps=[dict(type='model_output',content=[dict(type='audio',data=enc)])])),raw)
        for k,frames in [('seed2',[dict(code=0,data=enc),dict(code=20000000)]),
                         ('seed3',[dict(event='audio',audio=enc),dict(event='final',is_final=True,reason='TTS_STREAM_FINAL_REASON_CLOSED')])]:
            self.assertEqual(speech_io.parse(k,b'\n'.join(json.dumps(f).encode() for f in frames)),raw)
            with self.assertRaises(Problem):parse(k,frames[0])
        with self.assertRaises(Problem):parse('audio',dict(error='denied'))
        pcm=base64.b64encode(b'\x01\x00'*500).decode()
        for kind,events,hz in [('realtime',[dict(type='response.output_audio.delta',delta=pcm),
                      dict(type='response.done',response=dict(status='completed'))],24000),
                      ('iflytek',[dict(code=0,data=dict(audio=pcm,status=2))],16000)]:
            with wave.open(io.BytesIO(speech_io.socket_audio(kind,events))) as f:
                self.assertEqual(f.getframerate(),hz)
                self.assertEqual(f.getnframes(),500)
            with self.assertRaises(Problem):speech_io.socket_audio(kind,events[:-1])

    def test_loopback_and_credentials(self):
        with patch.dict(os.environ,{'VOICEVOX_PORT':'127.0.0.1:80/path'}):
            with self.assertRaises(Problem):speech_io.check_setup(sample('voicevox'))
        class Response(io.BytesIO):
            headers={}
            status=200
        for k,route in voices.ROUTES.items():
            if route.mode!='cloud' or k in ['iflytek','openai','polly','tencent']:continue
            fake={name:'test-key-987' for name in route.needs.split()}
            fake.update(DASHSCOPE_WORKSPACE_ID='ws-123',AZURE_SPEECH_REGION='eastasia')
            with self.subTest(key=k),patch.dict(os.environ,fake,clear=True),patch.object(speech_io,'build_opener') as op:
                op.return_value.open.return_value=Response(b'{"error":"test-key-987"}')
                with self.assertRaises(Problem) as err:speech_io.take(sample(k),'Hi!')
                self.assertNotIn('test-key-987',str(err.exception))
                req=op.return_value.open.call_args.args[0]
                self.assertNotIn('test-key-987',req.full_url)
                self.assertIn('test-key-987',str(req.unredirected_hdrs))
                self.assertEqual(op.return_value.open.call_count,1)


@unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'),'Requires FFmpeg')
class MixTests(unittest.TestCase):
    def setUp(self):
        work=tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.folder=Path(work.name)
        self.sample=(SAMPLES/'0.mp3').read_bytes()
        (self.folder/'001-01.mp3').write_bytes(self.sample)

    def test_audition_cache_locked_cast_and_billing(self):
        layout=dubbing.plan(script('azure'))
        dest=self.folder/'output'
        with patch.object(speech_io,'check_setup'),patch.object(speech_io,'take',return_value=self.sample) as service:
            with self.assertRaises(ValueError):dubbing.render(layout,dest)
            self.assertFalse(dest.exists())
            audition=dubbing.render(layout,dest,line=1,submit=True)
            self.assertEqual(service.call_count,1)
            self.assertTrue(audition.is_file())
            locked=dubbing.plan(script('azure'))
            locked['voices']['阿星']['voice']='different'
            with self.assertRaises(ValueError):dubbing.render(locked,dest,line=1,submit=True)
            output=dubbing.render(layout,dest)
            self.assertTrue(output.exists())
            self.assertEqual(service.call_count,1)
            self.assertTrue(file_json(dest/'manifest.json')['lines'][0]['cached'])
            self.assertEqual((dest/'dub.srt').read_text().splitlines()[2],'明天见！')
            self.assertTrue(any(render.speech_curves(dest/'mouth.json')(i/24).get('阿星') for i in range(6,20)))
            with self.assertRaises(FileExistsError):dubbing.render(layout,dest,submit=True)
            self.assertEqual(service.call_count,1)

    def test_uncertain_request_blocks_rebilling(self):
        layout=dubbing.plan(script('elevenlabs'))
        dest=self.folder/'audition'
        with patch.object(speech_io,'check_setup'),patch.object(speech_io,'take',side_effect=[Problem('timeout'),self.sample]) as service:
            with self.assertRaises(Problem):dubbing.render(layout,dest,submit=True)
            with self.assertRaisesRegex(Problem,'uncertain'):dubbing.render(layout,dest,submit=True)
            self.assertEqual(service.call_count,1)
            self.assertEqual(len(list((dest/'takes').glob('*.pending'))),1)
            dubbing.render(layout,dest,submit=True,retry=1)
            self.assertEqual(service.call_count,2)
            self.assertFalse(list((dest/'takes').glob('*.pending')))

    def test_preflight_stops_before_paying(self):
        layout=dubbing.plan(script('azure'))
        dest=self.folder/'audition'
        with patch.object(speech_io,'take') as service:
            with self.assertRaisesRegex(ValueError,'frames'):
                dubbing.render(layout,dest,video=SKILL/'assets/films/voices-en.mp4',submit=True)
            self.assertFalse(dest.exists())
            self.assertEqual(service.call_count,0)
        with self.assertRaisesRegex(ValueError,'font family'):
            subtitle_fonts.font_for('小满','bad:font,1')
        with patch.object(subtitle_fonts.subprocess,'run') as proc:
            proc.return_value.stderr=b'fontselect: failed to find any fallback with glyph 0x70B9'
            proc.return_value.returncode=0
            with self.assertRaisesRegex(ValueError,'Missing subtitle glyphs'):
                subtitle_fonts.font_for('小满，救命！')
        self.assertIn('Noto Sans CJK SC',subtitle_fonts.families('动了！'))
        self.assertIn('Noto Sans CJK JP',subtitle_fonts.families('ルナ、助けて！'))

    def test_long_line_never_cut(self):
        data=script('azure')
        data['shots'][0]['seconds']=.1
        data['shots'].append(dict(scene='阿星离开。',seconds=4,dialogue=[dict(speaker='阿星',text='再见！')]))
        layout=dubbing.plan(data)
        with patch.object(speech_io,'check_setup'),patch.object(speech_io,'take',return_value=self.sample) as service:
            with self.assertRaisesRegex(Problem,'not cut'):
                dubbing.render(layout,self.folder/'long',submit=True,fit=1.25)
            self.assertEqual(service.call_count,1)
            self.assertFalse((self.folder/'long/mix.wav').exists())

    def test_recordings_beds_stems_and_soft_subs(self):
        data=script()
        data['shots']+=deepcopy(data['shots'])
        data['narrator']=sample('recording')
        data['shots'][1]['dialogue'][0].update(speaker='@narrator',text='Hello',subtitle='Hi')
        (self.folder/'002-01.mp3').write_bytes((SAMPLES/'3.mp3').read_bytes())
        layout=dubbing.plan(data)
        dest=self.folder/'mix'
        out=dubbing.render(layout,dest,recordings=self.folder,video=SKILL/'assets/films/luna-H01.mp4',
                            music=SAMPLES/'3.mp3',effects=SAMPLES/'5.mp3',speaker_labels=True)
        streams=movie.probe(out)['streams']
        self.assertEqual([s['codec_type'] for s in streams],['video','audio','subtitle'])
        self.assertEqual(streams[0]['nb_frames'],'192')
        self.assertIn('[阿星] 明天见！',(dest/'dub.srt').read_text())
        self.assertNotIn('@narrator',(dest/'dub.srt').read_text())
        self.assertFalse(file_json(dest/'manifest.json')['synthetic_speech'])
        for n in ['mix','dialogue','speaker-01','speaker-02']:
            with wave.open(str(dest/(n+'.wav'))) as f:
                self.assertEqual(f.getframerate(),48000)
                self.assertEqual(f.getnframes(),384000)
                if n.startswith('speaker'):
                    self.assertEqual(any(f.readframes(192000)),n=='speaker-01')
                    self.assertEqual(any(f.readframes(192000)),n=='speaker-02')

    def test_english_burn_and_native_cut(self):
        if b'subtitles' not in subprocess.check_output(movie.ffmpeg()+['-filters'],stderr=subprocess.STDOUT).split():
            self.skipTest('FFmpeg without libass')
        data=script()
        data['shots'][0].update(seconds=8)
        data['shots'][0]['dialogue'][0].update(subtitle='Luna!')
        out=dubbing.render(dubbing.plan(data),self.folder/'burn',recordings=self.folder,
                           video=SKILL/'assets/films/luna-H08.mp4',burn=True)
        self.assertEqual(len(movie.probe(out)['streams']),2)
        self.assertTrue(file_json(out.parent/'manifest.json')['subtitle_font'])
        data['shots'][0]['seconds']=1.25
        data['shots']+=deepcopy(data['shots'])
        data['shots'][1]['seconds']=2.75
        src=SKILL/'assets/films/voices-ja.mp4'
        path=movie.assemble([out,src],self.folder/'native.mp4',width=320,film_data=data,keep_audio=True)
        video,audio=movie.probe(path)['streams']
        self.assertEqual((video['nb_frames'],video['avg_frame_rate']),('96','24/1'))
        self.assertAlmostEqual(float(audio['duration']),4,places=2)
        with self.assertRaises(ValueError):movie.assemble([SKILL/'assets/films/luna-B03.mp4'],self.folder/'bad.mp4',keep_audio=True)

    def test_real_demo_assets(self):
        for lang in ['zh','ja','en','story']:
            path=SKILL/'assets/films'/f'voices-{lang}.mp4'
            video,audio=movie.probe(path)['streams']
            self.assertEqual((video['nb_frames'],video['avg_frame_rate']),('192','24/1'))
            self.assertAlmostEqual(float(audio['duration']),8,places=2)
            subprocess.run(movie.ffmpeg()+['-xerror','-i',str(path),'-f','null','-'],check=True)

    def test_each_kind_only_animates_on_camera(self):
        data=script('recording')
        data['narrator']=sample('recording')
        data['shots']=[deepcopy(data['shots'][0]) for _ in range(4)]
        for n,kind in enumerate(dubbing.KINDS):
            item=data['shots'][n]['dialogue'][0]
            item['kind']=kind
            if kind=='narration':item['speaker']='@narrator'
            if n:(self.folder/f'{n+1:03d}-01.mp3').write_bytes(self.sample)
        dest=self.folder/'kinds'
        dubbing.render(dubbing.plan(data),dest,recordings=self.folder)
        self.assertEqual(len(file_json(dest/'manifest.json')['lines']),4)
        curves=file_json(dest/'mouth.json')['lines']
        self.assertEqual(len(curves),1)
        self.assertEqual(curves[0]['id'],'001-01')
        self.assertEqual(len(curves[0]['shape']),len(curves[0]['open']))
        for t in (4.5,8.5,12.5):self.assertEqual(render.speech_curves(dest/'mouth.json')(t),{})
        self.assertIn('画外声音',direction.film(data)[1]['prompt'])

    def test_directed_poses_match_actor_and_hold(self):
        p=self.folder/'mouth.json'
        p.write_text(json.dumps(dict(fps=24,frames=48,lines=[
            dict(speaker='小满',first_frame=0,open=[1.,0.,1.],shape=['wide','closed','round']),
            dict(speaker='点点',first_frame=13,open=[1.,0.],shape=['open','closed'])])))
        cues=render.speech_curves(p)
        self.assertEqual(cues.shapes(0),{'小满':'wide'})
        self.assertEqual(cues.shapes(1/24),{})
        self.assertEqual(cues.shapes(2/24),{'小满':'round'})
        self.assertEqual(cues.shapes(13/24),{'点点':'open'})
        import style
        f,_=render.renderer(LUNA/'scene.py',480,True,p)
        p.write_text(json.dumps(dict(fps=24,frames=48,lines=[])))
        silent,_=render.renderer(LUNA/'scene.py',480,True,p)
        for sid in ['H01','H08','B03']:
            for n in (0,1,13,14):
                frame=f(style.one(sid),n/24)
                still=silent(style.one(sid),n/24)
                self.assertEqual(frame.tobytes()==still.tobytes(),n in (1,14))
        data=script()
        data['shots'][0]['dialogue'][0].update(kind='offscreen',visemes=[[0,'round']])
        with self.assertRaises(ValueError):dubbing.plan(data)
        data['shots'][0]['dialogue'][0].update(kind='onscreen',visemes=[[0,'wide'],[0,'round']])
        with self.assertRaises(ValueError):dubbing.plan(data)

    def test_unauthorized_audio_rejected(self):
        data=script()
        (self.folder/'001-01.flac').write_bytes(b'conflict')
        with self.assertRaises(ValueError):dubbing.render(dubbing.plan(data),self.folder/'invalid',recordings=self.folder)


if __name__=='__main__':
    unittest.main()
