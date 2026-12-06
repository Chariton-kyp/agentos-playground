import json
import threading
import urllib.error
import urllib.request

import pytest

from playground.health import make_server


@pytest.fixture
def base():
    server = make_server()
    t = threading.Thread(target=server.serve_forever, daemon=True)
    t.start()
    yield f"http://127.0.0.1:{server.server_address[1]}"
    server.shutdown()
    server.server_close()


def test_health_with_sha(base, monkeypatch):
    monkeypatch.setenv("GIT_SHA", "abc123")
    with urllib.request.urlopen(base + "/health") as r:
        assert r.status == 200
        assert r.headers["Content-Type"].startswith("application/json")
        assert json.load(r) == {"status": "ok", "sha": "abc123"}


def test_health_unknown_and_dynamic(base, monkeypatch):
    monkeypatch.delenv("GIT_SHA", raising=False)
    with urllib.request.urlopen(base + "/health") as r:
        assert json.load(r) == {"status": "ok", "sha": "unknown"}
    monkeypatch.setenv("GIT_SHA", "new")
    with urllib.request.urlopen(base + "/health") as r:
        assert json.load(r)["sha"] == "new"


def test_other_path_404(base):
    with pytest.raises(urllib.error.HTTPError) as e:
        urllib.request.urlopen(base + "/nope")
    assert e.value.code == 404


def test_current_sha_set(monkeypatch):
    from playground.health import current_sha

    monkeypatch.setenv("GIT_SHA", "abc123")
    assert current_sha() == "abc123"


def test_current_sha_unset(monkeypatch):
    from playground.health import current_sha

    monkeypatch.delenv("GIT_SHA", raising=False)
    assert current_sha() == "unknown"
