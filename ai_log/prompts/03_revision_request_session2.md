# ROOMSENSE AI — COMPLETE PROJECT REVISION, QUALITY ASSURANCE, AND FINAL SUBMISSION

## 1. Your Role and Overall Objective

Act as a senior machine learning engineer, data scientist, software quality assurance engineer, GitHub repository maintainer, academic research assistant, professional PowerPoint designer, and user interface developer.

I have already completed an initial version of a university machine learning project called RoomSense AI.

I am providing you with:

- roomsense-ai.zip
- RoomSense_AI_Final_Presentation.pptx

Your job is to inspect the entire existing project, identify every weakness, correct technical and presentation issues, improve the overall quality, verify reproducibility, and prepare the project for final university submission.

I want this project to be as close to a 100/100 as possible under the professor's grading rubric.

Do not restart the project from scratch unless a specific component is fundamentally broken.

Preserve the existing research topic, valid experimental results, functional code, dataset, and authentic Git history.

Do not simply give me advice or a list of recommended improvements. Actually implement the improvements, modify the files, run the code, generate the updated deliverables, and verify your work.

The project should look like a thoughtful undergraduate research project with professional execution, not an unnecessarily complicated corporate software system.

It must also be easy for me to understand, explain, demonstrate, and defend in front of my professor.

---

# PART I — PROFESSOR'S EXACT REQUIREMENTS

## 2. Assignment Requirements

The professor requires a public GitHub repository containing:

1. README.md with the project title, team members, problem, dataset source, dataset size, license, methodology, final results table, and step-by-step reproduction instructions.

2. Python notebooks or scripts producing every result in the README, including data understanding, preprocessing, modeling, and analysis.

3. A requirements.txt or environment.yml file containing pinned package versions and the Python version.

4. The dataset itself, if redistribution is permitted, or a reliable download script.

5. Saved experimental results, figures, metrics tables, and small model artifacts.

6. An AI-agent log containing the actual prompts, what the AI generated, what was retained, and what the student corrected manually.

7. A short academic report, no more than four pages, discussing findings, successes, failures, and experience working with an AI coding agent.

8. Final PowerPoint presentation or PDF inside a slides directory.

The professor will clone the public GitHub repository onto a clean computer and follow the README instructions.

The code must execute without manual modifications and reproduce the reported numerical results to rounding.

The professor also expects an authentic commit history rather than a single final upload.

The written portions must be the student's own writing. AI-generated code is permitted, but I must understand and be able to explain it.

## 3. Grading Rubric

### Repeatability — 30%

Prioritize:

- Reliable fresh-clone execution.
- Pinned dependencies.
- Fixed random seeds.
- Relative paths.
- Automated data acquisition or a verified included dataset.
- One-command execution.
- Reproduction of actual saved results.

### Technical Quality — 30%

Prioritize:

- Data understanding.
- Appropriate preprocessing.
- Prevention of data leakage.
- Valid experimental design.
- Model selection.
- Appropriate evaluation metrics.
- Meaningful sensor-ablation experiments.
- Honest statistical interpretation.

### Results and Analysis — 20%

Prioritize:

- Meaningful experimental findings.
- Clear visualizations.
- Explanation of successful and unsuccessful approaches.
- Investigation of prediction errors.
- Limitations and potential applications.

### Documentation — 20%

Prioritize:

- Complete and understandable repository documentation.
- Accurate numerical tables.
- Well-organized report materials.
- Authentic AI-agent logs.
- Professional presentation.
- Clear reproduction instructions.

At the end of development, produce a rubric compliance matrix showing exactly how the finished project satisfies each requirement.

Do not guarantee a grade or claim that incomplete requirements are satisfied.

---

# PART II — PRESERVE THE RESEARCH IDENTITY

## 4. Project Information

Project name: RoomSense AI

Academic title:

RoomSense AI: Camera-Free Room Occupancy Estimation Through Environmental Sensor Optimization

Presentation title:

RoomSense AI

Presentation subtitle:

Can AI tell how many people are in a room without a camera?

Student: Mohamed Suliman

Repository name: roomsense-ai

Field:

- Applied machine learning
- Smart building technology
- Environmental sensor analysis
- Privacy-conscious occupancy monitoring

Primary research question:

Can machine learning estimate room occupancy without cameras, and how few types of environmental sensors are necessary?

Secondary research question:

How reliable are occupancy predictions when environmental conditions change between training and real-world testing?

These two research questions should remain central throughout the README, report, code, dashboard, and presentation.

## 5. Preserve the Main Research Story

The existing experiment produced an interesting unexpected result.

The models achieved very high performance when evaluated using randomly divided data but considerably lower performance when evaluated on a later recording session.

Light measurements were particularly informative during training and validation.

However, when people occupied the room with the lights turned off, the models frequently predicted that the room was empty.

This is an excellent demonstration of:

- Distribution shift.
- Spurious correlations.
- Limitations of machine learning.
- The importance of realistic evaluation.
- Why excellent benchmark performance does not guarantee reliable deployment.
- The trade-off between collecting more information and collecting useful information.

Do not conceal this failure.

Do not change the experimental design merely to obtain higher accuracy.

Do not replace disappointing results with more impressive-looking results.

Make this unexpected finding the central intellectual contribution of the project.

The presentation should communicate that discovering why a model fails can be more valuable than achieving a superficially impressive accuracy score.

---

# PART III — COMPLETE INITIAL AUDIT

## 6. Inspect Every Existing File

Before making changes, inspect the entire project directory.

Review:

- All Python scripts.
- Configuration files.
- Dataset files.
- Download scripts.
- Dataset checksums.
- Requirements files.
- Tests.
- Saved metrics.
- Saved predictions.
- Saved model artifacts.
- Generated figures.
- README.md.
- report.md.
- AI-agent logs.
- Presentation slides.
- Speaker notes.
- Dashboard files.
- Git history.
- Git ignore rules.
- Documentation.
- Existing study guides.

Identify:

- Incorrect code.
- Unused functions.
- Dead code.
- Redundant files.
- Outdated results.
- Inconsistent numerical claims.
- Missing documentation.
- Unfinished placeholders.
- Unnecessary complexity.
- Possible data leakage.
- Incorrect metric calculations.
- Broken relative paths.
- Missing dependencies.
- Environment incompatibilities.
- Chart readability issues.
- Slide design problems.
- Dashboard usability problems.

Create an audit summary documenting actual issues found.

Classify issues as:

- Critical: prevents submission or reproducibility.
- High priority: affects technical validity or reported findings.
- Medium priority: affects usability, clarity, or presentation.
- Low priority: cosmetic improvements.

Fix critical and high-priority issues first.

---

# PART IV — DATASET VALIDATION AND SCIENTIFIC ACCURACY

## 7. Verify the Dataset

The dataset should be the UCI Room Occupancy Estimation dataset.

Official source:

https://archive.ics.uci.edu/dataset/864/room+occupancy+estimation

DOI:

https://doi.org/10.24432/C5P605

Expected characteristics:

- 10,129 environmental observations.
- Five sensor modalities.
- Sixteen environmental measurement columns.
- Date and time fields.
- Four occupancy classes: zero, one, two, and three occupants.
- Measurements approximately 30 seconds apart.
- Creative Commons Attribution 4.0 International license.

Verify these facts against the official source and the actual dataset.

Confirm the correct dataset citation, author names, publication year, license, and attribution requirements.

Do not rely on citations from the previous presentation without checking them.

Confirm all actual column names.

Calculate:

- Total observation count.
- Missing values.
- Duplicate records.
- Number of dates.
- Recording periods.
- Number of occupied dates.
- Number of observations in each occupancy class.
- Minimum and maximum timestamps.
- Number of individual sensor columns.
- Number of sensor modalities.
- Measurement units.

The current presentation contains an inconsistency:

Slide 4 says people were present on only three days.

Slide 14 says people were present on only four days.

Determine which statement is correct from the actual data and correct every affected file.

## 8. Expected Occupancy Distribution

The existing project reports:

- Zero occupants: 8,228 observations.
- One occupant: 459 observations.
- Two occupants: 748 observations.
- Three occupants: 694 observations.

Verify these numbers programmatically.

If correct, ensure they appear consistently throughout all documentation.

Explain that approximately 81.2% of observations represent empty rooms.

This imbalance is important because a model that always predicts an empty room could achieve relatively high accuracy without learning anything meaningful about occupied rooms.

Do not confuse overall dataset proportions with test-set-specific proportions.

---

# PART V — EXPERIMENTAL DESIGN CORRECTIONS

## 9. Review Chronological Evaluation

The existing project reportedly uses December observations for training and validation and January observations for final testing.

Inspect the exact implementation.

Verify:

- Training timestamps precede validation timestamps.
- Validation timestamps precede test timestamps.
- No rows appear in multiple partitions.
- The same observations are not accidentally duplicated across partitions.
- All preprocessing is fitted only on the appropriate training data.
- Hyperparameter selection does not use final test performance.
- The temporal gap is correctly implemented.
- The final test session is genuinely held out.

Document:

- Exact training date ranges.
- Exact validation date ranges.
- Exact test date ranges.
- Number of observations per partition.
- Occupancy class counts per partition.
- Exact temporal gap.
- Reason for selecting the partition boundaries.

The existing January test set reportedly contains no one-person observations.

This is an important limitation.

Do not hide it.

Explain that the dataset is too limited to guarantee comprehensive chronological evaluation of every occupancy class.

Do not artificially insert, synthesize, duplicate, or move one-person observations into the final test session simply to make the metrics look more balanced.

## 10. Correct the Macro F1 Issue

The existing presentation incorrectly states that the chronological test macro F1 score averages all four classes.

The January test session reportedly contains observations from only three classes.

Inspect the actual metric implementation and determine exactly which class labels are included.

Produce both:

1. Observed-class macro F1, averaging classes supported by the evaluation partition.

2. Fixed-four-class macro F1, using the same four predefined labels consistently.

Clearly explain how classes with no true observations are handled.

Report the class support next to these metrics.

Explain that fixed-four-class macro F1 may penalize an absent class that cannot actually be evaluated in that session.

Do not portray either metric as a complete assessment of one-person prediction performance when no one-person test observations exist.

Correct the metric explanation in:

- README.
- Presentation.
- Report materials.
- Dashboard.
- Saved tables.
- Figure labels.
- Speaker notes.
- Study guide.

Use consistent terminology everywhere.

## 11. Improve the Random-versus-Chronological Comparison

The existing presentation reports approximately:

- Logistic Regression random test macro F1: 0.982.
- Logistic Regression chronological test macro F1: 0.551.

Verify both numbers.

Do not claim the full difference is caused solely by data leakage.

The difference may reflect:

- Similar neighboring observations.
- Temporal dependence.
- Different training sample compositions.
- Differences in occupancy class coverage.
- Changing environmental conditions.
- Changes in lighting behavior.
- Distribution shift.

Random splitting is not automatically invalid for every machine learning problem. Explain why it can be overly optimistic for this particular temporally structured dataset.

Where practical, add a sensitivity comparison using:

- Comparable training-set sizes.
- Consistent metric definitions.
- Explicit class coverage.

Do not alter the primary experimental design solely to improve the numerical outcome.

If a perfectly controlled comparison is not possible, explain that limitation.

---

# PART VI — MODELING AND SENSOR EXPERIMENTS

## 12. Audit the Existing Models

The project should compare:

- Majority-class Dummy Classifier.
- Logistic Regression.
- Decision Tree.
- Random Forest.
- Gradient Boosting.

Review each model.

Verify:

- Appropriate preprocessing.
- Correct feature columns.
- No target leakage.
- No timestamp leakage.
- Fixed random seeds.
- Valid model parameters.
- Reproducible predictions.
- Appropriate scaling for Logistic Regression.
- Proper separation between model development and evaluation.

Keep the models relatively simple and explainable.

Do not add neural networks, transformers, large language models, or unnecessary advanced algorithms unless there is a compelling scientific reason.

The current result that Logistic Regression outperforms more complex models on validation is interesting.

Preserve that result if verified.

Explain that model complexity does not automatically improve performance.

## 13. Validate the Sensor-Minimization Experiment

The project examines five sensor modalities:

1. Temperature.
2. Light.
3. Sound intensity.
4. Carbon dioxide.
5. Motion.

Five modalities produce 31 possible nonempty combinations.

Verify that all 31 combinations are unique and correctly generated.

The experiment should:

- Train comparable models for each combination.
- Use consistent preprocessing.
- Use the same validation data.
- Use the same model configuration unless a documented experimental reason requires otherwise.
- Compare macro F1 scores.
- Select the strongest configuration for each sensor-group count using validation performance.

The existing experiment uses a tolerance of 0.03 macro F1 relative to the full-sensor configuration.

Preserve this criterion.

Verify that it is applied as an absolute score difference rather than a relative percentage decrease.

The existing project reports approximately:

- Light-only validation macro F1: 0.999.
- Full-system validation macro F1: 0.973.
- Light-only test macro F1: 0.548.
- Full-system test macro F1: 0.551.

Verify these results against actual metrics and prediction files.

Do not claim that light alone is universally sufficient.

Use a scientifically defensible conclusion:

Light measurements preserved nearly the same performance as the complete sensor system in this dataset, but neither configuration generalized reliably to the later recording session.

Clarify that one sensor modality does not necessarily mean one physical sensor. Light-only modeling may use multiple light measurement columns.

## 14. Review Exploratory Post-Hoc Testing

Inspect whether the existing project evaluated all 31 sensor combinations on the final test set.

If it did, distinguish between:

- Configurations selected independently using validation data.
- Exploratory test-set analysis conducted after primary evaluation.

Do not use post-hoc test performance to select a new primary model.

Do not present the highest exploratory test result as an independently validated result.

Clearly label exploratory findings.

Document that repeated inspection of the final test set limits its usefulness as a completely untouched evaluation dataset.

Do not rewrite the experimental history to imply that exploratory analysis never occurred.

## 15. Privacy-Oriented Configurations

Verify the existing comparisons between:

- All five sensor modalities.
- All modalities except motion.
- All modalities except motion and sound.

The existing presentation reports approximately:

- All five: 0.551 test macro F1.
- Without motion: 0.569.
- Without motion and sound: 0.584.

Verify these results and the metric definitions.

Explain that removing certain measurements may reduce the types of information collected.

However, this project does not establish:

- Formal privacy guarantees.
- Anonymity guarantees.
- Actual energy savings.
- Installation cost savings.
- Commercial deployment readiness.

Avoid unsupported claims.

---

# PART VII — MAKE THE FAILURE ANALYSIS EXCEPTIONAL

## 16. Investigate the Lighting Failure

This should be the most compelling part of the finished project.

The existing presentation states that 184 of 201 three-person observations were predicted as an empty room.

Verify this directly from the saved predictions.

If accurate, calculate the corresponding percentage and report it clearly.

Investigate:

- Exact timestamps of the affected observations.
- Actual occupancy.
- Predicted occupancy.
- Light intensity.
- CO2 concentration.
- Temperature.
- Sound intensity.
- Motion readings.
- Whether the errors occurred during the same recording period.
- Whether comparable low-light occupied examples existed during training.

The existing presentation reports:

- A prolonged occupied period with low lighting on January 10.
- CO2 increasing from approximately 370 to 760 ppm.
- Motion detected in approximately 77% of relevant readings.
- December training and validation observations rarely containing occupied rooms with comparably low lighting.

Verify each claim.

Define how light measurements are summarized. For example, whether a light threshold refers to the mean, maximum, or another statistic across the four light channels.

Do not say the lights were definitively switched off unless the dataset or measured light values support that conclusion.

It may be more precise to describe this as a low-light occupied period.

Create a dedicated error-analysis section showing:

1. What the AI predicted.
2. What actually happened.
3. What the environmental measurements looked like.
4. Why reliance on light is a plausible explanation.
5. What additional evidence would be needed to establish the cause.

Distinguish observed data from interpretations.

## 17. Create an Intuitive Failure Comparison

Create a professional comparison graphic using two verified observations.

Example A:

- Occupied room.
- Higher light measurements.
- Actual occupancy: three.
- Model prediction: three.

Example B:

- Occupied room.
- Lower light measurements.
- Actual occupancy: three.
- Model prediction: zero.

Use actual dataset values.

Create two side-by-side room illustrations.

One room should have brighter lighting, and the other should have dimmer lighting.

Both should contain three illustrated occupants.

Clearly label the images as conceptual illustrations of the recorded conditions, not actual photographs of the experimental room.

The visual should communicate the failure within five seconds.

Add the actual recorded measurements beneath the illustrations.

This should become one of the most memorable slides in the presentation.

## 18. Improve Error Metrics

In addition to macro F1, report:

- Accuracy.
- Balanced accuracy.
- Precision.
- Recall.
- Weighted F1.
- Mean absolute occupancy error.
- Within-one-person accuracy.
- Per-class support.
- Confusion matrix.
- Empty-versus-occupied classification performance.

Specifically calculate:

- Percentage of occupied observations predicted as empty.
- Percentage of empty observations predicted as occupied.
- Percentage of three-person observations predicted as empty.
- Average occupancy prediction error.

Do not describe the model as reliable for room availability simply because it identifies empty rooms correctly.

A system that incorrectly identifies occupied rooms as empty would be problematic for real-world study-room availability applications.

Make that distinction explicit.

---

# PART VIII — REPRODUCIBILITY AND SOFTWARE QUALITY

## 19. Complete Clean-Environment Verification

This is the highest-priority engineering task because repeatability represents 30% of the grade.

Create a clean temporary copy of the repository.

Do not rely on existing generated artifacts, the current Python environment, or previously installed packages.

Perform the following:

1. Verify the exact Python version.
2. Create a fresh virtual environment.
3. Install all pinned dependencies.
4. Run the complete project.
5. Run the automated tests.
6. Compare regenerated numerical results with the original saved results.
7. Confirm all expected files are generated.
8. Verify that the required data is available from the repository or official download process.
9. Test quick mode.
10. Test the optional demonstration.
11. Test any presentation-generation scripts.

Use:

python run_all.py

And:

python -m pytest -q

A previous review reported 29 passing automated tests.

Do not assume those tests still pass after modifications.

Run them again.

Add tests where meaningful rather than simply increasing the number of tests.

If the environment prevents package installation, network access, or another necessary operation, explicitly report the blocker.

Never claim that fresh-environment reproduction passed unless you actually executed it successfully.

## 20. Dependency Management

Inspect requirements.txt.

Verify that:

- Every required dependency is present.
- Every dependency is pinned to a specific version.
- Every specified version is publicly available.
- The package versions are compatible.
- Unused packages are removed.
- Optional dashboard dependencies are separated where practical.
- Python version requirements are documented.

Do not unnecessarily upgrade dependencies if the original versions already work.

Avoid installing an enormous collection of packages that are not used by the project.

Generate a tested dependency lock or equivalent reproducible package specification.

Record the environment used during successful execution.

## 21. File Paths and Portability

Search the entire repository for machine-specific file paths.

Remove or replace paths such as:

- /Users/...
- /home/...
- C:\Users\...
- /mnt/data/...
- Personal desktop folders.

The repository must work from an arbitrary directory.

Use pathlib and paths relative to the project root.

Make sure paths work on macOS, Windows, and Linux.

Do not require the professor to edit a configuration file before running the project.

## 22. Deterministic Execution

Verify:

- Central random seed.
- Deterministic data splitting.
- Model random_state settings.
- Deterministic feature ordering.
- Stable combination generation.
- Stable model-selection tie breaking.
- Consistent metric rounding.
- Controlled parallelism where relevant.

Use the existing seed of 42 unless there is a valid reason to change it.

Ensure repeated executions produce the same reported metrics to rounding.

Execution times and generated timestamps do not need to match exactly.

Do not include unstable runtime values in reproducibility comparisons.

## 23. Improve the Single Entry Point

The main execution command should remain:

python run_all.py

Make the command automatically:

1. Validate the environment.
2. Locate the dataset.
3. Validate the dataset checksum.
4. Load and preprocess the data.
5. Establish the data partitions.
6. Generate exploratory analysis.
7. Train the required models.
8. Perform sensor experiments.
9. Evaluate predictions.
10. Generate all required metrics.
11. Generate all figures.
12. Save selected model artifacts.
13. Produce a readable results summary.
14. Record run metadata.

Provide clear terminal output indicating the current stage.

Do not require the professor to manually run ten different scripts.

Optional dashboard execution should remain separate.

## 24. Quick Mode

Verify that:

python run_all.py --quick

works correctly.

Quick mode must:

- Execute a smaller but valid experiment.
- Finish considerably faster than the full run.
- Generate clearly labeled reduced results.
- Avoid overwriting the primary experimental results.

Document the actual measured runtime of both modes.

Do not invent runtime estimates.

---

# PART IX — RESULTS AND VISUALIZATION QUALITY

## 25. Standardize All Figures

Inspect every existing chart.

Retain useful charts.

Remove redundant or misleading figures.

All publication-quality charts should use:

- Consistent fonts.
- Consistent color assignments.
- Large axis labels.
- Clear titles.
- Correct units.
- Legible legends.
- Appropriate axis ranges.
- Sufficient contrast.
- Clean backgrounds.
- Consistent decimal precision.
- Professional spacing.

Save high-resolution PNG and SVG versions when appropriate.

Use a consistent visual identity:

- Navy: #0F172A.
- Dark slate: #1E293B.
- Teal: #14B8A6.
- Cyan: #38BDF8.
- Amber: #F59E0B.
- Red: #EF4444.
- White: #FFFFFF.
- Light gray: #E2E8F0.

Use color consistently to represent the same concepts.

For example:

- Actual occupancy: dark navy.
- Predicted occupancy: amber.
- Correct predictions: teal.
- Incorrect predictions: red.
- Chronological test: amber.
- Random test: blue.

Do not use misleading truncated axes or inconsistent metric scales.

## 26. Essential Figures

Ensure the final project contains:

1. Occupancy class distribution.
2. Temperature by occupancy.
3. Light intensity by occupancy.
4. CO2 concentration by occupancy.
5. Sensor correlation heatmap.
6. Chronological data partition visualization.
7. Main model comparison.
8. Confusion matrix.
9. Random versus chronological comparison.
10. Single-modality comparison.
11. Sensor-count versus performance trade-off.
12. Grouped permutation importance.
13. Privacy-oriented sensor comparison.
14. Actual versus predicted occupancy over time.
15. Detailed lighting failure analysis.

Generate every figure from actual data and saved model results.

Do not manually create charts containing numbers that are disconnected from the experimental pipeline.

Use illustrative diagrams only when appropriate and label them as illustrations.

## 27. Improve the Main Results Table

Create a central results table containing:

- Model name.
- Validation accuracy.
- Validation macro F1.
- Chronological test accuracy.
- Chronological test observed-class macro F1.
- Chronological test fixed-four-class macro F1.
- Balanced accuracy.
- Mean absolute occupancy error.
- Within-one-person accuracy.

Create a separate random evaluation table.

Create a separate sensor-reduction table.

Do not overwhelm the presentation with every metric.

The README and detailed result files can contain comprehensive tables, while presentation slides should focus on the most meaningful numbers.

Use the same source CSV files for all numerical results throughout the project.

Where possible, automatically generate result tables and slide values from these files to prevent inconsistent manual copying.

---

# PART X — PROFESSIONAL INTERACTIVE DASHBOARD

## 28. Dashboard Design Objective

Improve the existing Streamlit dashboard so it resembles a polished smart-building analytics application.

The dashboard is for demonstration purposes only.

It should explicitly state:

Historical sensor data demonstration — not connected to live physical sensors.

Do not make the dashboard so complex that it becomes difficult to launch or demonstrate.

The dashboard should be optional and must not interfere with the primary machine learning pipeline.

## 29. Dashboard Visual Identity

Use a dark navy technology theme.

Design:

- Clean header.
- RoomSense AI branding.
- Teal accent colors.
- Readable typography.
- Consistent spacing.
- Clear navigation.
- Responsive content.
- High-contrast prediction displays.

Avoid:

- Excessive gradients.
- Distracting animations.
- Cluttered layouts.
- Huge blocks of explanatory text.
- Unnecessary emojis.
- Fake live sensor indicators.
- Claims that the app is commercially deployed.

## 30. Dashboard Layout

### Header

RoomSense AI

Camera-Free Occupancy Intelligence

Include a short explanatory subtitle:

Explore how environmental measurements can be used to estimate room occupancy.

### Sidebar

Include:

- Historical observation selector.
- Recording timestamp.
- Sensor configuration selector.
- Example category selector.
- Reset control.

Example categories:

- Empty room.
- Correct occupied-room prediction.
- Low-light prediction failure.
- Additional verified observations.

Do not offer a one-person chronological test example if none exists.

If displaying one-person examples from validation or random evaluation, label the source partition clearly.

### Main Prediction Panel

Display:

- Predicted occupancy.
- Actual occupancy, initially hidden if demonstration mode is enabled.
- Prediction correctness after reveal.
- Model configuration.
- Class probability estimates.

Label probabilities appropriately.

Do not describe uncalibrated model probabilities as guaranteed confidence.

### Room Illustration

Create a simple top-down room diagram containing:

- Walls.
- Table.
- Chairs.
- Environmental sensor icons.
- Zero to three human figures.

The number of illustrated people should correspond to the selected prediction.

After revealing the true label, display actual occupancy separately.

Use SVG or another lightweight graphical approach.

### Environmental Measurements

Display:

- Temperature.
- Light intensity.
- Sound intensity.
- CO2 concentration.
- Motion detection.

Use verified units.

Clearly indicate whether displayed values are individual measurements or aggregated values.

### Model Comparison

Display predictions side by side from:

- Full five-modality model.
- Light-only model.
- Selected additional reduced configuration.

Use separately trained models.

Do not simulate sensor removal by feeding zero values into a model trained using all sensors.

### Prediction Failure Panel

Include a dedicated explanation for the verified low-light failure case.

Show:

- Actual occupancy.
- Predicted occupancy.
- Light measurements.
- CO2 readings.
- Motion readings.

Explain that the model may have relied too strongly on light.

### Research Results Tab

Include:

- Model comparison chart.
- Confusion matrix.
- Sensor efficiency chart.
- Random versus chronological evaluation.
- Major limitations.

## 31. Dashboard Reliability

Test the dashboard by launching it.

Inspect:

- Layout rendering.
- Model loading.
- Data loading.
- Example selection.
- Prediction functionality.
- Actual-label reveal.
- Sensor comparison.
- Error handling.

If Streamlit cannot be launched in the available environment, document the limitation.

Provide a working command-line demonstration as a fallback.

Capture a genuine screenshot of the working dashboard if possible.

Use that screenshot in the updated presentation.

Do not generate a mockup and label it as a screenshot of a functioning application.

---

# PART XI — POWERPOINT REDESIGN

## 32. Presentation Goals

Redesign the existing presentation into a professional, visually engaging undergraduate research presentation.

The presentation should be suitable for approximately 8–10 minutes unless a different course requirement is provided.

Aim for approximately 13–15 slides.

The audience should understand the research question, experimental process, findings, and main failure even if they have little knowledge of machine learning.

The presentation should tell one coherent story:

1. Can we count people without cameras?
2. What environmental information is available?
3. Can fewer sensors perform just as well?
4. What happens when the environment changes?
5. What does the unexpected failure teach us?

Avoid turning the presentation into a long explanation of Python code.

The presentation should communicate the research, not the software implementation details.

## 33. Design Requirements

Use:

- 16:9 widescreen.
- Consistent navy and teal visual theme.
- Large, readable typography.
- Minimal text.
- Generous whitespace.
- Strong visual hierarchy.
- Professional diagrams.
- High-resolution charts.
- Consistent icon styling.
- Carefully aligned elements.
- Consistent footer treatment.
- Clear slide numbers.

Recommended typography:

- Headings: approximately 32–44 pt.
- Body text: approximately 20–26 pt.
- Key statistics: approximately 48–72 pt.

Adjust as necessary for the actual slide dimensions.

Avoid:

- Tiny text.
- Paragraphs on slides.
- Inconsistent alignment.
- Charts squeezed into small spaces.
- Generic stock photos.
- Decorative shapes that do not communicate anything.
- Excessive gradients.
- Unnecessary visual effects.
- Repetitive layouts.
- Excessive bullet points.
- Unverified claims.

Use conceptual illustrations when they clarify the experiment.

If externally sourced images or icons are used, verify the usage rights and maintain attribution where required.

Do not present AI-generated images as photographs of the actual experimental room.

## 34. Slide-by-Slide Instructions

### Slide 1 — Opening Hook

Title:

RoomSense AI

Subtitle:

Can AI tell how many people are in a room without a camera?

Student:

Mohamed Suliman

Create a strong visual showing a room with environmental sensors.

Use five small sensor icons:

- Temperature.
- Light.
- Sound.
- CO2.
- Motion.

Include a central prediction question:

How many people are inside?

Make the opening slide visually engaging and immediately understandable.

Leave course name and professor details clearly identified if they have not been provided. Do not invent them.

Speaker-note prompt:

Ask the audience whether they could determine how many people are inside a room without looking inside it.

### Slide 2 — The Real-World Problem

Title:

Counting people without watching them

Create two visual columns.

Left:

Camera-based occupancy monitoring.

Right:

Environmental sensor-based occupancy monitoring.

Explain that environmental sensors may provide occupancy-related information without recording images.

Include potential applications:

- Study-room availability.
- Smart classrooms.
- Building management.

Clearly describe these as potential applications, not measured project outcomes.

### Slide 3 — Research Question

Title:

How much information does AI actually need?

Display the five sensor modalities as large icons.

Show the core research question:

Can fewer sensor types provide nearly the same predictive performance?

Introduce the second question:

Will the model remain reliable when conditions change?

Use very little text.

### Slide 4 — The Dataset

Title:

10,129 measurements. One room.

Highlight:

- 10,129 observations.
- Five sensor modalities.
- Sixteen measurement columns.
- Four occupancy classes.

Include the verified occupancy distribution chart.

Highlight the approximately 81.2% empty-room class proportion.

Include a small, readable source citation.

Correct the inconsistency regarding occupied recording dates.

Explain why the class imbalance matters.

### Slide 5 — How RoomSense Works

Title:

From environmental signals to occupancy

Create a clean horizontal diagram:

Sensor measurements → Data preprocessing → Machine learning → Occupancy prediction

Show four output possibilities:

0, 1, 2, or 3 people.

Make this slide visually simple.

Do not display code.

### Slide 6 — Testing AI Realistically

Title:

A good test should resemble the future

Create a comparison of:

- Randomly shuffled observations.
- Chronologically separated observations.

Show why measurements collected close together may be similar.

Clearly show the later January recording session as the primary test set.

Mention that one-person observations are absent from this session.

Explain that random and chronological results differ for several possible reasons, including temporal dependence and changing conditions.

### Slide 7 — The Models

Title:

Five approaches to the same problem

Introduce:

- Majority-class baseline.
- Logistic Regression.
- Decision Tree.
- Random Forest.
- Gradient Boosting.

Use short, plain-language descriptions.

Include simple visual model icons or diagrams.

Highlight the validation-selected model using verified results.

Explain why the simplest model can sometimes perform best.

### Slide 8 — The First Surprise

Title:

Excellent benchmark performance did not transfer

Show the verified Logistic Regression comparison:

Approximately 0.982 random test macro F1.

Approximately 0.551 chronological test macro F1.

Verify these numbers before using them.

Clearly identify the metric and explain the difference in class coverage.

Use a large two-number comparison or a simple bar chart.

Do not label macro F1 as accuracy.

Explain that the chronological test provides a more challenging evaluation on later observations.

### Slide 9 — The Sensor Challenge

Title:

Five sensor types. Thirty-one combinations.

Show that each modality can either be included or excluded.

Visually display:

- One modality: five combinations.
- Two modalities: ten combinations.
- Three modalities: ten combinations.
- Four modalities: five combinations.
- Five modalities: one combination.

Show the total of 31.

Explain that configurations were selected using validation results.

Keep the mathematical explanation intuitive.

### Slide 10 — Main Research Finding

Title:

Light alone nearly matched all five sensor types

Create two visually comparable result panels.

Panel A:

Light-only configuration.

Panel B:

All five sensor modalities.

Show verified validation and test macro F1 values.

Include the sensor-count versus performance chart if readable.

Explain that fewer sensor modalities preserved nearly the same performance in this experiment.

Also emphasize that both configurations performed poorly under the later environmental conditions.

Avoid the claim that removing four sensor types had absolutely no cost.

### Slide 11 — Which Measurements Mattered?

Title:

The model depended heavily on light

Show grouped permutation importance.

Highlight the verified light importance result.

Explain in plain language:

When light information was disrupted, the model's validation performance decreased considerably.

Explain that correlated sensor measurements can complicate importance interpretation.

Do not treat feature importance as proof of causation.

### Slide 12 — The Biggest Discovery

Title:

Three people inside. AI predicted zero.

Create a dramatic but professional side-by-side comparison using actual historical examples.

Left:

Higher-light occupied observation.

Right:

Low-light occupied observation.

Both illustrations should depict three occupants.

Show actual occupancy and model predictions.

Include a concise key statistic:

184 of 201 three-person observations were reportedly classified as empty.

Verify the statistic before using it.

If correct, include the calculated percentage.

Explain that the model's reliance on a lighting pattern made it vulnerable when that pattern changed.

This should be the most memorable slide.

### Slide 13 — Demonstration

Title:

See RoomSense AI in action

Include a genuine screenshot of the working dashboard.

Explain how to select an observation, view predictions, reveal actual occupancy, and compare sensor configurations.

Include a compact static backup demonstration in case the live application fails.

The demonstration should take approximately one minute.

### Slide 14 — What Worked and What Did Not

Title:

Promising idea. Important limitations.

Use two columns.

What worked:

- Environmental measurements provided useful occupancy information.
- Sensor reduction preserved comparable performance.
- The model identified meaningful patterns.
- The evaluation revealed an important failure mode.

What did not work:

- Performance did not generalize reliably to later conditions.
- Low-light occupied rooms were frequently misclassified.
- One occupancy class was absent from the final test session.
- The dataset represents one room and a limited occupancy range.

Add one concise future improvement:

Collect more varied occupancy examples across different rooms and lighting conditions.

### Slide 15 — Conclusion

Title:

AI can learn from a room, but it can also learn the wrong thing

Summarize three evidence-based findings:

1. Camera-free occupancy estimation was feasible under familiar environmental conditions.
2. Light-only modeling nearly matched the complete sensor system in this experiment.
3. Changing lighting conditions exposed a major generalization weakness.

Include the public GitHub repository URL after publication.

Add a QR code only when the URL is confirmed.

End with:

Thank you — Questions?

## 35. Speaker Notes

Include meaningful speaker-note prompts on every slide.

Notes should:

- Explain the purpose of the slide.
- Identify the verified numbers to mention.
- Define important technical terms in simple language.
- Suggest natural transitions.
- Flag limitations.
- Identify likely professor questions.
- Help me understand the material.

Do not create a long, artificial script filled with technical jargon.

The speaker notes should be learning aids that I can personalize and practice in my own words.

## 36. Presentation Quality Assurance

Render every slide to an image or PDF where available.

Visually inspect every slide.

Verify:

- No clipped text.
- No overlapping objects.
- No off-slide elements.
- No broken images.
- No unreadable charts.
- No inappropriate font sizes.
- No missing speaker notes.
- No inconsistent numbers.
- No incorrect citations.
- No unresolved placeholders except explicitly documented missing personal information.

Provide a PDF version for convenient review in addition to the editable PowerPoint.

Keep the PowerPoint inside the repository's slides directory.

---

# PART XII — README AND RESEARCH REPORT

## 37. README Improvement

The README should be immediately useful to the professor.

Place reproduction instructions prominently.

Organize it as follows:

1. Project title.
2. Student or team members.
3. Brief project description.
4. Research questions.
5. Main findings.
6. Dataset source, size, license, and citation.
7. Experimental methodology.
8. Model comparison results.
9. Sensor-minimization results.
10. Error analysis.
11. Limitations.
12. Repository structure.
13. Python environment.
14. Installation instructions.
15. Full execution command.
16. Quick execution command.
17. Automated testing.
18. Dashboard instructions.
19. References.
20. AI-agent acknowledgment.

Provide exact tested installation commands.

Include instructions for macOS/Linux and Windows when needed.

Include numerical tables generated from the actual saved results.

Use relative image links so charts display correctly on GitHub.

Avoid unnecessarily long documentation that makes the reproduction instructions difficult to find.

Because the professor requires original student writing, identify narrative sections that I must personally complete.

Provide technical facts and section-specific writing guidance without falsely claiming that generated first-person writing represents my own work.

## 38. Four-Page Report Materials

The current report.md reportedly contains an incomplete outline.

Prepare a comprehensive factual reference packet enabling me to complete the report in my own words.

The final report must be no more than four pages.

Recommended structure:

### Page 1 — Introduction and dataset

Include:

- Research question.
- Project motivation.
- Dataset characteristics.
- Initial hypotheses.
- Potential applications.

Provide verified facts and an appropriate figure.

### Page 2 — Methodology

Include:

- Preprocessing.
- Training and validation approach.
- Chronological evaluation.
- Random evaluation.
- Models.
- Sensor-minimization experiment.
- Evaluation metrics.

Provide a concise workflow diagram.

### Page 3 — Results

Include:

- Main model comparison.
- Sensor-reduction findings.
- Generalization performance.
- Confusion matrix or main failure graphic.
- Verified numerical findings.

### Page 4 — Discussion

Include:

- What worked.
- What did not work.
- Interpretation of the lighting failure.
- Dataset limitations.
- Potential future improvements.
- Student reflection on using an AI coding agent.

Create a clean report template with clearly identified writing areas.

Create a separate results reference sheet explaining the actual evidence that belongs in each section.

Do not fabricate first-person reflections or personal contributions.

Provide suggested questions I can answer in my own language.

Once I supply my own written sections, help format the final report without changing its factual meaning or making claims I did not provide.

## 39. Suggested Report Reflection Questions

Include questions such as:

- Why did I choose this topic?
- What did I expect the model to learn?
- Which result surprised me most?
- What did I learn about random and chronological testing?
- Why was light so informative?
- Why did the model fail in the later session?
- What would I change about the dataset?
- Which parts of the implementation did the AI generate?
- Which outputs did I personally inspect?
- What did I personally test or correct?
- What did I learn about relying on AI-generated code?

Leave personal responses for me to complete honestly.

---

# PART XIII — AUTHENTIC AI-AGENT DOCUMENTATION

## 40. AI-Agent Log

The professor specifically requires documentation of AI involvement.

Preserve the existing actual logs.

Add a new entry covering this revision request.

Include:

- The complete prompt or an exact saved copy.
- Date of the actual development session.
- Files inspected.
- Issues discovered.
- Files modified.
- New code generated.
- Errors encountered.
- Debugging performed.
- Commands executed.
- Tests completed.
- Actual results.
- Remaining issues.

Distinguish between:

- AI-generated work.
- Student-provided instructions.
- Student-provided writing.
- Actual student manual corrections.
- Automated verification.

Do not invent student edits.

Do not create fake conversations.

Do not backdate activity.

Do not fabricate a personal account of what I learned.

Create a student manual-review checklist that I can complete after personally inspecting the code and outputs.

This should be honest and transparent enough to satisfy the professor's requirements.

---

# PART XIV — GITHUB REPOSITORY PREPARATION

## 41. Repository Organization

Inspect the existing directory structure and simplify it where appropriate.

A reasonable final structure is:

```text id="room-tree"
roomsense-ai/
├── README.md
├── requirements.txt
├── requirements-demo.txt
├── .python-version
├── .gitignore
├── LICENSE
├── run_all.py
├── config.py
├── report.md
│
├── data/
│   ├── README.md
│   ├── DATA_LICENSE.md
│   └── dataset files or download script
│
├── src/
│   ├── data_loading.py
│   ├── preprocessing.py
│   ├── modeling.py
│   ├── evaluation.py
│   ├── sensor_experiments.py
│   └── visualization.py
│
├── results/
│   ├── metrics files
│   ├── predictions
│   ├── run_metadata.json
│   └── figures/
│
├── models/
├── demo/
├── tests/
├── ai_log/
├── slides/
└── docs/
```

Do not rename functional files unnecessarily merely to match this suggested structure.

Preserve compatibility.

Remove actual unused files.

## 42. Repository Cleanliness

Ensure the repository does not contain:

- Virtual environments.
- Python cache directories.
- Personal operating-system files.
- Secret environment files.
- API credentials.
- Unnecessary temporary outputs.
- Large redundant model files.
- Duplicate datasets.
- Unnecessary dependency caches.
- Private personal information.
- Broken symbolic links.

Review .gitignore.

Check total repository size.

Keep necessary generated results because the professor explicitly requests them.

Ensure data redistribution complies with its license.

## 43. Git History

Preserve the existing authentic Git history.

Create meaningful new commits as actual revisions are completed.

Potential commit messages:

- Audit evaluation metrics and class coverage.
- Correct chronological evaluation documentation.
- Improve sensor-ablation analysis.
- Expand low-light prediction failure analysis.
- Refine reproducible execution and tests.
- Redesign occupancy demonstration dashboard.
- Revise presentation using verified results.
- Complete technical documentation and QA.

Do not create fake historical commits.

Do not impersonate student contributions.

If commits are agent-generated, document that accurately.

The student should make their own genuine commits when completing original writing, manual review, or actual project modifications.

## 44. Publishing the Repository

Prepare the project for publication to a public GitHub repository.

If authenticated GitHub access is available and I authorize publication, publish the repository and verify that it is public.

Otherwise, provide exact commands and instructions for me to publish the existing repository.

Preserve the existing Git history.

Do not expose credentials.

After the public URL exists:

- Update the README.
- Update the presentation.
- Generate a working GitHub QR code if appropriate.
- Verify that the repository can be accessed without signing in.

The final assignment submission is the public repository URL.

Do not claim that the repository is public unless its accessibility has been verified.

---

# PART XV — PREPARE ME TO PRESENT AND DEFEND THE PROJECT

## 45. Beginner-Friendly Study Guide

Create a separate document titled:

RoomSense AI — Presentation and Defense Study Guide

Explain the entire project as if I have limited machine learning experience.

Start with:

- What problem does the project solve?
- What exactly is the dataset?
- What are the five sensor modalities?
- What is the prediction target?
- What does the model learn?
- Why is this a classification problem?
- Why is the dataset imbalanced?
- Why is accuracy insufficient?
- What did the experiment discover?

Then explain the technical concepts:

- Supervised learning.
- Training data.
- Validation data.
- Test data.
- Data preprocessing.
- Feature scaling.
- Logistic Regression.
- Decision Trees.
- Random Forest.
- Gradient Boosting.
- Baseline models.
- Hyperparameters.
- Overfitting.
- Data leakage.
- Temporal dependence.
- Distribution shift.
- Spurious correlations.
- Precision.
- Recall.
- F1-score.
- Macro F1.
- Balanced accuracy.
- Confusion matrices.
- Permutation importance.
- Sensor ablation.
- Reproducibility.

Use RoomSense examples rather than abstract textbook definitions whenever possible.

## 46. Explain Every Major Python File

Create a file-by-file walkthrough.

For each important file, explain:

- What the file does.
- Why it is needed.
- What input it receives.
- What output it produces.
- How it connects to other files.
- What important functions do.
- What could go wrong.
- How it contributes to the final research results.

Also explain important lines and functions that a professor might ask about.

For example:

- Why random_state is set.
- How the target is separated from predictors.
- How sensor combinations are generated.
- Why preprocessing pipelines are used.
- How the chronological split works.
- How metrics are calculated.
- How model artifacts are saved.

Do not assume I understand code simply because it executes.

The professor requires me to understand and explain the implementation.

## 47. Professor Question Bank

Generate at least 35 realistic questions with concise and accurate answers.

Include easy, intermediate, and difficult questions.

Examples:

1. Why did you choose occupancy prediction?
2. What makes your project different from ordinary classification?
3. Where did your dataset come from?
4. How many observations are in the dataset?
5. How many features are used?
6. What are the five sensor modalities?
7. What does the target represent?
8. Why did you use classification instead of regression?
9. Why did you exclude timestamps from model input?
10. Why is the dataset imbalanced?
11. What is a baseline model?
12. What is Logistic Regression?
13. Why might Logistic Regression outperform Random Forest?
14. What is overfitting?
15. What is data leakage?
16. What is temporal dependence?
17. Why did you compare random and chronological splits?
18. Why are the two evaluations not perfectly comparable?
19. What is macro F1?
20. Why does the absence of the one-person class matter?
21. Why are there 31 sensor combinations?
22. How did you select the reduced sensor configuration?
23. Why did you use a 0.03 performance tolerance?
24. Which sensor was most informative?
25. What is permutation feature importance?
26. Does feature importance prove causation?
27. Why did the model fail under low-light conditions?
28. What is distribution shift?
29. What is a spurious correlation?
30. Could this model work in a different building?
31. Would this system actually save electricity?
32. Does it guarantee privacy?
33. What would you improve with more data?
34. What parts of the code were generated by AI?
35. How did you verify the AI-generated code?
36. How does the professor reproduce your project?
37. Why did you retain disappointing results?
38. What is your most important research finding?

Use the actual verified project results.

Do not invent answers involving personal work I have not performed.

## 48. Presentation Practice Guide

Create a simple presentation practice schedule.

For each slide, include:

- Main message.
- Important number to remember.
- Technical term to understand.
- Suggested time allocation.
- Likely audience question.
- Transition idea.

Create a one-page quick-reference sheet containing the key numbers and definitions.

Create a separate live demonstration guide.

Include a fallback plan if the dashboard does not launch during class.

---

# PART XVI — FINAL VERIFICATION

## 49. Numerical Consistency Audit

Search every relevant file for reported numerical results.

Verify consistency across:

- README.
- CSV files.
- JSON metadata.
- Report reference materials.
- Figures.
- Presentation slides.
- Speaker notes.
- Dashboard.
- Study guide.
- AI-agent logs.

Pay special attention to:

- 10,129 observations.
- Number of occupied dates.
- Occupancy class counts.
- Five sensor modalities.
- Sixteen measurement columns.
- Thirty-one sensor combinations.
- Chronological split sizes.
- Random split sizes.
- Validation macro F1.
- Random test macro F1.
- Chronological observed-class macro F1.
- Chronological fixed-four-class macro F1.
- Full-sensor performance.
- Light-only performance.
- Low-light prediction errors.
- False-empty rates.
- Test-set class coverage.

Create a central source of truth for numerical results.

Do not manually correct one slide while leaving conflicting values elsewhere.

## 50. Final Acceptance Tests

Before considering the technical project complete, verify:

### Dataset

- Correct source.
- Correct license.
- Correct checksum.
- Correct schema.
- Correct class counts.

### Code

- Runs without manual edits.
- Uses relative paths.
- Uses fixed random seeds.
- Contains no obvious dead code.
- Generates all required results.

### Machine Learning

- Valid train-validation-test separation.
- Appropriate preprocessing.
- No target leakage.
- No accidental timestamp leakage.
- Transparent metric definitions.
- Honest model selection.
- Correct sensor experiments.

### Reproducibility

- Tested clean environment.
- Pinned dependencies.
- Complete full execution.
- Working quick mode.
- Matching regenerated metrics.
- Passing automated tests.

### Results

- Saved numerical outputs.
- Saved figures.
- Correct error analysis.
- Consistent reported statistics.
- Appropriate limitations.

### Dashboard

- Launches successfully if supported by the environment.
- Loads real data.
- Produces valid predictions.
- Has clear historical-data labeling.
- Includes correct and incorrect examples.

### Presentation

- Actual PowerPoint file.
- PDF review version.
- Verified charts.
- No overlapping elements.
- Readable typography.
- Speaker notes.
- Accurate research conclusions.

### Documentation

- Exact reproduction commands.
- Dataset attribution.
- Complete factual references.
- Report writing template.
- Authentic AI-agent log.
- Student manual-review guidance.

### GitHub

- Authentic commit history preserved.
- Repository contains necessary files.
- No credentials.
- Public accessibility verified if published.
- Real URL inserted if available.

If any requirement cannot be verified, mark it as incomplete and explain why.

Do not silently skip failed acceptance tests.

---

# PART XVII — FINAL DELIVERABLES

## 51. Required Output Files

Return:

1. Updated roomsense-ai.zip containing the complete revised repository and genuine Git history if appropriate for the delivery format.

2. Updated RoomSense_AI_Final_Presentation.pptx.

3. RoomSense_AI_Final_Presentation.pdf.

4. Updated machine learning code.

5. Tested requirements.txt.

6. Verified dataset and license documentation.

7. Updated saved experimental results.

8. Updated publication-quality charts.

9. Improved interactive Streamlit dashboard.

10. Actual dashboard screenshot, if successfully captured.

11. Automated tests.

12. Reproducibility verification report.

13. Technical README materials.

14. Four-page report template and factual writing packet.

15. Updated authentic AI-agent logs.

16. Beginner-friendly study guide.

17. Code walkthrough guide.

18. Professor question bank.

19. One-page presentation cheat sheet.

20. GitHub publishing instructions.

21. Final rubric compliance matrix.

22. A short personal-action checklist showing everything I still need to complete.

Organize all files logically.

Do not create unnecessary duplicate deliverables.

Keep the repository's primary structure simple.

## 52. Final Completion Report

At the end, provide a structured completion report answering:

- What was wrong with the original project?
- What was corrected?
- Which files changed?
- What were the actual experimental results?
- Did any results change after correcting metric definitions?
- Which model was selected?
- Which sensor configuration was selected?
- How many tests passed?
- Did the clean-environment reproduction succeed?
- Did repeated runs reproduce the same numbers?
- What was the measured execution time?
- Does the dashboard work?
- Was the presentation visually inspected?
- Is the repository public?
- What limitations remain?
- What must the student personally complete?

Include evidence for important claims.

For example, include the actual terminal test summary rather than simply saying all tests passed.

## 53. Final Rubric Self-Audit

Create a table with:

- Grading category.
- Professor's requirement.
- Evidence in the repository.
- Verification performed.
- Current completion status.
- Remaining issue, if any.

Do not award yourself a fictional guaranteed score.

Be honest about incomplete written sections, missing publication authorization, unknown course details, or environment restrictions.

---

# PART XVIII — EXECUTION PRIORITIES

## 54. Work in This Order

Phase 1:

Inspect the existing project and identify problems.

Phase 2:

Correct experimental design descriptions, metric issues, and numerical inconsistencies.

Phase 3:

Verify the actual machine learning pipeline and improve the error analysis.

Phase 4:

Complete reproducibility and automated testing.

Phase 5:

Regenerate figures and results.

Phase 6:

Improve the dashboard.

Phase 7:

Redesign and verify the PowerPoint.

Phase 8:

Prepare technical documentation, report reference materials, and study guides.

Phase 9:

Update the AI-agent log and preserve authentic Git history.

Phase 10:

Complete the final acceptance tests and package all deliverables.

If resources or time are limited, prioritize the professor's mandatory requirements over optional dashboard features or decorative improvements.

## 55. Non-Negotiable Rules

- Do not fabricate experimental data.
- Do not fabricate model performance.
- Do not fabricate citations.
- Do not hide unfavorable results.
- Do not invent testing outcomes.
- Do not fabricate Git history.
- Do not backdate commits.
- Do not invent student contributions.
- Do not claim that AI-written personal reflections are my own work.
- Do not change the research question without a valid reason.
- Do not overcomplicate the machine learning models.
- Do not introduce unnecessary dependencies.
- Do not use private credentials.
- Do not claim that the project is submission-ready while mandatory requirements remain incomplete.
- Do not stop after giving recommendations.
- Actually execute the work and verify the resulting files.

The goal is to create a technically credible, original, visually professional, scientifically honest, fully reproducible university machine learning project that I can confidently understand and present.

Begin by auditing the existing files, then proceed through implementation, testing, and final delivery.