# Speech providers · 配音接口

[Dubbing guide · 配音指南](voices.md) · [Video and writing routes](providers.md)

The gallery plays 108 Kokoro samples locally. This table lists distinct adapters. Some share a vendor or API key. Select a model and a voice that your own account can access. Availability and price depend on account, region, model and voice. The ID shown here is an example for the first model. It does not imply that the voice speaks every language.

本页列出 23 个云端接口、5 种本地方式和 1 种已有录音方式。同一品牌可能有多个接口。链接指向服务商文档。模型和音色要配套，音色示例仅对应首选模型。工具不会创建、克隆或上传声纹。使用有权使用的声音，公开展示时按平台和音色的要求署名。

Two adapters support acting notes in this release. Use `instructions` on the voice and `delivery` on a line with `openai` or `gemini`. The other routes reject these fields if nonempty. All routes apply speed, pitch and gain in local post-production.

## Local · 本地

| Adapter | Documentation | Model | Example voice ID | Environment |
|---|---|---|---|---|
| `kokoro` | [Kokoro · 中文 / English](https://k2-fsa.github.io/sherpa/onnx/tts/all/Chinese-English/kokoro-multi-lang-v1_1.html) | `kokoro-multi-lang-v1_1` | `3` | `KOKORO_MODEL_DIR` |
| `kokoro-ja` | [Kokoro · 日本語](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md) | `kokoro-v1.0` | `jf_alpha` | `KOKORO_JA_DIR` |
| `voicevox` | [VOICEVOX · 日本語](https://voicevox.github.io/voicevox_engine/api/) | `voicevox` | `1` | `VOICEVOX_PORT` |
| `piper` | [Piper](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/CLI.md) | `piper` | `0` | `PIPER_MODEL_DIR` |
| `local-openai` | [Local · OpenAI compatible](https://github.com/remsky/Kokoro-FastAPI) | `kokoro` | `af_heart` | `LOCAL_TTS_PORT` |

## Recordings · 已有录音

| Adapter | Documentation | Model | Example voice ID | Environment |
|---|---|---|---|---|
| `recording` | WAV / MP3 / FLAC | `recorded` | `take` | — |

## Cloud · 云端

| Adapter | Documentation | Model | Example voice ID | Environment |
|---|---|---|---|---|
| `minimax-cn` | [MiniMax · 中国](https://platform.minimax.cn/docs/api-reference/speech-t2a-http) | `speech-2.8-hd`<br>`speech-2.8-turbo`<br>`speech-2.6-hd`<br>`speech-2.6-turbo` | `male-qn-qingse` | `MINIMAX_CN_API_KEY` |
| `doubao-3` | [豆包 Seed TTS 3.0](https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-http-streaming?lang=zh) | `doubao-seed-tts-3.0` | `multi_female_tuanzi_v3_uranus_bigtts` | `VOLC_TTS_API_KEY` |
| `doubao` | [豆包 Seed TTS 2.0](https://docs.volcengine.com/docs/doubao-voice/unidirectional-streaming-text-to-speech-http?lang=zh) | `seed-tts-2.0`<br>`seed-icl-2.0` | `zh_female_vv_uranus_bigtts` | `VOLC_TTS_API_KEY` |
| `qwen` | [通义千问 Qwen TTS](https://help.aliyun.com/zh/model-studio/qwen-tts-api) | `qwen3-tts-flash` | `Cherry` | `DASHSCOPE_API_KEY` · `DASHSCOPE_WORKSPACE_ID` |
| `cosyvoice` | [阿里云 CosyVoice](https://help.aliyun.com/zh/model-studio/cosyvoice-tts-http-api) | `cosyvoice-v3-flash`<br>`cosyvoice-v3-plus`<br>`cosyvoice-v3.5-flash`<br>`cosyvoice-v3.5-plus` | `longanyang` | `DASHSCOPE_API_KEY` · `DASHSCOPE_WORKSPACE_ID` |
| `glm` | [智谱 GLM TTS](https://docs.bigmodel.cn/cn/guide/models/sound-and-video/glm-tts) | `glm-tts` | `female` | `ZHIPU_API_KEY` |
| `iflytek` | [科大讯飞 iFLYTEK](https://www.xfyun.cn/doc/tts/online_tts/API.html) | `online-tts-v2` | `xiaoyan` | `XFYUN_APP_ID` · `XFYUN_API_PASSWORD` |
| `tencent` | [腾讯云 Tencent Cloud](https://cloud.tencent.com/document/product/1073/37995) | `TextToVoice` | `1001` | `TENCENTCLOUD_SECRET_ID` · `TENCENTCLOUD_SECRET_KEY` |
| `baidu` | [百度智能云 Baidu](https://cloud.baidu.com/doc/qianfan-api/s/jmwbk7j44) | `text2audio` | `5003` | `BAIDU_TTS_API_KEY` |
| `siliconflow` | [硅基流动 SiliconFlow](https://docs.siliconflow.cn/cn/userguide/capabilities/text-to-speech) | `FunAudioLLM/CosyVoice2-0.5B` | `FunAudioLLM/CosyVoice2-0.5B:alex` | `SILICONFLOW_API_KEY` |
| `minimax` | [MiniMax · Global](https://platform.minimax.io/docs/api-reference/speech-t2a-http) | `speech-2.8-hd`<br>`speech-2.8-turbo`<br>`speech-2.6-hd`<br>`speech-2.6-turbo` | `English_expressive_narrator` | `MINIMAX_API_KEY` |
| `elevenlabs` | [ElevenLabs](https://elevenlabs.io/docs/api-reference/text-to-speech/convert) | `eleven_multilingual_v2`<br>`eleven_v3`<br>`eleven_flash_v2_5`<br>`eleven_turbo_v2_5` | `JBFqnCBsd6RMkjVDRZzb` | `ELEVENLABS_API_KEY` |
| `openai` | [OpenAI Realtime](https://developers.openai.com/api/docs/guides/text-to-speech) | `gpt-realtime-2.1-mini` | `marin` | `OPENAI_API_KEY` |
| `azure` | [Microsoft Azure](https://learn.microsoft.com/azure/ai-services/speech-service/rest-text-to-speech) | `neural` | `zh-CN-XiaoxiaoNeural` | `AZURE_SPEECH_KEY` · `AZURE_SPEECH_REGION` |
| `gemini` | [Gemini TTS](https://aistudio.google.com/docs/speech-generation) | `gemini-3.8-flash-tts`<br>`gemini-3.8-flash-lite-tts` | `Kore` | `GEMINI_API_KEY` |
| `google` | [Google Cloud TTS](https://docs.cloud.google.com/text-to-speech/docs/reference/rest/v1/text/synthesize) | `text:synthesize` | `cmn-CN-Wavenet-A` | `GOOGLE_OAUTH_ACCESS_TOKEN` |
| `polly` | [Amazon Polly](https://docs.aws.amazon.com/polly/latest/dg/API_SynthesizeSpeech.html) | `neural`<br>`standard`<br>`generative`<br>`long-form` | `Joanna` | `AWS_REGION` |
| `fish` | [Fish Audio](https://docs.fish.audio/api-reference/endpoint/openapi-v1/text-to-speech) | `s3-pro`<br>`s2-pro` | `933563129e564b19a115bedd57b7406a` | `FISH_API_KEY` |
| `cartesia` | [Cartesia Sonic](https://docs.cartesia.ai/api-reference/tts/bytes) | `sonic-3.6` | `db6b0ed5-d5d3-463d-ae85-518a07d3c2b4` | `CARTESIA_API_KEY` |
| `deepgram` | [Deepgram Aura](https://developers.deepgram.com/reference/text-to-speech/speak-request) | `aura-2` | `aura-2-thalia-en` | `DEEPGRAM_API_KEY` |
| `xai` | [Grok Voice](https://docs.grok.com/developers/model-capabilities/audio/text-to-speech) | `tts` | `eve` | `XAI_API_KEY` |
| `inworld` | [Inworld](https://docs.inworld.ai/api-reference/ttsAPI/texttospeech/synthesize-speech) | `inworld-tts-2` | `Ashley` | `INWORLD_API_KEY` |
| `mistral` | [Mistral Voxtral](https://docs.mistral.ai/studio/audio/text-to-speech/quickstarts) | `voxtral-mini-tts-3-0` | `gb_jane_neutral` | `MISTRAL_API_KEY` |

## Setup notes · 配置说明

- `kokoro` and `kokoro-ja` discover packs installed by `scripts/voice_setup.py`. Environment variables override the default paths. `VOICEVOX_PORT` and `LOCAL_TTS_PORT` are optional loopback ports. See [local instructions](voices.md).
- OpenAI Realtime and iFLYTEK require `websockets>=14`. Tencent uses `tencentcloud-sdk-python-tts` with an optional `TENCENTCLOUD_TOKEN`. Amazon Polly uses `boto3`, its normal credential chain and `AWS_REGION`. Use the specific dependencies you need.
- Qwen and CosyVoice use the workspace endpoint. `DASHSCOPE_REGION` defaults to `cn-beijing`. The Qwen adapter also accepts `ap-southeast-1`. For CosyVoice 3.5 and Seed ICL use an authorized matching custom voice ID.
- Azure expects a region name and a subscription key. Google Cloud uses a current OAuth bearer token and optionally `GOOGLE_CLOUD_PROJECT` for quota billing. Inworld expects the credential value for Basic auth without the scheme. Deepgram expects the full voice name as its model ID.
- `studio.py voices --json` lists presets and requirements without reading secrets. Store credentials outside JSON, source control, prompts and gallery files. Previews check the request format locally. They do not verify account permissions or current service status.

## Native video audio · 视频原生声音

Use `--native-audio` on `prepare` and `video` only for these routes. This opt-in sends spoken text in the video prompt. It skips the speech adapters above. Use `assemble --keep-audio` to retain the returned tracks. Voice identity can vary across shots. For consistent casting, dub the picture edit instead.

[`happywan`](https://help.aliyun.com/zh/model-studio/happywan-video-generation-api-reference) · [`happywan-prime`](https://help.aliyun.com/zh/model-studio/happywan-video-generation-api-reference) · [`minimax`](https://platform.minimax.io/docs/api-reference/video-generation-v2-create) · [`minimax-fast`](https://platform.minimax.io/docs/api-reference/video-generation-v2-create) · [`seedance`](https://docs.volcengine.com/docs/ark/create-video-generation-task-api?lang=zh) · [`seedance-2.5`](https://docs.volcengine.com/docs/ark/create-video-generation-task-api?lang=zh)
