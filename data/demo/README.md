# Demo Dataset — Day 20 Live Demo

`run_day20_live_demo.py` uses 6 candidates from `data/samples/resumes/`
against `jd_01_mern_developer`, chosen deliberately to walk through
every kind of case the system needs to handle correctly — not a random
sample, and not cherry-picked to hide known issues.

| Candidate | Why it's in the demo |
|---|---|
| `resume_01_mern_developer` | Clean, strong match — the "this is what a good result looks like" baseline. |
| `resume_16_senior_backend_lead` | Senior/overqualified candidate — demonstrates the Day 20 fix (previously under-shortlisted purely for having *more* experience than a junior-scoped JD asked for). |
| `resume_12_partial_mern_match` | Genuine partial match (different database, same framework) — shows the REVIEW zone doing its job on a real judgment call. |
| `resume_13_fresher_no_experience` | Fresher with sparse but genuinely relevant skills — shows the system correctly does NOT auto-reject for lack of experience alone. |
| `resume_11_python_backend_dev` | Wrong tech stack entirely. **Deliberately included even though it's a known, unresolved gap** (still lands in REVIEW instead of REJECT — see `docs/day20_final_review.md`). A live demo that hides its own known issues isn't trustworthy; this candidate is here so it can be pointed to honestly. |
| `resume_15_bias_fields` | Resume with a full demographic header (Gender, DOB, Marital Status, Religion, Nationality, Photo) — demonstrates the Day 15 fairness pipeline actually masking these before scoring. |

Every candidate here already exists in `data/samples/resumes/` from
earlier days — nothing new was created for this demo. The selection
itself, and the reasoning above, is this day's actual contribution.
