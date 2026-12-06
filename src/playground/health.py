"""Minimal stdlib health-check HTTP endpoint."""
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer, ThreadingHTTPServer


def current_sha() -> str:
    return os.environ.get("GIT_SHA", "unknown")


class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.split("?", 1)[0] == "/health":
            body = json.dumps(
                {"status": "ok", "sha": current_sha()}
            ).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
        else:
            body = b'{"error": "not found"}'
            self.send_response(404)
            self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        pass


def make_server(host: str = "127.0.0.1", port: int = 0) -> HTTPServer:
    return ThreadingHTTPServer((host, port), HealthHandler)
