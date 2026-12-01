import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from refresh import merge  # noqa: E402
from status import compute_status  # noqa: E402

AS_OF = date(2026, 11, 1)


def st(section="completion", entry=None, **meta):
    return compute_status(section, entry or {}, meta, AS_OF)


def test_archived_beats_recent_push():
    assert st(archived=True, pushed_at="2026-10-30") == "archived"


def test_age_thresholds():
    assert st(pushed_at="2026-09-01") == "active"
    assert st(pushed_at="2026-05-01") == "maintained-slowly"
    assert st(pushed_at="2025-10-01") == "abandoned"


def test_superseded_and_override():
    assert st(entry={"superseded_by": "X"}, pushed_at="2026-10-30") == "superseded"
    assert st(entry={"status": "archived"}, pushed_at="2026-10-30") == "archived"


def test_models_have_no_staleness_and_unknown_is_none():
    assert st("models", pushed_at="2020-01-01") is None
    assert compute_status("completion", {}, None, AS_OF) is None


def test_merge_keeps_fetched_at_when_unchanged():
    old = {"stars": 5, "fetched_at": "2026-01-01T00:00:00Z"}
    assert merge(old, {"stars": 5}, "2026-02-01T00:00:00Z") is old
    assert (
        merge(old, {"stars": 6}, "2026-02-01T00:00:00Z")["fetched_at"]
        == "2026-02-01T00:00:00Z"
    )


class _FakeResp:
    def __init__(self, j, status=200):
        self._j, self.status_code = j, status

    def json(self):
        return self._j

    def raise_for_status(self):
        pass


class _RecordingSession:
    def __init__(self):
        self.calls = []

    def get(self, url, headers=None, timeout=None):
        self.calls.append((url, headers or {}))
        if "huggingface.co" in url:
            return _FakeResp({"likes": 0})
        if url.endswith("/releases/latest"):
            return _FakeResp({}, status=404)
        return _FakeResp(
            {
                "stargazers_count": 1,
                "created_at": "2024-01-01T00:00:00Z",
                "pushed_at": "2024-02-01T00:00:00Z",
                "archived": False,
            }
        )


def test_github_token_only_sent_to_github(monkeypatch):
    from refresh import fetch

    monkeypatch.setenv("GITHUB_TOKEN", "secret")
    s = _RecordingSession()
    fetch("https://huggingface.co/bigcode/starcoder2-15b", s)
    fetch("https://github.com/owner/repo", s)
    for url, headers in s.calls:
        has_token = headers.get("Authorization") == "Bearer secret"
        assert has_token == url.startswith("https://api.github.com/"), url
