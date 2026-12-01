"""Day 70 tests: the live demo prints the whole journey for any candidate, and the handover package is complete."""
from __future__ import annotations

import io
from pathlib import Path

import pytest

import run_day70_live_demo as demo

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"


def _run(*args):
    buf = io.StringIO()
    code = demo.main(list(args), out=buf)
    return code, buf.getvalue()


def test_the_default_demo_walks_resume_ats_screening_interview_decision():
    code, text = _run()
    assert code == 0
    for word in ("ATS", "SCREENING", "HR INTERVIEW", "DECISION", "RECOMMENDATION: selected"):
        assert word in text, word
    assert "matches" in text and "Nothing is rejected automatically" in text


def test_a_technical_candidate_also_shows_the_technical_and_machine_rounds():
    code, text = _run("DC-09")
    assert code == 0 and "TECHNICAL INTERVIEW" in text and "MACHINE TEST" in text and "integrity medium" in text


def test_the_demo_gives_the_same_output_every_time():
    assert _run("DC-13") == _run("DC-13")


def test_an_unknown_candidate_is_refused_with_a_hint():
    code, text = _run("DC-99")
    assert code == 2 and "--list" in text


def test_the_list_names_all_thirty_candidates():
    code, text = _run("--list")
    assert code == 0 and text.count("DC-") == 30


def test_no_reason_in_the_demo_ends_mid_word():
    for cid in ("DC-01", "DC-09", "DC-30"):
        for line in _run(cid)[1].splitlines():
            if line.strip().startswith(("Reason:", "Note:")):
                assert line.rstrip().endswith("."), (cid, line[-50:])


@pytest.mark.parametrize("name", ["day70_final_report.md", "day70_knowledge_transfer_guide.md", "day70_final_submission_index.md"])
def test_the_handover_documents_exist_and_state_their_limits(name):
    assert "## Honest limits" in (DOCS / name).read_text(encoding="utf-8")


def test_every_file_the_submission_index_names_exists():
    import re
    text = (DOCS / "day70_final_submission_index.md").read_text(encoding="utf-8")
    paths = set(re.findall(r"`((?:docs|tests|data|api|schemas)/[A-Za-z0-9_./-]+|run_[A-Za-z0-9_]+\.py|README\.md)`", text))
    assert paths, "the index names no files"
    missing = [p for p in sorted(paths) if "*" not in p and not (ROOT / p).exists()]
    assert not missing, missing
