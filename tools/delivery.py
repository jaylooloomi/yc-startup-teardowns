"""Generate an offline, single-operator review prototype contract."""
import json

DDL = """CREATE TABLE IF NOT EXISTS cases (
    id TEXT PRIMARY KEY NOT NULL CHECK(length(trim(id)) BETWEEN 1 AND 80),
    content TEXT NOT NULL CHECK(length(trim(content)) BETWEEN 1 AND 4000),
    approved_at TEXT
);
CREATE VIEW IF NOT EXISTS approved AS SELECT * FROM cases WHERE approved_at IS NOT NULL;
"""


def contract(b):
    fields = {k: dict(type="string", minLength=1, maxLength=n, description=d)
              for k, n, d in [("id", 80, "匿名案例編號"), ("content", 4000, b["input"])]}
    case = dict(type="object", required=[*fields, "approved_at"],
                properties=dict(fields, approved_at={"type": ["string", "null"]}))

    def media(schema):
        return {"application/json": {"schema": schema}}

    def operation(label, props=None):
        result = dict(description="OK", content=media(dict(type="array", items=case)))
        op = dict(summary=label, responses={"200": result})
        if props:
            schema = dict(type="object", properties=props, required=list(props), additionalProperties=False)
            op["requestBody"] = dict(required=True, content=media(schema))
            for code in ("400", "404", "409", "413"):
                op["responses"][code] = dict(description="Invalid, missing, duplicate or oversized input")
        return op

    review = dict(id=fields["id"], approve=dict(type="boolean"))
    return dict(openapi="3.1.0", info=dict(title=b["title"], version="0.1.0"),
                paths={"/cases": dict(get=operation("查詢"), post=operation("新增", fields),
                                      patch=operation("核准或撤銷", review)),
                       "/export": dict(get=operation(b["output"]))})


def bundle(b, path, doc):
    path.mkdir(parents=True, exist_ok=False)
    architecture = f"""# {b['title']} 本機單人原型

瀏覽器 → Python HTTP /cases → SQLite cases → approved 檢視表 → /export JSON。
輸入為{b['input']}。以 id 防止重複寫入。人工核准時記錄 UTC 時間，撤銷時清空。
產品目標為{b['output']}。領域邏輯仍需實作與驗收。

限制為{b['constraint']}。僅供本機合成資料，無登入、加密或外部串接。
"""
    for name, body in {"PRD.md": doc, "architecture.md": architecture, "schema.sql": DDL,
                       "openapi.json": json.dumps(contract(b), ensure_ascii=False, indent=2)}.items():
        (path / name).write_text(body, encoding="utf8")
