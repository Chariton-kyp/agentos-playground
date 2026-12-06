import importlib
import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

import pytest

SHA = "holdoutsha0123456789abcdef"


def _fetch(path="/health"):
    import playground.health as health

    health = importlib.reload(health)
    server = ThreadingHTTPServer(("127.0.0.1", 0), health.HealthHandler)
    t = threading.Thread(target=server.serve_forever, daemon=True)
    t.start()
    try:
        url = "http://127.0.0.1:%d%s" % (server.server_address[1], path)
        try:
            with urllib.request.urlopen(url, timeout=10) as resp:
                return resp.status, resp.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            return e.code, e.read().decode("utf-8", "replace")
    finally:
        server.shutdown()
        server.server_close()
        t.join(timeout=10)


def test_health_with_git_sha_set(monkeypatch):
    monkeypatch.setenv("GIT_SHA", SHA)
    status, body = _fetch()
    assert status == 200
    assert SHA in body
    status2, body2 = _fetch()
    assert (status2, body2) == (status, body)


def test_health_with_git_sha_unset(monkeypatch):
    monkeypatch.delenv("GIT_SHA", raising=False)
    status, body = _fetch()
    assert status == 200
    assert "unknown" in body
    assert SHA not in body
    status2, body2 = _fetch()
    assert (status2, body2) == (status, body)


def test_health_body_differs_only_by_sha(monkeypatch):
    monkeypatch.setenv("GIT_SHA", SHA)
    _, body_set = _fetch()
    monkeypatch.delenv("GIT_SHA", raising=False)
    _, body_unset = _fetch()
    assert body_set.replace(SHA, "unknown") == body_unset
