"""Local synthetic-data demo. Run python app.py."""
import json
import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

ROOT = Path(__file__).parent


class Handler(BaseHTTPRequestHandler):
    def reply(self, data, content="application/json"):
        self.send_response(200)
        self.send_header("Content-Type", content + "; charset=utf-8")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(data.encode())

    def do_GET(self):
        if self.headers.get("Host") != f"127.0.0.1:{self.server.server_port}":
            return self.send_error(403)
        db = self.server.db
        if self.command == "GET":
            if self.path == "/":
                return self.reply((ROOT / "index.html").read_text("utf8"), "text/html")
            if self.path not in ("/cases", "/export"):
                return self.send_error(404)
        else:
            if self.path != "/cases":
                return self.send_error(404)
            if self.headers.get_content_type() != "application/json":
                return self.send_error(415)
            try:
                size = int(self.headers.get("Content-Length", "0"))
                if not 0 < size <= 65536:
                    return self.send_error(413)
                data = json.loads(self.rfile.read(size))
                key = "content" if self.command == "POST" else "approve"
                if not isinstance(data, dict) or set(data) != {"id", key}:
                    return self.send_error(400)
                for field, limit in [("id", 80), ("content", 4000)]:
                    if field in data:
                        v = data[field]
                        if not isinstance(v, str) or not v.strip() or len(v) > limit or "\0" in v:
                            return self.send_error(400)
                with db:
                    if key == "content":
                        db.execute("INSERT INTO cases(id,content) VALUES(:id,:content)", data)
                    elif type(data[key]) is not bool:
                        return self.send_error(400)
                    elif not db.execute("UPDATE cases SET approved_at=CASE WHEN :approve THEN CURRENT_TIMESTAMP END "
                                        "WHERE id=:id", data).rowcount:
                        return self.send_error(404)
            except sqlite3.IntegrityError:
                return self.send_error(409)
            except (ValueError, RecursionError):
                return self.send_error(400)
        table = "approved" if self.path == "/export" else "cases"
        self.reply(json.dumps([dict(r) for r in db.execute("SELECT * FROM " + table)]))

    do_POST = do_PATCH = do_GET


def serve(db, port):
    db.row_factory = sqlite3.Row
    db.executescript((ROOT / "schema.sql").read_text("utf8"))
    server = HTTPServer(("127.0.0.1", port), Handler)
    server.db = db
    return server


if __name__ == "__main__":
    with serve(sqlite3.connect(ROOT / "demo.sqlite"), 8765) as server:
        print("http://127.0.0.1:8765")
        server.serve_forever()
