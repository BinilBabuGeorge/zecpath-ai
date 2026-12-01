# Day 70 – Final Internship Report

Zecpath – AI Job Portal | August to November 2026

## Objective

Report what was built, what it achieved, what is still open, and how the work measured up.

**Headline:** the AI layer of the Zecpath hiring platform is built as a rule-based, stateless Python system with 2,139 passing tests, a 30-candidate demo, a fixed API contract and a full documentation set. It is stable, but it is not production-ready: four accuracy problems are open and nothing has been tested on real candidates.

## Decisions requested

| # | Decision | Why now |
|---|---|---|
| D1 | Accept the four open accuracy items for hand-over? | They need more than the time left. |
| D2 | Who owns the repository after 30 November? | The roadmap needs an owner. |
| D3 | Is a pilot with real recruiters approved? | It is the only way to prove accuracy and time saved. |

## 1. What was asked and what was delivered

The Zecpath PRD describes a 100-phase, AI-powered hiring platform. This internship covered its AI layer: scoring a resume, a screening call, HR and technical interviews and a machine test, combining the rounds, and writing a recruiter report. Speech, video, telephony, login and a database belong to other teams and were not built.

## 2. Work by phase

| Days | Area | What was produced |
|---|---|---|
| 1 to 20 | Resume and ATS scoring | Resume reading, skill and experience extraction, ATS scoring, API specification, final review |
| 21 to 32 | Screening AI | Transcript handling, answer understanding, call scoring, API and system documentation |
| 33 to 45 | HR interview AI | Question bank, follow-ups, communication and aptitude scoring, ethics documentation |
| 46 to 47 | Technical interview AI | Questions by experience, answer scoring by skill |
| 48 to 50 | Behaviour, integrity, machine test | Behaviour signals, integrity detection, machine-test evaluation without running candidate code |
| 51 to 53 | Decision layer | Cross-round aggregation, final recommendation, recruiter report |
| 54 to 57 | Quality and governance | Optimization, security and AI governance, simulation, stabilization |
| 58 | Roadmap | Innovation proposal and roadmap |
| 59 to 62 | Integration and operations | API contract, performance benchmarks, observability design, technical handbook |
| 63 to 68 | Demo and quality | Demo dataset, internal review of 28 problems, polish, presentation, bug fixing |
| 69 to 70 | Hand-over | README, documentation index, AI roadmap, portfolio, knowledge transfer guide, this report |

Days 1 to 14 have no separate documents; their code is the resume and job-description understanding modules in `parsers/`.

## 3. Results

| Measure | Value |
|---|---|
| Python modules | 82 (about 22,900 lines) |
| Automated tests | 2,139 pass, 6 skipped (about 15,600 lines of tests) |
| Continuous testing | GitHub Actions passes on Python 3.11 and 3.12 |
| Documents | 80 Markdown and 15 Word documents |
| API contract | 24 schemas, 9 operations, 19 error codes |
| Demo | 30 synthetic candidates, 6 jobs, every round |
| Final validation | 8 of 8 checks pass |

Fixes with measured before and after numbers (Days 65 and 68): cut-off report lines 15 to 0; vague error messages 4 to 0; "six months" read as 6.0 years, now 0.5; a resume without headings 0 years and ATS 1.0, now 3.7 years and ATS 42.5; nonsense answers scoring 56.4, now 13.6.

## 4. What I learned

- **Measure your own work.** The Day 64 review found 28 problems in a system that already passed all its tests. Tests show that the code does what it was written to do, not that it is right.
- **Fixing one bug can expose another.** On Day 68, reading headingless resumes correctly broke the demo, because its data had been written around the old bug.
- **Tests can pass on one machine and fail on another.** On Day 69 the data the tests needed was not committed, so GitHub could not run them. After that, Python 3.12 rounded one score differently from 3.11. Continuous testing found both.
- **State the limits.** Every report here says what is not proven, and that made the work easier to defend.

## 5. Self-assessment against the objectives

This is my own view. The evaluation belongs to my mentor.

| Objective | Evidence | My assessment |
|---|---|---|
| Score resumes against a job (ATS) | `ats_engine/`, tests, demo | Met, in rule-based form |
| Score the screening call | `screening_ai/`, tests | Met for text transcripts; no speech |
| Score HR and technical interviews | `interview_ai/`, tests | Met, rule-based; off-topic answers still score too high (ACC-03) |
| Combine rounds into a recommendation | `scoring/`, handbook section 5 | Met; the ATS scale issue (ACC-05) is open |
| Integrity checks | `parsers/integrity_detection_engine.py` | Met for browser-event rules |
| Voice, video and telephony | Not built | Out of scope |
| Accuracy and time saved with real data | Not measured | Not met |
| Documentation | 80 documents, a generated handbook | Met |

**Strengths:** testing, documentation, honest reviewing of my own work.
**To improve:** start continuous testing earlier, commit smaller changes, and get real data sooner.

## 6. Recommendations

Finish ACC-01, ACC-03, ACC-05 and ENG-02 first. Then run a pilot with recruiters, add persistence, login and consent, and only then consider a learned scorer. The order and gates are in `docs/day69_ai_roadmap.md`.

## Honest limits

- The assessment in section 5 is mine; no mentor, client or recruiter has reviewed it.
- The demo data is synthetic, so the results show consistency, not accuracy.
- The system was built with an AI coding assistant (Claude Code); I ran it, read the results and can explain the design.
- Days 1 to 14 are described from the code only.

## Files

- `README.md`, `docs/INDEX.md`, `docs/day70_knowledge_transfer_guide.md`, `docs/day70_final_submission_index.md`, `docs/day69_internship_portfolio.md`
