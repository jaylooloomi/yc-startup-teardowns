"""Offline bilingual concept retrieval. No model downloads or remote requests."""
import math
import re
import unicodedata
from collections import Counter
from functools import lru_cache

from research import DATA, ROOT, read


def normalize(text):
    return unicodedata.normalize("NFKC", text).casefold().strip()


def tokens(text):
    words = set(re.findall(r"[a-z0-9]+", text)) - {"a", "the", "to", "for", "and", "my", "with", "of", "in"}
    for part in re.findall(r"[一-鿿]+", text):
        words.update(part[i:i+2] for i in range(len(part)-1))
    return words


@lru_cache(maxsize=1)
def catalog():
    get = lambda name: {r["topic"]: r for r in read(DATA / (name + ".json"))}
    concepts = read(DATA / "concepts.json")
    problems, users = get("problems"), get("personas")
    report = read(ROOT / "reports/opportunity-ranking.json")
    companies = {c["slug"]: c for c in report["companies"]}
    docs = []
    df = Counter()
    for t in report["topics"]:
        title = t["title"]
        concept = concepts[title]
        user = users[title]["proposed_user"]
        pain = problems[title]["hypothesis"]
        fields = [title, user, pain, concept["sector"], concept["subject"], concept["pattern"],
                  *concept["terms"], *t["keywords"].split("|")]
        terms = sorted({normalize(v) for v in fields if len(v.strip()) >= 2})
        bag = tokens(" ".join(terms))
        df.update(bag)
        refs = [companies[s] for s in t["members"]]
        row = dict(title=title, user=user, pain=pain, priority=t["score"], as_of=report["as_of"],
                   **{k: concept[k] for k in ("sector", "subject", "pattern")})
        docs.append((row, terms, bag, refs))
    return docs, {w: math.log((1+len(docs))/(1+n))+1 for w, n in df.items()}


def retrieve(query):
    text = normalize(query)
    if not text:
        raise ValueError("請輸入工作情境或公司名稱")
    docs, idf = catalog()
    query_terms = tokens(text)
    results = []
    for row, terms, bag, refs in docs:
        exact = [c for c in refs if text in (normalize(c["title"]), c["slug"])]
        phrases = [t for t in terms if (t in text if not t.isascii() else
                   re.search(r"(?<![a-z0-9])"+re.escape(t)+r"(?![a-z0-9])", text))]
        overlap = bag & query_terms
        if not (exact or phrases or overlap):
            continue
        relevance = sum(idf[w] for w in overlap) / math.sqrt(max(1, len(bag)))
        relevance += 4 * bool(phrases) + 10 * bool(exact) + 20 * (text == normalize(row["title"]))
        evidence = [dict(slug=c["slug"], url=c["source"]) for c in (exact or refs)[:3]]
        results.append(dict(**row, relevance=round(relevance, 4),
                            matched=[text] if exact else phrases or sorted(overlap),
                            examples=evidence, evidence_kind="inferred"))
    return sorted(results, key=lambda r: (-r["relevance"], -r["priority"], r["title"]))


# Distinct interventions along the same workflow. Never send messages or write live data.
ANGLES = [
    ("收件預檢", "收到新資料時", "讓提交者先看見缺漏欄位與可直接修正的範例", "退回補正次數"),
    ("例外工作台", "每天開始處理案件時", "把需人工處理的例外置頂，逐筆附原始片段與待辦", "人工逐筆查找時間"),
    ("交班回條", "負責人換手時", "將未決項目整理成接手人可逐項確認的回條", "交接後重問次數"),
    ("異動訂閱", "同一筆資料再次送達時", "只列出相對於上次確認版本的變化及受影響對象", "重讀舊資料的時間"),
    ("新人演練", "新人獨立作業前", "把過往錯誤改寫成匿名練習題，作答後顯示判斷依據", "新人第一次作答的錯誤數"),
]


@lru_cache(maxsize=1)
def offers():
    return read(ROOT / "sources/taiwan/2026-12-20.json")["items"]


def proposal(row, angle):
    action, output, stop = read(DATA / "idea-patterns.json")[row["pattern"]]
    name, when, intervention, metric = angle
    local = [dict(name=o["name"], url=o["source"], relation=o["relation"])
             for o in offers() if row["title"] in o["topics"]]
    return dict(title=row["subject"] + "・" + name, seed=row["title"], user=row["user"],
                sector=row["sector"], hypothesis=row["pain"], status="proposed",
                buyer_hypothesis=row["user"] + "所在團隊的預算負責人",
                mvp=f"{when}，針對{row['subject']}，{action}。以{output}為基礎，{intervention}。",
                interview=f"請 3 位{row['user']}展示最近一次處理{row['subject']}的步驟，詢問誰能決定採購。",
                test=f"7 天內每人以 10 筆合成資料交替測試原流程與原型。至少 2 人的{metric}降低 25%，且正確率不降。",
                stop=f"若發生「{stop}」立即停測。基準為零或樣本不足時不下結論。",
                examples=row["examples"], alternatives=local, as_of=row["as_of"])


def generate(query):
    matches = retrieve(query)
    if not matches:
        return []
    # Avoid filling a vague request with weak bigram matches.
    seeds = [r for r in matches[:5] if r["relevance"] >= matches[0]["relevance"] * 0.6]
    seen = set(read(DATA / "concepts.json"))
    results = []
    for angle in ANGLES:
        for seed in seeds:
            item = proposal(seed, angle)
            if item["title"] not in seen:
                seen.add(item["title"])
                results.append(item)
    return results
