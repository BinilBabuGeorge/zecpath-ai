# Zecpath AI System

The AI layer of the Zecpath AI-powered job portal: it scores resumes (ATS), screening calls, HR and technical interviews and
machine tests, combines the rounds into one hiring fit score, and writes a recruiter report. It **recommends; a person decides**.
It is a stateless Python layer: a backend sends a request, gets a result, and the AI layer keeps nothing.

Built during a Python / AI internship (August to November 2026). See `docs/INDEX.md` for every document.

## Status (Day 69)

| | |
|---|---|
| Modules | 82 Python modules in `parsers/`, `ats_engine/`, `screening_ai/`, `interview_ai/`, `scoring/` and `utils/` |
| Tests | 2,139 pass, 6 skipped (`python -m pytest tests/`) |
| Demo | 30 synthetic candidates, 6 jobs, run through every round (`python run_day63_demo_dataset.py`) |
| API contract | 24 schemas, 9 operations, 19 error codes (`api/`, `schemas/`, `docs/day59_ai_integration_document.md`) |
| Final validation | 8 of 8 checks pass (`python run_day68_validation.py`) |

**What it is not.** It is stable and tested, not production-ready. Four accuracy problems are still open (ACC-01 wrapped PDF lines,
ACC-03 off-topic HR answers, ACC-05 the ATS scale default, ENG-02 engine code that reads today's date). There are no trained models. Speech,
video, telephony, login and a database are not part of this project. The demo data is synthetic, so no accuracy claim holds for real
candidates. The full list is in `docs/day64_improvement_list.md`.

## Quick start

You need Python 3.11 or 3.12 and Git.

**Windows (PowerShell)**

```powershell
git clone https://github.com/BinilBabuGeorge/zecpath-ai.git
cd zecpath-ai
python -m venv venv
(Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned); & .\venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
```

**macOS / Linux**

```bash
git clone https://github.com/BinilBabuGeorge/zecpath-ai.git
cd zecpath-ai
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

## Run it

| To do this | Run | You should see |
|---|---|---|
| Run all tests | `python -m pytest tests/ -q` | `2139 passed, 6 skipped` (about a minute) |
| Run the demo (30 candidates, all rounds) | `python run_day63_demo_dataset.py` | the findings list, then `Wrote data/results/day63_demo_report.json ...` |
| Read a candidate report | open `data/demo_dataset/simulated/reports/DC-05.md` | the recruiter summary, scores and risks |
| Run the final validation | `python run_day68_validation.py` | eight lines that say `PASS` |
| Run the live demo for one candidate | `python run_day70_live_demo.py` (or `DC-13`, `DC-09`, `--list`) | the journey from resume to decision, step by step |
| Score one resume against a job | `python -m ats_engine.service` | a sample ATS result |
| Rebuild the handbook after a code change | `python run_day62_handbook.py` | `docs/day62_zecpath_ai_technical_handbook.md` rewritten |

Each `run_dayNN_*.py` script runs the work of that day and prints what it found. The `.env` file holds settings only; the demo needs none.

## Documentation map

| If you want to... | Read |
|---|---|
| see every document, by area | `docs/INDEX.md` |
| get set up and make a first change | `docs/day62_developer_onboarding_guide.md` |
| know what every module, API, score and data model is | `docs/day62_zecpath_ai_technical_handbook.md` (Word: `docs/Zecpath_AI_Technical_Handbook.docx`) |
| see how the pieces fit | `docs/day62_system_architecture.md` |
| know what is wrong and what is next | `docs/day64_improvement_list.md`, `docs/day64_action_plan.md` and `docs/day69_ai_roadmap.md` |
| see what was fixed last | `docs/day65_feature_enhancement_report.md` and `docs/day68_bug_fix_report.md` |
| read the internship summary | `docs/day69_internship_portfolio.md` |
| take over the project | `docs/day70_knowledge_transfer_guide.md` |
| read the final report | `docs/day70_final_report.md` |
| follow the coding rules | `docs/CODE_STANDARDS.md` |

The handbook is generated from the code. After changing a weight, threshold, API operation or module, run `python run_day62_handbook.py`.
`tests/test_day62_documentation.py` fails when the documents and the code disagree.

## Project structure

```
zecpath-ai/
├── ats_engine/     ATS service: resume parsing, scoring and ranking
├── screening_ai/   Screening-call service
├── interview_ai/   HR and technical interview service
├── scoring/        Decision and scoring service: combines the rounds
├── parsers/        The engines behind the services (extraction, scoring, reports, review)
├── utils/          Shared code: logger, config, base service, performance tools
├── api/, schemas/  The integration contract (OpenAPI file and JSON Schemas)
├── tests/          One test file per module, plus golden files in tests/golden/
├── data/           Synthetic sample data the tests read (committed); real data goes in data/private/, never committed
├── docs/           One document per day, the handbook, and docs/INDEX.md
├── logs/           Run logs (rotating log files are not committed)
├── run_dayNN_*.py  The runner for each day's work
├── requirements.txt
└── README.md
```

The `run_*.py` scripts stay in the project root because they and the documents refer to each other by path, and the tests check it.

## Logging

All modules log through `utils/logger.py`. Logs go to the console and to `logs/zecpath_ai.log` (rotated at 5 MB, 3 backups kept).

## Adding a new service

Create a folder with an `__init__.py` and a `service.py`, subclass `utils.base_service.BaseAIService` and implement `process()`, add a matching
`tests/test_<service>.py`, and document its input and output at the top of `service.py`. Then run `python run_day62_handbook.py`.

## Roadmap

`docs/day69_ai_roadmap.md` lists what comes next: finish the open accuracy problems, then persistence, login and consent, then a real speech
pipeline and recruiter pilots. A learned scorer comes last, and only after it beats the current rules against human ratings.
