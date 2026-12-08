"""Exploratory data analysis: summary numbers and figures 1-7.

Standardisation in figure 7 is descriptive only (whole-dataset z-scores to put
sensors on one scale for a picture). No model uses it.
"""
import numpy as np
import pandas as pd
import seaborn as sns

import config
from src.visualizations import C, class_label, plt, save


def summary(raw: pd.DataFrame, df: pd.DataFrame) -> dict:
    feats = df[config.FEATURES]
    q1, q3 = feats.quantile(0.25), feats.quantile(0.75)
    iqr = q3 - q1
    outliers = ((feats < q1 - 1.5 * iqr) | (feats > q3 + 1.5 * iqr)).sum()
    counts = df[config.TARGET].value_counts().reindex(config.CLASSES, fill_value=0)
    sessions = df.groupby("session")["timestamp"].agg(["min", "max", "size"])
    interval = df["timestamp"].diff().dt.total_seconds()
    return {
        "rows": int(len(raw)),
        "columns": int(raw.shape[1]),
        "sensor_features": len(config.FEATURES),
        "missing_values": int(raw.isna().sum().sum()),
        "exact_duplicate_rows": int(raw.duplicated().sum()),
        "repeated_sensor_readings_kept": int(df.duplicated(subset=config.FEATURES).sum()),
        "dtypes": {c: str(t) for c, t in raw.dtypes.items()},
        "unique_dates": int(df["Date"].nunique()),
        "occupied_dates": sorted(df.loc[df[config.TARGET] > 0, "Date"].unique().tolist()),
        "time_range": [str(df["timestamp"].min()), str(df["timestamp"].max())],
        "median_interval_seconds": float(interval.median()),
        "sessions": [{"session": int(i), "start": str(r["min"]), "end": str(r["max"]), "rows": int(r["size"])}
                     for i, r in sessions.iterrows()],
        "class_counts": {str(k): int(v) for k, v in counts.items()},
        "class_share": {str(k): round(float(v) / len(df), 4) for k, v in counts.items()},
        "class_counts_by_date": {d: {str(k): int(v) for k, v in row.items()}
                                 for d, row in pd.crosstab(df["Date"], df[config.TARGET])
                                 .reindex(columns=config.CLASSES, fill_value=0).iterrows()},
        "iqr_outlier_counts": {c: int(v) for c, v in outliers.items()},
    }


def sensor_stats(df) -> pd.DataFrame:
    s = df[config.FEATURES].describe().T[["mean", "std", "min", "max"]]
    s.insert(0, "group", [g for g in config.GROUP_ORDER for _ in config.SENSOR_GROUPS[g]])
    return s.round(4)


def _box_by_class(df, cols, ylabel, title, ax):
    long = df.melt(id_vars=[config.TARGET], value_vars=cols, var_name="sensor", value_name="value")
    sns.boxplot(data=long, x=config.TARGET, y="value", hue="sensor", ax=ax, fliersize=1.2, linewidth=0.8,
                palette=["#0F172A", "#14B8A6", "#38BDF8", "#F59E0B"][:len(cols)])
    ax.set_xticks(range(4), [class_label(c) for c in config.CLASSES])
    ax.set_xlabel("Actual occupancy")
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.legend(title="Sensor node", ncol=len(cols), loc="upper left", fontsize=9)


def figures(df, figures_dir):
    out = []

    # 1. class distribution
    counts = df[config.TARGET].value_counts().reindex(config.CLASSES)
    fig, ax = plt.subplots(figsize=(7, 4.2))
    bars = ax.bar([class_label(c) for c in config.CLASSES], counts.values, color=config.CLASS_COLORS)
    for b, v in zip(bars, counts.values):
        ax.text(b.get_x() + b.get_width() / 2, v + 60, f"{v:,}\n({v / len(df):.1%})", ha="center", fontsize=9.5)
    ax.set_ylim(0, counts.max() * 1.18)
    ax.set_ylabel("Observations (30-second readings)")
    ax.set_xlabel("Room occupancy")
    ax.set_title("Figure 1. Most readings come from an empty room")
    out.append(save(fig, figures_dir, "fig01_occupancy_distribution"))

    # 2. temperature
    fig, ax = plt.subplots(figsize=(8, 4.5))
    _box_by_class(df, config.SENSOR_GROUPS["Temperature"], "Temperature (°C)",
                  "Figure 2. Temperature by occupancy", ax)
    out.append(save(fig, figures_dir, "fig02_temperature_by_occupancy"))

    # 3. CO2
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
    for ax, col, lab in zip(axes, ["S5_CO2", "S5_CO2_Slope"], ["CO₂ concentration (ppm)", "CO₂ slope (ppm per reading, rolling)"]):
        sns.boxplot(data=df, x=config.TARGET, y=col, ax=ax, hue=config.TARGET, palette=config.CLASS_COLORS,
                    legend=False, fliersize=1.2, linewidth=0.8)
        ax.set_xticks(range(4), [class_label(c) for c in config.CLASSES])
        ax.set_xlabel("Actual occupancy")
        ax.set_ylabel(lab)
    axes[0].set_title("CO₂ level")
    axes[1].set_title("CO₂ rate of change")
    fig.suptitle("Figure 3. CO₂ by occupancy", fontweight="bold", color=C["navy"])
    out.append(save(fig, figures_dir, "fig03_co2_by_occupancy"))

    # 4. light
    fig, ax = plt.subplots(figsize=(8, 4.5))
    _box_by_class(df, config.SENSOR_GROUPS["Light"], "Light intensity (lux)", "Figure 4. Light intensity by occupancy", ax)
    out.append(save(fig, figures_dir, "fig04_light_by_occupancy"))

    # 5. correlation
    corr = df[config.FEATURES].corr()
    fig, ax = plt.subplots(figsize=(9, 7.5))
    sns.heatmap(corr, cmap="RdBu_r", vmin=-1, vmax=1, center=0, annot=True, fmt=".1f", annot_kws={"size": 7},
                linewidths=0.4, linecolor="white", cbar_kws={"label": "Pearson correlation"}, ax=ax)
    ax.set_title("Figure 5. Correlation between sensor measurements")
    ax.grid(False)
    out.append(save(fig, figures_dir, "fig05_sensor_correlation"))

    # 6. time series: first recording day (fixed rule: 22 Dec 10:49 to 23 Dec 00:00)
    seg = df[df["timestamp"] < pd.Timestamp("2017-12-23 00:00:00")]
    fig, axes = plt.subplots(5, 1, figsize=(11, 8.5), sharex=True)
    axes[0].step(seg["timestamp"], seg[config.TARGET], where="post", color=C["navy"], lw=1.6)
    axes[0].set_ylabel("People")
    axes[0].set_yticks(config.CLASSES)
    axes[1].plot(seg["timestamp"], seg["S1_Light"], color=config.GROUP_COLORS["Light"], lw=1)
    axes[1].set_ylabel("S1 light\n(lux)")
    axes[2].plot(seg["timestamp"], seg["S5_CO2"], color=config.GROUP_COLORS["CO2"], lw=1.2)
    axes[2].set_ylabel("CO₂\n(ppm)")
    axes[3].plot(seg["timestamp"], seg["S1_Sound"], color=config.GROUP_COLORS["Sound"], lw=0.7)
    axes[3].set_ylabel("S1 sound\n(V)")
    axes[4].plot(seg["timestamp"], seg["S6_PIR"] + seg["S7_PIR"], color=config.GROUP_COLORS["Motion"], lw=0.8)
    axes[4].set_ylabel("PIR\n(0-2)")
    axes[4].set_xlabel("Time on 22 Dec 2017")
    axes[0].set_title("Figure 6. Occupancy and sensor readings over the first recording day")
    import matplotlib.dates as mdates
    axes[4].xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
    out.append(save(fig, figures_dir, "fig06_occupancy_time_series"))

    # 7. standardised profile
    z = (df[config.FEATURES] - df[config.FEATURES].mean()) / df[config.FEATURES].std()
    prof = z.groupby(df[config.TARGET]).mean()
    fig, ax = plt.subplots(figsize=(11, 3.6))
    sns.heatmap(prof, cmap="RdBu_r", center=0, annot=True, fmt=".1f", annot_kws={"size": 8}, linewidths=0.4,
                linecolor="white", cbar_kws={"label": "Mean z-score"}, ax=ax)
    ax.set_yticklabels([class_label(c) for c in prof.index], rotation=0)
    ax.set_ylabel("Occupancy")
    ax.set_xlabel("")
    ax.set_title("Figure 7. Average standardised sensor profile for each occupancy level")
    ax.grid(False)
    out.append(save(fig, figures_dir, "fig07_sensor_profiles"))
    return out, corr
