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


@lru_cache(maxsize=1)
def sectors():
    return read(DATA / "transfer-sectors.json")


def transfer(source, target):
    """Move a mechanism into a different sector and preserve both sets of references."""
    seeds = retrieve(source)
    if not seeds:
        return []
    sectors_found = [name for name, cfg in sectors().items()
                     if normalize(target) in {normalize(x) for x in [name, *cfg["aliases"]]}]
    if not sectors_found:
        raise ValueError("Target sector: " + "、".join(sectors()))
    sector = sectors_found[0]
    src = seeds[0]
    if sector == src["sector"]:
        raise ValueError("請選擇不同於來源的目標產業")
    cfg = sectors()[sector]
    action, output, stop = read(DATA / "idea-patterns.json")[src["pattern"]]
    results = []
    for row, _, _, refs in catalog()[0]:
        if row["sector"] != sector or row["pattern"] == src["pattern"]:
            continue
        title = row["subject"] + "・" + output
        results.append(dict(title=title, status="proposed", source_topic=src["title"],
                            source_sector=src["sector"], target_sector=sector, target_topic=row["title"],
                            user=row["user"], hypothesis=row["pain"], mechanism=src["pattern"],
                            mvp=f"將{src['subject']}換成{row['subject']}，用{cfg['key']}辨識案件。{action}，交由{row['user']}複核。",
                            constraint=cfg["guard"], risk="若目標流程缺少穩定識別碼或負責人，先放棄自動化。",
                            test=f"7 天內邀請 3 位{row['user']}交替用現行方式及{output}處理各 10 筆合成案例。至少 2 人省時 25% 且正確率不降。",
                            stop=f"出現「{stop}」立即停測。資料不足則不判定。",
                            source_examples=src["examples"], target_examples=[
                                dict(slug=c["slug"], url=c["source"]) for c in refs[:3]],
                            alternatives=[o["source"] for o in offers() if row["title"] in o["topics"]],
                            as_of=row["as_of"]))
    return results


@lru_cache(maxsize=1)
def discussions():
    return read(ROOT / "sources/demand/discussions.json")


def demand_for(topic):
    entries = {s["url"]: s for s in discussions()["items"] if s["topic"] == topic}
    signals = sorted(entries.values(), key=lambda s: s["date"], reverse=True)
    direct = sum(s["kind"] == "direct" for s in signals)
    return dict(topic=topic, direct_threads=direct, total_threads=len(signals),
                evidence="reported" if direct else "indirect" if signals else "unknown",
                signals=signals, willingness_to_pay="unknown", as_of=discussions()["as_of"])


def demand(query):
    if query == "*":
        return sorted([demand_for(r["title"]) for r, *_ in catalog()[0]],
                      key=lambda r: (-r["direct_threads"], -r["total_threads"], r["topic"]))
    return [demand_for(r["title"]) for r in retrieve(query)]


# Same buyer workflow warrants review even if different words describe its steps.
FAMILIES = [
    ("診所預約改期分流", "診所行政來訊排程"),
    ("對帳異常清單", "應付帳款重複檢查", "財務月結清單"),
    ("客服工單分流", "電話留言歸檔", "客服聊天機器人回放"),
    ("招募面試排程整理", "招募履歷欄位核對"),
    ("銷售名單去重", "商機階段整理", "業務會後追蹤草稿"),
    ("工廠訂單差異檢查", "採購詢價比對"),
    ("語音逐字稿校訂", "影音文字校對"),
    ("法遵證據清冊", "資安問卷佐證整理", "稽核抽樣工作底稿"),
]


def canonical(text):
    return re.sub(r"[^a-z0-9一-鿿]+", "", normalize(text))


@lru_cache(maxsize=1)
def inventory():
    return [(row, angle[0], row["subject"]+"・"+angle[0])
            for row, *_ in catalog()[0] for angle in ANGLES]


def similarity(a, b):
    if a["title"] == b["title"]:
        return 1, ["相同主題"]
    reasons = []
    score = 0
    if any(a["title"] in group and b["title"] in group for group in FAMILIES):
        reasons.append("同一作業流程")
        score += 0.45
    for field, weight, label in (("sector", .2, "同領域"), ("pattern", .2, "同處理方式"),
                                 ("user", .15, "同角色")):
        if a[field] == b[field]:
            score += weight
            reasons.append(label)
    left, right = (tokens(x["subject"] + " " + x["pain"]) for x in (a, b))
    score += .3 * len(left & right) / max(1, len(left | right))
    return min(.99, round(score, 3)), reasons


@lru_cache(maxsize=1)
def collisions():
    from itertools import combinations
    pairs = []
    for (a, *_), (b, *_) in combinations(catalog()[0], 2):
        score, reasons = similarity(a, b)
        if score < .45:
            continue
        for name, *_ in ANGLES:
            pairs.append(dict(left=a["subject"]+"・"+name, right=b["subject"]+"・"+name,
                              topics=[a["title"], b["title"]], status="review", similarity=score,
                              reasons=reasons + ["同切入方式"]))
    return sorted(pairs, key=lambda p: -p["similarity"])


def dedup(query):
    if query == "*":
        return collisions()
    exact = {canonical(title): (r, angle, title) for r, angle, title in inventory()}
    output = []
    seen = {}
    topic_inputs = {}
    for value in query.split("|"):
        raw = value.strip()
        key = canonical(raw)
        if not key:
            raise ValueError("請提供題目或提案，以 | 分隔")
        if key in seen:
            output.append(dict(input=raw, status="duplicate", keep=seen[key]))
            continue
        seen[key] = exact[key][2] if key in exact else raw
        if key in exact:
            row, _, title = exact[key]
            matches = [p for p in collisions() if title in (p["left"], p["right"])]
            topic_inputs.setdefault(row["title"], []).append(raw)
            output.append(dict(input=raw, status="existing", keep=title, similar=matches))
            continue
        hits = retrieve(raw)
        if not hits:
            output.append(dict(input=raw, status="unmatched"))
            continue
        topic = hits[0]["title"]
        related = [p for p in collisions() if topic in p["topics"]]
        overlaps = list(topic_inputs.get(topic, []))
        topic_inputs.setdefault(topic, []).append(raw)
        output.append(dict(input=raw, status="review", topic=topic, related_inputs=overlaps,
                           candidates=[title for r, _, title in inventory() if r["title"] == topic],
                           similar=related))
    return output
