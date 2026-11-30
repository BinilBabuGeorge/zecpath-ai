# Hiring Intelligence Report -- cand-C

> **CONFIDENTIAL -- RECRUITER USE ONLY. Not for sharing with the candidate.**

| Field | Value |
|---|---|
| Report ID | HIR-2a8a21c9dd45 |
| Generated | 2026-10-23T09:30:00+00:00 |
| Role | Backend Developer |
| Role type / experience | technical / experienced |

## Executive summary

- cand-C -- Backend Developer: REJECTION RECOMMENDED (needs human confirmation). Hiring Fit 34.15%, confidence 96.7/100 (high).
- Why: Hiring Fit 34.15% is below the hold threshold (50).
- Strongest areas: none at or above 75.
- Main concerns: coding-two-sum: correctness (20, Machine test); answer\_depth (25, Technical interview); experience (30, ATS resume match)
- Evidence: 5 of 5 applicable rounds scored (coverage 100%).
- Next step: Confirm or override this recommendation: it is advice, and nothing is rejected automatically.

## Recommendation

| Item | Value |
|---|---|
| Outcome | REJECTION RECOMMENDED (needs human confirmation) |
| Hiring Fit | 34.15% |
| Confidence | 96.7/100 (high) |
| Evidence coverage | 100% |
| Human confirmation required | Yes |

Why:

- Hiring Fit 34.15% is below the hold threshold (50).

Suggested next steps:

- Confirm or override this recommendation: it is advice, and nothing is rejected automatically.
- Until you confirm, the candidate sees only 'under review'.
- Reaching 50 (+15.9 points) would move this to review.

## Strengths

No area scored at or above 75.

## Weaknesses

| Area | Score | Source | Evidence |
|---|---|---|---|
| coding-two-sum: correctness | 20 | Machine test | correctness on 'coding-two-sum' scored 20/100 |
| coding-two-sum: efficiency | 20 | Machine test | efficiency on 'coding-two-sum' scored 20/100 |
| coding-two-sum: time | 20 | Machine test | time on 'coding-two-sum' scored 20/100 |
| answer\_depth | 25 | Technical interview | 3 of 4 technical answers were shallow |
| experience | 30 | ATS resume match | experience component scored 30/100 |
| react | 30 | Technical interview | Skill 'react' scored 30/100 across the technical answers |
| skill\_match | 35 | ATS resume match | Matched 1 of 4 required skills; missing: react, node, docker |
| skills | 35 | Screening call | Screening answer on 'skills' scored 35/100 |

6 more weakness(s) not shown here; the JSON export lists all 14.

## Risk indicators

No risk indicators were raised.

## Behavioral flags

- Response-time spikes: 0 (pacing consistency 92/100).
- Verbal hesitation: 3 per 100 words -- shown for information only and NOT used in the recommendation (it penalises nervous and non-native speakers).
- Behavioral timing signals are weak evidence: they can lower confidence but never change a recommendation by themselves.

## Round-by-round results

### ATS resume match

36/100 (counts for 10% of the Hiring Fit, 3.6 points).

- Role category used for weighting: tech.
- skill\_match: 35/100 (effective weight 25%).
- Matched skills: python.
- Missing skills: react, node, docker.
- experience: 30/100 (effective weight 25%).
- semantic: 40/100 (effective weight 25%).
- education: not available (no degree stated).

Note: ATS role category: tech

### Screening call

38/100 (counts for 10% of the Hiring Fit, 3.8 points).

- 2 screening answer(s) scored; overall 38/100.
- introduction: 40/100.
- skills: 35/100.

Note: 2 screening answer(s) scored

### HR interview

40/100 (counts for 20% of the Hiring Fit, 8 points).

- 5 HR answer(s) scored; overall 40/100.
- Average relevance 38, communication 45, confidence 36 (each /100).
- Answer-consistency issue rate: 0%.

Note: 5 HR answer(s) scored

### Technical interview

34/100 (counts for 30% of the Hiring Fit, 10.2 points).

- 4 technical answer(s) scored; overall 34/100.
- node: 38/100.
- react: 30/100.
- Answer depth: 1 deep, 3 shallow.

Note: 4 technical answer(s) scored

### Machine test

28.5/100 (counts for 30% of the Hiring Fit, 8.55 points).

- 1 task(s); overall 28.5/100 (limited band, difficulty-weighted).
- coding-two-sum (coding, intermediate): 28.5/100.

Note: Execution results come from a sandbox runner that does not exist yet; treat machine-test scores as provisional in a real deployment.

Note: difficulty-weighted over 1 task(s)

## How the Hiring Fit was calculated

Weight profile: technical/experienced/v1. hiring\_fit = sum(score\_r x effective\_weight\_r) over scored rounds; effective\_weight\_r = adjusted\_weight\_r / sum(adjusted\_weight of scored rounds).

| Round | Status | Score | Weight | Points |
|---|---|---|---|---|
| ATS resume match | scored | 36 | 10% | 3.6 |
| Screening call | scored | 38 | 10% | 3.8 |
| HR interview | scored | 40 | 20% | 8 |
| Technical interview | scored | 34 | 30% | 10.2 |
| Machine test | scored | 28.5 | 30% | 8.55 |

Hiring Fit if a round were left out: without ATS resume match: 33.94%; without Screening call: 33.72%; without HR interview: 32.69%; without Technical interview: 34.21%; without Machine test: 36.57%.

## Decision rule trace

| Rule | Fired | Effect | Detail |
|---|---|---|---|
| R1\_EVIDENCE\_COMPLETE | no | none |  |
| R2\_CRITICAL\_ROUND\_FLOORS | no | none |  |
| R3\_INTEGRITY\_GATE | no | none |  |
| R4\_REVIEW\_FLAGS | no | none |  |
| R5\_SELECT\_CONFIDENCE\_FLOOR | no | none |  |
| R6\_REJECT\_CONFIDENCE\_FLOOR | no | none |  |
| R7\_REJECTION\_NEEDS\_HUMAN | YES | human confirmation mandatory | nothing is rejected automatically |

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
