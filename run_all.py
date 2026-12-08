"""RoomSense AI: run the whole project with one command.

    python run_all.py           # full run -> results/, models/
    python run_all.py --quick   # smaller grids -> results_quick/, models_quick/ (never overwrites full results)
"""
import argparse
import time

import joblib
import numpy as np
import pandas as pd

import config
from data.download_data import ensure_dataset
from src import error_analysis as ea
from src import exploratory_analysis as eda
from src import interpretability as interp
from src import result_figures as rf
from src import sensor_experiments as se
from src import splitting as sp
from src import train_models as tm
from src.data_loader import load_raw
from src.evaluate_models import MAIN_COLUMNS, confusion, multiclass_metrics, per_class_table
from src.preprocessing import X_y, preprocess
from src.utilities import check_python, environment, md_table, write_json
from src.visualizations import apply_style


def step(msg):
    print(f"\n=== {msg}")


def main(quick=False):
    t_start = time.perf_counter()
    mode = "quick" if quick else "full"
    np.random.seed(config.SEED)
    apply_style()
    results, figs, models_dir = config.output_dirs(quick)
    check_python()

    step("1. Dataset")
    path = ensure_dataset()
    raw = load_raw(path)
    df, prep_log = preprocess(raw)
    print(f"{len(df):,} rows, {len(config.FEATURES)} sensor features, {df['session'].nunique()} sessions")

    step("2. Exploratory analysis")
    summary = eda.summary(raw, df)
    summary["preprocessing_decisions"] = prep_log
    eda.sensor_stats(df).to_csv(results / "sensor_statistics.csv")
    _, corr = eda.figures(df, figs)
    corr.round(4).to_csv(results / "sensor_correlation.csv")

    step("3. Partitions")
    chrono = sp.chronological_split(df)
    rand = sp.random_split(df)
    split_tbl = sp.describe(df, chrono)
    split_tbl.to_csv(results / "split_chronological.csv", index=False)
    sp.describe(df, rand).to_csv(results / "split_random.csv", index=False)
    summary["naive_60_20_20_class_counts"] = sp.naive_split_coverage(df)
    print(split_tbl.to_string(index=False))
    rf.split_timeline(df, chrono, figs)
    trval = np.sort(np.concatenate([chrono["train"], chrono["val"]]))

    X, y = X_y(df)

    step("4. Model selection on validation data (chronological)")
    log, best = tm.search(X.loc[chrono["train"]], y[chrono["train"]], X.loc[chrono["val"]], y[chrono["val"]], quick)
    search_df = pd.DataFrame(log)
    search_df.drop(columns="fit_seconds").to_csv(results / "model_search.csv", index=False)
    val_scores, val_acc = {}, {}
    for name in tm.MODEL_ORDER:
        _, _, m, _ = tm.fit_score(name, best[name], X.loc[chrono["train"]], y[chrono["train"]],
                                  X.loc[chrono["val"]], y[chrono["val"]])
        val_scores[name], val_acc[name] = m["macro_f1"], m["accuracy"]
    primary = tm.pick_primary(val_scores)
    print("Validation macro F1:", {k: round(v, 4) for k, v in val_scores.items()})
    print("Primary model:", primary, best[primary])

    step("5. Final evaluation: refit on train+val, score on the test session (once)")
    chrono_rows, preds, fitted = [], {}, {}
    te = chrono["test"]
    for name in tm.MODEL_ORDER:
        model = tm.refit(name, best[name], X.loc[trval], y[trval])
        p = model.predict(X.loc[te])
        preds[name], fitted[name] = p, model
        chrono_rows.append({"model": name, "params": str(best[name]), "val_accuracy": val_acc[name],
                            "val_macro_f1": val_scores[name],
                            **multiclass_metrics(y[te], p)})
    chrono_df = pd.DataFrame(chrono_rows)
    chrono_df.to_csv(results / "metrics_chronological.csv", index=False)
    per_class_table(y[te], preds[primary]).to_csv(results / "per_class_primary_test.csv", index=False)
    cm = confusion(y[te], preds[primary])
    pd.DataFrame(cm, index=[f"actual_{c}" for c in config.CLASSES],
                 columns=[f"pred_{c}" for c in config.CLASSES]).to_csv(results / "confusion_primary_test.csv")

    step("6. Random-split comparison (same settings)")
    rand_trval = np.sort(np.concatenate([rand["train"], rand["val"]]))
    rand_rows = []
    for name in tm.MODEL_ORDER:
        model = tm.refit(name, best[name], X.loc[rand_trval], y[rand_trval])
        rand_rows.append({"model": name, "params": str(best[name]),
                          **multiclass_metrics(y[rand["test"]], model.predict(X.loc[rand["test"]]))})
    rand_df = pd.DataFrame(rand_rows)
    rand_df.to_csv(results / "metrics_random.csv", index=False)
    cmp = pd.DataFrame({"model": tm.MODEL_ORDER,
                        "random_accuracy": rand_df["accuracy"], "chrono_accuracy": chrono_df["accuracy"],
                        "random_macro_f1": rand_df["macro_f1"], "chrono_macro_f1": chrono_df["macro_f1"]})
    cmp["macro_f1_gap_pp"] = (cmp["random_macro_f1"] - cmp["chrono_macro_f1"]) * 100
    # Sensitivity: random split inside December only (no January data anywhere), same seed and 80/20 ratio.
    # Compared with the within-December chronological check (train -> validation).
    dec = sp.random_split_subset(df, trval)
    dec_rows = []
    for name in tm.MODEL_ORDER:
        model = tm.refit(name, best[name], X.loc[dec["train"]], y[dec["train"]])
        dec_rows.append(multiclass_metrics(y[dec["test"]], model.predict(X.loc[dec["test"]])))
    cmp["dec_random_macro_f1"] = [r["macro_f1"] for r in dec_rows]
    cmp["dec_chrono_val_macro_f1"] = [val_scores[m] for m in tm.MODEL_ORDER]
    cmp["random_train_rows"] = len(rand_trval)
    cmp["chrono_train_rows"] = len(trval)
    cmp["dec_random_train_rows"] = len(dec["train"])
    cmp["random_test_classes"] = rand_df["classes_present"]
    cmp["chrono_test_classes"] = chrono_df["classes_present"]
    cmp.to_csv(results / "random_vs_chronological.csv", index=False)
    light_lt = ea.light_max(df) < ea.DARK_LUX
    occ_all = df[config.TARGET] > 0
    random_split_info = {
        "random_train_rows": int(len(rand_trval)), "chrono_train_rows": int(len(trval)),
        "low_light_occupied_total": int((light_lt & occ_all).sum()),
        "low_light_occupied_in_random_train": int((light_lt & occ_all).loc[rand_trval].sum()),
        "january_rows_in_random_train": int((df.loc[rand_trval, "timestamp"] >= pd.Timestamp(config.TEST_START)).sum()),
    }

    step("7. Sensor minimisation: all 31 modality combinations")
    combos, full_val = se.run_combinations(df, chrono, primary, best[primary])
    combos.to_csv(results / "sensor_combinations.csv", index=False)
    selected = se.select_per_count(combos)
    smallest = se.smallest_meeting_criterion(combos)
    abl = se.ablation(combos)
    abl.to_csv(results / "sensor_ablation.csv", index=False)
    sel_cfg = {f"Best {int(r.n_modalities)}-modality": r.modalities.split(" + ") for r in selected.itertuples()}
    test_sel, sel_models = se.test_configs(df, chrono, primary, best[primary], sel_cfg, trval)
    test_sel = selected[["n_modalities", "modalities", "n_features", "val_macro_f1", "val_accuracy",
                         "diff_from_full_pp", "meets_3pp_criterion"]].merge(
        test_sel.drop(columns=["modalities", "n_features"]), on="n_modalities")
    test_sel.to_csv(results / "selected_sensor_results.csv", index=False)
    print(test_sel[["n_modalities", "modalities", "val_macro_f1", "test_macro_f1"]].to_string(index=False))

    step("8. Privacy-oriented configurations")
    priv, priv_models = se.test_configs(df, chrono, primary, best[primary], config.PRIVACY_CONFIGS, trval)
    priv["val_macro_f1"] = [combos.loc[combos["modalities"] == m, "val_macro_f1"].iloc[0] for m in priv["modalities"]]
    priv.to_csv(results / "privacy_comparison.csv", index=False)
    posthoc = se.posthoc_test_all(df, chrono, primary, best[primary], trval)
    posthoc.to_csv(results / "posthoc_sensor_combinations_test.csv", index=False)

    step("9. Interpretability (validation data, model fitted on train)")
    m_tr = tm.refit(primary, best[primary], X.loc[chrono["train"]], y[chrono["train"]])
    n_rep = 3 if quick else interp.N_REPEATS
    fi = interp.feature_importance(m_tr, X.loc[chrono["val"]], y[chrono["val"]], n_rep)
    gi = interp.group_importance(m_tr, X.loc[chrono["val"]], y[chrono["val"]], n_rep)
    fi.to_csv(results / "feature_importance.csv", index=False)
    gi.to_csv(results / "sensor_group_importance.csv", index=False)
    tree = fitted["Decision Tree"]
    (results / "decision_tree_rules.txt").write_text(interp.tree_rules(tree, config.FEATURES))

    step("10. Error analysis (primary model, test session)")
    err, err_df, reps = ea.analyse(df.loc[te], preds[primary])
    err["lighting_shift"] = ea.lighting_shift(df, chrono, preds[primary])
    err["random_split_info"] = random_split_info
    profile = ea.condition_profile(df, chrono, preds[primary])
    profile.to_csv(results / "low_light_condition_profile.csv", index=False)
    examples = ea.failure_examples(df, chrono, preds[primary])
    examples.to_csv(results / "failure_examples.csv", index=False)
    ea.accuracy_by_date(df.loc[chrono["val"]], fitted_val_pred(primary, best, X, y, chrono)).to_csv(
        results / "validation_accuracy_by_date.csv")
    reps.to_csv(results / "error_examples.csv", index=False)
    pred_out = df.loc[te, ["timestamp", config.TARGET]].reset_index(drop=True)
    for name in tm.MODEL_ORDER:
        pred_out[f"pred_{name.lower().replace(' ', '_')}"] = preds[name]
    proba = fitted[primary].predict_proba(X.loc[te])
    for i, c in enumerate(fitted[primary].classes_):
        pred_out[f"primary_prob_{c}"] = proba[:, i].round(6)
    pred_out.to_csv(results / "predictions.csv", index=False)
    write_json(err, results / "error_analysis.json")
    write_json(summary, results / "data_summary.json")

    step("11. Figures")
    rf.model_comparison(chrono_df, primary, figs)
    rf.confusion_plot(cm, f"{primary}: test-session confusion matrix", figs, "fig10_confusion_matrix")
    rf.group_importance_plot(gi, figs)
    rf.tradeoff_plot(combos, selected, full_val, test_sel, figs)
    rf.single_sensor_plot(combos, full_val, figs)
    rf.privacy_plot(priv, figs)
    rf.random_vs_chrono_plot(cmp, figs)
    rf.actual_vs_pred_plot(err_df, figs)
    rf.tree_plot(tree, config.FEATURES, figs)
    rf.feature_importance_plot(fi, figs)
    rf.posthoc_light_plot(posthoc, figs)
    rf.failure_comparison_plot(examples, figs)
    rf.low_light_evidence_plot(df, chrono, preds[primary], figs)

    step("12. Model artifacts")
    joblib.dump({"model": fitted[primary], "features": config.FEATURES, "name": primary, "params": best[primary]},
                models_dir / "primary_model.joblib", compress=3)
    joblib.dump({"model": tree, "features": config.FEATURES}, models_dir / "decision_tree.joblib", compress=3)
    demo_cfgs = {"Full sensor system": (fitted[primary], config.FEATURES)}
    for k in (1, 2, 3):
        mod, feats = sel_models[f"Best {k}-modality"]
        demo_cfgs[f"Best {k}-modality ({' + '.join(sel_cfg[f'Best {k}-modality'])})"] = (mod, feats)
    demo_cfgs["No motion"] = priv_models["B: No motion"]
    demo_cfgs["No motion, no sound"] = priv_models["C: No motion, no sound"]
    joblib.dump(demo_cfgs, models_dir / "demo_configurations.joblib", compress=3)

    step("13. Summary and metadata")
    runtime = time.perf_counter() - t_start
    meta = {
        "mode": mode,
        "seed": config.SEED,
        **environment(),
        "dataset_sha256": config.DATA_SHA256,
        "dataset_shape": list(raw.shape),
        "chronological_partitions": split_tbl.to_dict(orient="records"),
        "gap_rows_dropped": int(len(chrono["gap"])),
        "random_partition_sizes": {k: int(len(v)) for k, v in rand.items()},
        "selected_params": best,
        "primary_model": primary,
        "runtime_seconds": round(runtime, 1),
    }
    write_json(meta, results / "run_metadata.json")
    write_key_numbers(results, df, summary, split_tbl, primary, chrono_df, rand_df, cmp, combos, full_val, test_sel,
                      priv, gi, err, examples, runtime, quick)
    write_summary(results, mode, primary, best, chrono_df, rand_df, cmp, combos, full_val, test_sel, smallest,
                  priv, abl, gi, err, split_tbl, posthoc)
    tables = results_tables(chrono_df, rand_df, cmp, test_sel, priv)
    (results / "tables.md").write_text(tables)
    if not quick:
        update_readme(tables)
    print(f"\nDone in {runtime:.0f} s. Results in {results.name}/")


def fitted_val_pred(primary, best, X, y, chrono):
    m = tm.refit(primary, best[primary], X.loc[chrono["train"]], y[chrono["train"]])
    return m.predict(X.loc[chrono["val"]])


BEGIN, END = "<!-- BEGIN GENERATED RESULTS (run_all.py) -->", "<!-- END GENERATED RESULTS -->"


def results_tables(chrono_df, rand_df, cmp, test_sel, priv) -> str:
    """Markdown tables generated from the saved CSVs; copied into README.md by update_readme()."""
    main = chrono_df[["model", "val_accuracy", "val_macro_f1", "accuracy", "macro_f1", "macro_f1_fixed4",
                      "balanced_accuracy", "mae_people", "within_one_accuracy"]].copy()
    main.columns = ["Model", "Val. accuracy", "Val. macro F1", "Test accuracy", "Test macro F1 (observed: 0, 2, 3)",
                    "Test macro F1 (fixed 4 classes)", "Test balanced acc.", "Test MAE (people)", "Test within-one acc."]
    rnd = rand_df[["model", "accuracy", "macro_f1", "macro_f1_fixed4", "balanced_accuracy", "mae_people"]].copy()
    rnd.columns = ["Model", "Accuracy", "Macro F1 (observed: 0-3)", "Macro F1 (fixed 4)", "Balanced acc.", "MAE (people)"]
    sens = cmp[["model", "random_macro_f1", "dec_random_macro_f1", "dec_chrono_val_macro_f1", "chrono_macro_f1"]].copy()
    sens.columns = ["Model", "Random split, all data", "Random split, December only", "December chronological (validation)",
                    "January chronological test"]
    sel = test_sel[["n_modalities", "modalities", "n_features", "val_macro_f1", "diff_from_full_pp", "meets_3pp_criterion",
                    "test_macro_f1"]].copy()
    sel.columns = ["Modalities", "Best combination (chosen on validation)", "Columns", "Val. macro F1",
                   "Diff. vs all five (points)", "Within 0.03?", "Test macro F1 (observed)"]
    pv = priv[["configuration", "val_macro_f1", "test_macro_f1", "test_accuracy", "test_false_empty_rate"]].copy()
    pv.columns = ["Configuration", "Val. macro F1", "Test macro F1 (observed)", "Test accuracy", "Test false-empty rate"]
    return "\n".join([
        BEGIN, "",
        "**Table 1. Chronological evaluation (primary).** Trained on train, scored on validation; then refit on train + validation and scored once on the January test session.", "",
        md_table(main), "",
        "**Table 2. Stratified random split (comparison, seed 42, 60/20/20).**", "",
        md_table(rnd), "",
        "**Table 3. Sensitivity check: observed-class macro F1 under different evaluation designs.**", "",
        md_table(sens), "",
        "**Table 4. Sensor minimisation (Logistic Regression).**", "",
        md_table(sel), "",
        "**Table 5. Privacy-oriented configurations.**", "",
        md_table(pv), "", END])


def update_readme(tables: str):
    readme = config.ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    if BEGIN in text and END in text:
        a, b = text.index(BEGIN), text.index(END) + len(END)
        readme.write_text(text[:a] + tables + text[b:], encoding="utf-8")


def write_key_numbers(results, df, summary, split_tbl, primary, chrono_df, rand_df, cmp, combos, full_val, test_sel,
                      priv, gi, err, examples, runtime, quick):
    """One source of truth for every headline number used in the README, slides and dashboard."""
    c = chrono_df.set_index("model")
    r = rand_df.set_index("model")
    k = cmp.set_index("model")
    sel = test_sel.set_index("n_modalities")
    pv = priv.set_index("configuration")
    ls = err["lighting_shift"]
    p = c.loc[primary]
    ex = examples.set_index("example")
    kn = {
        "mode": "quick" if quick else "full",
        "dataset": {"rows": int(len(df)), "sensor_columns": len(config.FEATURES), "modalities": len(config.GROUP_ORDER),
                    "classes": config.CLASSES, "class_counts": summary["class_counts"],
                    "empty_share": summary["class_share"]["0"], "unique_dates": summary["unique_dates"],
                    "occupied_dates": summary["occupied_dates"], "n_occupied_dates": len(summary["occupied_dates"]),
                    "time_range": summary["time_range"], "sessions": len(summary["sessions"])},
        "split": split_tbl.to_dict(orient="records"),
        "primary_model": primary,
        "models": {m: {"val_accuracy": c.loc[m, "val_accuracy"], "val_macro_f1": c.loc[m, "val_macro_f1"],
                       "test_accuracy": c.loc[m, "accuracy"], "test_macro_f1_observed": c.loc[m, "macro_f1"],
                       "test_macro_f1_fixed4": c.loc[m, "macro_f1_fixed4"],
                       "test_balanced_accuracy": c.loc[m, "balanced_accuracy"], "test_mae": c.loc[m, "mae_people"],
                       "test_within_one": c.loc[m, "within_one_accuracy"],
                       "random_macro_f1": r.loc[m, "macro_f1"], "random_accuracy": r.loc[m, "accuracy"],
                       "dec_random_macro_f1": k.loc[m, "dec_random_macro_f1"]} for m in c.index},
        "primary_test": {"false_empty_rate": p["false_empty_rate"], "false_occupied_rate": p["false_occupied_rate"],
                         "three_pred_empty_rate": p["three_pred_empty_rate"],
                         "empty_vs_occupied_accuracy": p["empty_vs_occupied_accuracy"],
                         "always_empty_accuracy": c.loc["Baseline", "accuracy"]},
        "sensor": {"full_val": full_val, "criterion": full_val - config.REDUCTION_TOLERANCE,
                   "n_meeting": int(combos["meets_3pp_criterion"].sum()),
                   "light_only_val": combos.loc[combos["modalities"] == "Light", "val_macro_f1"].iloc[0],
                   "light_only_test": sel.loc[1, "test_macro_f1"] if sel.loc[1, "modalities"] == "Light" else None,
                   "full_test": sel.loc[5, "test_macro_f1"],
                   "selected": {int(i): {"modalities": sel.loc[i, "modalities"], "val": sel.loc[i, "val_macro_f1"],
                                         "test": sel.loc[i, "test_macro_f1"]} for i in sel.index},
                   "without_light_val": combos.loc[combos["modalities"] == "Temperature + Sound + CO2 + Motion", "val_macro_f1"].iloc[0]},
        "privacy": {n: {"val": pv.loc[n, "val_macro_f1"], "test": pv.loc[n, "test_macro_f1"]} for n in pv.index},
        "group_importance": dict(zip(gi["group"], gi["drop_in_macro_f1_mean"])),
        "low_light": {k2: ls[k2] for k2 in ("trainval_occupied", "trainval_occupied_and_dark", "test_occupied",
                                            "test_occupied_and_dark", "test_dark_occupied_predicted_empty",
                                            "test_dark_occupied_time_range", "test_dark_occupied_co2_start_end",
                                            "test_dark_occupied_share_with_motion", "dark_threshold_lux", "light_summary")},
        "three_person_test": {"total": int(p["support_3"]),
                              "predicted_empty": int(round(p["three_pred_empty_rate"] * p["support_3"]))},
        "random_split_info": err["random_split_info"],
        "examples": {e: {"timestamp": str(ex.loc[e, "timestamp"]), "actual": int(ex.loc[e, config.TARGET]),
                         "predicted": int(ex.loc[e, "pred"]),
                         "light": [int(ex.loc[e, col]) for col in config.SENSOR_GROUPS["Light"]],
                         "co2": int(ex.loc[e, "S5_CO2"]), "pir": [int(ex.loc[e, "S6_PIR"]), int(ex.loc[e, "S7_PIR"])],
                         "temp_s1": float(ex.loc[e, "S1_Temp"]), "sound_s1": float(ex.loc[e, "S1_Sound"])}
                     for e in ex.index},
        "runtime_seconds": round(runtime, 1),
    }
    write_json(kn, results / "key_numbers.json")


def write_summary(results, mode, primary, best, chrono_df, rand_df, cmp, combos, full_val, test_sel, smallest,
                  priv, abl, gi, err, split_tbl, posthoc):
    """Auto-generated, numbers only. Prose interpretation belongs in your own README/report."""
    def main_tbl(d):
        t = d[["model"] + MAIN_COLUMNS].copy()
        t.columns = ["Model", "Accuracy", "Macro F1 (observed)", "Macro F1 (fixed 4)", "Balanced acc.",
                     "MAE (people)", "Within-one acc."]
        return md_table(t)
    s = [f"# RoomSense AI — results summary ({mode} run)", "",
         "_Generated by `run_all.py`. Every number here comes from the saved CSV/JSON files in this folder._", "",
         "## Chronological partitions", md_table(split_tbl[["partition", "rows", "start", "end", "class_0",
                                                            "class_1", "class_2", "class_3"]]), "",
         f"Primary model (best validation macro F1): **{primary}** {best[primary]}", "",
         "## Main results — chronological test session (primary evaluation)", main_tbl(chrono_df), "",
         "Validation macro F1: " + ", ".join(f"{r.model} {r.val_macro_f1:.3f}" for r in chrono_df.itertuples()), "",
         "## Comparison — stratified random split (seed 42)", main_tbl(rand_df), "",
         "## Random vs chronological (test macro F1)",
         md_table(cmp[["model", "random_macro_f1", "chrono_macro_f1", "macro_f1_gap_pp", "dec_random_macro_f1",
                       "dec_chrono_val_macro_f1"]].rename(columns={"macro_f1_gap_pp": "gap (points)",
                       "dec_random_macro_f1": "Dec-only random", "dec_chrono_val_macro_f1": "Dec chronological (val)"})), "",
         "## Sensor minimisation (validation selects, test reports)",
         f"All-modality validation macro F1: {full_val:.3f}. Criterion: at least {full_val - config.REDUCTION_TOLERANCE:.3f}.", "",
         md_table(test_sel[["n_modalities", "modalities", "val_macro_f1", "diff_from_full_pp", "meets_3pp_criterion",
                            "test_macro_f1", "test_accuracy"]]), ""]
    if smallest is None:
        s.append("**No reduced configuration met the 3-point criterion on validation.**")
    else:
        s.append(f"**Smallest configuration meeting the criterion:** {int(smallest['n_modalities'])} modalities "
                 f"({smallest['modalities']}), validation macro F1 {smallest['val_macro_f1']:.3f}.")
    s += [f"Combinations meeting the criterion: {int(combos['meets_3pp_criterion'].sum())} of 31.", "",
          "### Remove one modality", md_table(abl), "",
          "## Privacy-oriented configurations",
          md_table(priv[["configuration", "val_macro_f1", "test_macro_f1", "test_accuracy",
                         "test_empty_vs_occupied_accuracy"]]), "",
          "## Sensor-group permutation importance (validation)",
          md_table(gi[["group", "drop_in_macro_f1_mean", "drop_in_macro_f1_std"]]), "",
          "## Error analysis (primary model, test)", "```", *[f"{k}: {v}" for k, v in err.items()], "```", "",
          "## Post-hoc diagnostic (NOT used for any selection)",
          "Test macro F1 of all 31 combinations, computed after all choices were fixed. Mean by light use:", "",
          md_table(posthoc.groupby("uses_Light")["posthoc_test_macro_f1"].agg(["count", "mean", "min", "max"])
                   .reset_index()), ""]
    (results / "RESULTS_SUMMARY.md").write_text("\n".join(s))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Run the RoomSense AI pipeline.")
    ap.add_argument("--quick", action="store_true", help="small grids; writes to results_quick/")
    main(ap.parse_args().quick)
