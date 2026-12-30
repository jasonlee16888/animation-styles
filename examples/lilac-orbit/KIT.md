# 寄往昨天 · Yesterday’s Post

[百变动画屋 / Anime Studio](https://github.com/jasonlee16888/animation-styles) · [分镜与影片说明](https://github.com/jasonlee16888/animation-styles/tree/main/examples/lilac-orbit) · B03 Lilac Orbit

本工程包含 25 个分层画面素材、完整 72 秒立体声混音、24 镜双语分镜、字幕和动画源代码。进入解压后的 `lilac-orbit` 文件夹，使用 Python 3.9+ 和带 libx264 的 FFmpeg。无需模型密钥。请保留目录结构。

This production kit includes 25 original cel and environment files, a 72-second stereo mix, bilingual shot lists, subtitle tracks and the Python renderer. Open a terminal in the extracted `lilac-orbit` directory with Python 3.9+ and FFmpeg with libx264. Keep the directory structure. No model credentials are needed.

```sh
python3 -m pip install "Pillow>=9.1" "numpy>=1.21"
python3 工程/orbit.py --proof --width 640
python3 工程/orbit.py --width 1920 --jobs 3 --out movie.mp4
```

Use the `检查` directory to review representative frames. `--clean` hides the narrative captions, preserving titles and lettering on illustrated props. `--silent` skips the audio. The renderer updates working files and the requested film path, so use a fresh directory or filename. The code uses macOS fonts, Noto CJK on Linux and standard Windows fonts where available. Override `FILM_FONT_TEXT`, `FILM_FONT_SERIF`, `FILM_FONT_TITLE`, `FILM_FONT_NUM` and `FILM_FONT_ITAL` with local font paths as needed. The appearance of lettering depends on fonts.

修改 `工程/orbit.py` 中的 `CUTS`、`CAPTIONS` 和各场景函数可以调整动作、文字与节奏。分镜 JSON 用来向编程助手和视频模型说明设计，不会自动重写 Python 动画。更改时长后还需要重配混音与字幕。使用 `--shots 13 14 15` 单独渲染起跳镜头，所有镜头渲染完成后可用 `--join-only --out new.mp4` 合成。

The included source is under [MIT](LICENSE). The artwork, film and mix have [separate terms](ARTWORK.md). Use this kit to study and reproduce the example. Use your own designs and sound for independent client work.
