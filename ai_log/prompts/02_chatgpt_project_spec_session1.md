# ROOMSENSE AI
## How Much Can a Room Reveal Without a Camera?
### Complete Project Development Specification

---

## 1. Instructions to the AI Coding Agent

Act as a senior machine learning engineer, data scientist, software developer, research assistant, and technical presentation designer.

I am completing a university machine learning project. I need you to develop the complete technical implementation of a professional, original, reproducible machine learning project.

The project must be sophisticated enough to demonstrate meaningful technical understanding but simple enough for an undergraduate student to explain during a classroom presentation.

Do not simply provide suggestions or sample code. Create the actual project files, execute the code, troubleshoot errors, generate real experimental results, and verify that the project works.

Prioritize the following:

- Reproducibility
- Technical correctness
- Originality of the experiment
- Clear and understandable code
- Professional visualizations
- Meaningful findings
- Ease of presentation
- Compliance with the professor's grading requirements

The professor allows AI-generated code but requires students to write their own report, README narrative, and personal reflections. Therefore, generate technical documentation, factual results, structured writing outlines, and explanation notes for me to use when completing these sections myself.

Do not fabricate experimental results, personal experiences, citations, testing outcomes, or GitHub commit history.

---

## 2. Project Identity

**Project name:** RoomSense AI

**Full academic title:** RoomSense AI: Camera-Free Room Occupancy Estimation Through Environmental Sensor Optimization

**Presentation subtitle:** Can a room tell us how many people are inside without watching them?

**Student:** Mohamed Suliman

**Repository name:** roomsense-ai

**Project category:** Applied Machine Learning, Smart Buildings, Privacy-Conscious Technology, and Sensor Analytics.

**Primary programming language:** Python

**Primary machine learning library:** Scikit-learn

---

## 3. Project Concept

Traditional occupancy monitoring systems may use cameras or other technologies to determine whether people are present inside a building.

However, cameras can introduce privacy concerns, installation costs, and unnecessary data collection.

This project investigates whether machine learning can estimate the number of people inside a room using ordinary environmental measurements instead of images or video.

The model will use information such as:

- Temperature
- Light intensity
- Sound intensity
- Carbon dioxide concentration
- Passive infrared motion detection

The system will predict one of four occupancy classes:

- 0 people
- 1 person
- 2 people
- 3 people

The project will also investigate whether certain sensor types can be removed without substantially reducing prediction performance.

The central idea is not merely to predict occupancy. It is to determine how much environmental information is actually necessary to make reliable predictions.

This creates a practical trade-off between predictive performance and sensor requirements.

---

## 4. Research Questions

### Primary research question

Can machine learning accurately estimate room occupancy without cameras while using fewer environmental sensor types?

### Secondary research questions

1. Which machine learning model performs best when predicting the number of occupants?

2. Which environmental sensor types provide the most useful information?

3. Can a model using only two sensor types perform nearly as well as a model using all five?

4. How does performance change when motion sensors are removed?

5. Can occupancy be estimated using only relatively passive environmental measurements?

6. Does a randomly shuffled train-test split produce overly optimistic performance compared with a chronological split?

7. Are prediction errors typically off by one person, or do models frequently confuse empty and occupied rooms?

8. Can the system reliably distinguish empty rooms from occupied rooms even when its exact occupancy prediction is incorrect?

---

## 5. Hypotheses

### Hypothesis 1

Tree-based machine learning models will outperform Logistic Regression because environmental measurements may interact in nonlinear ways.

### Hypothesis 2

Light and carbon dioxide measurements will provide useful information for predicting occupancy.

### Hypothesis 3

A carefully selected combination of two or three sensor types may achieve performance close to that of the complete sensor system.

### Hypothesis 4

Randomly splitting time-series observations may produce higher performance estimates than chronological evaluation because nearby observations can be highly similar.

These are hypotheses, not predetermined conclusions. Report the actual outcomes even if they contradict the hypotheses.

---

## 6. Real-World Motivation

Consider the possible applications of this technology in:

- University libraries
- College classrooms
- Study rooms
- Office buildings
- Conference rooms
- Hospitals
- Smart homes
- Shared workspaces

A university could potentially use occupancy estimates to identify available rooms or improve scheduling.

Building managers could potentially use occupancy estimates when deciding when heating, air conditioning, or lighting is necessary.

The system may also reduce reliance on camera-based monitoring.

Do not claim that the project directly measures energy savings, installation costs, or privacy guarantees. Those outcomes are not included in the dataset and should be discussed only as potential applications.

Sound-level readings are not audio recordings. The dataset contains numerical sensor measurements, not recorded conversations.

---

## 7. Dataset

Use the Room Occupancy Estimation dataset from the UCI Machine Learning Repository.

Official dataset URL:

https://archive.ics.uci.edu/dataset/864/room+occupancy+estimation

Dataset DOI:

https://doi.org/10.24432/C5P605

Dataset characteristics:

- Approximately 10,129 observations
- 16 environmental measurement columns
- Two additional date and time fields
- One target variable
- Four occupancy classes
- Measurements collected approximately every 30 seconds
- Data collected in a controlled indoor room
- License: Creative Commons Attribution 4.0 International

Verify the actual dataset structure after downloading it.

Include attribution to the original dataset creators using the citation provided by UCI.

Do not substitute synthetic data or use an unrelated dataset.

### Expected feature groups

**Temperature**

- S1_Temp
- S2_Temp
- S3_Temp
- S4_Temp

**Light intensity**

- S1_Light
- S2_Light
- S3_Light
- S4_Light

**Sound intensity**

- S1_Sound
- S2_Sound
- S3_Sound
- S4_Sound

**Carbon dioxide**

- S5_CO2
- S5_CO2_Slope

**Motion detection**

- S6_PIR
- S7_PIR

**Time information**

- Date
- Time

**Target variable**

- Room_Occupancy_Count

Use the actual column names in the downloaded dataset and validate them programmatically.

Date and time should be used for chronological ordering, data understanding, and splitting, but should not be included as prediction features in the primary models.

---

## 8. Data Acquisition

Create an automatic dataset acquisition script.

The script must:

1. Download the dataset directly from its official source.
2. Create the necessary data directory.
3. Extract the appropriate file if the download is compressed.
4. Validate that the expected columns exist.
5. Validate the target labels.
6. Record the original dataset source.
7. Calculate and save a SHA-256 checksum.
8. Avoid downloading the dataset again when a verified local copy exists.
9. Provide clear error messages if downloading fails.
10. Use relative paths.

Because the dataset is small and licensed for redistribution with attribution, consider including a verified original dataset copy in the repository to make the project more reliable during grading.

Include the dataset citation and license information.

The project should not depend on private credentials, paid services, or secret files.

---

## 9. Exploratory Data Analysis

Perform a thorough but understandable exploratory analysis.

Calculate and save:

- Number of observations
- Number of features
- Number of missing values
- Number of duplicate records
- Data types
- Number of unique recording dates
- Recording time range
- Distribution of occupancy classes
- Minimum and maximum sensor measurements
- Means and standard deviations
- Potential outliers
- Class frequencies by recording date
- Correlations between numerical sensors

Distinguish repeated environmental measurements from accidental duplicate observations. Do not remove legitimate repeated measurements merely because the sensor values are identical.

### Required visualizations

**Figure 1: Occupancy distribution**

Create a bar chart showing the number of observations for each occupancy class.

**Figure 2: Temperature versus occupancy**

Create a boxplot showing how temperature measurements change with occupancy.

**Figure 3: Carbon dioxide versus occupancy**

Show whether CO2 concentration tends to differ between empty and occupied rooms.

**Figure 4: Light intensity versus occupancy**

Show whether light measurements contain useful predictive information.

**Figure 5: Sensor correlation heatmap**

Create a readable correlation matrix of environmental sensor features.

**Figure 6: Occupancy over time**

Show a chronological segment of occupancy labels alongside selected sensor readings.

**Figure 7: Sensor profiles**

Create a visualization showing how average standardized environmental measurements differ between occupancy classes.

Every figure must contain:

- Descriptive title
- Clearly labeled axes
- Appropriate units
- Readable legend when necessary
- Consistent visual styling
- High-resolution PNG output

Save the underlying numerical summaries when appropriate.

---

## 10. Data Preprocessing

Create a dedicated preprocessing module.

Perform the following:

- Parse Date and Time into a combined timestamp.
- Sort the observations chronologically.
- Validate numerical measurement columns.
- Investigate missing values.
- Confirm the target contains only expected occupancy classes.
- Remove accidental exact duplicate records only when justified.
- Keep legitimate repeated measurements.
- Separate predictors from the target.
- Exclude dates and timestamps from model input.
- Preserve a record of preprocessing decisions.

For models that require feature scaling, use Scikit-learn pipelines.

For missing values, use training-set-fitted imputation when necessary.

Never fit scalers, imputers, or feature selection procedures using the entire dataset before splitting.

Never allow information from the test set to influence preprocessing or model selection.

Avoid unnecessary transformations unless they improve the technical experiment.

---

## 11. Experimental Design and Data Leakage

This is one of the most important sections of the project.

Because the dataset contains measurements recorded approximately every 30 seconds, neighboring observations may be highly similar.

A random train-test split could place almost identical observations into the training and testing datasets.

That could make the model appear more accurate than it actually is.

### Experiment A: Primary chronological evaluation

Use approximately:

- First 60% of chronological observations for training
- Next 20% for validation
- Final 20% for testing

Where feasible, place boundaries between recording sessions or dates rather than splitting closely related observations.

Inspect class coverage in each partition.

If the default chronological split creates unsuitable partitions, establish an alternative session-based or chronological split that is scientifically defensible.

Document the final split and the reason for choosing it.

Do not silently replace chronological evaluation with random splitting simply because chronological performance is lower.

If one or more occupancy classes are absent from a partition, explicitly report this limitation and define how the evaluation handles it.

Use a temporal gap at split boundaries where practical, especially because the dataset contains a rolling CO2 slope measurement.

### Experiment B: Random evaluation

Create a conventional stratified random split for comparison.

Use random seed 42.

Use comparable training and test proportions.

Keep all other model settings as consistent as possible.

### Purpose of comparing the two

Determine whether ignoring chronological relationships leads to an overly optimistic estimate of performance.

Show the results of both approaches, but treat the chronological experiment as the primary evaluation.

This distinction should be one of the strongest technical aspects of the project.

---

## 12. Machine Learning Models

Train and compare the following models.

### Model 0: Majority-class baseline

Use DummyClassifier with the most_frequent strategy.

Purpose:

Determine how well an extremely simple prediction method performs without meaningful learning.

### Model 1: Logistic Regression

Use multiclass classification with appropriate feature scaling.

Purpose:

Provide a straightforward and interpretable machine learning model.

Suggested initial settings:

- Maximum iterations: 2000
- Random seed: 42 where applicable

### Model 2: Decision Tree

Purpose:

Provide an understandable model that can be visualized and explained through simple decision rules.

Control tree depth to reduce overfitting.

### Model 3: Random Forest

Purpose:

Investigate whether combining multiple decision trees improves prediction performance.

Suggested starting configuration:

- 100 estimators
- Fixed random seed
- Controlled maximum depth or minimum leaf size
- Conservative parallelism for repeatability

### Model 4: Gradient Boosting

Purpose:

Evaluate a more advanced ensemble method that learns by sequentially improving earlier predictions.

Use a manageable configuration suitable for a standard laptop.

### Model selection

Use only training and validation data to compare settings.

Use a small, documented hyperparameter search.

Possible parameters include:

- Maximum tree depth
- Minimum leaf size
- Number of estimators
- Logistic Regression regularization strength

Do not perform excessive hyperparameter searches.

Do not repeatedly modify the models after inspecting final test performance.

Record the selected settings for every model.

---

## 13. Original Research Experiment: Sensor Minimization

This is the central contribution of the project.

Instead of stopping after identifying the best-performing model, investigate how much sensor information is necessary.

Divide all measurement features into five groups:

1. Temperature
2. Light
3. Sound intensity
4. Carbon dioxide
5. Motion detection

Treat each group as one sensor modality, even when the group contains multiple individual measurement columns.

Do not describe two sensor modalities as exactly two physical sensors.

### Experiment 1: Complete sensor system

Train the selected model using all five sensor groups.

Use its validation performance as the reference for sensor reduction.

### Experiment 2: Individual sensor groups

Train the same model using:

- Temperature only
- Light only
- Sound intensity only
- CO2 only
- Motion only

This identifies which sensor modality provides the strongest individual predictive signal.

### Experiment 3: Two-sensor-group combinations

Evaluate all ten unique combinations:

- Temperature and light
- Temperature and sound
- Temperature and CO2
- Temperature and motion
- Light and sound
- Light and CO2
- Light and motion
- Sound and CO2
- Sound and motion
- CO2 and motion

### Experiment 4: Three-sensor-group combinations

Evaluate all ten possible combinations of three modalities.

### Experiment 5: Four-sensor-group combinations

Evaluate all five possible combinations of four modalities.

### Experiment 6: Sensor removal

Remove one modality at a time from the full configuration.

Measure how much validation performance changes.

This provides an interpretable sensor-ablation analysis.

There are 31 possible nonempty combinations of five sensor groups. Evaluate all 31 using a consistent model configuration and validation methodology.

Reuse results for the four-group ablation experiment rather than training unnecessary duplicate models.

Select the strongest combination for each sensor-group count using validation data only.

Evaluate those selected configurations on the untouched test set after all selections have been finalized.

### Main sensor-efficiency question

What is the smallest number of sensor modalities that achieves a validation macro F1 score within three percentage points of the full-sensor model?

For example, if the complete model achieves a macro F1 of 0.90, a reduced configuration would need at least 0.87 to satisfy this criterion.

These are explanatory example numbers, not expected experimental outcomes.

If no reduced configuration satisfies the criterion, report that honestly.

Report the actual test performance of the selected reduced configuration.

Create a final trade-off graph showing sensor-group count versus predictive performance.

This should be the central visual in the presentation.

---

## 14. Privacy-Oriented Experiment

Create a separate comparison between:

**Configuration A: Complete environmental system**

Uses temperature, light, sound intensity, CO2, and motion.

**Configuration B: No motion detection**

Uses temperature, light, sound intensity, and CO2.

**Configuration C: No motion or sound intensity**

Uses temperature, light, and CO2.

Compare their validation performance and report the final test performance for these predefined configurations.

The purpose is to determine whether occupancy estimation remains useful without motion or sound measurements.

Be careful with terminology. Removing sensors may reduce the kinds of information collected, but this experiment does not measure actual privacy risks or establish formal privacy guarantees.

---

## 15. Evaluation Metrics

Calculate the following for every primary model:

- Accuracy
- Balanced accuracy
- Macro precision
- Macro recall
- Macro F1-score
- Weighted F1-score
- Mean absolute occupancy error
- Per-class precision
- Per-class recall
- Per-class F1-score
- Confusion matrix

Use macro F1-score as the primary metric because class frequencies may be imbalanced.

Define how classes absent from evaluation partitions are handled. Report class support clearly.

### Mean absolute occupancy error

Because occupancy classes represent numerical counts, calculate the average absolute difference between predicted and actual occupancy.

For example:

- Actual occupancy: 3
- Predicted occupancy: 2
- Absolute error: 1 person

This metric makes model performance easier for a nontechnical audience to understand.

### Within-one-person accuracy

Calculate the percentage of predictions that are within one person of the actual occupancy count.

### Empty versus occupied accuracy

Convert the multiclass predictions into a binary decision:

- Zero people = empty
- One or more people = occupied

Calculate:

- Binary accuracy
- Precision
- Recall
- F1-score
- False-empty rate among actually occupied observations
- False-occupied rate among actually empty observations

This is particularly relevant for possible room availability applications.

---

## 16. Results and Analysis

Save a main model comparison table containing:

| Model | Accuracy | Macro F1 | Balanced Accuracy | MAE | Within-One Accuracy |
|---|---|---|---|---|---|
| Baseline | Actual result | Actual result | Actual result | Actual result | Actual result |
| Logistic Regression | Actual result | Actual result | Actual result | Actual result | Actual result |
| Decision Tree | Actual result | Actual result | Actual result | Actual result | Actual result |
| Random Forest | Actual result | Actual result | Actual result | Actual result | Actual result |
| Gradient Boosting | Actual result | Actual result | Actual result | Actual result | Actual result |

Generate separate tables for chronological and random evaluation.

Generate an additional table showing the results of the sensor-reduction experiment.

For every sensor combination, record:

- Sensor modalities included
- Number of modalities
- Number of measurement features
- Validation accuracy
- Validation macro F1-score
- Validation mean absolute error
- Difference from the full-sensor configuration
- Training duration
- Whether the configuration satisfies the sensor-reduction criterion

Clearly distinguish validation results from final test results.

Do not fabricate percentages.

Do not report the best test result from all 31 combinations as though that combination was selected independently of the test data.

---

## 17. Error Analysis

Examine actual incorrect predictions.

Determine:

- Which occupancy classes are easiest to predict?
- Which classes are most frequently confused?
- Are empty rooms usually recognized correctly?
- Are two-person and three-person rooms difficult to distinguish?
- Are mistakes associated with occupancy transitions?
- Does carbon dioxide remain elevated after occupants leave?
- Do stationary occupants create difficulties for motion-based predictions?
- Does the model perform differently during different recording sessions?

Investigate these questions using the available evidence.

Do not present possible explanations as established facts unless supported by the data.

Create a chronological plot showing actual versus predicted occupancy for a selected continuous test period.

Select the displayed period using a documented rule, not solely because it makes the model look good.

Include representative failures.

---

## 18. Model Interpretability

Generate permutation feature importance for the selected primary model.

Calculate importance using an appropriate held-out validation dataset.

Additionally, calculate grouped sensor importance by permuting or removing sensor groups using a documented method.

Discuss the limitations of feature importance when sensor measurements are correlated.

For the Decision Tree model, generate a simplified tree visualization showing the first few decision levels.

This should make it possible to explain the model during the presentation using intuitive questions such as:

- Is the light level high?
- Has CO2 concentration changed?
- Has movement been detected?

Actual decision rules must come from the trained model.

Do not invent threshold values.

---

## 19. Required Final Visualizations

Generate at least the following:

1. Occupancy class distribution
2. Temperature by occupancy
3. CO2 by occupancy
4. Light intensity by occupancy
5. Sensor correlation heatmap
6. Occupancy and sensor time-series plot
7. Model comparison chart
8. Best model confusion matrix
9. Sensor-group importance chart
10. Sensor-count versus performance trade-off chart
11. Single-sensor performance comparison
12. Privacy-oriented configuration comparison
13. Random versus chronological evaluation comparison
14. Actual versus predicted occupancy over time
15. Simplified decision tree

Use a consistent design system.

Suggested colors:

- Dark navy: #0F172A
- Teal: #14B8A6
- Light blue: #38BDF8
- Amber: #F59E0B
- White: #FFFFFF
- Light gray: #E2E8F0

Make the charts professional and presentation-ready.

Avoid unnecessary three-dimensional charts, excessive legends, distracting backgrounds, and unreadable labels.

Save charts at 300 DPI.

Where reasonable, also export SVG versions for the slides.

---

## 20. Interactive Demonstration

After completing the core machine learning project, build a lightweight demonstration using Streamlit if time and reproducibility permit.

The demonstration should be optional. Running the core project must not require starting the dashboard.

The demonstration should contain:

### Dashboard title

RoomSense AI — What Can a Room Tell Us?

### Section A: Live occupancy prediction

Allow the user to select an actual held-out dataset observation.

Display:

- Temperature readings
- Light readings
- Sound intensity readings
- CO2 measurements
- Motion indicators
- Predicted occupancy
- Actual occupancy
- Predicted class probabilities, labeled as model estimates rather than guaranteed confidence

Create a simple illustration of a room displaying zero, one, two, or three people based on the prediction.

### Section B: Sensor configuration comparison

Allow the user to switch between:

- Full sensor system
- Selected two-modality system
- Selected three-modality system
- No-motion configuration
- No-motion-or-sound configuration

Use separately trained models for these configurations.

Never simulate removing a sensor by simply setting its measurements to zero in a model that was not trained for that situation.

### Section C: Performance dashboard

Display:

- Model comparison table
- Confusion matrix
- Sensor reduction chart
- Feature importance

### Section D: Presentation examples

Provide a few genuine held-out observations for demonstrating:

- An empty room
- A room with one occupant
- A room with two occupants
- A room with three occupants
- An incorrect prediction

Use actual dataset records.

If dashboard development adds unnecessary complexity, prioritize the core assignment and create a simpler command-line demonstration instead.

---

## 21. Repository Structure

Create the following repository:

```text
roomsense-ai/
│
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
│   ├── download_data.py
│   └── raw/
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── exploratory_analysis.py
│   ├── splitting.py
│   ├── train_models.py
│   ├── evaluate_models.py
│   ├── sensor_experiments.py
│   ├── error_analysis.py
│   ├── visualizations.py
│   └── utilities.py
│
├── results/
│   ├── metrics_chronological.csv
│   ├── metrics_random.csv
│   ├── sensor_combinations.csv
│   ├── selected_sensor_results.csv
│   ├── privacy_comparison.csv
│   ├── feature_importance.csv
│   ├── predictions.csv
│   ├── data_summary.json
│   ├── run_metadata.json
│   └── figures/
│
├── models/
│   └── selected_model_artifacts
│
├── demo/
│   └── app.py
│
├── tests/
│   ├── test_data.py
│   ├── test_splits.py
│   ├── test_preprocessing.py
│   ├── test_models.py
│   └── test_reproducibility.py
│
├── ai_log/
│   ├── 01_project_planning.md
│   ├── 02_data_processing.md
│   ├── 03_model_development.md
│   ├── 04_debugging.md
│   ├── 05_results.md
│   └── 06_manual_review.md
│
└── slides/
    └── RoomSense_AI_Final_Presentation.pptx
```

You may simplify this structure if some files are unnecessary.

Do not create empty, redundant, or unused source files merely to match the diagram.

---

## 22. Single Entry Point

The project must execute using:

```bash
python run_all.py
```

This command must automatically:

1. Verify the Python environment.
2. Locate or download the dataset.
3. Validate the dataset.
4. Preprocess the data.
5. Generate exploratory analysis.
6. Establish reproducible data partitions.
7. Train the baseline and machine learning models.
8. Select model configurations using validation data.
9. Perform the sensor-minimization experiment.
10. Perform privacy-oriented experiments.
11. Evaluate the selected configurations.
12. Save all numerical results.
13. Generate every required figure.
14. Save selected model artifacts when appropriate.
15. Generate a concise technical results summary.
16. Record execution metadata.

Create an optional quick mode:

```bash
python run_all.py --quick
```

Quick mode should use smaller model configurations or fewer validation candidates while preserving the general workflow.

Clearly distinguish quick-mode outputs from full experimental results.

Do not allow quick mode to overwrite the primary results.

The complete project should ideally run within 30 minutes on an ordinary CPU-based laptop.

---

## 23. Reproducibility Requirements

The professor will clone the repository onto a clean computer.

The project must work without manually editing any code.

Implement the following:

- Fixed random seeds
- Relative paths
- Pinned dependencies
- Documented Python version
- Consistent model settings
- Deterministic data partitions
- Saved data checksums
- Clear dataset acquisition instructions
- Automatic directory creation
- Portable file handling
- No secret credentials
- No GPU requirement
- No dependency on my personal computer

Use a centralized random seed of 42.

Use deterministic sorting and stable ordering when selecting model configurations.

Where multithreading could affect numerical reproducibility, use conservative settings or document the limitation.

Store the following in run_metadata.json:

- Python version
- Package versions
- Random seed
- Dataset checksum
- Dataset dimensions
- Training partition size
- Validation partition size
- Testing partition size
- Selected model parameters
- Runtime
- Execution mode
- Data partition boundaries

Do not require runtimes, timestamps, or binary file checksums to match exactly between separate executions. Compare actual experimental metrics and prediction outputs.

---

## 24. Python Environment

Use Python 3.11 unless there is a documented compatibility reason to choose another version.

Use the following libraries where necessary:

- NumPy
- Pandas
- Scikit-learn
- Matplotlib
- Seaborn
- Joblib
- Pytest
- Python-pptx
- Streamlit, as an optional demonstration dependency

Choose compatible package versions, install them, and test the entire environment.

Generate pinned requirements files from the tested environment.

Do not invent dependency versions or claim compatibility without checking.

Separate optional dashboard dependencies from core machine learning dependencies.

---

## 25. Automated Testing

Create meaningful tests verifying that:

- The dataset loads correctly.
- Required columns exist.
- The target contains valid labels.
- Chronological ordering is correct.
- Training and testing indices do not overlap.
- Validation and testing indices do not overlap.
- No target column appears among model predictors.
- No timestamp leaks into primary model predictors.
- Sensor groups contain the expected features.
- Preprocessing is fitted only on appropriate training data.
- Models produce valid predictions.
- All required metrics are generated.
- All expected figures are saved.
- Repeated runs produce equivalent rounded results.

Run the tests using:

```bash
python -m pytest -q
```

Also perform a fresh-clone-style test using a separate directory and clean virtual environment.

Do not claim that a fresh-clone test was performed unless it actually was.

---

## 26. README Requirements

Prepare the technical structure and verified facts for a README containing:

1. Project title
2. Student and team member names
3. Problem description
4. Research questions
5. Dataset source
6. Dataset dimensions
7. Dataset license and attribution
8. Experimental methodology
9. Machine learning models
10. Sensor-minimization methodology
11. Model performance table
12. Sensor-minimization findings
13. Selected figures
14. Repository structure
15. Python version
16. Installation instructions
17. Execution instructions
18. Quick-mode instructions
19. Demonstration instructions
20. Known limitations
21. References

Include exact installation commands for macOS, Linux, and Windows.

Generate the technical performance tables directly from saved experimental results.

Provide me with clearly identified sections where I should write my own explanations.

Avoid promotional filler and unnecessarily long technical descriptions.

---

## 27. Four-Page Academic Report

Create a report outline limited to a maximum of four pages.

Provide actual experiment results and relevant graphs for me to incorporate into my own writing.

### Page 1: Introduction and dataset

Include:

- Project title
- Student name
- Motivation
- Research question
- Hypotheses
- Dataset characteristics
- Practical applications

Recommended figure: occupancy distribution.

### Page 2: Methodology

Include:

- Data preprocessing
- Chronological splitting
- Random split comparison
- Machine learning model selection
- Sensor-group experiments
- Evaluation metrics

Recommended figure: experimental workflow.

### Page 3: Results

Include:

- Main model performance table
- Full versus reduced sensor performance
- Most informative sensor combinations
- Confusion matrix discussion
- Chronological versus random evaluation findings

Recommended figure: sensor-count versus performance trade-off.

### Page 4: Discussion and reflection

Include:

- What worked
- What did not work
- Whether the hypotheses were supported
- Limitations
- Potential improvements
- Experience working with an AI coding agent

Provide reflection questions that I can answer based on what actually happened.

Do not manufacture a first-person account of my work.

The written report must remain within the professor's four-page limit.

---

## 28. Final PowerPoint Presentation

Create an actual PowerPoint file using Python-pptx or another suitable presentation-generation method.

Save it to:

slides/RoomSense_AI_Final_Presentation.pptx

Use the actual experimental charts and verified results.

### Visual identity

Style the presentation like a modern technology research presentation.

Use:

- 16:9 widescreen format
- Dark navy backgrounds
- Teal and light-blue accents
- White text
- Large typography
- Minimal text per slide
- Clean diagrams
- Consistent spacing
- Professional chart placement

Avoid generic stock photographs when diagrams or actual research figures communicate the idea better.

Do not place paragraphs of technical explanations on slides.

Include speaker-note prompts explaining the purpose of each slide and the verified findings. I will personalize these notes before presenting.

### Slide 1: Opening

Title:

RoomSense AI

Subtitle:

Can AI Tell How Many People Are in a Room Without a Camera?

Include:

- Student name
- Course information placeholder
- Simple room illustration showing environmental sensors

Make this slide visually memorable.

### Slide 2: The Problem

Explain:

- Buildings do not always know how many occupants are inside rooms.
- Camera-based monitoring can introduce privacy concerns.
- Environmental sensors may provide useful alternative information.

Use a simple comparison between a camera-based room and a sensor-based room.

### Slide 3: Research Question

Display the central question:

How few sensor types does AI need to estimate room occupancy?

Show five sensor categories visually.

Explain that the project is investigating both performance and sensor requirements.

### Slide 4: Dataset

Highlight:

- 10,129 observations
- Five sensor modalities
- Four occupancy classes
- Approximately 30-second measurement intervals

Include the actual occupancy distribution chart.

Use the verified dataset citation.

### Slide 5: How the System Works

Create a horizontal workflow:

Environmental measurements → Preprocessing → Machine learning → Occupancy prediction

Show the four possible output classes.

Keep the explanation understandable to a general audience.

### Slide 6: Preventing Misleading Results

Show the difference between random splitting and chronological splitting.

Explain why nearby time-series measurements may be similar.

Make the chronological evaluation the primary approach.

### Slide 7: Models

Introduce:

- Majority-class baseline
- Logistic Regression
- Decision Tree
- Random Forest
- Gradient Boosting

Use short descriptions explaining each model.

### Slide 8: Model Performance

Insert the actual model comparison chart.

Highlight the selected model using verified results.

Explain the importance of macro F1 rather than accuracy alone.

### Slide 9: The Sensor Challenge

Show all five sensor modalities.

Explain that the project evaluates all 31 possible nonempty modality combinations.

Visually demonstrate reducing the system from five modalities to fewer modalities.

### Slide 10: Main Finding

Insert the actual sensor-count versus performance graph.

Highlight:

- Full-sensor performance
- Selected reduced configuration
- Actual performance difference
- Number of modalities removed

Do not claim that fewer sensors are equally effective unless the results support that conclusion.

This should be the most important slide.

### Slide 11: Which Sensors Matter?

Insert the sensor importance chart.

Explain which measurements provided the most useful predictive information.

Discuss plausible interpretations without overstating causality.

### Slide 12: What the Model Gets Wrong

Insert the confusion matrix and one real incorrect prediction.

Discuss why distinguishing certain occupancy levels may be challenging.

Show that the project investigated failures rather than hiding them.

### Slide 13: Live Demonstration

Show a screenshot or illustration of the RoomSense dashboard.

Demonstrate selecting a real dataset observation and predicting occupancy.

Include the actual and predicted occupancy.

Provide a backup static example in case the live demonstration fails.

### Slide 14: Real-World Applications and Limitations

Potential applications:

- Study room availability
- Smart classrooms
- Building management

Limitations:

- One controlled room
- Limited occupancy range
- Sensor placement and calibration
- Time dependence
- No direct measurement of energy savings
- Unverified performance in other buildings

### Slide 15: Conclusion

Answer the original research question using actual results.

Include three concise evidence-based takeaways.

Display the public GitHub URL when available.

Include a QR code only after the repository URL is confirmed.

End with:

Thank you — Questions?

---

## 29. Presentation Demonstration Strategy

Prepare a simple classroom demonstration lasting approximately 60 seconds.

Suggested sequence:

1. Select a held-out observation.
2. Show its environmental sensor readings.
3. Ask the audience to guess how many people were present.
4. Reveal the AI prediction.
5. Reveal the actual occupancy.
6. Compare the prediction from the full-sensor model and a reduced-sensor model.
7. Explain whether the reduced configuration preserved useful predictive performance.

Prepare at least one incorrect example as well.

Do not use artificial measurements designed to guarantee the correct prediction.

---

## 30. Presentation Questions and Answers

Create a study guide helping me understand and answer questions about the project.

Include:

- What is machine learning?
- What is supervised learning?
- Why is this a classification problem?
- What is the target variable?
- What are the predictor variables?
- What is Logistic Regression?
- How does a Decision Tree work?
- What is Random Forest?
- What is Gradient Boosting?
- What is overfitting?
- What is data leakage?
- Why did we use chronological splitting?
- What is accuracy?
- What is macro F1?
- What is a confusion matrix?
- What is mean absolute error?
- What is permutation importance?
- Why did we compare sensor combinations?
- Why were there 31 combinations?
- Why did we exclude timestamps from model inputs?
- Why can CO2 be related to occupancy?
- Can the system work in every classroom?
- What are the main limitations?
- What did the AI coding agent generate?
- How did we verify that the code works?
- What would we improve with more time?

Use beginner-friendly explanations.

Provide answers based on the actual project, not generic invented claims.

Also create a function-by-function explanation of the code so I can explain its purpose during grading.

---

## 31. AI-Agent Log

Maintain an accurate AI-agent log throughout development.

Record:

- Actual prompts received
- Date or development session
- Task requested
- Files generated
- Code modifications
- Errors encountered
- Debugging actions
- Tests performed
- Experimental outcomes
- Remaining issues

Use this structure:

**Prompt:** The actual request provided to the agent.

**Agent output:** What the agent actually generated.

**Verification:** Tests or inspections actually performed.

**Accepted changes:** Code retained in the project.

**Corrections:** Changes made by the agent during debugging.

**Student manual review:** Leave space for the student to document actual personal review and modifications.

Do not claim that I manually corrected something unless I actually did.

Do not create fictional earlier project sessions.

---

## 32. GitHub Requirements

Initialize a Git repository if one does not already exist.

Create meaningful commits as actual development occurs.

Suggested authentic commit sequence:

1. Initialize project structure and configuration.
2. Implement dataset acquisition and validation.
3. Add exploratory data analysis.
4. Implement chronological data partitions.
5. Add baseline and classification models.
6. Implement sensor-minimization experiments.
7. Generate evaluation metrics and figures.
8. Add optional interactive demonstration.
9. Implement automated testing.
10. Generate presentation and technical documentation.
11. Fix reproducibility issues.

Do not backdate commits.

Do not fabricate team member contributions.

Do not claim to have uploaded a public repository unless the upload actually succeeded.

If GitHub authentication is unavailable, provide the exact commands required for me to create and push the repository myself.

Never include authentication credentials in the repository.

---

## 33. Grading Rubric Compliance

The professor's grading criteria are:

### Repeatability — 30%

Ensure:

- Single execution command
- Fresh environment installation
- Fixed random seeds
- Relative paths
- Verified dataset acquisition
- Saved numerical results
- Repeated execution consistency

### Technical quality — 30%

Demonstrate:

- Data understanding
- Valid preprocessing
- Prevention of data leakage
- Baseline comparison
- Appropriate machine learning models
- Chronological evaluation
- Sensor optimization
- Correct performance metrics

### Results and analysis — 20%

Demonstrate:

- Real experimental findings
- Model comparisons
- Sensor-efficiency analysis
- Error analysis
- Honest treatment of unsuccessful experiments
- Scientific limitations

### Documentation — 20%

Provide:

- Accurate technical README structure
- Verified reproduction instructions
- Four-page report outline
- Authentic AI-agent log
- Complete presentation
- Clearly explained code

---

## 34. Final Verification Checklist

Before completing the project, confirm:

- The original dataset source is documented.
- The dataset license is included.
- All expected dataset features are validated.
- No future information leaks into the training process.
- Every primary result is generated programmatically.
- All random seeds are fixed.
- All dependencies are pinned.
- The project runs using one command.
- Saved figures correspond to actual results.
- Quick mode does not overwrite full results.
- The code contains no unnecessary files.
- No private credentials are committed.
- Automated tests have been executed.
- Repeated runs have been compared.
- README metrics match saved metrics.
- Presentation metrics match saved metrics.
- Report materials fit within four pages.
- The AI log records actual development.
- Git history reflects actual development.
- The GitHub repository is public if successfully uploaded.
- All team members are listed when their names are provided.

---

## 35. Final Deliverables

Provide the following:

1. Complete Python project.
2. Reproducible data acquisition process.
3. Pinned requirements files.
4. Trained machine learning models.
5. Actual saved performance tables.
6. All exploratory and results visualizations.
7. Complete sensor-minimization experiment.
8. Chronological and random evaluation comparison.
9. Error analysis.
10. Optional interactive demonstration.
11. Automated tests.
12. Technical README materials.
13. Four-page report outline with verified results.
14. Authentic AI-agent development log.
15. Actual PowerPoint presentation.
16. Speaker-note prompts.
17. Presentation study guide.
18. GitHub publishing instructions.
19. Final verification report.

---

## 36. Execution Instructions for Claude

Begin by inspecting the working directory and any existing project files.

If no project exists, create the RoomSense AI repository structure.

Implement the project in logical stages.

After each major stage:

- Execute the relevant code.
- Inspect the output.
- Fix errors.
- Record actual changes in the AI log.
- Commit completed work when Git is available.

Prioritize a working, reproducible machine learning pipeline over the optional dashboard or decorative features.

Do not stop after generating a plan. Implement and execute the code using the available development tools.

If internet access, file permissions, GitHub authentication, or other environmental restrictions prevent a step, explicitly document the blocker.

At the end, provide a concise completion report containing:

- Files created
- Commands executed
- Actual model results
- Selected sensor configurations
- Actual runtime
- Test outcomes
- Reproducibility verification outcomes
- Outstanding issues
- Sections I must personally complete
- Exact steps required to submit the project

The finished project should be technically credible, visually professional, understandable to an undergraduate student, and reproducible on a clean machine.

The primary goal is to answer the research question with actual evidence, not to manufacture impressive results.