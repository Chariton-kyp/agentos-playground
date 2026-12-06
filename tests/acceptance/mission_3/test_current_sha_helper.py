def test_current_sha_returns_env_value(monkeypatch):
    from playground.health import current_sha

    monkeypatch.setenv("GIT_SHA", "deadbeef42")
    assert current_sha() == "deadbeef42"


def test_current_sha_reads_env_each_call(monkeypatch):
    from playground.health import current_sha

    monkeypatch.setenv("GIT_SHA", "first111")
    assert current_sha() == "first111"
    monkeypatch.setenv("GIT_SHA", "second222")
    assert current_sha() == "second222"
    monkeypatch.delenv("GIT_SHA")
    assert current_sha() == "unknown"


def test_current_sha_unknown_when_unset(monkeypatch):
    from playground.health import current_sha

    monkeypatch.delenv("GIT_SHA", raising=False)
    result = current_sha()
    assert isinstance(result, str)
    assert result == "unknown"
