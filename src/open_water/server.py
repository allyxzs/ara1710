import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from .core import PORT, demo_course, plan
from .web import PAGE


class Handler(BaseHTTPRequestHandler):
    def _json(self, code, obj):
        body = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara1710", "porta": PORT})
        elif self.path == "/api/demo":
            self._json(200, plan(demo_course()))
        elif self.path in ("/", "/index.html"):
            body = PAGE.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self._json(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/api/plan":
            self._json(404, {"error": "not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length) or b"{}")
            self._json(200, plan(data))
        except Exception as e:  # validation errors -> 400 with message
            self._json(400, {"error": str(e)})

    def log_message(self, *a):
        pass


def make_server(port=PORT):
    return HTTPServer(("127.0.0.1", port), Handler)


def serve():
    print(f"ARA 1710 Open Water Swim Planner at http://127.0.0.1:{PORT}")
    make_server().serve_forever()
