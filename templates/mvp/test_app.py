import json
import sqlite3
import threading
import unittest
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from app import serve


class Smoke(unittest.TestCase):
    def test_review(self):
        db = sqlite3.connect(":memory:", check_same_thread=False)
        self.addCleanup(db.close)
        server = serve(db, 0)
        self.addCleanup(server.server_close)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.shutdown)

        def call(path="cases", method="GET", **kw):
            req = Request(f"http://127.0.0.1:{server.server_port}/" + path,
                          json.dumps(kw).encode() if kw else None,
                          {"Content-Type": "application/json"}, method=method)
            with urlopen(req, timeout=4) as response:
                return json.load(response) if path else response.read()

        self.assertIn(b"<form>", call(""))
        call(method="POST", id="x", content="demo")
        with self.assertRaises(HTTPError) as err:
            call(method="POST", id="x", content="duplicate")
        self.assertEqual(err.exception.code, 409)
        self.assertFalse(call("export"))
        for value in (True, False):
            call(method="PATCH", id="x", approve=value)
            self.assertEqual(bool(call("export")), value)
