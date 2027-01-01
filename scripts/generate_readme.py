"""Render README.md from data/data.yaml + data/metadata.yaml. Offline and deterministic:
"today" is the newest fetched_at in the metadata, not the wall clock."""

from collections import Counter
from datetime import date
from pathlib import Path
from urllib.parse import quote

import yaml
from jinja2 import Environment, FileSystemLoader

from status import compute_status

ROOT = Path(__file__).resolve().parent.parent

# Section key -> (label in the history table, is it a tool rather than a model/dataset).
SECTIONS = {
    "completion": ("Completion", True),
    "editor-agent": ("Editor agent", True),
    "ide": ("IDE", True),
    "cli-agent": ("CLI agent", True),
    "autonomous": ("Autonomous", True),
    "chat": ("Chat", True),
    "runtime": ("Runtime", True),
    "other": ("Other", True),
    "models": ("Model", False),
    "datasets": ("Dataset", False),
}
INACTIVE = {"abandoned", "archived", "superseded"}


def snapshot_date(metadata: dict) -> date:
    fetched = [m["fetched_at"][:10] for m in metadata.values() if m.get("fetched_at")]
    return date.fromisoformat(max(fetched)) if fetched else date.today()


def enrich(section: str, entry: dict, meta: dict, as_of: date) -> dict:
    # No hand-written release date: fall back to the repo's creation date, marked "~".
    released = entry.get("released")
    since = released or (meta.get("created") or "")[:10]
    return {
        **entry,
        "category": SECTIONS[section][0],
        "stars": meta.get("stars"),
        "since": since,
        "since_label": ("" if released or not since else "~") + since[:7],
        "last_activity": (meta.get("pushed_at") or "")[:7],
        "status": compute_status(section, entry, meta, as_of),
    }


def build_context(data: dict, metadata: dict) -> dict:
    """Template variables: per-section active/inactive rows plus the full timeline."""
    as_of = snapshot_date(metadata)
    active: dict[str, list] = {}
    inactive: dict[str, list] = {}
    for section, (_, is_tool) in SECTIONS.items():
        rows = [
            enrich(section, e, metadata.get(e["link"]) or {}, as_of)
            for e in data.get(section, [])
        ]
        # ISO prefixes ("2025-07" vs "2025-07-14") compare correctly as strings; undated
        # rows go last and ties keep file order (sorted is stable).
        if is_tool:
            rows.sort(key=lambda r: r["stars"] or 0, reverse=True)
        else:
            rows.sort(key=lambda r: r.get("released") or "", reverse=True)
        key = section.replace("-", "_")
        active[key] = [r for r in rows if r["status"] not in INACTIVE]
        inactive[key] = [r for r in rows if r["status"] in INACTIVE]

    everything = [r for g in (active, inactive) for rows in g.values() for r in rows]
    tools = [
        r
        for section, (_, is_tool) in SECTIONS.items()
        if is_tool
        for g in (active, inactive)
        for r in g[section.replace("-", "_")]
    ]
    return {
        "as_of": as_of.isoformat(),
        "active": active,
        "inactive": inactive,
        "history": sorted(
            everything, key=lambda r: (not r["since"], r["since"], r["name"].lower())
        ),
        "n_tools": len(tools),
        "n_status": Counter(r["status"] for r in tools),
    }


def md_cell(value: object) -> str:
    """Escape pipes and newlines so a cell value cannot break a Markdown table."""
    if value is None:
        return ""
    text = str(value).replace("\r\n", " ").replace("\r", " ").replace("\n", " ")
    return text.replace("|", r"\|")


def md_link_text(value: object) -> str:
    """Escape Markdown table and link-label delimiters in a link's display text."""
    return md_cell(value).replace("[", r"\[").replace("]", r"\]")


def md_url(value: object) -> str:
    """Percent-encode characters that could break a Markdown link or table cell."""
    if value is None:
        return ""
    return quote(str(value), safe="A-Za-z0-9._~:/?#[]@!$&'*+,;=%-")


def render(data: dict, metadata: dict) -> str:
    env = Environment(
        loader=FileSystemLoader(ROOT),
        trim_blocks=True,
        lstrip_blocks=True,
        keep_trailing_newline=True,
    )
    env.filters["md_cell"] = md_cell
    env.filters["md_link_text"] = md_link_text
    env.filters["md_url"] = md_url
    return env.get_template("README.md.in").render(build_context(data, metadata))


def main() -> None:
    data = yaml.safe_load((ROOT / "data" / "data.yaml").read_text())
    metadata = yaml.safe_load((ROOT / "data" / "metadata.yaml").read_text()) or {}
    (ROOT / "README.md").write_text(render(data, metadata))
    print("README.md generated")


if __name__ == "__main__":
    main()
