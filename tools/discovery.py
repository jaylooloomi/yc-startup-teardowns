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
