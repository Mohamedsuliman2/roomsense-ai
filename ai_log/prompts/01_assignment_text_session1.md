# Prompt given to Claude, session 1 (7 Dec 2026): the professor's assignment text, pasted by the student

> This is step two of Project 2. Step one was the proposal you presented and I approved on October/22.
> What to submit here (due Tuesday, December/01, 11:59 PM ET)
>
> * The URL of your project's public GitHub repository (submit it as a website URL). I will clone that repository and verify that it runs.
> * Groups: every team member submits the same URL (so each of you receives the grade). List all team members in the README.
>
> What the repository must contain
>
> 1. README.md — project title, team members, the problem, the dataset (source link, size, license), the approach, the final results (a table of your main numbers), and step-by-step instructions to reproduce everything from a fresh clone.
> 2. Code — the Python notebooks and/or scripts that produce every result in your README, covering data understanding, preprocessing, modeling, and analysis of the results. Clean out dead code and unused files.
> 3. Environment — a `requirements.txt` (or `environment.yml`) with pinned versions, and the Python version you used.
> 4. Data — either the data files themselves (if they are small and the license allows redistribution) or a script / clear instructions that download them. Never commit data you are not allowed to share.
> 5. Results — saved outputs (figures, metrics tables, model files if small) so I can compare them with what I get when I re-run your code.
> 6. AI-agent log — a folder (e.g. `ai_log/`) with the prompts you gave Claude Code / Codex / ChatGPT and a short note on what the agent produced, what you kept, and what you fixed by hand.
> 7. Report — a short write-up (PDF or Markdown, at most 4 pages) with the findings, what worked, what did not, and what you learned about working with an AI coding agent.
> 8. Final presentation slides — your PowerPoint (.pptx) or PDF in a `slides/` folder.
>
> Repeatability is a grading requirement
> I will clone your repository on a clean machine and follow your README. Your project passes the repeatability check if I can run it without editing any code and obtain the same numbers (to rounding) that you report. To make that possible:
>
> * Fix all random seeds (train/test splits, model initialization, sampling).
> * Use relative paths only — nothing that points to your own laptop (`C:\Users\…`, `/Users/…`).
> * Provide a single entry point (for example `python run_all.py` or "run the notebooks in this order: 1, 2, 3").
> * Do not depend on anything that is not in the repository or downloaded by your script (no secret files, no files emailed separately).
> * If the full run takes longer than 30 minutes, include a smaller "quick" configuration that finishes in a few minutes and reproduces a reduced version of your results.
> * Keep API keys out of the repository; read them from environment variables and say so in the README.
>
> Repository access
> The repository must be public on GitHub so that I (and your classmates) can clone it. Commit history matters: I expect to see commits from every team member over the life of the project, not one upload on the last day.
> Grading
>
> * 30% — Repeatability check (runs from a fresh clone, same numbers)
> * 30% — Technical quality (data understanding, preprocessing, modeling, evaluation)
> * 20% — Results and analysis (does the project reach its proposed goal; honest discussion of failures)
> * 20% — README, report, and AI-agent log (clarity, completeness, your own words)
>
> The written parts must be your own writing. The code may be produced with the AI agent, but you are responsible for understanding and being able to explain every line of it.

Other student messages in session 1: "read all this very carefully" (the attachment did not arrive), then the ChatGPT specification (`02_chatgpt_project_spec_session1.md`) with five screenshots of the ChatGPT conversation.
