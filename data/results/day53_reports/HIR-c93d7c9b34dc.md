# Hiring Intelligence Report -- cand-B

> **CONFIDENTIAL -- RECRUITER USE ONLY. Not for sharing with the candidate.**

| Field | Value |
|---|---|
| Report ID | HIR-c93d7c9b34dc |
| Generated | 2026-10-23T09:30:00+00:00 |
| Role | Backend Developer |
| Role type / experience | technical / experienced |

## Executive summary

- cand-B -- Backend Developer: HOLD / REVIEW (score would select, but a flagged item needs review first). Hiring Fit 85.9%, confidence 68.5/100 (medium).
- Why: The score (85.9%) would select this candidate, but selection is held for review because the interview integrity tag is MEDIUM.
- Strongest areas: coding-two-sum: code\_quality (100, Machine test); communication (90, HR interview); skill\_match (88, ATS resume match)
- Main concerns: docker (35, Technical interview); salary (40, Screening call); confidence (45, HR interview); Interview integrity tag MEDIUM (flags: FREQUENT\_FOCUS\_LOSS, BURST\_SWITCHING)
- Evidence: 5 of 5 applicable rounds scored (coverage 100%).
- Next step: Review the flagged items under Risk indicators before advancing this candidate.

## Recommendation

| Item | Value |
|---|---|
| Outcome | HOLD / REVIEW -- score would select, but a flagged item needs review first |
| Hiring Fit | 85.9% |
| Confidence | 68.5/100 (medium) |
| Evidence coverage | 100% |
| Human confirmation required | Yes |

Why:

- The score (85.9%) would select this candidate, but selection is held for review because the interview integrity tag is MEDIUM.
- Behavioral timing signals (3 response-time spikes) lowered confidence; they never change the category by themselves.

Suggested next steps:

- Review the flagged items under Risk indicators before advancing this candidate.
- A reviewer clears the integrity concern after looking at the session.

## Strengths

| Area | Score | Source | Evidence |
|---|---|---|---|
| coding-two-sum: code\_quality | 100 | Machine test | code\_quality on 'coding-two-sum' scored 100/100 |
| coding-two-sum: correctness | 100 | Machine test | correctness on 'coding-two-sum' scored 100/100 |
| coding-two-sum: efficiency | 100 | Machine test | efficiency on 'coding-two-sum' scored 100/100 |
| communication | 90 | HR interview | Average communication across HR answers: 90/100 |
| skill\_match | 88 | ATS resume match | Matched 4 of 5 required skills; missing: docker |
| skills | 88 | Screening call | Screening answer on 'skills' scored 88/100 |
| react | 88 | Technical interview | Skill 'react' scored 88/100 across the technical answers |
| relevance | 82 | HR interview | Average relevance across HR answers: 82/100 |

1 more strength(s) not shown here; the JSON export lists all 9.

## Weaknesses

| Area | Score | Source | Evidence |
|---|---|---|---|
| docker | 35 | Technical interview | Skill 'docker' scored 35/100 across the technical answers |
| salary | 40 | Screening call | Screening answer on 'salary' scored 40/100 |
| confidence | 45 | HR interview | Average confidence across HR answers: 45/100 |

## Risk indicators

| Severity | Category | Indicator | Source |
|---|---|---|---|
| MEDIUM | integrity | Interview integrity tag MEDIUM (flags: FREQUENT\_FOCUS\_LOSS, BURST\_SWITCHING); a reviewer should look at the session. | integrity |
| LOW | behavior | Behavioral timing signals (medium): 3 response-time spikes. Weak evidence; lowers confidence only. | behavior |
| LOW | consistency | HR answers: Confidence swings between answers | hr\_interview |
| LOW | consistency | Screening consistency: Stated 2 years vs 5 in resume | screening |

## Behavioral flags

- Response-time spikes: 3 (pacing consistency 30/100).
- Verbal hesitation: 25 per 100 words -- shown for information only and NOT used in the recommendation (it penalises nervous and non-native speakers).
- Interview integrity tag: MEDIUM (browser-event flags: FREQUENT\_FOCUS\_LOSS, BURST\_SWITCHING).
- Behavioral timing signals are weak evidence: they can lower confidence but never change a recommendation by themselves.

## Round-by-round results

### ATS resume match

82/100 (counts for 10% of the Hiring Fit, 8.2 points).

- Role category used for weighting: tech.
- skill\_match: 88/100 (effective weight 25%).
- Matched skills: python, sql, flask, git.
- Missing skills: docker.
- experience: 80/100 (effective weight 25%).
- semantic: 70/100 (effective weight 25%).
- education: not available (no degree stated).

Note: ATS role category: tech

### Screening call

80/100 (counts for 10% of the Hiring Fit, 8 points).

- 2 screening answer(s) scored; overall 80/100.
- salary: 40/100.
- skills: 88/100.

Note: 2 screening answer(s) scored

### HR interview

80/100 (counts for 20% of the Hiring Fit, 16 points).

- 5 HR answer(s) scored; overall 80/100.
- Average relevance 82, communication 90, confidence 45 (each /100).
- Answer-consistency issue rate: 20%.

Note: 5 HR answer(s) scored

### Technical interview

82/100 (counts for 30% of the Hiring Fit, 24.6 points).

- 4 technical answer(s) scored; overall 82/100.
- docker: 35/100.
- react: 88/100.
- Answer depth: 3 deep, 1 shallow.

Note: 4 technical answer(s) scored

### Machine test

97/100 (counts for 30% of the Hiring Fit, 29.1 points).

- 1 task(s); overall 97/100 (strong band, difficulty-weighted).
- coding-two-sum (coding, intermediate): 97/100.

Note: Execution results come from a sandbox runner that does not exist yet; treat machine-test scores as provisional in a real deployment.

Note: difficulty-weighted over 1 task(s)

## How the Hiring Fit was calculated

Weight profile: technical/experienced/v1. hiring\_fit = sum(score\_r x effective\_weight\_r) over scored rounds; effective\_weight\_r = adjusted\_weight\_r / sum(adjusted\_weight of scored rounds).

| Round | Status | Score | Weight | Points |
|---|---|---|---|---|
| ATS resume match | scored | 82 | 10% | 8.2 |
| Screening call | scored | 80 | 10% | 8 |
| HR interview | scored | 80 | 20% | 16 |
| Technical interview | scored | 82 | 30% | 24.6 |
| Machine test | scored | 97 | 30% | 29.1 |

Hiring Fit if a round were left out: without ATS resume match: 86.33%; without Screening call: 86.56%; without HR interview: 87.37%; without Technical interview: 87.57%; without Machine test: 81.14%.

## Decision rule trace

| Rule | Fired | Effect | Detail |
|---|---|---|---|
| R1\_EVIDENCE\_COMPLETE | no | none |  |
| R2\_CRITICAL\_ROUND\_FLOORS | no | none |  |
| R3\_INTEGRITY\_GATE | YES | blocks SELECTED | integrity tag MEDIUM |
| R4\_REVIEW\_FLAGS | no | none |  |
| R5\_SELECT\_CONFIDENCE\_FLOOR | no | none |  |
| R6\_REJECT\_CONFIDENCE\_FLOOR | no | none |  |
| R7\_REJECTION\_NEEDS\_HUMAN | no | none |  |

## About this report

Start with the executive summary; the sections below give the evidence behind each statement.

Template-based and rule-driven; no language model is used.

Limitations:

- This is decision support. The recommendation is advice for a recruiter; nothing is rejected without a named person confirming it.
- Strengths, weaknesses and risk indicators are rule-based (score thresholds), not written by a language model.
- Thresholds and weights are reasoned, not calibrated; no hiring-outcome data exists to validate them.
- A confidence value measures how robust the evidence is, not how likely the candidate is to succeed.
- The report is only as trustworthy as its weakest round (for example, machine-test results still depend on a sandbox that has not been built).
- Behavioral timing signals are weak evidence and never change a recommendation by themselves.
- No bias audit of these recommendations by group has been done.

Not implemented:

- native pdf export: Print the HTML export to PDF from a browser; native PDF generation is not built.
- access control and payment: The preview view exists, but enforcing pay-to-unlock access (PRD Phases 23/48/73/100) is not built.
- recruiter usability testing: The layout has not been tested with real recruiters.
- report delivery and storage: Reports are generated as data and files; delivery, storage and audit logging are not built.
- bias audit: No disparate-impact analysis of the recommendations has been done.
