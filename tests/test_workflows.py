"""Run the PR-check shell steps against a delayed, shallow merge checkout."""

import os
import subprocess
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def git(checkout, *args):
    return subprocess.check_output(
        ["git", "-C", str(checkout), *args], text=True
    ).strip()


def test_readme_writers_preserve_pending_runs():
    for name in ("build", "refresh"):
        workflow = yaml.safe_load(
            (ROOT / ".github" / "workflows" / f"{name}.yml").read_text()
        )
        assert workflow["concurrency"] == {"group": "readme-push", "queue": "max"}


def test_delayed_pr_uses_tested_base(tmp_path):
    workflow = yaml.safe_load((ROOT / ".github/workflows/test.yml").read_text())
    steps = workflow["jobs"]["check"]["steps"]
    source = tmp_path / "source"
    subprocess.run(["git", "clone", "--quiet", str(ROOT), str(source)], check=True)
    git(source, "config", "user.name", "Bob")
    git(source, "config", "user.email", "bob@superuserlabs.org")
    git(source, "config", "commit.gpgsign", "false")
    git(source, "config", "merge.gpgsign", "false")
    git(source, "checkout", "-B", "base-tip")
    git(source, "checkout", "-b", "data-edit")
    data_path = source / "data/data.yaml"
    data = yaml.safe_load(data_path.read_text())
    data["completion"][0]["notes"] = "PR-only-note"
    data_path.write_text(yaml.safe_dump(data))
    git(source, "add", "data/data.yaml")
    git(source, "commit", "-qm", "Data-only PR")
    git(source, "checkout", "base-tip")
    git(source, "merge", "--no-ff", "data-edit", "-m", "Test merge")
    git(source, "branch", "tested-merge")
    # The event's merge ref stays fixed while master receives another commit.
    readme = source / "README.md"
    readme.write_text(readme.read_text() + "\nUNRELATED-NEW-MASTER-ROW\n")
    git(source, "add", "README.md")
    git(source, "commit", "-qm", "Newer master change")
    checkout = tmp_path / "checkout"
    depth = steps[0].get("with", {}).get("fetch-depth", 1)
    subprocess.run(
        [
            "git",
            "clone",
            "--quiet",
            f"--depth={depth}",
            "--branch",
            "tested-merge",
            source.as_uri(),
            str(checkout),
        ],
        check=True,
    )
    assert git(checkout, "rev-parse", "--is-shallow-repository") == "true"
    summary = tmp_path / "summary.md"
    env = {**os.environ, "BASE_REF": "base-tip", "GITHUB_STEP_SUMMARY": str(summary)}
    for name in ("README edits match the render", "Summarize for review"):
        script = next(step["run"] for step in steps if step.get("name") == name)
        script = script.replace("/tmp/base", str(tmp_path / "base"))
        result = subprocess.run(
            ["bash", "-eo", "pipefail", "-c", script],
            cwd=checkout,
            env=env,
            text=True,
            capture_output=True,
        )
        assert result.returncode == 0, result.stdout + result.stderr
        if name == "README edits match the render":
            assert "README.md not edited by this PR" in result.stdout
    rendered = summary.read_text()
    assert "data-only: yes" in rendered
    assert "+" in rendered and "PR-only-note" in rendered
    assert "UNRELATED-NEW-MASTER-ROW" not in rendered
