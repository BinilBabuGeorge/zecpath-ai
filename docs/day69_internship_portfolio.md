# AI Internship Portfolio – Binil

Zecpath AI Job Portal | August to November 2026

## Summary

I built the AI layer of an AI-powered hiring platform in Python: services that score resumes, screening calls, HR and technical interviews and machine tests, combine the rounds into one explainable hiring fit score, and write a recruiter report. The system recommends and a person decides.

I also reviewed my own work and wrote down what is still wrong. This portfolio states that plainly.

**Repository:** https://github.com/BinilBabuGeorge/zecpath-ai

**Education:** MCA, College of Engineering, Chengannur (2024 to 2026); BSc Computer Science, Mannam Memorial NSS College, Konni (2020 to 2023). Skilled in Python and SQL.

## The project at a glance

| Measure | Value |
|---|---|
| Python modules (services and engines) | 82 |
| Lines of engine code | about 22,900 |
| Automated tests | 2,129 pass, 6 skipped (about 15,600 lines of test code) |
| Documents | 77 Markdown documents and 13 Word documents |
| Integration contract | 24 schemas, 9 operations, 19 error codes |
| Demo dataset | 30 synthetic candidates, 6 jobs, run through every round |
| Final validation | 8 of 8 checks pass |

## What I built

| Area | What it does | Document |
|---|---|---|
| ATS resume scoring | Reads a resume, finds skills, experience and education, scores it against a job description and explains the score | `day16_api_specification.md`, `day20_final_review.md` |
| Screening AI | Scores the answers of a first screening call, handles silence, mumbling and dropped calls | `day32_final_system_documentation.md` |
| HR interview AI | Question bank, follow-ups, communication and aptitude scoring, interview summary | `day37_hr_interview_scoring_engine.md` |
| Technical interview AI | Questions by experience level, answer scoring by skill | `day47_technical_skill_scoring_model.md` |
| Integrity and machine test | Browser-event integrity signals; evaluation of coding tasks without running candidate code | `day49_malpractice_integrity_detection_design.md`, `day50_machine_test_ai_design.md` |
| Decision layer | Combines all rounds into a hiring fit score, recommendation and confidence, and a recruiter report | `day52_final_recommendation_ai.md`, `day53_hiring_intelligence_report_generator.md` |
| Integration and operations | A fixed API contract, performance benchmarks, an observability plan | `day59_ai_integration_document.md`, `day60_performance_benchmark_report.md` |
| Governance | Ethics and fairness review, security and AI governance | `day43_ai_ethics_documentation.md`, `day55_security_and_ai_governance.md` |

## How I worked

- **Tests for every module.** One test file per module, golden files for results that must not change, and a documentation test that fails when the handbook and the code disagree.
- **Fairness checks.** For example, swapping candidate names and personal details and checking that the score does not move.
- **Reviewing my own system.** On Day 64 I measured 28 problems and ranked them. Days 65 and 68 fixed six and then three more, each with a before and after number.
- **Documentation from the code.** The technical handbook is generated from the code, so it cannot drift.

## Results I can show

| What | Before | After |
|---|---|---|
| Recruiter report summary lines cut off | 15 of 30 reports | 0 |
| Vague error messages | 4 | 0 |
| "Six months of experience" read as years | 6.0 | 0.5 |
| Resume without headings (3.5 years) | 0 years, ATS 1.0 (reject) | 3.7 years, ATS 42.5 (review) |
| Seven answers of "asdf qwer zxcv" | screening score 56.4 | 13.6 |

## Skills shown by this work

| Skill | Evidence |
|---|---|
| Python | 82 modules, services built on a shared base class |
| Testing and quality | 2,129 tests, golden files, regression runs, a CI workflow for Python 3.11 and 3.12 |
| NLP and scoring (rule-based) | Resume parsing, skill matching, answer scoring with explanations |
| API design | JSON Schema and OpenAPI contract with request and response examples |
| Data analysis | A 30-candidate dataset, before and after measurements, an internal review |
| Documentation and communication | Handbook, onboarding guide, reports, a demo script and presentation |
| Fairness and ethics | Bias checks and an ethics review; a recommendation against emotion inference |

## Where this fits the roles I am applying for

- **Python Developer:** the services, shared base class, tests and tooling.
- **AI/ML Engineer:** scoring design, evaluation, fairness checks, and a clear view of what needs trained models and real data.
- **Software Tester:** the test suite, regression runs, edge cases and the bug fix reports.
- **Data Analyst / Data Engineer:** the demo dataset, the measurements behind each fix, and the structured results files.

## Honest limits

- The system is rule-based. It has no trained models, and its accuracy on real candidates is unknown. The demo data is synthetic.
- Four accuracy problems are still open and are listed in `docs/day64_improvement_list.md`.
- I built this with an AI coding assistant (Claude Code). I ran the code, read the results and can explain the design, but I would not claim that I wrote every line alone.
- Speech, video, telephony, login and a database were outside this project.

## Resume bullets

- Built the AI scoring layer of a hiring platform in Python: 82 modules covering resume, screening, interview and machine-test scoring, with a combined, explainable hiring fit score.
- Wrote 2,129 automated tests and a CI workflow; reviewed my own system, measured 28 problems and fixed nine with before and after numbers.
- Designed the integration contract (24 JSON schemas, 9 operations) and a technical handbook generated from the code, within a set of 77 documents.
- Added fairness checks and an ethics review; recommended against emotion inference in hiring.

## Files

- Code and documents: the repository above
- AI roadmap: `docs/day69_ai_roadmap.md`
- Setup: `README.md`
