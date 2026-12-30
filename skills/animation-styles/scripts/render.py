#!/usr/bin/env python3
"""用同一场景导出不同画风的 JPG 或连续的无声 MP4。"""
import argparse
import math
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile

from PIL import Image
from paint import Stage
from style import STYLES, one


def load_scene(path):
    if path is None or path.suffix.lower() != ".py" or not path.is_file():
        raise ValueError("--scene 需要一个已审阅的本地 Python 场景文件。")
    scene = runpy.run_path(str(path))
    if not callable(scene.get("draw")):
        raise ValueError("场景文件需要定义 draw(stage, t)。")
    logical = scene.get("LOGICAL", (960, 540))
    if not (isinstance(logical, (tuple, list)) and len(logical) == 2
            and all(type(v) is int and v > 0 for v in logical)):
        raise ValueError("LOGICAL 必须包含两个正整数。")
    return scene["draw"], logical


def renderer(path, width, video):
    draw, logical = load_scene(path)
    w, h = logical
    unit = 2 if video else 1
    height = unit * max(1, round(width * h / (w * unit)))
    # Render in the exact logical ratio, then accommodate even H.264 dimensions.
    step = w // math.gcd(w, h)
    rw = ((width + step - 1) // step) * step
    rh = rw * h // w

    def frame(style, t):
        stage = Stage(style, rw, rh, logical)
        draw(stage, t)
        image = stage.finish()
        if image.size != (width, height):
            method = Image.Resampling.NEAREST if stage.mode == "pixel" else Image.Resampling.LANCZOS
            image = image.resize((width, height), method)
        return image

    return frame, height


def sequence(styles, frame, frames, fps, override=None):
    for index, style in enumerate(styles):
        print(f"[{index+1}/{len(styles)}] {style['id']} {style['name']}", file=sys.stderr)
        cadence = override or style["render"]["fps"]
        start = index * frames / fps
        last = None
        for i in range(frames):
            tick = i * cadence // fps
            if tick != last:
                pixels = frame(style, start + tick / cadence).tobytes()
                last = tick
            yield pixels


def video(styles, args):
    if args.out.suffix.lower() != ".mp4":
        raise ValueError("--out 需要新的 .mp4 文件名。")
    if os.path.lexists(args.out):
        raise FileExistsError(f"已存在 {args.out}，请指定新文件。")
    if args.width % 2:
        raise ValueError("MP4 的 --width 请使用偶数。")
    frames = round(args.seconds * args.fps)
    if frames < 1:
        raise ValueError("每种画风至少需要一帧，请增加 --seconds。")
    if not shutil.which("ffmpeg"):
        raise ValueError("请安装带 libx264 的 FFmpeg，或改用 --stills 输出静帧。")
    frame, height = renderer(args.scene, args.width, True)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=args.out.parent) as tmp:
        target = Path(tmp) / "clip.mp4"
        command = [
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-n",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{args.width}x{height}",
            "-framerate", str(args.fps), "-i", "pipe:0", "-an",
            "-vf", "scale=out_color_matrix=bt709", "-colorspace", "bt709",
            "-color_primaries", "bt709", "-color_trc", "bt709",
            "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p",
            "-movflags", "+faststart", str(target),
        ]
        with subprocess.Popen(command, stdin=subprocess.PIPE) as proc:
            for pixels in sequence(styles, frame, frames, args.fps, args.cadence):
                proc.stdin.write(pixels)
        if proc.returncode:
            raise ValueError("FFmpeg 导出失败，请查看上方错误信息。")
        os.link(target, args.out)  # Only publish the complete file. Never overwrite.
    print(args.out)


def stills(styles, args):
    targets = [args.stills / (s["id"] + ".jpg") for s in styles]
    if len(targets) != len(set(targets)):
        raise ValueError("导出静帧时请勿重复指定同一画风。")
    for path in targets:
        if os.path.lexists(path):
            raise FileExistsError(f"已存在 {path}，请指定新目录。")
    frame, _ = renderer(args.scene, args.width, False)
    args.stills.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=args.stills) as tmp:
        for style, path in zip(styles, targets):
            target = Path(tmp) / path.name
            frame(style, args.time).save(target, "JPEG", quality=95, subsampling=0)
            os.link(target, path)
            print(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("styles", help="画风编号，多个用英文逗号分开，ALL 表示全部")
    parser.add_argument("--scene", type=Path, required=True, help="已审阅的自定义 Python 场景文件")
    parser.add_argument("--width", type=int, default=960, help="输出宽度，默认 960 像素")
    parser.add_argument("--seconds", type=float, default=4, help="每种画风的秒数，默认 4")
    parser.add_argument("--fps", type=int, default=24, help="视频帧率，默认 24")
    parser.add_argument("--cadence", type=int, choices=range(1,121), metavar="HZ", help="Override pose cadence for a continuously moving camera")
    parser.add_argument("--time", type=float, default=1.5, help="静帧的采样秒数，默认 1.5")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--out", type=Path, help="导出一条连续的无声 MP4")
    group.add_argument("--stills", type=Path, metavar="DIR", help="按编号分别保存 JPG")
    args = parser.parse_args()
    if args.width <= 0 or args.fps <= 0 or not 0 < args.seconds < math.inf or not 0 <= args.time < math.inf:
        parser.error("宽度、帧率、每段时长必须为正数，静帧时间不能为负。")
    styles = STYLES if args.styles.strip().upper() == "ALL" else [one(s) for s in args.styles.split(",")]
    try:
        if args.stills:
            stills(styles, args)
        else:
            video(styles, args)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
