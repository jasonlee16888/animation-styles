"""Check the three timed Luna scenes, including the files distributed with the skill."""
from pathlib import Path
import sys
import unittest
import hashlib
import json
import subprocess

ROOT=Path(__file__).resolve().parents[1]
SKILL=ROOT/'skills/animation-styles'
LUNA=SKILL/'examples/luna'
sys.path.insert(0,str(SKILL/'scripts'))
from render import renderer
from style import one
from movie import probe
from timeline import frame_spans


class Luna(unittest.TestCase):
    def test_poses(self):
        render,h=renderer(LUNA/'scene.py',320,True)
        seen=set()
        for sid in ('B03','H01','H08'):
            style=one(sid)
            for t in (.5,1.625,2.75,4.25,6.375,7.875):
                frame=render(style,t)
                self.assertEqual(frame.size,(320,180))
                seen.add(hashlib.sha256(frame.tobytes()).digest())
                if sid=='H08':
                    self.assertIsNotNone(frame.getcolors(16))
            self.assertEqual(render(style,1.625).tobytes(),render(style,1.625).tobytes())
        self.assertEqual(len(seen),18)
        with self.assertRaises(ValueError):
            render(one('A02'),1.65)

    def test_movies(self):
        design=json.loads((LUNA/'film.en.json').read_text())
        self.assertEqual(frame_spans(design,24),[(0,60),(60,132),(132,192)])
        for sid in ('H01','B03','H08','comparison'):
            comparison=sid=='comparison'
            folder=ROOT/'docs/assets/luna' if comparison else SKILL/'assets/films'
            path=folder/('luna-'+sid+'.mp4')
            video,=probe(path)['streams']
            self.assertEqual((video['width'],video['height']),(1080,1920) if comparison else (1280,720))
            self.assertEqual((video['codec_name'],video['avg_frame_rate']),('h264','24/1'))
            self.assertEqual((int(video['nb_frames']),float(video['duration'])),(192,8.))
            subprocess.run(['ffmpeg','-hide_banner','-v','error','-xerror','-nostdin',
                            '-i',str(path),'-f','null','-'],check=True)


if __name__=='__main__':
    unittest.main()
