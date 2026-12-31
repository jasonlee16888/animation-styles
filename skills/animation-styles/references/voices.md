# 角色配音与口型 · Voice casting and mouth animation

[试听 108 个音色](https://jasonlee16888.github.io/animation-styles/#voices) · [中文对白](https://jasonlee16888.github.io/animation-styles/#dub-zh) · [日本語](https://jasonlee16888.github.io/animation-styles/#dub-ja) · [English](https://jasonlee16888.github.io/animation-styles/#dub-en) · [纯旁白](https://jasonlee16888.github.io/animation-styles/#dub-story) · [接口与密钥名称](speech-providers.md)

## 先看一段，再改成自己的

1. 打开 `assets/gallery.html`，点击「配音 → 三语样片」。在同一时刻听对白和旁白。选择「编辑这版分镜」可载入角色和台词。你也可以从任意画风新建故事。
2. 点角色下的「选择音色」，或者单独设置旁白。浏览器可直接播放 100 个中文、5 个日语、3 个英语的 **Kokoro 预录样音**。这些是不同声音，和 100 种画风没有对应关系。切换配音服务时，可填写已授权的音色 ID。语速、音高和音量在生成时生效。
3. 在「编辑台词」里选镜头，逐句填说话人、声音类型、起止秒数和台词。**台词写想听到的语言**。日语配中文字幕时，选 `kokoro-ja`，台词写「任せて！」，翻译字幕写「交给我！」。分镜说明可以继续用中文。文字不会自动翻译。
4. 导出分镜 JSON，交给装有本 Skill 的编程助手。想复用角色照片和音色时另存 `cast.json`。网页只编辑、试听和导出，生成由本地脚本或获准的接口完成。不要在页面、角色卡、仓库或台词里填写密钥。

> 用百变动画屋按我导出的分镜做一部短片。先各试听一句，再沿用同一批录音。小满说话时点点只听，点点开口时小满闭嘴。旁白不带动任何角色的嘴。用原来的画风和角色，交付带中文字幕的 MP4、分轨和可改的工程。

## 什么时候动嘴 · Who moves their mouth

| 声音类型 | `kind` | `speaker` | 画面行为 |
|---|---|---|---|
| 画内对白 | `onscreen` | 角色名 | 只驱动正在说话且可见的角色。露出嘴部，听者不跟读。 |
| 画外对白 | `offscreen` | 角色名 | 镜头外有人说话。画面里的人可以转头或做反应。 |
| 内心独白 | `thought` | 角色名 | 用本人的音色。以眼神或动作表达，不张口。 |
| 旁白 | `narration` | `@narrator` | 讲故事的声音单独设置，画内无人跟读。 |

同一部片可混用四种声音。只想用字幕或信件文字时，不填 `dialogue`。只有旧的 `caption`、`narration` 或全局 `subtitles` 时，保持原有的文字字幕流程。配音版默认根据实际对白生成 `dub.srt`。需要独立的原片字幕时，保留原分镜并用 `studio.py captions` 另导。

## 日本語の吹き替え

[日本語版の台本](../examples/luna/dialogue.ja.json)にはルナとテンの声が別々に設定されています。台詞は `text`、翻訳字幕は `subtitle` に入力します。`subtitle` を省略すると、日本語の台詞をそのまま表示します。地の文には `@narrator` を使い、画面に映っていない人物の声には `offscreen` を指定します。固有名詞の読み方が違う場合は、台詞をかなで書き、字幕に漢字を残してください。

## Project format

Use one profile per named character and an optional film-level `narrator`. The editor supports up to three character slots plus the narrator. Times are **seconds from the start of each shot**. Leave a gap for the reply. Supply an existing voice ID as a string, including numeric IDs. No API tokens, arbitrary endpoints or model uploads are accepted on a voice profile.

```json
{
  "style": "B03",
  "ratio": "16:9",
  "language": "zh",
  "characters": [
    {
      "name": "小满",
      "traits": "白猫，蓝雨靴，左耳尖有黑斑。",
      "voice": {"provider": "kokoro-ja", "voice": "jf_tebukuro", "language": "ja-JP", "speed": 1, "pitch": 0, "gain_db": 0}
    }
  ],
  "narrator": {"provider": "kokoro", "voice": "15", "language": "zh-CN"},
  "shots": [
    {
      "seconds": 6,
      "scene": "小满发现搁浅的纸船，抬起右爪，向岸边的朋友点头。",
      "dialogue": [
        {"speaker": "@narrator", "kind": "narration", "text": "一艘纸船搁浅了。", "start": 0.1, "end": 2.8},
        {"speaker": "小满", "kind": "onscreen", "text": "任せて！", "subtitle": "交给我！", "start": 3.2, "end": 5.5}
      ]
    }
  ]
}
```

- `language` at film level sets the direction language, `zh` or `en`. The voice has its own locale. `model` defaults to the first model for the adapter. Choose a voice that supports the spoken language. A locale alone cannot add a language to a voice.
- `speed` is 0.70–1.40, `pitch` is −6 to +6 semitones and `gain_db` is −18 to +9 dB. These are consistent post-processing controls. The gain stage includes peak protection. Only `openai` and `gemini` implement overall `instructions` and per-line `delivery`. Listen for unintended changes in pronunciation or acting.
- `start` and `end` default to the shot boundaries. Use non-overlapping intervals of at least 50 ms. Limit each line to 600 characters or the provider's smaller byte limit, at most 40 lines per shot and 1,200 per project. An omitted `kind` defaults to on-screen for named actors and narration for `@narrator`.
- `subtitle` overrides the displayed text only. `--speaker-labels` adds names in brackets. Text, timings, voice settings and rendered audio can be sensitive. Inspect every file before sharing.

## Local setup · 本地安装

From the installed skill folder, use a Python 3.11 virtual environment with FFmpeg and ffprobe on PATH. Install a font that covers the target language for burned subtitles. For this CPU example no account, microphone or cloud key is required. The installer downloads the selected packs from the [Sherpa-ONNX collection](https://github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models) and [Kokoro ONNX](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.1). It verifies checksums before use. Model weights are separate from the skill package.

```sh
python3.11 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-voices.txt
python scripts/voice_setup.py all
python scripts/studio.py doctor
python scripts/studio.py voices
python scripts/studio.py voices --samples ja
```

可将 `all` 换为 `zh-en` 或 `ja`，只装需要的模型。默认目录为 `~/.local/share/animation-styles/models`。已下载好文件可加 `--from-dir DIR`，文件名见下表。两套都装需要约 700 MB 下载空间，另需运行库与解压空间。模型就绪后可断网合成。Windows 可直接运行虚拟环境里的 `python.exe`。

| Route | Files and configuration | Voices |
|---|---|---|
| `kokoro` | Unpack `kokoro-multi-lang-v1_1.tar.bz2`. `KOKORO_MODEL_DIR` points to the folder containing `model.onnx` and `voices.bin`. | [0–2 English, 3–57 Mandarin female, 58–102 Mandarin male](https://k2-fsa.github.io/sherpa/onnx/tts/all/Chinese-English/kokoro-multi-lang-v1_1.html) |
| `kokoro-ja` | `KOKORO_JA_DIR` contains `kokoro-v1.0.onnx` and `voices-v1.0.bin`. | `jf_alpha`, `jf_gongitsune`, `jf_nezumi`, `jf_tebukuro`, `jm_kumo` |
| `voicevox` | Start a local VOICEVOX engine. `VOICEVOX_PORT` defaults to 50021. | Use the engine's style ID and follow the selected speaker's license and credit requirements. |
| `piper` | Install `piper-tts`. Put a matching `NAME.onnx` and `NAME.onnx.json` under `PIPER_MODEL_DIR`. | Set `model` to `NAME` and `voice` to the speaker number. |
| `local-openai` | Run a trusted loopback server with `/v1/audio/speech`. `LOCAL_TTS_PORT` defaults to 8880. `LOCAL_TTS_KEY` is optional. | Set the loaded model name and voice ID. |

## Render a complete example

Use the same film and fps throughout. [Mandarin](../examples/luna/dialogue.zh.json), [Japanese](../examples/luna/dialogue.ja.json), [English](../examples/luna/dialogue.en.json) and [Mandarin narration](../examples/luna/dialogue.story.json) share the same picture edit. The following uses Japanese speech and translated Chinese captions. Filenames are relative to the installed skill directory.

```sh
python scripts/studio.py dub --film examples/luna/dialogue.ja.json --out plan.json
python scripts/studio.py dub --film examples/luna/dialogue.ja.json --line 1 --render --out sound
python scripts/studio.py dub --film examples/luna/dialogue.ja.json --render --out sound
python scripts/render.py B03 --scene examples/luna/scene.py --seconds 8 --fps 24 --cadence 24 --width 1280 --mouth sound/mouth.json --out picture.mp4
python scripts/studio.py dub --film examples/luna/dialogue.ja.json --render --video picture.mp4 --takes sound/takes --burn --out final
```

先合成人声，再用这份音轨的节奏绘制嘴部。最后一条命令复用同一批录音，把声音和字幕合到画面上。`--burn` 会用本机 FFmpeg 预先试绘字幕字符，找不到合适字形时停止。可用 `--subtitle-font "Heiti SC"` 或已安装的 `"Noto Sans CJK SC"` 指定字体。去掉 `--burn` 可导出能单独切换的字幕轨。成片后仍应抽查每句，尤其是小语种和混排字幕。

**Mouth motion** · `mouth.json` contains frame numbers, openings from 0 to 1 and pose names. The Python stage exposes `stage.speaking.get(name, 0)` and `stage.visemes.get(name, 'closed')`. The example hand-times six poses. For a new performance, either let the acoustic estimator approximate the poses or set `visemes` on an on-screen line, for example `[[0,"closed"],[0.08,"open"],[0.25,"round"],[0.38,"closed"]]`. Times are relative to the start of the spoken line after speed changes. Valid poses are `closed`, `teeth`, `wide`, `open`, `round` and `small`. Retune if the words, delivery, speed or recording change. Other renderers can use the same data. A rig must draw the pose. A finished video will not acquire new mouth movements simply by replacing its audio.

**Mix** · The renderer preserves the original takes in a private cache and writes `voices.lock.json`, `manifest.json`, dry `speaker-*.wav` tracks, `dialogue.wav`, `mix.wav`, `dub.srt`, `mouth.json` and, with a matching picture edit, `dubbed.mp4`. `--video` replaces existing audio. Supply approved stems with `--music music.wav --effects fx.wav`. The default mix attenuates music by 12 dB and effects by 6 dB. Speech ducks music another 10 dB. Adjust with `--music-db`, `--effects-db` and `--duck-db`. A long take stops the edit. Shorten its words or extend the shot. `--fit 1.12` allows up to 12% extra speed without an intentional pitch change. The cap is 1.25.

**Recorded lines** · Use `{"provider":"recording","voice":"my-actor"}` on the role and `--recordings DIR` with `--render`. Provide exactly one WAV, FLAC or MP3 for each recorded line, such as `001-01.wav` for the first shot and first line. Files must be under 32 MiB. Listen to verify identity yourself. A label cannot verify a recording.

## Cloud workflow · 云端配音

[Choose a provider and model](speech-providers.md). The 23 cloud routes include separate versions and regions of the same provider. Use the official documentation linked there for locale, voice, account and pricing details. Configure only the chosen service on your machine. The gallery never requests an API key.

```sh
python scripts/studio.py dub --film film.json --line 1
python scripts/studio.py dub --film film.json --line 1 --submit --out sound
python scripts/studio.py dub --film film.json --submit --out sound
```

第一条只预览。后两条是可能收费的请求，需要明确授权。云端只接收相应台词、音色和服务所需参数。不要把密钥、未授权声音或私有样音放入项目。台词改动会生成新录音。切换画风、调整字幕或移动剪辑点可以复用相同的原始录音。更换音色或调整全局声音参数时换一个输出目录，必要时加 `--takes sound/takes`。同一配置能减少漂移，服务商新合成的语气仍可能有差异。对已确认片段，保留实际录音最可靠。

Each paid attempt leaves a `.pending` marker until a result is saved. After a timeout check the service history before authorizing `--submit --retry-line N`. Reuse the original takes directory. Never blindly repeat a submission in a fresh folder. Cached takes, plans, manifests, lock files and voice IDs belong in a private project. The code does not switch providers on failure.

**Native video sound** · When synchronized model sound is desired, use `prepare --native-audio`, then pass `--native-audio` to the matching `video` calls, including resume, and `--keep-audio` to `assemble`. See the six supported [native routes](speech-providers.md). This sends the actual dialogue in the prompt when submitted. Native voice identity may vary across shots. For a fixed cast, prefer the separate dialogue workflow above. Keep a copy of any original soundtrack before re-dubbing.
