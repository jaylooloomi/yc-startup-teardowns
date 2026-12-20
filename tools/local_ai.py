"""Use installed local Ollama models only. No remote fallback or model downloads."""
from hashlib import sha256
import http.client
import json
import math
import os
from pathlib import Path
import tempfile


def request(endpoint, payload=None):
    conn = http.client.HTTPConnection("127.0.0.1", 11434, timeout=180)
    try:
        body = json.dumps(payload).encode() if payload is not None else None
        conn.request("POST" if body else "GET", "/api/" + endpoint, body,
                     {"Content-Type": "application/json"})
        response = conn.getresponse()
        if response.status != 200:
            raise ValueError(f"Ollama {endpoint}: HTTP {response.status}")
        return json.loads(response.read())
    except (OSError, http.client.HTTPException) as exc:
        raise ValueError("Start local Ollama on port 11434 and check model availability") from exc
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
    from discovery import catalog, retrieve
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
    from discovery import normalize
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
