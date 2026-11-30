# Hiring Intelligence Report -- cand-A

> **CONFIDENTIAL -- RECRUITER USE ONLY. Not for sharing with the candidate.**

| Field | Value |
|---|---|
| Report ID | HIR-41ad3f5e51b3 |
| Generated | 2026-10-23T09:30:00+00:00 |
| Role | Backend Developer |
| Role type / experience | technical / experienced |

## Executive summary

- cand-A -- Backend Developer: SELECTED (recommended). Hiring Fit 88.7%, confidence 95.7/100 (high).
- Why: Hiring Fit 88.7% clears the selection threshold (70) with no rule blocking it.
- Strongest areas: coding-two-sum: code\_quality (100, Machine test); skill\_match (92, ATS resume match); react (90, Technical interview)
- Main concerns: none flagged.
- Evidence: 5 of 5 applicable rounds scored (coverage 100%).
- Next step: Confirm the selection and move the candidate to the next stage.

## Recommendation

| Item | Value |
|---|---|
| Outcome | SELECTED (recommended) |
| Hiring Fit | 88.7% |
| Confidence | 95.7/100 (high) |
| Evidence coverage | 100% |
| Human confirmation required | Yes |

Why:

- Hiring Fit 88.7% clears the selection threshold (70) with no rule blocking it.

Suggested next steps:

- Confirm the selection and move the candidate to the next stage.

## Strengths

| Area | Score | Source | Evidence |
|---|---|---|---|
| coding-two-sum: code\_quality | 100 | Machine test | code\_quality on 'coding-two-sum' scored 100/100 |
| coding-two-sum: correctness | 100 | Machine test | correctness on 'coding-two-sum' scored 100/100 |
| coding-two-sum: efficiency | 100 | Machine test | efficiency on 'coding-two-sum' scored 100/100 |
| skill\_match | 92 | ATS resume match | Matched 4 of 5 required skills; missing: docker |
| react | 90 | Technical interview | Skill 'react' scored 90/100 across the technical answers |
| communication | 88 | HR interview | Average communication across HR answers: 88/100 |
| skills | 87.5 | Screening call | Screening answer on 'skills' scored 87.5/100 |
| relevance | 86 | HR interview | Average relevance across HR answers: 86/100 |

5 more strength(s) not shown here; the JSON export lists all 13.

## Weaknesses

No area scored below 50.

## Risk indicators

No risk indicators were raised.

## Behavioral flags

- Response-time spikes: 0 (pacing consistency 92/100).
- Verbal hesitation: 3 per 100 words -- shown for information only and NOT used in the recommendation (it penalises nervous and non-native speakers).
- Behavioral timing signals are weak evidence: they can lower confidence but never change a recommendation by themselves.

## Round-by-round results

### ATS resume match

88/100 (counts for 10% of the Hiring Fit, 8.8 points).

- Role category used for weighting: tech.
- skill\_match: 92/100 (effective weight 25%).
- Matched skills: python, sql, flask, git.
- Missing skills: docker.
- experience: 85/100 (effective weight 25%).
- semantic: 78/100 (effective weight 25%).
- education: not available (no degree stated).

Note: ATS role category: tech

### Screening call

82/100 (counts for 10% of the Hiring Fit, 8.2 points).

- 3 screening answer(s) scored; overall 82/100.
- location: 70/100.
- skills: 87.5/100.

Note: 3 screening answer(s) scored

### HR interview

84/100 (counts for 20% of the Hiring Fit, 16.8 points).

- 5 HR answer(s) scored; overall 84/100.
- Average relevance 86, communication 88, confidence 78 (each /100).
- Answer-consistency issue rate: 0%.

Note: 5 HR answer(s) scored

### Technical interview

86/100 (counts for 30% of the Hiring Fit, 25.8 points).

- 4 technical answer(s) scored; overall 86/100.
- node: 84/100.
- react: 90/100.
- sql: 78/100.
- Answer depth: 4 deep.

Note: 4 technical answer(s) scored

### Machine test

97/100 (counts for 30% of the Hiring Fit, 29.1 points).

- 1 task(s); overall 97/100 (strong band, difficulty-weighted).
- coding-two-sum (coding, intermediate): 97/100.

Note: Execution results come from a sandbox runner that does not exist yet; treat machine-test scores as provisional in a real deployment.

Note: difficulty-weighted over 1 task(s)

## Screening highlights

| Item | Detail |
|---|---|
| Confirmed skills | python; sql; flask |
| Salary expectation | amount: 1400000, currency: INR |
| Availability | notice\_days: 30 |
| Missing data | Notice period not stated |

## How the Hiring Fit was calculated

Weight profile: technical/experienced/v1. hiring\_fit = sum(score\_r x effective\_weight\_r) over scored rounds; effective\_weight\_r = adjusted\_weight\_r / sum(adjusted\_weight of scored rounds).

| Round | Status | Score | Weight | Points |
|---|---|---|---|---|
| ATS resume match | scored | 88 | 10% | 8.8 |
| Screening call | scored | 82 | 10% | 8.2 |
| HR interview | scored | 84 | 20% | 16.8 |
| Technical interview | scored | 86 | 30% | 25.8 |
| Machine test | scored | 97 | 30% | 29.1 |

Hiring Fit if a round were left out: without ATS resume match: 88.78%; without Screening call: 89.44%; without HR interview: 89.88%; without Technical interview: 89.86%; without Machine test: 85.14%.

## Decision rule trace

| Rule | Fired | Effect | Detail |
|---|---|---|---|
| R1\_EVIDENCE\_COMPLETE | no | none |  |
| R2\_CRITICAL\_ROUND\_FLOORS | no | none |  |
| R3\_INTEGRITY\_GATE | no | none |  |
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
