#!/usr/bin/env python3
"""Search the animation library and compose portable shot specifications."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STYLES = json.loads((ROOT / "references/styles.json").read_text(encoding="utf-8"))


def key(s):
    return re.sub(r'[\s_\-／/#＃·]+', '', s).casefold()


def find(query):
    query = key(query)
    if not query:
        return STYLES
    if query in "abcdefghij" and len(query)==1:
        return [s for s in STYLES if s["id"][0].lower()==query]
    if query.isdecimal() and 1 <= int(query) <= len(STYLES):
        return [STYLES[int(query)-1]]
    if re.fullmatch(r'[a-j]\d', query):
        query = query[0] + "0" + query[1]
    hits = [s for s in STYLES if query in (key(s["name"]), key(s["id"]), key(s["title"]))]
    if hits:
        return hits
    tags = [s for s in STYLES if query in map(key, s["tags"])]
    if tags:
        return tags
    return [s for s in STYLES if any(query in key(word) for word in
            [s["name"], s["group"], s["title"], *s["tags"], s["look"], s["motion"], s["en"]])
            or query == s["id"][0].lower()]


def one(query):
    hits = find(query)
    if len(hits) != 1:
        raise SystemExit("请选择一个画风编号。候选有 " + "、".join(s["id"] + " " + s["name"] for s in hits[:12])
                         if hits else f"未找到 {query}，请按名称、序号或分组编号查找。")
    return hits[0]


def compose(style, scene, seconds=6, ratio="16:9", camera="", anchor="", language="zh"):
    from direction import shot
    result = shot(style, scene, seconds, ratio, language, camera, anchor)
    result.update(avoid_zh=style["avoid"], code_zh=style["code"])
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="action", required=True)
    q = sub.add_parser("list", help="按编号、组别、题材或关键词搜索")
    q.add_argument("query", nargs="?", default="")
    s = sub.add_parser("show", help="查看一条配方和本地图例")
    s.add_argument("style")
    m = sub.add_parser("shot", help="生成一个镜头的 JSON 参数")
    m.add_argument("style")
    m.add_argument("scene")
    m.add_argument("--seconds", type=float, default=6)
    m.add_argument("--ratio", default="16:9")
    m.add_argument("--camera", default="")
    m.add_argument("--anchor", default="")
    m.add_argument("--lang", choices=["zh", "en"], default="zh")
    m.add_argument("--out", type=Path)
    args = p.parse_args()
    if args.action == "list":
        hits = find(args.query)
        for row in hits:
            print(f"{row['id']}  {row['name']}  {row['group']}  {', '.join(row['tags'])}")
        if not hits:
            p.error("没有找到，请换一个关键词。")
        return
    row = one(args.style)
    if args.action == "show":
        n=int(row["id"][1:])-1
        out = dict(row, art=str(ROOT / "assets/art" / (row["id"][0] + ".png")),
                   art_row=n//5+1, art_column=n%5+1, proof=str(ROOT / "assets/proofs" / (row["id"][0] + ".png")))
    else:
        try:
            out = compose(row, args.scene, args.seconds, args.ratio, args.camera, args.anchor, args.lang)
        except ValueError as e:
            p.error(str(e))
    raw = json.dumps(out, ensure_ascii=False, indent=2)
    if getattr(args, "out", None):
        with args.out.open("x", encoding="utf-8") as f:
            f.write(raw + "\n")
    else:
        print(raw)


if __name__ == "__main__":
    main()
