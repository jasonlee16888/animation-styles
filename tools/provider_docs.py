"""Build an offline capability matrix from the same registry used by the CLI."""
from pathlib import Path
import sys

SKILL=Path(__file__).resolve().parents[1]/'skills/animation-styles'
sys.path.insert(0,str(SKILL/'scripts'))
from providers import ROUTES
from writer import WRITERS

head="""# Video and writing APIs · 视频与编程模型

An adapter is a specific endpoint and capability set. Several belong to the same vendor. The tables document the implemented subset. Provider releases, regional availability, accepted dimensions, account permissions and charges can change. Follow the linked API documents and preview every request.

各接口默认只预览请求。真实生成需要你的账户已开通相应服务、设置本机环境变量并显式使用 `--submit`。下表区分同一品牌的不同版本、地域与托管平台。仅凭离线适配测试不能证明你的账户一定能成功调用。费用以服务商为准。

## Video

Every route supports a text prompt. **First** accepts an opening image as a local PNG/JPEG under 10 MiB or an HTTPS URL. **First + ref** accepts either an opening frame or an appearance reference, one at a time. **URL** requires an HTTPS opening frame. **Local** requires a local opening frame. A dash means this adapter only sends text.

| Route | API and official docs | Seconds | Ratios | Image | Credential |
|---|---|---|---|---|---|
"""
media={'':'—','first':'First','both':'First + ref','url':'URL','local':'Local'}
def table():
    rows=[head.rstrip()]
    for key,r in ROUTES.items():
        ds=r.durations
        times=f'{ds[0]}–{ds[-1]}' if len(ds)>4 else ', '.join(map(str,ds))
        rows.append(f'| `{key}` | [{r.name}]({r.doc}) | {times} | {" · ".join(r.ratios)} | {media[r.media]} | `{r.key}` |')
    rows.append("""
### Additional setup

- For HappyWan, Wan, HappyHorse, Kling on Model Studio and Qwen, also set `DASHSCOPE_WORKSPACE_ID`. The default `DASHSCOPE_REGION` is `cn-beijing`. Select a supported region in the official documentation. Use a matching workspace and key. For international Kling use the API credential issued for the linked endpoint, not a website cookie.
- Vertex AI needs `GOOGLE_CLOUD_PROJECT` and a current OAuth access token with access to the Vertex project. This route uses `us-central1`. Gemini Omni is a different endpoint. Pika uses the direct developer API. The two routes starting with `fal-` and `replicate-` require the hosting service's credentials.
- Run `python3 scripts/studio.py providers --json` for exact models, formats, duration arrays and enforced prompt limits. Only use credentials on your own machine. Never put them in a prompt, repository, JSON file, screenshot or public command history.
- An opening frame can determine framing or aspect on some providers. Match it to the brief yourself. A reference may also affect content. For all shots prefer the film's own character and prop sheets. Uploaded material leaves your machine when you submit. Local previews redact media values.
- Certain providers require signed HTTPS result URLs or issue them briefly. The downloader checks HTTPS destinations, including redirects, for public addresses. Save the task ID and use the provider console when a media URL has expired. The client strips generated audio before export.

### HappyWan and Kling

```sh
python3 scripts/studio.py video B03 "邮差骑着飞车掠过星际航标" --provider happywan --seconds 5 --style-ref art
python3 scripts/studio.py video B03 "The courier lands on the ferry" --provider kling --seconds 5 --first start.png
python3 scripts/studio.py video --film film.json --index 1 --provider seedance --reference cast.png
```

These commands are **previews**. After reviewing the exact scene, model, duration, image, region and cost, append `--submit --out shot01.mp4` to the selected command to send one generation job. To continue polling use the provider and the saved ID. Avoid repeating a submission when its status is uncertain.

```sh
python3 scripts/studio.py video --provider happywan --resume TASK_ID --out shot01.mp4
```

## Writing models

Use the exact model ID supplied by the provider. These adapters send text, not image references. When using a host assistant with vision, show it the art and ask it to revise the resulting storyboard or geometry.

| Writer | Protocol | API base | Credential |
|---|---|---|---|""")
    for key,(kind,url,cred) in WRITERS.items():
        base={'ali':'Your Model Studio workspace','custom':'`STUDIO_CHAT_BASE`'}.get(url,'`'+url+'`')
        rows.append(f'| `{key}` | {kind} | {base} | '+('`'+cred+'`' if cred else 'Local')+' |')
    rows.append("""
For Ollama and LM Studio, start your server and load your chosen model. The compatible route expects your trusted HTTPS base including any `/v1` prefix. A loopback HTTP endpoint does not need a token. Inspect the preview URL before submitting. `--writer` is optional. A coding assistant already running the skill can author a new scene directly without another service.
""")
    return '\n'.join(rows)

if __name__=='__main__':
    (SKILL/'references/providers.md').write_text(table(),encoding='utf-8')
