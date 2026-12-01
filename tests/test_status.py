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


def test_archived_beats_superseded():
    assert st(entry={"superseded_by": "X"}, archived=True) == "archived"


def test_models_have_no_staleness_and_unknown_is_none():
    assert st("models", pushed_at="2020-01-01") is None
    assert st("models", archived=True, pushed_at="2020-01-01") == "archived"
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


class _DeadUpstreamSession(_RecordingSession):
    """Every link under github.com/dead/ 404s."""

    def get(self, url, headers=None, timeout=None):
        if "/repos/dead/" in url:
            self.calls.append((url, headers or {}))
            raise RuntimeError("404 Not Found")
        return super().get(url, headers, timeout)


def _write(tmp_path, data, meta):
    import yaml

    d, m = tmp_path / "data.yaml", tmp_path / "metadata.yaml"
    d.write_text(yaml.safe_dump(data))
    m.write_text(yaml.safe_dump(meta))
    return d, m


def test_refresh_does_not_count_failures_on_hand_set_status(tmp_path):
    from refresh import refresh

    gone = {"link": "https://github.com/dead/gone", "status": "abandoned"}
    d, m = _write(tmp_path, {"completion": [gone]}, {})
    assert refresh(d, m, _DeadUpstreamSession()) == 0
    gone.pop("status")
    d, m = _write(tmp_path, {"completion": [gone]}, {})
    assert refresh(d, m, _DeadUpstreamSession()) == 1


def test_refresh_missing_only_fetches_new_links(tmp_path):
    import yaml

    from refresh import refresh

    old = {"stars": 7, "fetched_at": "2026-01-01T00:00:00Z"}
    data = {
        "completion": [
            {"link": "https://github.com/owner/known"},
            {"link": "https://github.com/owner/new"},
        ]
    }
    d, m = _write(
        tmp_path,
        data,
        {"https://github.com/owner/known": old, "https://github.com/owner/removed": old},
    )
    s = _RecordingSession()
    assert refresh(d, m, s, missing_only=True) == 0
    assert {url for url, _ in s.calls} == {
        "https://api.github.com/repos/owner/new",
        "https://api.github.com/repos/owner/new/releases/latest",
    }
    meta = yaml.safe_load(m.read_text())
    assert meta["https://github.com/owner/known"] == old
    assert meta["https://github.com/owner/new"]["stars"] == 1
    # A partial fetch keeps the snapshot date, so it cannot age the other rows.
    assert meta["https://github.com/owner/new"]["fetched_at"] == old["fetched_at"]
    assert "https://github.com/owner/removed" not in meta


class _RateLimitedReleases(_RecordingSession):
    """Repo call succeeds, the optional releases call is rate limited."""

    def get(self, url, headers=None, timeout=None):
        if url.endswith("/releases/latest"):
            self.calls.append((url, headers or {}))
            r = _FakeResp({}, status=403)

            def boom():
                raise RuntimeError("403 rate limit")

            r.raise_for_status = boom
            return r
        return super().get(url, headers, timeout)


def test_releases_failure_keeps_repo_fields(tmp_path):
    from refresh import fetch

    out = fetch("https://github.com/owner/repo", _RateLimitedReleases())
    assert out["stars"] == 1 and "latest_release" not in out
    # A failed lookup keeps the last known release; a 404 (no releases) drops it.
    known = {"latest_release": {"tag": "v1", "date": "2025-01-01"}}
    out = fetch("https://github.com/owner/repo", _RateLimitedReleases(), known)
    assert out["latest_release"] == known["latest_release"]
    out = fetch("https://github.com/owner/repo", _RecordingSession(), known)
    assert "latest_release" not in out


def test_partial_full_refresh_keeps_snapshot_date(tmp_path):
    import yaml

    from refresh import refresh

    old = {"stars": 7, "pushed_at": "2026-11-30", "fetched_at": "2026-01-01T00:00:00Z"}
    data = {
        "completion": [
            {"link": "https://github.com/owner/ok"},
            {"link": "https://github.com/dead/failed"},
        ]
    }
    d, m = _write(tmp_path, data, {"https://github.com/dead/failed": old})
    assert refresh(d, m, _DeadUpstreamSession()) == 1
    meta = yaml.safe_load(m.read_text())
    # One link succeeded, one failed: the date must not advance past the snapshot.
    assert meta["https://github.com/owner/ok"]["fetched_at"] == "2026-01-01T00:00:00Z"
    assert meta["https://github.com/dead/failed"] == old


class _TimedOutReleases(_RecordingSession):
    """Repo call succeeds, the optional releases call times out."""

    def get(self, url, headers=None, timeout=None):
        if url.endswith("/releases/latest"):
            import requests

            raise requests.Timeout("read timed out")
        return super().get(url, headers, timeout)


def test_releases_timeout_keeps_repo_fields():
    from refresh import fetch

    known = {"latest_release": {"tag": "v1", "date": "2025-01-01"}}
    out = fetch("https://github.com/owner/repo", _TimedOutReleases(), known)
    assert out["stars"] == 1
    assert out["latest_release"] == known["latest_release"]
