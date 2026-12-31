# Video and writing APIs · 视频与编程模型

An adapter is a specific endpoint and capability set. Several belong to the same vendor. The tables document the implemented subset. Provider releases, regional availability, accepted dimensions, account permissions and charges can change. Follow the linked API documents and preview every request.

各接口默认只预览请求。真实生成需要你的账户已开通相应服务、设置本机环境变量并显式使用 `--submit`。下表区分同一品牌的不同版本、地域与托管平台。仅凭离线适配测试不能证明你的账户一定能成功调用。费用以服务商为准。

## Video

[Voice casting, full-film dubbing and local speech](voices.md) · [配音接口一览](speech-providers.md)

Each route accepts a text prompt. **First** accepts an opening PNG/JPEG under 10 MiB or an HTTPS URL. **URL** and **Local** restrict the opening frame to that input type. **Refs** accepts up to three character pictures plus an optional style image. **Subject** takes one picture of one subject. Choose either an opening frame or references. A dash means this adapter sends text only.

所有画风都能自定义角色。`--anchor` 写文字设定，`--character` 指定角色图片，`--reference` 指定画风图，`--first` 只用于真正的开场画面。参阅[角色卡与模型限制](characters.md)。图像参考不能保证跨镜完全一致。

| Route | API and official docs | Seconds | Ratios | Image | Credential |
|---|---|---|---|---|---|
| `kling` | [Kling 3.0 · 可灵](https://kling.ai/document-api/api/video/3-0-omni/text-to-video) | 3–15 | 16:9 · 9:16 · 1:1 | First | `KLING_API_KEY` |
| `kling-omni` | [Kling 3.0 Omni · 可灵](https://kling.ai/document-api/api/video/3-0-omni/video-omni) | 3–15 | 16:9 · 9:16 · 1:1 | First or Refs | `KLING_API_KEY` |
| `kling-4-omni` | [Kling 4.0 Omni · 可灵](https://kling.ai/document-api/api/video/4-0) | 3–30 | 16:9 · 9:16 · 1:1 · 21:9 | First or Refs | `KLING_API_KEY` |
| `happywan` | [HappyWan](https://help.aliyun.com/zh/model-studio/happywan-video-generation-api-reference) | 2–45 | 16:9 · 9:16 · 1:1 · 4:3 · 3:4 · 21:9 | First or Refs | `DASHSCOPE_API_KEY` |
| `happywan-prime` | [HappyWan Prime](https://help.aliyun.com/zh/model-studio/happywan-video-generation-api-reference) | 2–45 | 16:9 · 9:16 · 1:1 · 4:3 · 3:4 · 21:9 | First or Refs | `DASHSCOPE_API_KEY` |
| `wan` | [Wan 2.7 · 通义万相](https://help.aliyun.com/zh/model-studio/text-to-video-api-reference) | 2–15 | 16:9 · 9:16 · 1:1 · 4:3 · 3:4 | — | `DASHSCOPE_API_KEY` |
| `happyhorse` | [HappyHorse 1.1](https://help.aliyun.com/zh/model-studio/happyhorse-text-to-video-api-reference) | 3–15 | 16:9 · 9:16 · 1:1 · 4:3 · 3:4 · 21:9 | — | `DASHSCOPE_API_KEY` |
| `kling-cn` | [Kling 3.0 · 百炼](https://help.aliyun.com/zh/model-studio/kling-video-generation-api-reference/) | 3–15 | 16:9 · 9:16 · 1:1 | URL | `DASHSCOPE_API_KEY` |
| `kling-v4` | [Kling 4.0 · 百炼](https://help.aliyun.com/zh/model-studio/kling-video-generation-api-reference/) | 3–30 | 16:9 · 9:16 · 1:1 · 21:9 | URL | `DASHSCOPE_API_KEY` |
| `seedance` | [Seedance 2.6 · 豆包](https://docs.volcengine.com/docs/ark/create-video-generation-task-api?lang=zh) | 4–30 | 16:9 · 9:16 · 1:1 · 4:3 · 3:4 · 21:9 | First or Refs | `ARK_API_KEY` |
| `seedance-2.5` | [Seedance 2.5](https://docs.volcengine.com/docs/ark/create-video-generation-task-api?lang=zh) | 4–30 | 16:9 · 9:16 · 1:1 · 4:3 · 3:4 · 21:9 | First or Refs | `ARK_API_KEY` |
| `minimax` | [MiniMax H3 · 海螺](https://platform.minimax.io/docs/api-reference/video-generation-v2-create) | 4–15 | 16:9 · 9:16 · 1:1 · 4:3 · 3:4 · 21:9 | — | `MINIMAX_API_KEY` |
| `minimax-fast` | [MiniMax H3 Highspeed](https://platform.minimax.io/docs/api-reference/video-generation-v2-create) | 4–15 | 16:9 · 9:16 · 1:1 · 4:3 · 3:4 · 21:9 | — | `MINIMAX_API_KEY` |
| `vidu` | [Vidu Q3 Pro](https://platform.vidu.cn/docs/api-reference/video-models/vidu-q3/text-to-video) | 1–16 | 16:9 · 9:16 · 1:1 · 4:3 · 3:4 | — | `VIDU_API_KEY` |
| `vidu-turbo` | [Vidu Q3 Turbo](https://platform.vidu.cn/docs/api-reference/video-models/vidu-q3/text-to-video) | 1–16 | 16:9 · 9:16 · 1:1 · 4:3 · 3:4 | Refs | `VIDU_API_KEY` |
| `pixverse` | [PixVerse V7](https://docs.platform.pixverse.ai/text-to-video-generation-13016634e0) | 3–60 | 16:9 · 9:16 · 1:1 · 4:3 · 3:4 · 21:9 · 2:3 · 3:2 | — | `PIXVERSE_API_KEY` |
| `pixverse-v6` | [PixVerse V6](https://docs.platform.pixverse.ai/text-to-video-generation-13016634e0) | 1–15 | 16:9 · 9:16 · 1:1 · 4:3 · 3:4 · 21:9 · 2:3 · 3:2 | — | `PIXVERSE_API_KEY` |
| `hunyuan` | [Hunyuan 1.5 · 混元](https://cloud.tencent.com/document/product/1823/137202) | 5 | 16:9 · 9:16 · 1:1 · 4:3 · 3:4 | First | `TOKENHUB_API_KEY` |
| `cogvideo` | [CogVideoX-3 · 智谱](https://docs.bigmodel.cn/api-reference/模型-api/视频生成异步) | 5, 10 | 16:9 · 9:16 · 1:1 | URL | `ZHIPU_API_KEY` |
| `runway` | [Runway Gen-4.5](https://docs.dev.runwayml.com/api/) | 2–10 | 16:9 · 9:16 | First | `RUNWAYML_API_SECRET` |
| `veo` | [Veo 3.1 · Vertex AI](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/use-reference-images-to-guide-video-generation) | 4, 6, 8 | 16:9 · 9:16 | Local or Subject | `GOOGLE_OAUTH_ACCESS_TOKEN` |
| `gemini-omni` | [Gemini Omni Flash](https://aistudio.google.com/docs/omni) | 3–15 | 16:9 · 9:16 | Local Refs | `GEMINI_API_KEY` |
| `grok` | [Grok Imagine Video](https://docs.x.ai/developers/model-capabilities/video/generation) | 1–15 | 16:9 · 9:16 · 1:1 · 4:3 · 3:4 · 21:9 · 2:3 · 3:2 | — | `XAI_API_KEY` |
| `pika` | [Pika 2.5](https://dev.pika.art/models/pika/pika-2.5/text-to-video) | 5, 10 | 16:9 · 9:16 · 1:1 · 4:3 · 4:5 · 5:2 | — | `PIKA_API_KEY` |
| `luma` | [Luma Ray 3.2](https://docs.agents.lumalabs.ai/guides/videos/generation/) | 5, 10 | 16:9 · 9:16 | — | `LUMA_AGENTS_API_KEY` |
| `ltx` | [LTX 2.5 Pro](https://docs.ltx.io/api-documentation/api-reference/async-video-generation/submit-text-to-video/) | 6, 8, 10 | 16:9 · 9:16 · 1:1 · 3:2 · 2:3 | — | `LTX_API_KEY` |
| `fal-kling` | [Kling v3 Standard · fal](https://fal.ai/models/fal-ai/kling-video/v3/standard/text-to-video/api) | 3–15 | 16:9 · 9:16 · 1:1 | — | `FAL_KEY` |
| `replicate-hailuo` | [Hailuo 2.3 · Replicate](https://replicate.com/minimax/hailuo-2.3/api/schema) | 6, 10 | 16:9 | URL | `REPLICATE_API_TOKEN` |

### Character references

- `happywan`, `happywan-prime`, `kling-omni`, `kling-4-omni`, `seedance` and `seedance-2.5` accept named character images and a separate drawing style guide. For ordinary Kling first-frame animation use `kling`. Model Studio's `kling-cn` and `kling-v4` first frames use HTTPS URLs. See [Kling image inputs](https://kling.ai/document-api/api/video/3-0-omni/image-to-video) and [Seedance image roles](https://docs.volcengine.com/docs/ark/create-video-generation-task-api?lang=zh). Keep real human likeness restrictions and account requirements in mind.
- `vidu-turbo` changes to [reference-to-video](https://platform.vidu.com/docs/api-reference/video-models/vidu-q3/reference-to-video) for references. Use 3–16 s, up to 5,000 prompt characters and under 20 MB for the complete request. `gemini-omni` accepts local images. `veo` supports one local subject image for 8 s, with style defined by text. See [Veo subject guidance](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/use-reference-images-to-guide-video-generation).
- All routes below describe this project's implemented subset. Some models may render audio even when the request asks for a silent clip. The client discards that audio by default. Preserve it only through the explicit native-audio workflow in [the voice guide](voices.md).

### Additional setup

- For HappyWan, Wan, HappyHorse, Kling on Model Studio and Qwen, also set `DASHSCOPE_WORKSPACE_ID`. The default `DASHSCOPE_REGION` is `cn-beijing`. Select a supported region in the official documentation. Use a matching workspace and key. For international Kling use the API credential issued for the linked endpoint, not a website cookie.
- Vertex AI needs `GOOGLE_CLOUD_PROJECT` and a current OAuth access token with access to the Vertex project. This route uses `us-central1`. Gemini Omni is a different endpoint. Pika uses the direct developer API. The two routes starting with `fal-` and `replicate-` require the hosting service's credentials.
- Run `python3 scripts/studio.py providers --json` for exact models, formats, duration arrays and enforced prompt limits. Only use credentials on your own machine. Never put them in a prompt, repository, JSON file, screenshot or public command history.
- An opening frame can determine framing or aspect on some providers. Match it to the brief yourself. A reference may also affect content. For all shots prefer the film's own character and prop sheets. Uploaded material leaves your machine when you submit. Local previews redact media values.
- Certain providers require signed HTTPS result URLs or issue them briefly. The downloader checks HTTPS destinations, including redirects, for public addresses. Save the task ID and use the provider console when a media URL has expired. Resume with the original sound setting.

### HappyWan and Kling

```sh
python3 scripts/studio.py video B03 "邮差骑着飞车掠过星际航标" --provider happywan --seconds 5 --style-ref art
python3 scripts/studio.py video B03 "The courier lands on the ferry" --provider kling --seconds 5 --first start.png
python3 scripts/studio.py video --film film.json --index 1 --provider seedance --character cast.png --style-ref art
python3 scripts/studio.py video --film film.json --index 1 --provider kling-4-omni --cast cast.json --style-ref art
```

These commands are **previews**. After reviewing the exact scene, model, duration, image, region and cost, append `--submit --out shot01.mp4` to the selected command to send one generation job. To continue polling use the provider and the saved ID. Avoid repeating a submission when its status is uncertain.

```sh
python3 scripts/studio.py video --provider happywan --resume TASK_ID --out shot01.mp4
```

## Writing models

Use the exact model ID supplied by the provider. These adapters send text, not image references. When using a host assistant with vision, show it the art and ask it to revise the resulting storyboard or geometry.

| Writer | Protocol | API base | Credential |
|---|---|---|---|
| `openai` | responses | `https://api.openai.com/v1` | `OPENAI_API_KEY` |
| `claude` | messages | `https://api.anthropic.com/v1` | `ANTHROPIC_API_KEY` |
| `gemini` | google | `https://generativelanguage.googleapis.com/v1beta` | `GEMINI_API_KEY` |
| `deepseek` | chat | `https://api.deepseek.com` | `DEEPSEEK_API_KEY` |
| `qwen` | chat | Your Model Studio workspace | `DASHSCOPE_API_KEY` |
| `glm` | chat | `https://open.bigmodel.cn/api/paas/v4` | `ZHIPU_API_KEY` |
| `kimi` | chat | `https://api.moonshot.cn/v1` | `MOONSHOT_API_KEY` |
| `doubao` | chat | `https://ark.cn-beijing.volces.com/api/v3` | `ARK_API_KEY` |
| `minimax` | chat | `https://api.minimax.io/v1` | `MINIMAX_API_KEY` |
| `mistral` | chat | `https://api.mistral.ai/v1` | `MISTRAL_API_KEY` |
| `grok` | responses | `https://api.x.ai/v1` | `XAI_API_KEY` |
| `openrouter` | chat | `https://openrouter.ai/api/v1` | `OPENROUTER_API_KEY` |
| `siliconflow` | chat | `https://api.siliconflow.cn/v1` | `SILICONFLOW_API_KEY` |
| `ollama` | chat | `http://127.0.0.1:11434/v1` | Local |
| `lmstudio` | chat | `http://127.0.0.1:1234/v1` | Local |
| `compatible` | chat | `STUDIO_CHAT_BASE` | `STUDIO_CHAT_KEY` |

For Ollama and LM Studio, start your server and load your chosen model. The compatible route expects your trusted HTTPS base including any `/v1` prefix. A loopback HTTP endpoint does not need a token. Inspect the preview URL before submitting. `--writer` is optional. A coding assistant already running the skill can author a new scene directly without another service.
