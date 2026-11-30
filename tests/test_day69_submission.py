"""Day 69 tests: the submission package is complete and its documents point at things that exist."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"


def test_every_document_is_listed_in_the_index():
    index = (DOCS / "INDEX.md").read_text(encoding="utf-8")
    missing = [p.name for p in sorted(DOCS.glob("*.md")) if p.name != "INDEX.md" and f"`{p.name}`" not in index]
    assert not missing, missing


def test_every_file_the_readme_points_at_exists():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    paths = set(re.findall(r"`((?:docs|data|api|schemas)/[A-Za-z0-9_./-]+)`", readme)) | set(re.findall(r"`(run_[A-Za-z0-9_]+\.py)`", readme))
    missing = [p for p in sorted(paths) if "*" not in p and not (ROOT / p).exists()]
    assert not missing, missing


def test_the_readme_has_setup_and_run_instructions_for_windows_and_unix():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for needle in ("## Quick start", "## Run it", "Activate.ps1", "source venv/bin/activate", "pip install -r requirements.txt", "python -m pytest"):
        assert needle in readme, needle


def test_the_roadmap_and_portfolio_exist_and_state_their_limits():
    for name in ("day69_ai_roadmap.md", "day69_internship_portfolio.md"):
        text = (DOCS / name).read_text(encoding="utf-8")
        assert "## Honest limits" in text, name
    assert "## Decisions requested" in (DOCS / "day69_ai_roadmap.md").read_text(encoding="utf-8")


def test_the_portfolio_does_not_hide_the_open_problems():
    text = (DOCS / "day69_internship_portfolio.md").read_text(encoding="utf-8")
    assert "Four accuracy problems are still open" in text and "AI coding assistant" in text


def test_the_requirements_file_lists_what_the_code_imports():
    req = (ROOT / "requirements.txt").read_text(encoding="utf-8").lower()
    for pkg in ("scikit-learn", "pdfplumber", "python-docx", "jsonschema", "pyyaml", "pytest"):
        assert pkg in req, pkg
