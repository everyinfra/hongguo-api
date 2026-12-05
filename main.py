"""红果短剧 API 示例（Hongguo Short Drama API in Python）。

  python main.py search 重生 --out series.csv       # 搜短剧 / search series
  python main.py series "<剧 ID>" --out series.json # 短剧详情 / series detail
  python main.py toplist hot --out toplist.csv      # 榜单 / chart
  python main.py suggest 总裁                       # 搜索联想词 / suggestions
"""
import argparse

from everyinfra import fetch, report

CATEGORYS = ["ai", "comic", "real"]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="按关键词搜短剧 / search short dramas")
    s.add_argument("keyword")
    se = sub.add_parser("series", help="短剧详情 / one series")
    se.add_argument("url")
    t = sub.add_parser("toplist", help="短剧榜单 / a chart")
    t.add_argument("board")
    t.add_argument("--category", choices=CATEGORYS, help="real 真人剧 / comic 漫剧 / ai AI 剧")
    su = sub.add_parser("suggest", help="搜索联想词 / search suggestions")
    su.add_argument("keyword")
    for x in (s, t):
        x.add_argument("--pages", type=int, default=1, help="最多翻几页，每页算一次调用 / max pages, one call each")
    for x in (s, se, t, su):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "search":
        rows, charged = fetch("search", {"keyword": a.keyword}, a.pages)
    elif a.cmd == "series":
        rows, charged = fetch("series_detail", {"url": a.url})
    elif a.cmd == "toplist":
        params = {"board": a.board, **({"category": a.category} if a.category else {})}
        rows, charged = fetch("toplist", params, a.pages)
    else:
        rows, charged = fetch("search_suggest", {"keyword": a.keyword})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
