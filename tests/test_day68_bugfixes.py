"""Day 68 tests: the bugs fixed (headingless resumes, non-answers) and the final validation."""
from __future__ import annotations

import json
from datetime import date
from pathlib import Path

import pytest

from parsers.answer_intent_engine import is_non_answer
from parsers.experience_parser import compute_total_experience, parse_experience, reference_date
from screening_ai.service import ScreeningService

ROOT = Path(__file__).resolve().parent.parent


def _years(text: str) -> float:
    with reference_date(date(2026, 11, 1)):
        return compute_total_experience(parse_experience(text)).total_years


# ------------------------------------------------------------------------------------------------------ ACC-04: resume written in sentences
def test_a_resume_written_in_sentences_keeps_its_years():
    text = ("Java Developer at Sapphire Systems from Oct 2024 to now. Built Spring Boot services.\n"
            "Junior Java Developer at Sapphire Systems from Apr 2023 to Sep 2024. Fixed defects and wrote unit tests.")
    assert 3.4 <= _years(text) <= 3.9


def test_the_sentence_form_reads_title_company_dates_and_the_description():
    entries = parse_experience("Data Analyst at Acme Corp from Jan 2022 to Dec 2023. Built dashboards in Power BI.")
    assert len(entries) == 1
    e = entries[0]
    assert (e.title, e.company, e.start_year, e.end_year, e.is_current) == ("Data Analyst", "Acme Corp", 2022, 2023, False)
    assert "dashboards" in e.description


def test_the_old_title_company_dates_format_still_works():
    assert _years("Software Engineer, Infosys (Jan 2020 - Dec 2022)") == pytest.approx(3.0, abs=0.1)


def test_text_that_only_mentions_a_company_is_not_an_experience_entry():
    assert parse_experience("I would love to work at Google. I studied from 2018 to 2021.") == []


def test_the_two_headingless_demo_resumes_no_longer_score_as_zero():
    rows = {r["id"]: r for r in json.loads((ROOT / "data/demo_dataset/simulated/ats_results.json").read_text(encoding="utf-8"))}
    for cid in ("DC-13", "DC-25"):
        assert rows[cid]["years_parsed"] > 2.5 and rows[cid]["overall_score"] > 25, cid


def test_skills_listed_in_a_sentence_still_count_when_there_is_no_skills_section():
    from ats_engine.service import ATSService
    jd = "Job Title: Java Developer\nRequired Skills: Java, Spring Boot, MySQL"
    cv = "Name: A B\n3 years as a Java developer. Technologies I work with: Java, Spring Boot, MySQL."
    r = ATSService().run({"resume_text": cv, "job_description": jd})
    skill = [c for c in r["components"] if c["name"] == "skill_match"][0]
    assert skill["score"] > 50


# ------------------------------------------------------------------------------------------------------ ACC-02: non-answers
@pytest.mark.parametrize("text", ["asdf qwer zxcv", "I do not know.", "I don't know", "no idea", "qwerty", "", "   "])
def test_these_replies_are_not_answers(text):
    assert is_non_answer(text) is True


@pytest.mark.parametrize("text", ["Java, Spring Boot", "Pune", "I worked on React and Node.", "Two years", "I am a developer", "30 days"])
def test_short_real_answers_are_kept(text):
    assert is_non_answer(text) is False


def test_a_call_of_keyboard_mashing_no_longer_scores_like_a_real_call():
    bad = ScreeningService().run({"candidate_id": "C", "turns": [{"text": "asdf qwer zxcv", "confidence": 0.9}] * 7})
    good = ScreeningService().run({"candidate_id": "C", "turns": [{"text": "I am Asha, a developer from Kochi.", "confidence": 0.9}]})
    # one real answer is an incomplete call, so it is low too; the point is that seven mashed turns do not beat it (they used to score 56.4)
    assert bad["screening_score"] is None or bad["screening_score"] < 40
    assert bad["screening_score"] is None or bad["screening_score"] <= good["screening_score"]


# ------------------------------------------------------------------------------------------------------ final validation
def test_the_committed_validation_passed_every_check():
    data = json.loads((ROOT / "data" / "review" / "day68_validation.json").read_text(encoding="utf-8"))
    assert data["checks"] and all(c["passed"] for c in data["checks"]), [c["id"] for c in data["checks"] if not c["passed"]]
