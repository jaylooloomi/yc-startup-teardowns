"""Offline YC analysis, sample selection and independent review."""
import argparse
from collections import Counter
import csv
import json
from pathlib import Path
import random

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
ROLES = ("infrastructure", "application", "other", "unknown")
FIELDS = ("batch", "industry", "customer", "revenue_model", "agent_role", "borderline", "training_supplier")
TARGETS = ("W26 SP26 W25 SP25 S25 F25 W24 S24 F24 W23 S23 W22 S22").split()


def read(path):
    return json.loads(path.read_text(encoding="utf8"))


def roster(batch):
    base = DATA / "catalog"
    datasets = [read(base / (batch + ".json")),
                read(base / "verified-supplements.json")["batches"].get(batch, {})]
    manifest = ROOT / "sources/yc" / batch / "manifest.json"
    if manifest.exists():
        datasets.append(read(manifest))
    return {r["slug"]: r for d in datasets for r in d.get("sources", [])}


def sample():
    for batch in TARGETS:
        pool = roster(batch)
        keys = sorted(pool)
        for group in range(1, 3 if batch in ("W26", "SP26") else 2):
            seed = f"yc-v1-{batch}-{group}"
            selected = random.Random(seed).sample(keys, 34)
            keys = sorted(set(keys) - set(selected))
            for slug in selected:
                yield dict(batch=batch, seed=seed, slug=slug, source_url=pool[slug]["source_url"])


def records():
    for path in sorted((DATA / "classifications").glob("*.json")):
        companies = roster(path.stem)
        for row in read(path):
            yield dict(row, company=companies[row["slug"]]["company"])


def matches(row, filters):
    return all(str(row[k]).lower() == str(v).lower() for k, v in filters.items() if v is not None)


def counts(rows):
    roles = Counter(r["agent_role"] for r in rows)
    return [len(rows), *(roles[k] for k in ROLES), sum(r["borderline"] for r in rows),
            sum(r["training_supplier"] is True for r in rows),
            sum(r["agent_role"] in ROLES[:2] and not r["borderline"] for r in rows)]


def report(rows):
    print("# 公司分類統計\n")
    print("各列為符合篩選的樣本。嚴格合計只計非邊界的基礎設施與應用。訓練端與主分類重疊。\n")
    print("|批次|索引|未評估|篩選樣本|基礎設施|應用|其他|未知|邊界|訓練端|嚴格合計|")
    print("|---|" + "---:|" * 10)
    all_rows = list(records())
    for batch in sorted({r["batch"] for r in rows}, key=lambda b: (b[-2:], ("W", "SP", "S", "F").index(b[:-2]))):
        n = len(roster(batch))
        missing = n - sum(r["batch"] == batch for r in all_rows)
        stats = counts([r for r in rows if r["batch"] == batch])
        cells = [f"{k} ({k/stats[0]:.1%})" for k in stats[1:]]
        print("", batch, n, missing, stats[0], *cells, "", sep="|")
    for field in ("industry", "customer", "revenue_model"):
        print(f"\n{field} · " + " / ".join(f"{k or '未研究'} {v}" for k, v in
                                            Counter(r[field] for r in rows).most_common()))
    if rows:
        print("\n評估日期", min(r["as_of"] for r in rows), "至", max(r["as_of"] for r in rows))
        print("\n來源", "、".join(sorted(set(r["report"] for r in rows))))


def blind(rows):
    return [dict(batch=r["batch"], slug=r["slug"], source_url=r["source_url"], review="")
            for r in rows]


def compare(rows, answers):
    original = {(r["batch"], r["slug"]): r["agent_role"] for r in rows}
    result = {}
    for row in answers:
        key = batch, slug = row["batch"], row["slug"]
        if key not in original or row["review"] not in ROLES:
            raise ValueError(f"Invalid or duplicate review: {key}")
        a, b = original.pop(key), row["review"]
        out = result.setdefault(batch, dict(matrix={k: dict.fromkeys(ROLES, 0) for k in ROLES},
                                            differences=[], total=0, infra_errors=0))
        out["matrix"][a][b] += 1
        out["total"] += 1
        out["infra_errors"] += (a == ROLES[0]) != (b == ROLES[0])
        if a != b:
            out["differences"].append(dict(slug=slug, original=a, review=b))
    if original:
        raise ValueError(f"{len(original)} missing reviews")
    for out in result.values():
        out["agreement"] = 1 - len(out["differences"]) / out["total"]
        out["infra_disagreement"] = out["infra_errors"] / out["total"]
        out["within_threshold"] = out["agreement"] >= .85 and out["infra_disagreement"] <= .05
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action", choices=["query", "report", "dashboard", "sample", "blind", "compare"])
    p.add_argument("--file", type=Path)
    for key in FIELDS:
        p.add_argument("--" + key.replace("_", "-"))
    p.add_argument("--year", type=int)
    a = p.parse_args()
    rows = [r for r in records() if matches(r, {k: vars(a)[k] for k in FIELDS})
            and (a.year is None or 2000 + int(r["batch"][-2:]) == a.year)]
    if a.action == "report":
        return report(rows)
    if a.action in ("blind", "compare", "dashboard") and not a.file:
        p.error("--file required")
    if a.action == "blind":
        with a.file.open("x", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, ["batch", "slug", "source_url", "review"])
            w.writeheader()
            w.writerows(blind(rows))
        return
    if a.action == "dashboard":
        template = (ROOT / "tools/dashboard.html").read_text(encoding="utf8")
        a.file.write_text(template.replace("/*DATA*/", json.dumps(rows).replace("<", r"\u003c")), encoding="utf8")
        return
    if a.action == "compare":
        with a.file.open(encoding="utf-8-sig", newline="") as f:
            rows = compare(rows, csv.DictReader(f))
    if a.action == "sample":
        rows = list(sample())
    print(json.dumps(rows, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
