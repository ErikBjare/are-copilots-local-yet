import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from generate_readme import SECTIONS, build_context, render  # noqa: E402

META = {
    "https://x.test/live": {"stars": 5, "pushed_at": "2026-10-30", "created": "2024-01-02"},
    "https://x.test/hot": {"stars": 50, "pushed_at": "2026-10-30"},
    "https://x.test/slow": {"stars": 9, "pushed_at": "2026-05-01"},
    "https://x.test/dead": {"stars": 99, "pushed_at": "2023-01-01"},
    "https://x.test/any": {"fetched_at": "2026-11-01T00:00:00Z"},
}


def entry(name, **kw):
    return {"name": name, "link": f"https://x.test/{name}", **kw}


DATA = {
    "completion": [
        entry("live"),
        entry("hot", released="2025-02-03"),
        entry("slow", released="2023-05"),
        entry("dead", released="2022"),
        entry("gone", status="abandoned", status_note="404"),
    ],
    "models": [
        entry("old", released="2023-05", superseded_by="new"),
        entry("new", released="2024-02"),
    ],
}


def real():
    data = yaml.safe_load((ROOT / "data" / "data.yaml").read_text())
    meta = yaml.safe_load((ROOT / "data" / "metadata.yaml").read_text())
    return data, meta


def names(rows):
    return [r["name"] for r in rows]


def test_active_by_default_sorted_by_stars():
    ctx = build_context(DATA, META)
    assert names(ctx["active"]["completion"]) == ["hot", "slow", "live"]
    assert names(ctx["inactive"]["completion"]) == ["dead", "gone"]
    assert names(ctx["active"]["models"]) == ["new"]
    assert names(ctx["inactive"]["models"]) == ["old"]
    # Models are not tools and don't count in the summary.
    assert ctx["n_tools"] == 5
    assert ctx["n_status"]["abandoned"] == 2


def test_history_has_every_entry_oldest_first_undated_last():
    ctx = build_context(DATA, META)
    assert names(ctx["history"]) == ["dead", "old", "slow", "live", "new", "hot", "gone"]
    # A date taken from the repository instead of a release is marked as such.
    assert [r["since_label"] for r in ctx["history"]][3] == "~2024-01"


def test_status_note_explains_inactive_rows():
    assert "| 404 |" in render(DATA, META)


def test_status_context_survives_every_table():
    data = {
        "completion": [
            entry("live", notes="Completion tool", status_note="Moved to a new repo"),
            entry("dead", status_note="Warning: compromised releases"),
            entry("retired", superseded_by="live"),
        ],
        "models": [
            entry("new", notes="Local model", status_note="New model location"),
            entry("old", superseded_by="new"),
        ],
        "datasets": [entry("older", superseded_by="new")],
    }
    main, history = render(data, META).split("\n## 📜 History\n")
    for name, note in [
        ("live", "Completion tool — Moved to a new repo"),
        ("new", "Local model — New model location"),
    ]:
        row = next(line for line in main.splitlines() if f"[{name}]" in line)
        assert note in row
    for name, successor in [("retired", "live"), ("old", "new"), ("older", "new")]:
        row = next(line for line in main.splitlines() if f"[{name}]" in line)
        assert f"superseded by {successor}" in row
    for name, note in [
        ("live", "Moved to a new repo"),
        ("dead", "Warning: compromised releases"),
        ("new", "New model location"),
    ]:
        row = next(line for line in history.splitlines() if f"[{name}]" in line)
        assert note in row


def test_real_readme_structure():
    data, meta = real()
    assert set(data) <= set(SECTIONS)
    md = render(data, meta)
    assert md == render(data, meta)
    main, history = md.split("\n## 📜 History\n")
    folded = "".join(re.findall(r"<details>.*?</details>", main, re.S))
    shown = re.sub(r"<details>.*?</details>", "", main, flags=re.S)
    ctx = build_context(data, meta)
    for key in ctx["active"]:
        for r in ctx["active"][key]:
            assert f"| [{r['name']}]({r['link']})" in shown
        for r in ctx["inactive"][key]:
            assert f"| [{r['name']}]({r['link']})" in folded
            assert f"| [{r['name']}]({r['link']})" not in shown
    for rows in data.values():
        for e in rows:
            assert f"| [{e['name']}]({e['link']})" in history
    # An unclosed fence once swallowed the rest of the page.
    assert md.count("```") % 2 == 0
    # Every table row has as many cells as its header.
    for table in re.findall(r"(?:^\|.*\n)+", md, re.M):
        assert len({row.count("|") for row in table.splitlines()}) == 1, table[:200]


def test_toc_anchors_resolve():
    data, meta = real()
    md = render(data, meta)
    headings = re.findall(r"^## (.+)$", md, re.M)
    # GitHub keeps U+FE0F in the anchor, so "## 🖥️ IDEs" is not reachable as #-ides.
    assert not [h for h in headings if "️" in h]
    anchors = {
        re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-") for h in headings
    }
    links = set(re.findall(r"\]\(#([^)]+)\)", md))
    assert links <= anchors, links - anchors


def test_render_escapes_table_and_link_injection_defense_in_depth():
    data = {
        "models": [
            {
                "name": "Evil | 1\n| [Phish](https://evil.example)",
                "link": "https://example.com/tool)|injected\nrow",
                "size": "7B | fake\nrow",
                "languages": "Python\n| Rust",
                "notes": "Note | cell\nbreak",
                "status_note": "Status | cell\nbreak",
            }
        ]
    }
    md = render(data, META)
    assert "\n| [Phish](https://evil.example)" not in md
    for table in re.findall(r"(?:^\|.*\n)+", md, re.M):
        rows = table.splitlines()
        # Count unescaped pipes per row; every row must match the table header.
        unescaped = {len(re.findall(r"(?<!\\)\|", row)) for row in rows}
        assert len(unescaped) == 1, table[:300]
