# Day 70 – Knowledge Transfer Guide

Zecpath – AI Job Portal | For the person who takes over the AI layer

## Objective

Let a new developer understand, run, explain and safely change the system after a one-hour read, and prepare for the evaluation discussion.

**Headline:** the system is a rule-based, stateless Python layer that scores each hiring round and combines them into a recommendation for a person. It contains no trained models. It is stable and tested (2,139 tests pass), but four accuracy problems are open, so it is not yet safe for real candidates.

## Decisions requested

| # | Decision | Why now |
|---|---|---|
| D1 | Who owns the open accuracy items (ACC-01, ACC-03, ACC-05, ENG-02)? | The intern's work ends on 30 November; nobody owns them after that. |
| D2 | Who supplies real recruiter ratings for calibration? | Weights are reasoned defaults, not calibrated. |

## 1. The system in one paragraph

A backend sends a request (a resume, a screening transcript, interview answers, machine-test results). The AI layer returns scores with reasons. Each round has its own service. The decision service combines the rounds into a Hiring Fit Score and a recommendation (`selected`, `hold_review` or `rejected`). The layer keeps nothing between requests and never touches a database.

## 2. Architecture

- **Backend (not in this repository):** stores data, calls the AI, saves results.
- **Contract (`api/`, `schemas/`):** 24 schemas, 9 operations, 19 error codes. Both sides follow it.
- **AI layer (this repository):** four services (`ats_engine/service.py`, `screening_ai/service.py`, `interview_ai/service.py`, `scoring/service.py`) on a shared base class in `utils/base_service.py`. They call engines in `parsers/`, which hold the real logic.

Diagrams: `docs/diagrams/day62_architecture.png`, `day62_request_lifecycle.png`, `day62_candidate_workflow.png` and `day62_scoring_flow.png`.

## 3. The AI models, honestly

| Part | What it uses | Trained? |
|---|---|---|
| Resume reading | Text extraction from DOCX and PDF, rules for sections, dates and skills | No |
| ATS skill match | A skill dictionary and set matching | No |
| ATS semantic match | TF-IDF cosine similarity (scikit-learn), fitted on the resume and job description of the request | No (a word-count measure, not a neural model) |
| Experience, education | Rules and date arithmetic | No |
| Screening answers | Rule-based intent and number extraction, four scores per answer | No |
| HR and technical scoring | Rule-based scoring of text features, per answer | No |
| Machine test | Static analysis with Python's `ast` module; it never runs candidate code | No |
| Integrity | Rules on browser events (tab switches and similar) | No |
| Decision | Weighted sums and rules | No |

The layer calls no external AI service. If someone says "the AI model", the accurate answer is: a set of explainable rules and one text-similarity measure.

## 4. Scoring logic

**ATS score** = four parts, each 0 to 100: skill match, experience, semantic, education. Weights by role: tech 35 / 30 / 20 / 15, business 25 / 35 / 25 / 15, creative 25 / 25 / 30 / 20, default 30 / 30 / 20 / 20. A missing part is marked unavailable and its weight goes to the others; it is never a silent zero. Personal fields are masked before scoring.

**Hiring Fit Score** combines the rounds, by role:

| Round | Technical role | Non-technical role |
|---|---|---|
| ATS | 10 % | 25 % |
| Screening | 10 % | 15 % |
| HR interview | 20 % | 60 % |
| Technical interview | 30 % | 0 % |
| Machine test | 30 % | 0 % |

**Recommendation:** at or above 70 is `selected`, at or above 50 is `hold_review`, otherwise `rejected`. Then rules only ever move the result toward human review: missing evidence, a skill round below 40, an integrity tag of medium or high, a borderline score, rounds that disagree by 35 points or more, or low confidence all block `selected`. Any rejection always needs a named person. Full detail: `docs/day62_zecpath_ai_technical_handbook.md`, section 5.

## 5. Code walkthrough: read in this order

| Stop | File | What to look for | Its test |
|---|---|---|---|
| 1 | `utils/base_service.py` and `ats_engine/service.py` | How every service validates input and builds the response envelope | `tests/test_service_contracts.py` |
| 2 | `parsers/resume_extractor.py` | How DOCX and PDF become clean text and sections | `tests/test_resume_extractor.py` |
| 3 | `parsers/skill_extractor.py`, `parsers/experience_parser.py` | Skills and job entries (see the Day 68 sentence-form fix) | their test files |
| 4 | `parsers/ats_scoring_engine.py` | The four components, weights and zones | `tests/test_ats_scoring_engine.py` |
| 5 | `parsers/screening_pipeline.py`, `parsers/answer_intent_engine.py` | A call turn by turn, and non-answers | `tests/test_answer_intent_engine.py` |
| 6 | `parsers/hr_interview_scoring_engine.py`, `parsers/technical_skill_scoring_engine.py` | Per-answer scoring and weights | their test files |
| 7 | `parsers/machine_test_evaluation_engine.py`, `parsers/integrity_detection_engine.py` | Static analysis and event rules | their test files |
| 8 | `parsers/unified_scoring_engine.py`, `parsers/cross_round_aggregation_engine.py` | Weights by role and the fresher adjustment | their test files |
| 9 | `parsers/final_recommendation_engine.py` | Rules R1 to R7 and confidence | its test file |
| 10 | `parsers/hiring_report_generator.py` | How the recruiter report is written | its test file |

Every module has a test file in `tests/` with the same name.

## 6. Run the system

Setup is in `README.md`. For the live demo, run `python run_day70_live_demo.py`. It walks one candidate from resume to decision and prints what each step does. Good candidates to show:

- **DC-17** (default): a clean selected case, Resume, ATS, Screening, HR interview, Decision.
- **DC-09:** strong scores, but repeated tab switching, so the integrity rule holds it for review.
- **DC-13:** a good developer whose resume has no headings; fixed on Day 68.
- **DC-01:** a strong developer held for review because the rounds disagree. This is the open ATS-scale problem (ACC-05).

Other commands: `python run_day68_validation.py` (eight system checks) and `python -m pytest tests/ -q`.

## 7. How to change something safely

Change one weight or rule in the engine file. Run that module's tests, then the full suite. If the handbook test fails, run `python run_day62_handbook.py`. If the review evidence test fails, run `python run_day64_internal_review.py` and read what moved before accepting it. If a number differs only in its last digit between Python versions, that is rounding, not a bug. Never commit real candidate data: use `data/private/`, which is ignored.

## 8. Known problems

| Id | Problem |
|---|---|
| ACC-01 | Wrapped lines of the Skills section in a PDF are dropped |
| ACC-03 | Off-topic HR answers still score about 75 |
| ACC-05 | The raw ATS scale makes the "rounds disagree" rule fire for most candidates |
| ENG-02 | Engine code reads today's date in nine places |
| ACC-04 (part) | Education written as a sentence is still not read |

The full ranked list is `docs/day64_improvement_list.md`; the plan is `docs/day69_ai_roadmap.md`.

## 9. Questions to expect in the evaluation discussion

**What did you build?** The AI layer: services that score each hiring round and combine them into an explainable recommendation.

**Is it AI?** It is rule-based AI with one text-similarity measure. There are no trained models.

**How do you know it works?** 2,139 automated tests, a 30-candidate demo, eight system checks, and tests on two Python versions in CI. That shows it is consistent, not that it is accurate on real people.

**What is the biggest weakness?** Accuracy is unproven on real data, and four known accuracy problems are open.

**What did you learn?** Fixing one bug can expose another (Day 68), tests can pass on one Python version and fail on another (Day 69), and data a test needs must be committed or CI cannot see it.

**Did you use AI tools?** Yes, Claude Code as a coding assistant. You ran the code, read the results and can explain the design.

**What would you do next?** Fix the open problems, then run a pilot with recruiters.

## Honest limits

- This guide was written from the repository and the earlier documents by one intern; no second developer has followed it yet.
- A new reader should try the code walkthrough and report where it is unclear.
- Test and score numbers are from the last run on the intern's machine and on GitHub's runners.
- The handbook (`docs/day62_zecpath_ai_technical_handbook.md`) is the detailed reference; this guide is a shorter route into it.

## Files

- `README.md`, `docs/INDEX.md`, `docs/day62_zecpath_ai_technical_handbook.md`, `docs/day69_ai_roadmap.md`, `run_day70_live_demo.py`
