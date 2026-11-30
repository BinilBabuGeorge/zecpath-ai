# Zecpath AI Hiring System – Demo Script

Day 66 – Presentation Preparation

A seven-minute talk to go with the slides. Speak slowly, one idea per sentence. Lines in quotes are what to say; the lines after them are what to do on screen.

## Before you start

Open the project in VS Code with the terminal ready, and open the slides. Run `python -m pytest -q` once beforehand so you know the tests pass on your machine. Keep the demo report open: `data/demo_dataset/simulated/reports/DC-05.md`.

## Slide 1 – The problem (about 45 seconds)

"Hiring teams screen CVs by hand, repeat the same first call with every candidate, and keep scores from each round in different places. Two recruiters can judge the same person differently, and the final choice is hard to explain."

## Slide 2 – The AI solution (about 45 seconds)

"My project is the AI layer for Zecpath. It scores each round and gives the reasons for every score. It tests itself for fairness, for example by swapping candidate names to see whether the score changes. It never rejects anyone automatically: it recommends, and the recruiter decides."

## Slide 3 – System architecture (about 60 seconds)

"The backend stores the data and calls my services. My layer is stateless, which means it never touches the database. It receives a request, returns a result, and forgets it. The two sides talk through a fixed contract: 24 schemas, 9 operations and 19 error codes, so the backend team knows exactly what to send and what comes back."

## Slide 4 – Demo flow (about 45 seconds)

"I will now show one candidate from CV to recommendation. The demo data has 30 candidates and 6 jobs, with good, average and weak profiles, so the results look like real hiring."

## Live demo (about 2 minutes)

In the terminal run `python run_day63_demo_dataset.py`. While it runs, say: "This rebuilds the demo, runs the real engines on each candidate, and saves the results." Then open `DC-05.md`.

Point at the top of the report: "The summary names the strongest areas and the main concerns in plain words. Below it, every concern has its full reason, so a recruiter can check it." Then run `python run_day68_validation.py` and show that every line says PASS: "These are the final checks on the whole system, and all eight pass."

## Slide 5 – Hiring pipeline (about 45 seconds)

"The CV goes through the ATS score, then the screening call, the HR interview, the technical round and the machine test. Each round gives a score and reasons. The decision step combines them and hands a recommendation to the recruiter."

## Slide 6 – AI modules (about 45 seconds)

"There are six modules, each with one job: the ATS engine, screening AI, interview AI, scoring, reports and the integration API. Each has its own tests, so a change in one is caught quickly."

## Slide 7 – Business impact (about 60 seconds)

"The value is less repeated screening work, the same rules for every candidate, and reasons behind every score. What I have proven so far is that 2,121 automated tests pass and 30 demo candidates run end to end."

## Slide 8 – Limits and next steps (about 45 seconds)

"What I have not proven is the time saved with real recruiters, or accuracy on real data. The demo data is synthetic, and my review lists accuracy problems that are still open. Those are my next priority before real candidates are scored."

## Questions you may be asked

**Does it use machine learning?** Be honest: the scoring is rule-based and explainable. There are no trained models yet, and the speech, video and phone parts are not built in this project.

**Why no automatic rejection?** A wrong automatic rejection harms a real person, so the system only recommends.

**What would you do next?** Fix the open accuracy problems, then test with real recruiters.
