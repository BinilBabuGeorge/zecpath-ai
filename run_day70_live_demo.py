"""Day 70: the live demo. One candidate, from resume to decision, printed step by step with a line to say at each step.

    python run_day70_live_demo.py            # DC-17, a strong sales candidate: resume, ATS, screening, HR interview, decision (the clean story)
    python run_day70_live_demo.py DC-01      # a strong developer held for review because the rounds disagree (the open ATS-scale problem, ACC-05)
    python run_day70_live_demo.py DC-13      # a good developer whose resume has no section headings (fixed on Day 68)
    python run_day70_live_demo.py DC-09      # strong scores, but repeated tab switching in the machine test (integrity)
    python run_day70_live_demo.py DC-04      # a keyword-stuffed resume with shallow interviews
    python run_day70_live_demo.py --list     # every demo candidate

The numbers are not typed in: the real engines run on the demo data (the same code the tests check), with the clock frozen at the dataset's date,
so the output is the same every time. The recommendation is for a person to act on; nothing is rejected automatically.
"""
from __future__ import annotations

import io
import logging
import sys
from datetime import date
from pathlib import Path

logging.disable(logging.CRITICAL)
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from parsers import demo_environment as env      # noqa: E402
from parsers import internal_review as ir        # noqa: E402

SAY = {
    "ATS": "The resume is read, and its skills, experience and education are compared with the job description. Four parts, each 0 to 100, with a weight for each.",
    "Screening": "The first call. Seven questions (introduction, education, experience, skills, location, notice period, salary). Each answer is scored for clarity, relevance, completeness and consistency.",
    "HR interview": "Six HR answers are scored for relevance, communication, confidence and consistency.",
    "Technical interview": "Questions for the candidate's level (basics, intermediate or advanced). Answers are scored for accuracy, depth, reasoning and real-world sense.",
    "Machine test": "Two coding tasks. The system does not run the code; it scores the results it is given, and checks hidden cases so hard-coded answers do not pay.",
    "Decision": "All rounds are combined into one Hiring Fit Score, with confidence and reasons. The rules only ever move an outcome toward human review, never toward rejection.",
}


def _tidy(text: str, limit: int = 230) -> str:
    """The engine shortens long reasons mid-word. End on a whole clause instead."""
    text = " ".join(str(text).split())
    if text.endswith("."):
        return text
    if ";" in text:
        text = text.rsplit(";", 1)[0]
    return text.rstrip(" ,;:") + "."


def _list(ds, out) -> int:
    print("Demo candidates (python run_day70_live_demo.py <id>):\n", file=out)
    for c in ds["candidates"]:
        print(f"  {c['id']}  {c['scenario']}  [{c['job_title']}]", file=out)
    return 0


def main(argv=None, out=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    out = out or sys.stdout
    ds = env.load_dataset()
    if argv and argv[0] in ("--list", "-l"):
        return _list(ds, out)
    cid = (argv[0] if argv else "DC-17").upper()
    cand = next((c for c in ds["candidates"] if c["id"] == cid), None)
    if cand is None:
        print(f"No candidate '{cid}'. Run with --list to see them.", file=out)
        return 2

    def p(text=""):
        print(text, file=out)

    run = env.run_candidate(ds, cand, date.fromisoformat(ds["as_of"]))
    trace = ir.walkthrough([run], [cid])[0]
    p("=" * 78)
    p(f"LIVE DEMO  {cid}: {cand['scenario']}")
    p(f"Job: {cand['job_title']}   Resume: {cand['resume_format'].upper()}   Role type: {cand['role_type']}")
    p("=" * 78)
    for n, st in enumerate(trace["stages"], 1):
        p(f"\nSTEP {n}  {st['stage'].upper()}")
        p(f"  Say:    {SAY.get(st['stage'], '')}")
        p(f"  In:     {st['input']}")
        p(f"  Out:    {st['output']}")
        parts = [f"{k} {v}" for k, v in st["detail"].items() if v not in (None, [], "")]
        if parts:
            p("  Detail: " + ", ".join(parts))
        if st["note"]:
            p(f"  Note:   {_tidy(st['note'])}")
    d = run.decision
    p("\n" + "-" * 78)
    p(f"RECOMMENDATION: {run.outcome}   (Hiring Fit {run.score.hiring_fit_percentage:.1f}, confidence {d.confidence.score:.1f})")
    for reason in d.reasons[:3]:
        p(f"  Reason: {_tidy(reason)}")
    p(f"  Expected for this demo case: {', '.join(cand['expected_outcomes'])}  ->  {'matches' if run.met else 'does not match'}")
    p("  A recruiter reads this and decides. Nothing is rejected automatically.")
    report = ds["base"] / "simulated" / "reports" / f"{cid}.md"
    p(f"  Full recruiter report: {report.relative_to(ROOT) if report.exists() else '(run run_day63_demo_dataset.py to create it)'}")
    p("-" * 78)
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    sys.exit(main())
