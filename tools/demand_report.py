"""Validate curated discussion links and render their topic coverage."""
from collections import Counter
from datetime import date
import sys
from urllib.parse import urlsplit

from research import DATA, ROOT, read


def render():
    topics = read(DATA / "concepts.json")
    archive = read(ROOT / "sources/demand/discussions.json")
    by_topic = {topic: [] for topic in topics}
    seen = set()
    for item in archive["items"]:
        topic = item["topic"]
        url = urlsplit(item["url"])
        key = (topic, url.netloc, url.path.rstrip("/"))
        if (key in seen or url.scheme != "https" or not url.hostname or topic not in topics
                or date.fromisoformat(item["date"]) > date.fromisoformat(archive["as_of"])
                or item["kind"] not in {"direct", "adjacent", "alternative"}
                or not item["summary"].strip()):
            raise ValueError(item)
        by_topic[topic].append(item)
        seen.add(key)
    totals = Counter("direct" if any(r["kind"] == "direct" for r in rows)
                     else "indirect" if rows else "missing" for rows in by_topic.values())
    lines = ["# 公開討論與反證測試", "",
             f"截至 {archive['as_of']}，{len(topics)} 個題目共 {len(seen)} 筆主題與討論連結。"
             f"其中 {totals['direct']} 題有直接案例，{totals['indirect']} 題僅有相鄰情境或替代方案，"
             f"{totals['missing']} 題待查。", "",
             "按工作情境在 Reddit 和 iT 邦幫忙選查可見貼文或回覆，日期為所參照討論或留言日期。"
             "每題依網址去重。摘要是編輯轉述，未核實身分、地區、採購預算或產品成效。"
             "樣本不是隨機抽取，不可推估市場規模或台灣付費意願。", "",
             "direct 為直接描述工作困難或求助，adjacent 為相關背景，alternative 為現行做法。"
             "未根據討論數調高原始研究優先分。", "",
             "[結構化資料](../sources/demand/discussions.json) · [方法與操作](../docs/agent-workflows.md)", "",
             "|題目|公開討論|關係|摘要|", "|---|---|---|---|"]
    for topic, rows in by_topic.items():
        for r in rows:
            lines.append(f"|{topic}|[{r['forum']} · {r['date']}]({r['url']})|{r['kind']}|{r['summary']}|")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    path = ROOT / "reports/demand.md"
    if "--check" in sys.argv:
        if path.read_text(encoding="utf8") != render():
            sys.exit("Run python tools/demand_report.py")
    else:
        path.write_text(render(), encoding="utf8")
