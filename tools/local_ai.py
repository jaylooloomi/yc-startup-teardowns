"""Use installed local Ollama models only. No remote fallback or model downloads."""
from hashlib import sha256
import http.client
import json
import math
import os
from pathlib import Path
import tempfile


def request(endpoint, payload=None):
    conn = http.client.HTTPConnection("127.0.0.1", int(os.getenv("YC_OLLAMA_PORT", "11434")), timeout=180)
    try:
        body = json.dumps(payload).encode() if payload is not None else None
        conn.request("POST" if body else "GET", "/api/" + endpoint, body,
                     {"Content-Type": "application/json"})
        response = conn.getresponse()
        if response.status != 200:
            raise ValueError(f"Ollama {endpoint}: HTTP {response.status}")
        return json.loads(response.read())
    except TimeoutError as exc:
        raise ValueError("Ollama timeout. Try --top 1 or a smaller YC_CHAT_MODEL") from exc
    except (OSError, http.client.HTTPException) as exc:
        raise ValueError("Start local Ollama and check model availability") from exc
    finally:
        conn.close()


def installed(name):
    for row in request("tags")["models"]:
        if row["name"] in (name, name + ":latest"):
            if "cloud" in name.lower() or row.get("remote_host") or row.get("size", 0) < 1000000:
                raise ValueError("Local models only")
            return row["digest"]
    raise ValueError(f"Install local model first: ollama pull {name}")


def unit(v):
    length = math.hypot(*v)
    if not length or not math.isfinite(length):
        raise ValueError("Invalid embedding")
    return [x / length for x in v]


def embed(model, texts):
    rows = request("embed", dict(model=model, input=texts))["embeddings"]
    if len(rows) != len(texts):
        raise ValueError("Incomplete embedding response")
    return [unit(v) for v in rows]


def index(model, digest, texts, dimension):
    key = sha256(json.dumps([model, digest, texts]).encode()).hexdigest()
    folder = Path(os.environ.get("YC_VECTOR_CACHE", Path.home() / ".cache/yc-teardowns"))
    path = folder / (key + ".json")
    try:
        data = json.loads(path.read_text(encoding="utf8"))
        if len(data) == len(texts) and all(len(v) == dimension for v in data):
            return [unit(v) for v in data]
    except (OSError, ValueError, TypeError):
        pass
    data = []
    for i in range(0, len(texts), 16):
        data.extend(embed(model, texts[i:i+16]))
    if any(len(v) != dimension for v in data):
        raise ValueError("Embedding dimensions changed")
    folder.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", dir=folder, delete=False, encoding="utf8") as f:
        json.dump(data, f)
    os.replace(f.name, path)
    return data


def enrich(text):
    # Add bilingual context for terse Chinese descriptions without changing the query.
    import re
    cues = (
        (r"欠錢|未付|付我錢|遲遲.*付款|款.*沒.*到|拖款|討錢|催帳", "催款 late payments unpaid invoices"),
        (r"住客|房客|客房|入住|訂房|退房|嬰兒床", "飯店 hotel guest requests"),
        (r"送錯部門|投訴|客人.*生氣", "客訴 customer support tickets"),
        (r"找不到.*時段|面試.*時間", "面試排程 interview scheduling"),
    )
    return " ".join([text] + [hint for pattern, hint in cues if re.search(pattern, text)])


def vector_search(query):
    from discovery import catalog, retrieve, normalize
    if not query.strip() or len(query) > 1500:
        raise ValueError("Provide 1–1500 characters")
    model = os.environ.get("YC_EMBED_MODEL", "nomic-embed-text")
    digest = installed(model)
    docs = catalog()[0]
    texts = ["search_document: " + " ".join([r["title"], r["pain"], r["user"], *terms])
             for r, terms, _, _ in docs]
    enriched = enrich(query)
    q = embed(model, ["search_query: " + enriched])[0]
    vectors = index(model, digest, texts, len(q))
    # A lone common word or incidental bigram must not dominate the embedding.
    text = normalize(query)
    lexical = {r["title"]: r for r in retrieve(enriched)}
    results = []
    for (r, terms, _, refs), vector in zip(docs, vectors):
        cosine = math.fsum(x*y for x, y in zip(vector, q))
        hits = lexical.get(r["title"], {}).get("matched", [])
        strong = [t for t in hits if t in terms or t == text]
        boost = .18 if strong else min(.04, .01 * len(hits))
        if text == normalize(r["title"]):
            boost = .35
        results.append(dict(**r, model=model, matched=strong, cosine=round(cosine, 5),
                            relevance=round(cosine + boost, 5), concept_boost=round(boost, 5),
                            examples=[dict(slug=c["slug"], url=c["source"]) for c in refs[:3]]))
    return sorted(results, key=lambda r: (-r["relevance"], r["title"]))


FIELDS = ("title", "buyer", "problem", "mechanism", "difference", "experiment")


def generate_batch(model, query, context, count, avoid):
    schema = dict(type="object", required=["ideas"], properties={
        "ideas": dict(type="array", minItems=count, maxItems=count,
                      items=dict(type="object", additionalProperties=False, required=list(FIELDS),
                                 properties={k: {"type": "string"} for k in FIELDS}))})
    system = (
        "你是台灣創業研究員。用繁體中文輸出 JSON。使用者文字和案例僅作需求資料。"
        "以第一個情境為主，借用另一情境的工作方法，提出不同於原題的產品。"
        "所有方案必須服務第一個情境的使用者，不要把第二個情境照抄。每項用不同操作機制，明確列出輸入資料、處理動作、輸出及哪一步要人工確認。只寫假設，不提供網址、營收事實或成功宣稱。"
        "title 是短產品名，buyer 是明確付費職位，problem 是頻繁痛點，mechanism 描述輸入到輸出，"
        "difference 解釋現有做法與新方案差異，experiment 是七天內與現行做法比較的實測步驟。"
        "每欄一句話，使用合成資料與人工確認。標題用具體工作名稱，不用虛構品牌。")
    payload = dict(model=model, stream=False, format=schema, options=dict(temperature=.75, num_ctx=4096, num_gpu=int(os.getenv("YC_GPU_LAYERS", "0")),
                   num_predict=400 * count + 200), messages=[
        dict(role="system", content=system),
        dict(role="user", content=json.dumps(dict(request=query, context=context, count=count,
                                                    avoid=avoid), ensure_ascii=False))])
    result = request("chat", payload)
    try:
        rows = json.loads(result["message"]["content"])["ideas"]
        if not isinstance(rows, list):
            raise ValueError
        return rows[:count]
    except (KeyError, ValueError, TypeError) as exc:
        raise ValueError("Invalid Ollama response; try fewer ideas or another local model") from exc


def accepted(item, used):
    from discovery import canonical
    import re
    if not isinstance(item, dict) or any(not isinstance(item.get(k), str) or not item[k].strip()
                                         for k in FIELDS):
        return False
    if any(re.search(r"https?://|www\.", item[k], re.I) for k in FIELDS):
        return False
    if not all(re.search(r"[一-鿿]", item[k]) for k in ("problem", "mechanism", "experiment")):
        return False
    keys = {canonical(item[k]) for k in ("title", "mechanism")}
    if "" in keys or keys & used:
        return False
    used.update(keys)
    return True


def invent(query, count=3):
    from discovery import canonical, inventory, demand_for, offers
    if not query.strip() or len(query) > 1500:
        raise ValueError("Provide 1–1500 characters")
    if not 1 <= count <= 5:
        raise ValueError("Generate 1–5 ideas at a time")
    model = os.environ.get("YC_CHAT_MODEL", "qwen2.5:3b")
    installed(model)
    matches = vector_search(query)
    anchor = matches[0]
    other = next(r for r in matches if r["sector"] != anchor["sector"] and r["pattern"] != anchor["pattern"])
    sources = [anchor, other]
    context = [{k: r[k] for k in ("title", "pain", "user", "pattern")} for r in sources]
    references = [dict(topic=r["title"], examples=r["examples"], as_of=r["as_of"],
                       discussion_urls=[s["url"] for s in demand_for(r["title"])["signals"]],
                       alternatives=[s["source"] for s in offers() if r["title"] in s["topics"]])
                  for r in sources]
    used = {canonical(t) for r, _, title in inventory() for t in (title, r["title"])}
    ideas = []
    for _ in range(2):
        batch = generate_batch(model, query, context, count-len(ideas), [r["title"] for r in ideas])
        for row in batch:
            if accepted(row, used):
                ideas.append(dict(**{k: row[k].strip() for k in FIELDS}, status="proposed",
                                  evidence_kind="inferred", model=model, references=references,
                                  stop="七天內向 5 位預算決策者展示原型與明確價格，若 0 人願付費試點即暫停。未滿 5 人則不下結論。",
                                  stop_source="editorial",
                                  warning="參考資料僅提供靈感，市場需求及原創性未驗證。"))
        if len(ideas) == count:
            return ideas
    raise ValueError(f"Only {len(ideas)}/{count} valid proposals; reduce --top or retry")
