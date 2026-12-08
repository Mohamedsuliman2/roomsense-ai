# Presentation practice guide (about 9 minutes, 15 slides)

| # | Slide | Main message | Number to remember | Term to understand | Time | Likely question | Transition |
|---|---|---|---|---|---|---|---|
| 1 | RoomSense AI | Can a room tell us how many people are inside? | — | sensor modality | 0:30 | — | "Let's start with why this matters." |
| 2 | Counting people without watching them | Sensors give numbers, not images | — | potential vs measured | 0:30 | Does it guarantee privacy? (No) | "So, how much information is needed?" |
| 3 | How much information does AI actually need? | Two questions: fewer sensors? reliable over time? | 5 modalities | distribution shift | 0:30 | — | "Here's the data we used." |
| 4 | 10,129 measurements. One room. | Mostly empty → accuracy misleads | 81.2% empty; people on 3 dates | class imbalance | 0:40 | Why macro F1? | "How does the system work?" |
| 5 | From environmental signals to occupancy | 16 numbers in, 0–3 out | 16 columns | supervised learning | 0:30 | Why no timestamps? | "How do we test it fairly?" |
| 6 | A good test should resemble the future | Train on the past, test two weeks later | 3,086 / 4,980 / 2,045 rows; no 1-person test readings | temporal dependence | 0:50 | Why not 60/20/20? | "Which models did we try?" |
| 7 | Five approaches to the same problem | Simple Logistic Regression won on validation | 0.973 | hyperparameters | 0:40 | Why did the simple model win? | "Then came the first surprise." |
| 8 | Excellent benchmark performance did not transfer | 0.982 random vs 0.551 chronological | 0.982 / 0.551 (0.414 fixed 4) | macro F1 (observed vs fixed) | 0:50 | Is it all leakage? (No — see §8 of README) | "Next: do we need all five sensors?" |
| 9 | Five sensor types. Thirty-one combinations. | We tried every mix | 31 = 5+10+10+5+1 | sensor ablation | 0:30 | How was the best chosen? | "And the answer…" |
| 10 | Light alone nearly matched all five | One modality ≈ five, but both fell on January | 0.999→0.548 vs 0.973→0.551 | 0.03 criterion | 0:50 | Is light enough in general? (No) | "Why light?" |
| 11 | The model depended heavily on light | Shuffling light hurts most | 0.703 drop | permutation importance | 0:40 | Does importance prove cause? | "That dependence explains the biggest discovery." |
| 12 | Three people inside. AI predicted zero. | Low-light occupancy → predicted empty | 184 of 201 (91.5%); 2 of 1,589 in December | spurious correlation | 1:00 | Were the lights off? (Unknown; light was low) | "Let me show it live." |
| 13 | See RoomSense AI in action | Real readings, prediction, reveal | — | — | 1:00 | Is it live data? (No, historical) | "So what worked and what didn't?" |
| 14 | Promising idea. Important limitations. | Honest scope | 3 dates, 1 room | generalisation | 0:40 | Different building? | "To wrap up…" |
| 15 | AI can learn from a room — but also learn the wrong thing | Three findings | — | — | 0:30 | Questions | — |

## Live demonstration guide (about 60 seconds)

**Before class:** `pip install -r requirements-demo.txt`, run `python run_all.py` once, then `streamlit run demo/app.py`. Open the page at http://localhost:8501 and leave it on the first screen. Keep `python demo/cli_demo.py` ready in a second terminal.

1. Sidebar → *Example category* → **Correct occupied-room prediction** (10 Jan 17:01:17). Read the light and CO₂ values aloud and ask: "How many people?"
2. Point to the predicted count (3), then press **Reveal actual occupancy** (3, Correct).
3. Switch to **Low-light prediction failure** (10 Jan 15:25:48). Point out that motion is 1/1 but the light is 10/11/56/35 lux. Prediction: 0. Reveal: 3. The red failure panel appears.
4. Show the three configuration cards: full, light-only and Light + CO₂ + Motion all predict 0.
5. Optional: the **Research results** tab.

**Fallback if the dashboard doesn't start:** show slide 13 (a real screenshot) and read the two example cards on it, or run `python demo/cli_demo.py`, which prints the same examples in the terminal.

**If asked "is this live?":** No. It replays historical readings from the held-out January session through the saved models.
