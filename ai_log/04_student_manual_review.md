# 04 — Student review and development record

**Student:** Mohamed Suliman  
**Project:** RoomSense AI

## Prompts and project direction
The assignment requirements were provided to ChatGPT, followed by requests for an original, manageable machine learning project and a detailed implementation specification for Claude. The selected topic was camera-free room occupancy estimation, with an experiment comparing different combinations of environmental sensors. The full implementation and revision prompts are preserved in `prompts/`.

## What the coding agents produced
Claude generated the Python pipeline, dataset processing, classification models, sensor-combination experiments, evaluation metrics, figures, dashboard, tests and presentation. ChatGPT assisted with planning, reviewing the submitted outputs, revision instructions and formatting the report and repository documentation.

## What was retained
The project retained the UCI dataset, five classification approaches, chronological and random evaluation, the 31 sensor-modality combinations, and the analysis of low-light prediction failures. The revised presentation and dashboard were also retained.

## Issues identified and corrections requested
The first project version contained inconsistent descriptions of the number of occupied recording dates and the macro F1 calculation. The comparison between random and chronological evaluation also needed more careful interpretation. A revision request was prepared with ChatGPT and provided to Claude. Claude corrected the descriptions, added fixed-four-class macro F1, expanded the error analysis and improved the presentation and dashboard. These were agent-implemented corrections, not independently hand-written student code changes.

## Verification and contributions
The conversation documents the student providing the assignment, requesting project specifications and revisions, uploading the original and revised outputs, supplying a revised report draft, requesting report formatting and creating a GitHub account. The agent logs document automated verification, including 36 passing tests and Claude's reported fresh-environment reproduction. See `06_revision_session.md` and `07_submission_preparation.md` for details and limitations.

No independent student execution of the Python pipeline, line-by-line code review or manual source-code correction has been confirmed. Agent verification is not a substitute for student verification.

## Personal reflection — student to confirm or supplement
The development process illustrates why generated code and reported results need to be checked. The initial output required revisions even though the code appeared functional. The distinction between random and chronological evaluation, and the failure of the model under low-light conditions, are important examples of why strong scores alone do not demonstrate real-world reliability.

## Remaining personal checks
- [ ] Run the project in the pinned environment on my computer.
- [ ] Compare the regenerated results with the README.
- [ ] Review the important Python modules and understand the evaluation metrics.
- [ ] Try the dashboard and practice the presentation.
- [ ] Confirm the written reflection represents my own experience.

No unverified manual changes or test results are claimed in this record.
