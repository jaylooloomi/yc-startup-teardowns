"""Offline opportunity ranking. All scores measure research priority."""
import argparse
import json
import math
from pathlib import Path
from statistics import mean

if __package__:
    from .research import ROOT, read
    from .coverage_yc import expanded as records
else:
    from research import ROOT, read
    from coverage_yc import expanded as records

CONFIG = ROOT / "data/opportunity-rules.json"
SIGNALS = read(ROOT / "sources/topic-signals.json")
KEYS = ("ease", "payment", "space", "taiwan", "solo")
HARD = ("機器人", "晶片", "火箭", "衛星", "無人機", "貨運飛機", "藥物", "疫苗", "基因", "硬體", "半導體")


def validate(config):
    weights = config["weights"]
    if set(weights) != set(KEYS) or not all(type(v) is int and 0 <= v <= 100 for v in weights.values()) or not sum(weights.values()):
        raise ValueError("Set five integer weights from 0 to 100, at least one positive")
    seen = set()
    for t in config["topics"]:
        if t["title"] in seen or not all(t["keywords"].split("|")):
            raise ValueError("Duplicate title or empty keyword")
        seen.add(t["title"])
        for key in ("ease", "taiwan", "solo"):
            if type(t[key]) is not int or not 1 <= t[key] <= 5:
                raise ValueError(f"Invalid {key} for {t['title']}")


def score(values, weights):
    # Missing dimensions contribute a neutral prior but no evidence coverage.
    total = sum(weights.values())
    coverage = sum(weights[k] for k in KEYS if values[k] is not None)
    points = sum(weights[k] * ((values[k] if values[k] is not None else 3) - 1) for k in KEYS)
    return dict(score=math.floor(250 * points / total + 0.5) / 10 if coverage else None,
                coverage=math.floor(1000 * coverage / total + 0.5) / 10)


def assign(row, topics):
    text = row["rationale"].split("。產業與客群推論")[0].lower()
    if any(word in text for word in HARD):
        return None, "涉及實體設備或生醫研發", 1, 1
    for t in topics:
        if t.get("match_source"):
            title, word = SIGNALS.get(row["slug"], (None, None))
            if title == t["title"] and word in t["keywords"].split("|"):
                return t, word, t["ease"], t["solo"]
            continue
        if t["industries"] and row["industry"] not in t["industries"]:
            continue
        for word in t["keywords"].split("|"):
            if word.lower() in text:
                return t, word, t["ease"], t["solo"]
    if row["training_supplier"] is True:
        return None, "需取得訓練資料或環境", 2, 2
    if row["agent_role"] == "infrastructure":
        return None, "需整合執行環境", 2, 2
    return None, "尚無對應的原型假設", None, None


def payment(row):
    if row["revenue_model"] == "unknown" or not row["revenue_model"]:
        return None
    return 5 if row["customer"] not in (None, "unknown") else 4


def space(n):
    return 5 if n <= 2 else 4 if n <= 5 else 3 if n <= 10 else 2 if n <= 20 else 1


def order(item):
    return (-(item["score"] if item["score"] is not None else -1), -item["coverage"], item["title"])


def rank(rows, config):
    validate(config)
    rows = list(rows)
    if len({r["slug"] for r in rows}) != len(rows):
        raise ValueError("Duplicate company slug")
    weights = config["weights"]
    groups = {t["title"]: [] for t in config["topics"]}
    cases = []
    for r in rows:
        topic, why, ease, solo = assign(r, config["topics"])
        title = topic["title"] if topic else None
        values = dict(ease=ease, solo=solo, payment=payment(r), space=None,
                      taiwan=topic["taiwan"] if topic else None)
        case = dict(title=r["company"], slug=r["slug"], batch=r["batch"], topic=title,
                    industry=r["industry"], customer=r["customer"], revenue=r["revenue_model"],
                    source=r["source_url"], borderline=r["borderline"], reason=why, values=values)
        cases.append(case)
        if topic:
            groups[title].append(case)
    topics = []
    for t in config["topics"]:
        members = groups[t["title"]]
        if not members:
            continue
        for case in members:
            case["values"]["space"] = space(len(members) - 1)
        values = {k: members[0]["values"][k] for k in KEYS}
        # Shrink sparse pricing signals toward neutral, never treat a missing price as free.
        paid = [c["values"]["payment"] for c in members if c["values"]["payment"]]
        values["payment"] = mean(paid + [3] * (len(members) - len(paid))) if paid else None
        topics.append(dict(**t, values=values, n=len(members), priced=len(paid),
                           members=[c["slug"] for c in members], **score(values, weights)))
    for case in cases:
        case.update(score(case["values"], weights))
    return dict(version=config["version"], as_of=max((r["as_of"] for r in rows), default=None), weights=weights, topics=sorted(topics, key=order),
                companies=sorted(cases, key=order))


def markdown(result):
    cases = result["companies"]
    index = {c["slug"]: c for c in cases}
    lines = ["# 台灣小團隊 SaaS 驗證優先順序", "",
             f"截至 {result['as_of']}，樣本 {len(cases)} 家，{sum(bool(c['topic']) for c in cases)} 家匹配題目。"
             "分數是原型驗證假設。相似案例只計本樣本，沒有台灣市場需求或實際營收資料。",
             "", "[方法與限制](../docs/opportunities.md) · [互動排名](opportunity-ranking.html)", "",
             "權重（相對值） " + " / ".join(f"{k} {v}" for k, v in result["weights"].items()), "",
             "|題目|分數|容易開發|付費訊號|競爭空間|台灣適用|單人可行|可判定收費／匹配|",
             "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for t in result["topics"]:
        cells = ["—" if t["values"][k] is None else f"{t['values'][k]:.2f}" for k in KEYS]
        lines.append("|" + "|".join([t["title"], str(t["score"]), *cells, f"{t['priced']}/{t['n']}"]) + "|")
    lines += ["", "## 解讀限制", "",
              f"未匹配者中有 {sum(c['score'] is None for c in cases)} 家缺少適用訊號，不強制排名。"
              "其餘未匹配案例只供初篩。題目命中代表使用場景相關，無法證明公司提供相同功能。"
              "收費可判定數少於三家時，先查明採購方和現行替代方案。",
              "", "## 待驗證的原型", "",
              "各題均為提案。兩週內找 3 位目標使用者在離線環境交替操作兩組等難度的合成資料，"
              "每人每種方法各 10 件。至少 2 人的中位耗時降低 25% 且無停止條件才進入付費測試。"
              "樣本不足列資料不足。來源連結只支援產品定位。"]
    for t in result["topics"]:
        refs = "、".join(f"[{s}]({index[s]['source']})" for s in t["members"])
        lines += ["", "### " + t["title"], "", t["task"] + "。對照方式為" + t["baseline"] +
                  "。出現下列情形就停止測試，" + t["stop"] + "。", "", refs]
    return "\n".join(lines) + "\n"


def html(result):
    template = (ROOT / "tools/opportunities.html").read_text(encoding="utf8")
    return template.replace("/*DATA*/", json.dumps(result).replace("<", r"\u003c"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=CONFIG)
    parser.add_argument("--weights", type=int, nargs=5, metavar=KEYS)
    parser.add_argument("--build", type=Path, help="Write Markdown, HTML and JSON to this directory")
    args = parser.parse_args()
    config = read(args.config)
    if args.weights:
        config["weights"] = dict(zip(KEYS, args.weights))
    try:
        result = rank(list(records()), config)
    except ValueError as exc:
        parser.error(str(exc))
    if args.build:
        args.build.mkdir(parents=True, exist_ok=True)
        for ext, content in [("md", markdown(result)), ("html", html(result)),
                             ("json", json.dumps(result, ensure_ascii=False, indent=2) + "\n")]:
            (args.build / ("opportunity-ranking." + ext)).write_text(content, encoding="utf8")
    else:
        print(markdown(result), end="")


if __name__ == "__main__":
    main()
