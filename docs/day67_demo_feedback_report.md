# Day 67 – Demo Feedback Report

Zecpath AI Hiring System – Mock Demo Day

## Objective

Practice and refine the final presentation.

**Headline:** the demo is ready to present, with six weak areas found and fixed in the slides. I could not watch you present, so the Q&A below is simulated and the timing is an estimate. Two timed run-throughs by you are still needed; there is a table for them near the end.

## What the mock session covered

I reviewed the slides, the demo script and the live demo commands as a stakeholder would, then wrote the hardest questions I would ask and the simplest honest answers. I also checked the slides for words an audience may not know.

## Weak areas found, and what changed

| Weak area | Why it matters | What changed |
|---|---|---|
| "ATS" was never explained | A manager outside HR tech may not know it | The pipeline slide now says: ATS scores a CV against a job |
| "Stateless" and "contract" were jargon | The architecture slide is the hardest to follow | The slide now explains both in one plain line |
| No slide said what is missing | Hiding limits looks worse than stating them | A new slide 8 lists what is not done and the next steps |
| The impact slide had no number | Listeners ask "how much time does it save?" | Slide 8 says it is not measured yet and how a pilot would measure it |
| The live demo could fail on the day | A broken terminal ruins the talk | Added a backup plan in the readiness checklist below |
| The script was written, not spoken | Long sentences are hard to say calmly | Use the short phrases in the confidence section |

## Simulated stakeholder Q&A

Say the answers in your own words. They are short on purpose: one idea per sentence.

**Does it use machine learning?** The CV matching uses text similarity. The other scores follow clear rules that I can explain. I have not trained any model yet, and speech and video are not part of my project.

**How accurate is it?** I tested it on 30 demo candidates and 2,121 automated tests, but the data is synthetic. My internal review found accuracy problems that are still open, so I would not use it on real candidates yet.

**Is it fair?** I test fairness by swapping candidate names and checking that the score does not change. The system never rejects anyone automatically; a recruiter decides. I have not tested it on real data.

**What happens if a candidate answers in Malayalam or Hindi?** My layer scores text. Turning speech into text is not built in my project. That would be needed first.

**How do you protect candidate data?** The AI layer is stateless. It does not touch the database, and the logs do not keep personal content.

**How fast is it?** One resume parse takes about 7 to 20 milliseconds on my machine. Real timing will depend on the server.

**How much time will it save?** I have not measured it. The next step is a small pilot: compare recruiter hours for the first round with and without the system.

**Did you use AI tools to build this?** Yes, I used Claude Code as a coding assistant. I can explain the design, run it, and read the tests, and I reviewed the results myself.

**What would you do with more time?** Fix the open accuracy problems first. Then test with real recruiters and add real speech-to-text.

**What was the hardest part?** Keep this one personal and true. Pick one real moment from your 70 days and say what you learned. A good one: fixing one bug on Day 68 exposed another, so you rebuilt and retested.

## Improve clarity and confidence

Because you are working on spoken English, use short sentences and pause after each one. These phrases are safe to repeat.

- To start a slide: "Let me explain this slide in one sentence."
- To explain a word: "In simple words, this means..."
- To buy a moment: "That is a good question. Let me think for a second."
- When you do not know: "I have not measured that yet. I would test it by..."
- To close a point: "So the main idea is..."

Speak slowly. A slow, clear talk sounds more confident than a fast one. Look at the audience at the end of each slide, not at the screen.

## Demo flow timing

These are estimates for a slow, clear pace (about 110 words a minute). Your own timed runs should replace them.

| Part | Estimated time |
|---|---|
| Slides 1 and 2 | 1 min 30 s |
| Slide 3 (architecture) | 1 min |
| Slide 4 and live demo | 2 min 30 s |
| Slides 5 and 6 | 1 min 30 s |
| Slides 7 and 8 | 1 min 45 s |
| **Total** | **about 8 minutes** |

If you are short of time, skip slide 6 and say the six module names in one sentence.

## Your timed runs (fill these in)

| Run | Total time | One thing to improve |
|---|---|---|
| Run 1 | | |
| Run 2 | | |

## Final demo readiness checklist

Open VS Code and the terminal ten minutes early. Run these commands before the audience arrives, to be sure everything works on your machine:

`(Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned); & .\venv\Scripts\Activate.ps1`

`python -m pytest -q` (expect 2121 passed, 6 skipped)

`python run_day68_validation.py` (expect eight lines that say PASS)

Keep the report `data/demo_dataset/simulated/reports/DC-05.md` open in a tab. Download the deck as a PDF and save it on your desktop in case the internet fails. Take screenshots of the passing test run and the eight PASS lines as a backup, so you can show them if a command fails live.

## Honest limits

- This was a simulated session: no real stakeholder asked these questions, and I did not hear you speak.
- The timings are estimates until you do two timed runs.
- The answers are based on the project as it is now. If you change the code, check the facts again.

## Files

- Improved deck: the presentation, now with slide 8 and plain explanations on slides 3 and 5
- Demo script: the Day 66 script, with the timing table above
- This report
