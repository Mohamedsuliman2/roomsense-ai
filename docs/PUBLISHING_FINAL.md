# Final publishing steps (Mac)

1. Extract the final ZIP. Do not delete the hidden `.git` folder.
2. Confirm the professor accepts the RoomSense topic and late submission. Confirm team members and course details. Review the report and README for compliance with the student-writing rule. Complete `ai_log/04_student_manual_review.md` using only actions you actually performed.
3. Install Python 3.11 if needed. Open Terminal in the extracted repository and run:
   ```bash
   python3.11 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   python run_all.py
   python -m pytest -q
   ```
   Compare the results with README. Record your actual experience in the manual review log. If a command fails, save the error; do not claim it passed.
4. Install GitHub Desktop from https://desktop.github.com/download/ and sign in to Mohamedsuliman2. Select File > Add Local Repository and select the extracted `roomsense-ai` folder (the one containing `run_all.py`).
5. Review the uncommitted changes, complete your personal edits, and commit with an honest message such as `Integrate report and review submission materials`. The earlier history remains intact.
6. Select Publish repository. Name it `roomsense-ai`. Uncheck Keep this code private. Verify that you are allowed to publish all files and that there is no private information or credential in the files or history. Publish.
7. Open https://github.com/Mohamedsuliman2/roomsense-ai in a private browser window. Confirm that the README, report, code, results, and slides are accessible. Submit that URL only after it works.

No GitHub publication has been performed by ChatGPT. Course and professor names were not supplied, so the cover identifies the assignment as Project 2 rather than inventing details. The exact pinned environment has not been independently installed on the student's Mac.
