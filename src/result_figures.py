"""Figures 8-17: model results, sensor experiments, errors and the decision tree."""
import re

import matplotlib.dates as mdates
import numpy as np
import pandas as pd
import seaborn as sns
from matplotlib.patches import Patch
from sklearn.tree import plot_tree

import config
from src.visualizations import C, class_label, plt, save

SHORT = {"Baseline": "Baseline", "Logistic Regression": "Logistic\nRegression", "Decision Tree": "Decision\nTree",
         "Random Forest": "Random\nForest", "Gradient Boosting": "Gradient\nBoosting"}


def split_timeline(df, split, figures_dir):
    """Two panels with a broken time axis: the December recording and the January session."""
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 3.6), sharey=True, gridspec_kw={"width_ratios": [4, 1.3]})
    parts = [("train", "Train", C["navy"]), ("val", "Validation", C["blue"]), ("test", "Test", C["amber"]),
             ("gap", "Dropped 10-min gap", C["red"])]
    windows = [df["timestamp"] < pd.Timestamp(config.TEST_START), df["timestamp"] >= pd.Timestamp(config.TEST_START)]
    for ax, win in zip(axes, windows):
        for key, lab, col in parts:
            idx = np.asarray(split.get(key, []), dtype=int)
            sub = df.loc[idx][win.loc[idx].to_numpy()] if len(idx) else df.iloc[0:0]
            if len(sub):
                ax.axvspan(sub["timestamp"].min(), sub["timestamp"].max(), color=col, alpha=0.18, lw=0)
        ax.step(df.loc[win, "timestamp"], df.loc[win, config.TARGET], where="post", color=C["navy"], lw=1)
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%d %b\n%H:%M"))
        ax.xaxis.set_major_locator(mdates.AutoDateLocator(maxticks=6))
    axes[0].set_yticks(config.CLASSES, [class_label(c) for c in config.CLASSES])
    axes[0].set_ylabel("Actual occupancy")
    axes[0].set_title("December recording (train, then validation)", fontsize=11)
    axes[1].set_title("January session (test)", fontsize=11)
    axes[1].xaxis.set_major_locator(mdates.HourLocator(byhour=[18, 0, 6]))
    axes[1].xaxis.set_major_formatter(mdates.DateFormatter("%d Jan\n%H:%M"))
    handles = [Patch(color=col, alpha=0.35, label=lab) for _, lab, col in parts]
    fig.legend(handles=handles, loc="lower center", ncol=4, bbox_to_anchor=(0.5, -0.08))
    fig.suptitle("Chronological split: train on the past, test on a session two weeks later",
                 fontweight="bold", color=C["navy"], y=1.05)
    return save(fig, figures_dir, "fig08_chronological_split")


def model_comparison(chrono, primary, figures_dir):
    fig, ax = plt.subplots(figsize=(9, 4.6))
    x = np.arange(len(chrono))
    w = 0.38
    ax.bar(x - w / 2, chrono["val_macro_f1"], w, color=C["gray"], edgecolor=C["slate"],
           label="Validation, 23-26 Dec (classes 0-3)")
    b = ax.bar(x + w / 2, chrono["macro_f1"], w, color=C["amber"], label="Chronological test, 10-11 Jan (classes 0, 2, 3)",
               edgecolor=[C["navy"] if m == primary else C["amber"] for m in chrono["model"]],
               linewidth=[2.5 if m == primary else 0 for m in chrono["model"]])
    for rect, v in zip(b, chrono["macro_f1"]):
        ax.text(rect.get_x() + rect.get_width() / 2, v + 0.015, f"{v:.3f}", ha="center", fontsize=9)
    ax.set_xticks(x, [SHORT[m] for m in chrono["model"]])
    ax.set_ylim(0, 1.1)
    ax.set_ylabel("Observed-class macro F1")
    ax.set_title(f"Model comparison (outlined: {primary}, chosen on validation)")
    ax.legend(loc="upper center", ncol=2, bbox_to_anchor=(0.5, -0.14), fontsize=9)
    return save(fig, figures_dir, "fig09_model_comparison")


def confusion_plot(cm, title, figures_dir, name):
    fig, ax = plt.subplots(figsize=(5.4, 4.6))
    row = cm.sum(axis=1, keepdims=True)
    pct = np.divide(cm, row, out=np.zeros_like(cm, dtype=float), where=row > 0)
    annot = np.array([[f"{cm[i, j]}\n{pct[i, j]:.0%}" if row[i, 0] else "—" for j in range(4)] for i in range(4)])
    sns.heatmap(pct, annot=annot, fmt="", cmap="Blues", vmin=0, vmax=1, cbar=False, linewidths=1,
                linecolor="white", ax=ax, annot_kws={"size": 10})
    ax.set_xticklabels([class_label(c) for c in config.CLASSES])
    ax.set_yticklabels([class_label(c) for c in config.CLASSES], rotation=0)
    ax.set_xlabel("Predicted occupancy")
    ax.set_ylabel("Actual occupancy")
    ax.set_title(title, fontsize=11.5)
    ax.grid(False)
    return save(fig, figures_dir, name)


def group_importance_plot(gi, figures_dir):
    gi = gi.sort_values("drop_in_macro_f1_mean")
    fig, ax = plt.subplots(figsize=(7.5, 4))
    ax.barh(gi["group"], gi["drop_in_macro_f1_mean"], xerr=gi["drop_in_macro_f1_std"],
            color=[config.GROUP_COLORS[g] for g in gi["group"]], capsize=3)
    ax.set_xlabel("Drop in validation macro F1 when the modality is shuffled")
    ax.set_title("Which sensor modalities matter? (permutation, 10 repeats)")
    ax.axvline(0, color=C["slate"], lw=0.8)
    return save(fig, figures_dir, "fig11_sensor_group_importance")


def tradeoff_plot(res, selected, full_val, test_sel, figures_dir):
    fig, ax = plt.subplots(figsize=(9.5, 5.2))
    rng = np.random.default_rng(config.SEED)
    jitter = rng.uniform(-0.12, 0.12, len(res))
    ax.scatter(res["n_modalities"] + jitter, res["val_macro_f1"], s=22, color="#CBD5E1", zorder=2,
               label="All 31 combinations (validation)")
    ax.axhspan(full_val - config.REDUCTION_TOLERANCE, full_val, color=C["teal"], alpha=0.10, zorder=1,
               label="Within 3 points of all-sensor model")
    ax.plot(selected["n_modalities"], selected["val_macro_f1"], "-o", color=C["navy"], lw=2, ms=7, zorder=3,
            label="Best combination per count (validation)")
    t = test_sel.set_index("n_modalities")["test_macro_f1"]
    ax.plot(t.index, t.values, "--D", color=C["amber"], lw=1.6, ms=6, zorder=3,
            label="Same combination, held-out test")
    abbr = {"Temperature": "T", "Light": "L", "Sound": "S", "CO2": "CO₂", "Motion": "M"}
    for i, (_, r) in enumerate(selected.iterrows()):
        txt = "+".join(abbr[g] for g in r["modalities"].split(" + "))
        ax.annotate(txt, (r["n_modalities"], r["val_macro_f1"]), textcoords="offset points",
                    xytext=(0, 10 if i % 2 == 0 else -16), ha="center", fontsize=9, color=C["navy"], fontweight="bold")
    ax.text(0.01, 0.02, "T=temperature  L=light  S=sound  CO₂=carbon dioxide  M=motion", transform=ax.transAxes,
            fontsize=8, color=C["slate"])
    ax.set_xlim(0.6, 5.4)
    ax.set_xticks([1, 2, 3, 4, 5])
    ax.set_xlabel("Number of sensor modalities used")
    ax.set_ylabel("Macro F1")
    ax.set_ylim(max(0, res["val_macro_f1"].min() - 0.08), 1.04)
    ax.set_title("Sensor count vs. performance")
    ax.legend(loc="center right", fontsize=8.5)
    return save(fig, figures_dir, "fig12_sensor_tradeoff")


def single_sensor_plot(res, full_val, figures_dir):
    s = res[res["n_modalities"] == 1].sort_values("val_macro_f1")
    fig, ax = plt.subplots(figsize=(7.5, 4))
    ax.barh(s["modalities"], s["val_macro_f1"], color=[config.GROUP_COLORS[g] for g in s["modalities"]])
    for y, v in enumerate(s["val_macro_f1"]):
        ax.text(v + 0.01, y, f"{v:.3f}", va="center", fontsize=9)
    ax.axvline(full_val, color=C["navy"], ls="--", lw=1.2, label=f"All five modalities ({full_val:.3f})")
    ax.set_xlim(0, 1.1)
    ax.set_xlabel("Validation macro F1")
    ax.set_title("One modality at a time")
    ax.legend(loc="lower right")
    return save(fig, figures_dir, "fig13_single_sensor_performance")


def privacy_plot(priv, figures_dir):
    fig, ax = plt.subplots(figsize=(8.5, 4.2))
    x = np.arange(len(priv))
    w = 0.38
    ax.bar(x - w / 2, priv["val_macro_f1"], w, color=C["gray"], edgecolor=C["slate"], label="Validation")
    b = ax.bar(x + w / 2, priv["test_macro_f1"], w, color=C["teal"], label="Test")
    for rect, v in zip(b, priv["test_macro_f1"]):
        ax.text(rect.get_x() + rect.get_width() / 2, v + 0.015, f"{v:.3f}", ha="center", fontsize=9)
    ax.set_xticks(x, [c.replace(": ", ":\n") for c in priv["configuration"]])
    ax.set_ylim(0, 1.1)
    ax.set_ylabel("Macro F1")
    ax.set_title("Removing motion and sound sensors")
    ax.legend(loc="upper right", ncol=2)
    return save(fig, figures_dir, "fig14_privacy_configurations")


def random_vs_chrono_plot(cmp, figures_dir):
    cmp = cmp[cmp["model"] != "Baseline"]
    fig, ax = plt.subplots(figsize=(10, 4.8))
    x = np.arange(len(cmp))
    w = 0.27
    series = [("random_macro_f1", "Random split, all data (test classes 0-3)", C["blue"], None),
              ("dec_random_macro_f1", "Random split, December only (classes 0-3)", "#BAE6FD", None),
              ("chrono_macro_f1", "Chronological test, January (classes 0, 2, 3)", C["amber"], None)]
    for i, (col, lab, color, hatch) in enumerate(series):
        bars = ax.bar(x + (i - 1) * w, cmp[col], w, color=color, label=lab, edgecolor="white")
        for rect in bars:
            v = rect.get_height()
            ax.text(rect.get_x() + rect.get_width() / 2, v + 0.012, f"{v:.3f}", ha="center", fontsize=8)
    ax.set_xticks(x, [SHORT[m] for m in cmp["model"]])
    ax.set_ylim(0, 1.1)
    ax.set_ylabel("Test macro F1 (observed classes)")
    ax.set_title("Random vs. chronological evaluation")
    ax.legend(loc="upper center", ncol=3, bbox_to_anchor=(0.5, -0.12), fontsize=8.5)
    return save(fig, figures_dir, "fig15_random_vs_chronological")


def actual_vs_pred_plot(d, figures_dir):
    """Window rule: start of the test session to 60 minutes after the last occupied reading."""
    occ_end = d.loc[d[config.TARGET] > 0, "timestamp"].max()
    w = d[d["timestamp"] <= occ_end + pd.Timedelta(minutes=60)]
    fig, (ax, ax2, ax3) = plt.subplots(3, 1, figsize=(11, 6.8), sharex=True, gridspec_kw={"height_ratios": [2, 1, 1]})
    ax.step(w["timestamp"], w[config.TARGET], where="post", color=C["navy"], lw=2, label="Actual")
    ax.step(w["timestamp"], w["pred"], where="post", color=C["amber"], lw=1.2, alpha=0.9, label="Predicted")
    err = w[w["error"]]
    ax.scatter(err["timestamp"], err["pred"], s=12, color=C["red"], zorder=3, label="Wrong prediction")
    low = w["S1_Light"].where(w[[c for c in config.SENSOR_GROUPS["Light"]]].max(axis=1) < 100)
    if low.notna().any() and (w[config.TARGET] > 0).any():
        lw_rows = w[(w[config.SENSOR_GROUPS["Light"]].max(axis=1) < 100) & (w[config.TARGET] > 0)]
        for a in (ax, ax2, ax3):
            a.axvspan(lw_rows["timestamp"].min(), lw_rows["timestamp"].max(), color=C["red"], alpha=0.07, lw=0)
        ax.text(lw_rows["timestamp"].min(), 1.5, "  occupied, all light channels < 100 lux", color=C["red"], fontsize=9)
    ax.set_yticks(config.CLASSES, [class_label(c) for c in config.CLASSES])
    ax.set_title("Actual vs. predicted occupancy, test session (10 Jan 2018)")
    ax.legend(loc="center right", ncol=1)
    ax2.plot(w["timestamp"], w[config.SENSOR_GROUPS["Light"]].max(axis=1), color=config.GROUP_COLORS["Light"], lw=1.2)
    ax2.axhline(100, color=C["slate"], ls=":", lw=1)
    ax2.set_ylabel("Light, max of\n4 channels (lux)")
    ax3.plot(w["timestamp"], w["S5_CO2"], color=config.GROUP_COLORS["CO2"], lw=1.4)
    ax3.set_ylabel("CO₂\n(ppm)")
    ax3.set_xlabel("Time on 10 Jan 2018")
    ax3.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
    return save(fig, figures_dir, "fig16_actual_vs_predicted")


def posthoc_light_plot(ph, figures_dir):
    """Post-hoc only: test macro F1 for every combination, split by whether it uses light."""
    fig, ax = plt.subplots(figsize=(9, 4.6))
    rng = np.random.default_rng(config.SEED)
    for uses, col, lab in [(True, config.GROUP_COLORS["Light"], "Includes light"),
                           (False, C["navy"], "No light sensors")]:
        s = ph[ph["uses_Light"] == uses]
        ax.scatter(s["n_modalities"] + rng.uniform(-0.12, 0.12, len(s)), s["posthoc_test_macro_f1"], s=30,
                   color=col, label=lab, alpha=0.85)
    ax.set_xticks([1, 2, 3, 4, 5])
    ax.set_xlabel("Number of sensor modalities used")
    ax.set_ylabel("Test macro F1")
    ax.set_ylim(0, 1)
    ax.set_title("Post-hoc check (not used for selection): all 31 combinations on the test session")
    ax.legend(loc="lower right")
    return save(fig, figures_dir, "fig19_posthoc_combinations_test")


def tree_plot(tree, feature_names, figures_dir):
    fig, ax = plt.subplots(figsize=(15, 7))
    nodes = plot_tree(tree, max_depth=2, feature_names=list(feature_names),
                      class_names=[class_label(c) for c in tree.classes_], filled=True, rounded=True,
                      impurity=False, proportion=False, fontsize=9, ax=ax)
    light = {0: "#E2E8F0", 1: "#BAE6FD", 2: "#99F6E4", 3: "#FDE68A"}
    for n in nodes:
        m = re.search(r"class = (\d)", n.get_text())
        if m and n.get_bbox_patch() is not None:
            n.get_bbox_patch().set_facecolor(light[int(m.group(1))])
    ax.set_title("Decision Tree, first levels (thresholds learned from train + validation data)")
    return save(fig, figures_dir, "fig17_decision_tree")


def feature_importance_plot(fi, figures_dir):
    fi = fi.sort_values("importance_mean")
    fig, ax = plt.subplots(figsize=(7.5, 6))
    ax.barh(fi["feature"], fi["importance_mean"], xerr=fi["importance_std"], capsize=2,
            color=[config.GROUP_COLORS[g] for g in fi["group"]])
    ax.legend(handles=[Patch(color=config.GROUP_COLORS[g], label=g) for g in config.GROUP_ORDER], loc="lower right")
    ax.set_xlabel("Drop in validation macro F1 when the column is shuffled")
    ax.set_title("Permutation importance, individual columns")
    ax.axvline(0, color=C["slate"], lw=0.8)
    return save(fig, figures_dir, "fig18_feature_importance")


def _room(ax, x0, bright, title, subtitle, sub_color):
    """Conceptual top-down room: walls, table, chairs, three people, a lamp."""
    from matplotlib.patches import Circle, FancyBboxPatch
    floor = "#FEF3C7" if bright else "#1E293B"
    ax.add_patch(FancyBboxPatch((x0, 0), 4, 3, boxstyle="round,pad=0.02,rounding_size=0.15",
                                fc=floor, ec=C["navy"], lw=2.5))
    if bright:
        ax.add_patch(Circle((x0 + 2, 1.55), 1.35, fc="#FDE68A", ec="none", alpha=0.6))
    ax.add_patch(Circle((x0 + 2, 2.7), 0.12, fc=C["amber"] if bright else "#475569", ec="none"))
    ax.add_patch(FancyBboxPatch((x0 + 1.35, 1.05), 1.3, 0.9, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc="#CBD5E1" if bright else "#334155", ec="none"))
    person = C["teal"] if bright else C["blue"]
    for px, py in [(x0 + 0.85, 1.5), (x0 + 3.15, 1.5), (x0 + 2, 0.55)]:
        ax.add_patch(Circle((px, py + 0.12), 0.17, fc=person, ec="none"))
        ax.add_patch(FancyBboxPatch((px - 0.22, py - 0.25), 0.44, 0.24, boxstyle="round,pad=0.01,rounding_size=0.1",
                                    fc=person, ec="none"))
    ax.text(x0 + 2, -0.35, title, ha="center", fontsize=13, fontweight="bold", color=C["navy"])
    ax.text(x0 + 2, -0.75, subtitle, ha="center", fontsize=13, fontweight="bold", color=sub_color)


def failure_comparison_plot(examples, figures_dir):
    """Two conceptual rooms with the real recorded measurements underneath (see failure_examples rule)."""
    if len(examples) < 2:
        return None
    a, b = examples.iloc[0], examples.iloc[1]
    fig, ax = plt.subplots(figsize=(11, 6.2))
    ax.set_xlim(-0.3, 9.3)
    ax.set_ylim(-2.6, 3.5)
    ax.axis("off")
    _room(ax, 0, True, "Well-lit room", f"Actual {int(a[config.TARGET])} · Predicted {int(a['pred'])}", C["teal"])
    _room(ax, 5, False, "Low-light room", f"Actual {int(b[config.TARGET])} · Predicted {int(b['pred'])}", C["red"])
    for x0, r in ((0, a), (5, b)):
        lights = " / ".join(str(int(r[c])) for c in config.SENSOR_GROUPS["Light"])
        txt = (f"{pd.Timestamp(r['timestamp']):%d %b %Y %H:%M:%S}\n"
               f"Light S1-S4: {lights} lux\nCO₂: {int(r['S5_CO2'])} ppm   Motion (PIR): {int(r['S6_PIR'])}, {int(r['S7_PIR'])}\n"
               f"Temperature S1: {r['S1_Temp']:.2f} °C   Sound S1: {r['S1_Sound']:.2f} V")
        ax.text(x0 + 2, -1.2, txt, ha="center", va="top", fontsize=9.5, color="#334155", linespacing=1.5)
    ax.set_title("Three people inside. The model predicted zero.", fontsize=15)
    ax.text(4.5, 3.3, "Conceptual illustrations of the recorded conditions, not photographs of the experimental room. "
            "Measurements are real held-out readings.", ha="center", fontsize=8.5, color=C["slate"], style="italic")
    return save(fig, figures_dir, "fig20_failure_comparison")


def low_light_evidence_plot(df, split, test_pred, figures_dir):
    light = df[config.SENSOR_GROUPS["Light"]].max(axis=1)
    occ = df[config.TARGET] > 0
    trval = np.concatenate([split["train"], split["val"]])
    te = split["test"]
    pred = pd.Series(np.asarray(test_pred), index=te)
    fig, ax = plt.subplots(figsize=(9.5, 5))
    tv = trval[occ.loc[trval].to_numpy()]
    ax.scatter(light.loc[tv], df.loc[tv, "S5_CO2"], s=8, color=C["navy"], alpha=0.35,
               label=f"December train+val, occupied (n={len(tv):,})")
    to = te[occ.loc[te].to_numpy()]
    ok = to[(pred.loc[to] == df.loc[to, config.TARGET]).to_numpy()]
    bad = to[(pred.loc[to] != df.loc[to, config.TARGET]).to_numpy()]
    ax.scatter(light.loc[ok], df.loc[ok, "S5_CO2"], s=16, color=C["teal"], label=f"January test, occupied, correct (n={len(ok)})")
    ax.scatter(light.loc[bad], df.loc[bad, "S5_CO2"], s=16, color=C["red"], marker="x",
               label=f"January test, occupied, wrong (n={len(bad)})")
    ax.axvline(100, color=C["slate"], ls="--", lw=1)
    ax.text(103, ax.get_ylim()[1] * 0.97, "100 lux", color=C["slate"], fontsize=9, va="top")
    ax.set_xlabel("Light: maximum of the four light channels (lux)")
    ax.set_ylabel("CO₂ (ppm)")
    ax.set_title("Occupied readings: December training data vs. the January test session")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=2, fontsize=8.5, markerscale=1.5)
    return save(fig, figures_dir, "fig21_low_light_evidence")
