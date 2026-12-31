# Code animation · 代码动画

There are three levels of control. For a finished story, have your coding assistant author the actual shots. For a quick motion study, use the vector planner. For precise graphic motion without running generated code, describe keyframed layers in JSON. Only the first approach has an open-ended vocabulary.

完整短片建议按故事编写专属场景。内置的双语关键词解析适合检查时长、方向和大体构图。它不能解释任意情节，也不能还原全部手绘细节。

## Original scene code

Run these commands in the skill directory. Install Python dependencies into a virtual environment and install FFmpeg and ffprobe on PATH.

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 scripts/studio.py brief H01 "Two cranes fold their wings to pass through a narrow arch" --to python --seconds 8 --out prompt.txt
```

Give the brief and the two extracted art references to your coding assistant. Ask it to implement the full film, then test the geometry and render. The built-in stage is optional. For example, a custom local scene might begin with this five-point signal that lights in sequence.

```python
from math import cos, sin, tau
LOGICAL = (960, 540)

def draw(stage, t):
    stage.gradient([(0, stage.ink), (540, stage.dark)])
    for k in range(5):
        a = tau*k/5 + t*.34
        x, y = 480 + 172*cos(a), 270 + 132*sin(a)
        stage.line([(480,270), (x,y)], stage.base, 3)
        on = (t*2-k) % 5 < 1
        stage.oval(x,y,17,17,stage.light if on else stage.base)
    stage.oval(480,270,26,26,stage.accent)
```

- Save reviewed Python as `scene.py`. `LOGICAL` defines aspect ratio and coordinate space. `t` is absolute seconds. For multiple shots branch on cumulative boundaries. Share the same rig and materials.
- Colors are RGB triples. `ink`, `dark`, `base`, `light`, `accent` come from the current record. `stage.poly(points, color, edge=0)` accepts 2D points. `stage.path(color, points, edge=0, stroke=0)` accepts an initial point followed by straight (x,y) or cubic (cx1,cy1,cx2,cy2,x,y) segments. Stroke zero fills. See `scripts/paint.py`.
- For fast camera moves set `--cadence 24` and quantize only cel poses inside the scene. The default holds frames at the selected style's drawing cadence. `--fps` is delivery rate. Choose an even width.
- To use Remotion, Blender, Canvas or another tool, set `--to agent --engine "Three.js"` and have the host implement the brief in that engine. The CLI only bundles a Python renderer.
- The project includes a complete multi-shot example at [paper_flight.py](https://github.com/jasonlee16888/animation-styles/blob/main/examples/paper_flight.py). It builds individual sheets, hinged primary feathers, cast shadows and depth-dependent camera movement.

```sh
python3 scripts/render.py H01 --scene scene.py --time 1.4 --stills frames
python3 scripts/render.py H01 --scene scene.py --seconds 8 --fps 24 --width 1280 --out final.mp4
```

## Local motion studies

```sh
python3 scripts/studio.py code B03 "A rocket rises in space" --seconds 4 --plan motion.json --out test.mp4
python3 scripts/studio.py code H08 "一只狐狸在森林奔跑 || 一只狐狸跳过溪流" --ratio 9:16 --seconds 6 --width 540 --plan fox.json
python3 scripts/studio.py code --story fox.json --out fox.mp4 --width 540
```

Here `--seconds` is the total, divided across `||` shots. In the gallery it is **per shot**. Use `--subject`, `--world`, `--action` and `--camera` to clarify cues. Inspect the plan because incidental nouns can be detected as objects and certain actor/action pairs have limited motion. Do not present a vector study as the full reference art.

## A custom storyboard

```json
{
  "version": 1, "style": "F04", "ratio": "16:9",
  "shots": [{
    "seconds": 3, "world": "paper", "camera": "locked",
    "layers": [
      {"type":"line","points":[[-320,0],[320,0]],"color":"ink","stroke":4,"y":0.68},
      {"type":"poly","points":[[-45,25],[-15,-35],[46,0],[8,25]],
       "color":"accent","ease":"smooth","keys":[
         {"at":0,"x":0.2,"y":0.63,"angle":0},
         {"at":0.5,"x":0.5,"y":0.27,"angle":180},
         {"at":1,"x":0.8,"y":0.63,"angle":360}
       ]}
    ]
  }]
}
```

Positions `x,y` are fractions of the output frame. Dimensions, stroke and local points use 540 logical units of height. Key times `at` must increase from 0 to 1. Angle is in degrees. Set `ease` to `smooth` for eased intervals. Shape types include `rect`, `ellipse`, `line`, `poly` and `star`. Colors may use palette roles or hex. Actors use `kind`, `action`, `direction` (1 or -1), `speed`, `scale` and optional keyed transforms. Keep one global style. To see the current vocabulary, run this from the scripts directory.

```sh
python3 -c "from story import ACTORS, BACKDROPS, ACTIONS; print(list(ACTORS), list(BACKDROPS), list(ACTIONS))"
```

## Optional writing models

An existing coding agent needs no additional writing API. External writers take the complete text brief and an explicit provider model ID. Choose `--to film` for a shot list, `--to python` for source text, or `--to story` for the local vector format. A Python draft is syntax-checked and kept as `.txt`. JSON drafts are validated for duration, ratio and style. Independently review all model output.

```sh
python3 scripts/studio.py brief H08 "A clock rebuilds its hands inside a snow globe" --to python --writer deepseek --model YOUR_MODEL_ID
python3 scripts/studio.py brief H08 "A clock rebuilds its hands inside a snow globe" --to python --writer deepseek --model YOUR_MODEL_ID --submit --out draft.txt
```

The first call only previews the payload. The second sends the brief to the selected writer, which may charge your account. Check the [provider table](providers.md) for environment variable names.

## Finish

```sh
python3 scripts/studio.py assemble 01.mp4 02.mp4 --audio soundtrack.wav --srt captions.srt --burn --ratio 16:9 --width 1280 --out film.mp4
python3 scripts/studio.py inspect film.mp4
```

The assembler normalizes dimensions using padding without cropping. Use matched shot dimensions for full bleed. Short soundtracks are padded, overlong ones rejected. Without `--burn`, SRT becomes a selectable subtitle stream. By default clip audio is stripped. Use `--keep-audio` to retain audio from every clip or [dub the assembled film](voices.md) with a fixed cast. `--burn` tests all caption characters using the installed fonts.
