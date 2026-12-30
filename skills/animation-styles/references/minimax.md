# 用 MiniMax H3 生成无声短片

已有视频服务时，可直接使用 `style.py shot` 输出的 JSON，把 `prompt`、`duration` 和 `ratio` 对应到服务的提示词、秒数和画幅字段。支持负面提示词时可另用 `avoid_zh`。以下示例只接入 MiniMax 国际站 V2 文生视频，预览使用 Python 3.9 及以上版本的标准库。下载前需要安装 FFmpeg 和 ffprobe。

## 先在本地预览

在本 Skill 根目录运行以下命令。预览无需密钥，不联网。

```sh
python3 scripts/style.py shot C03 "信使沿石阶向上跑，风吹起外套下摆" --seconds 6 --ratio 16:9 --out shot.json
python3 scripts/minimax.py shot.json
```

脚本从镜头文件中只取上述三个字段，不上传图例或素材。固定使用 MiniMax-H3、768P 和 `generate_audio=false`。时长为 4 至 15 秒的整数，画幅可用 21:9、16:9、4:3、1:1、3:4、9:16。详见[创建任务文档](https://platform.minimax.io/docs/api-reference/video-generation-v2-create)。

## 提交一次并下载

仅在允许发送提示词并承担费用时使用 `--submit`。通过本机环境变量 `MINIMAX_API_KEY` 提供密钥，请勿将密钥写进聊天、镜头文件或脚本。输出目录需已存在，文件名需未被占用。

```sh
python3 scripts/minimax.py shot.json --submit --out clip.mp4
```

保存终端 `RESUME` 行内的任务编号。脚本默认最多轮询 1200 秒，可用 `--timeout` 调整。下载后会核对 MP4 容器结构，服务器提供文件长度时也会校验长度。

## 中断后续查

将下方的 `TASK_ID` 换成实际编号。续查仅查询并下载已有任务，不重新提交。

```sh
python3 scripts/minimax.py --resume TASK_ID --out clip.mp4 --timeout 1800
```

停止本地等待不会取消云端任务。提交后若未收到编号，先在控制台核对记录，避免重复扣费。[官方查询接口](https://platform.minimax.io/docs/api-reference/video-generation-v2-query)可查询最近 7 天的任务。
