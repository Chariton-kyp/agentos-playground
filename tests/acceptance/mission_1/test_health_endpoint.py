import http.client
import json
import threading

import pytest


@pytest.fixture
def server():
    from playground.health import make_server

    srv = make_server("127.0.0.1", 0)
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    try:
        yield srv
    finally:
        srv.shutdown()
        srv.server_close()
        t.join(timeout=5)


def _get(srv, path):
    port = srv.server_address[1]
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
    try:
        conn.request("GET", path)
        resp = conn.getresponse()
        body = resp.read()
        return resp.status, resp.getheader("Content-Type") or "", body
    finally:
        conn.close()


def test_health_returns_200(server, monkeypatch):
    monkeypatch.delenv("GIT_SHA", raising=False)
    status, _, _ = _get(server, "/health")
    assert status == 200


def test_health_content_type_json(server, monkeypatch):
    monkeypatch.setenv("GIT_SHA", "abc123")
    _, ctype, _ = _get(server, "/health")
    assert ctype.lower().startswith("application/json")


def test_health_body_with_git_sha(server, monkeypatch):
    monkeypatch.setenv("GIT_SHA", "abc123")
    status, _, body = _get(server, "/health")
    assert status == 200
    assert json.loads(body.decode("utf-8")) == {"status": "ok", "sha": "abc123"}


def test_health_body_without_git_sha(server, monkeypatch):
    monkeypatch.delenv("GIT_SHA", raising=False)
    status, _, body = _get(server, "/health")
    assert status == 200
    assert json.loads(body.decode("utf-8")) == {"status": "ok", "sha": "unknown"}


def test_git_sha_read_per_request(monkeypatch):
    monkeypatch.setenv("GIT_SHA", "first111")
    from playground.health import make_server

    srv = make_server("127.0.0.1", 0)
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    try:
        _, _, body1 = _get(srv, "/health")
        assert json.loads(body1.decode("utf-8")) == {"status": "ok", "sha": "first111"}
        monkeypatch.setenv("GIT_SHA", "second222")
        _, _, body2 = _get(srv, "/health")
        assert json.loads(body2.decode("utf-8")) == {"status": "ok", "sha": "second222"}
        monkeypatch.delenv("GIT_SHA", raising=False)
        _, _, body3 = _get(srv, "/health")
        assert json.loads(body3.decode("utf-8")) == {"status": "ok", "sha": "unknown"}
    finally:
        srv.shutdown()
        srv.server_close()
        t.join(timeout=5)


def test_other_path_returns_404(server):
    status, _, _ = _get(server, "/nope")
    assert status == 404


def test_other_paths_return_404_variants(server):
    for path in ("/", "/healthz", "/health/extra"):
        status, _, _ = _get(server, path)
        assert status == 404, path


def test_handler_class_exposed():
    import http.server

    from playground.health import HealthHandler

    assert issubclass(HealthHandler, http.server.BaseHTTPRequestHandler)
