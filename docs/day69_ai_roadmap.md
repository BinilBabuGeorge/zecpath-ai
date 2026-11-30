# Day 69 – Zecpath AI Roadmap

Zecpath – AI Job Portal | AI roadmap document

## Objective

Say what the AI layer is today, what is still wrong, and what should be built next and in which order.

**Headline:** the rule-based AI layer is built and stable, but not yet safe for real candidates. The next work is not new features. It is finishing four open accuracy problems, then persistence, login and consent, then real recruiter ratings. A learned model comes last, and only if it beats the current rules against human ratings. This roadmap builds on the Day 58 proposal and the Day 64 action plan; where a fact comes from one of them, it says so.

## Decisions requested

| # | Decision | Why now |
|---|---|---|
| D1 | Change the default ATS scale to the common one (ACC-05)? | It changes outcomes for 7 of 30 demo candidates, so an owner must decide, not the developer. |
| D2 | Who provides recruiter ratings of real cases (F3)? | Nothing can be calibrated or proven accurate without them (ACC-13). |
| D3 | Who commissions the legal review of consent, retention and fairness (GOV-02)? | Retention periods and consent rules are proposed defaults only. |

## 1. Where the system stands

**Built and tested (Phase 0):** resume parsing and ATS scoring, screening-call scoring, HR and technical interview scoring, machine-test evaluation with integrity signals, cross-round aggregation into a hiring fit score, recommendation and recruiter reports, an integration contract (24 schemas, 9 operations, 19 error codes), observability design, a developer handbook, a 30-candidate demo dataset, an internal review, and final validation. 2,129 automated tests pass.

**Not built:** persistence, login, a job queue, real speech-to-text, video, telephony, trained models, a sandbox for running candidate code, and tenant isolation (designs exist, systems do not).

**Not proven:** accuracy on real candidates, and the time saved for recruiters. The demo data is synthetic.

## 2. Next: finish what the review found

These are the Day 64 items, with their state after Days 65 and 68.

| Item | Problem | State |
|---|---|---|
| ACC-01 | Wrapped lines of the Skills section in a PDF are dropped | Open (P0) |
| ACC-02 | Nonsense answers score like answers | Screening call fixed on Day 68; HR round open (see ACC-03) |
| ACC-03 | Off-topic HR answers score about 75 | Open (P0) |
| ACC-04 | Resumes without headings are read as no experience | Years and skills fixed on Day 68; education written as a sentence still not read |
| ACC-05 | The raw ATS scale makes the disagreement rule fire for most candidates | Open; needs decision D1 |
| ENG-02 | Engine code reads today's date (9 places) | Open (P0) |
| UX-01 | Answers are matched to questions by position | Open |
| ACC-10, UX-02, UX-03, UX-04, ENG-01, ENG-04 | Months read as years, cut-off report lines, vague errors, silent turns scored, no CI, line endings | Fixed on Day 65 |

**Then (Day 64 Wave 2):** better separation between candidates (ACC-06 to ACC-09, ACC-11), shorter reports (UX-02 follow-up), the code standard enforced in CI (ENG-03), a test file for every module (ENG-05), and faster PDF reading and first request (PERF-01, PERF-02).

**Exit gate:** a fresh run of the Day 64 review script meets the correctness targets, and the demo dataset is re-run and re-read.

## 3. Product phases

These come from the Day 58 proposal. They are ordered by dependency, not by date, because no headcount or budget is known.

| Phase | Goal | Main items | Exit gate |
|---|---|---|---|
| 1. Make it real and safe | Services behind login, with a stored audit log and consent | Persistence, authentication and deployment (F1); consent wired to intake (F4); human rating pipeline (F3); evaluation harness (F2); resume readiness check (C1) | At least two recruiters have rated a defined set of real cases |
| 2. Candidate and recruiter value | Coaching and dashboards in pilot | Practice interview coach (C2); bias audit and monitoring (F6); jurisdiction rules (S4); real speech pipeline (F5); analytics dashboard (C5) | Pilot with measured outcomes; bias monitoring running |
| 3. Media and scale | Real calls and the machine-test stage | Telephony (S1); machine test in the pipeline (S2); fairness and drift panel (C6) | Real calls in pilot |
| 4. Learn responsibly | A learned scorer | Semantic or learned scoring (S3) | Beats the rules against human ratings with no group gap beyond the agreed limit |

Two dates from the Day 58 research fix the order: India's data protection rules (consent and security duties from mid-May 2027) and the EU rules for recruitment AI (from 2 December 2027). Check both again before relying on them, because the law changes.

## 4. What is not recommended

Inferring emotion, stress, confidence or honesty from a face or voice for hiring decisions (the PRD's Phases 18, 41 and 87). The Day 58 review found the evidence weak and the practice restricted or prohibited in some places. The text-based confidence signals that exist today should be relabelled and reviewed (R1).

## 5. Risks

- **Rules mistaken for a trained model.** The scoring is rule-based. Saying otherwise would mislead the client.
- **Fairness is untested on real data.** Name-swap tests pass on synthetic data only.
- **Open accuracy problems reach real candidates** if the system is used before Section 2 is done.
- **Roadmap dates.** None are promised; they depend on team size, which is unknown.

## Honest limits

- This roadmap was written by one intern from the repository and the earlier Day 58 and Day 64 documents. No client, recruiter or lawyer has reviewed it.
- Effort figures are the Day 58 and Day 64 estimates; they have not been checked against a real team.
- Legal dates come from the Day 58 research and may have changed.

## Files

- Built on: `docs/day58_ai_roadmap_and_innovation_proposal.md`, `docs/day64_action_plan.md`, `docs/day64_improvement_list.md`, `docs/day68_bug_fix_report.md`
