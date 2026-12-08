"""RoomSense AI dashboard (optional):  streamlit run demo/app.py

Historical data only. Every reading shown is a real held-out observation from
the 10-11 Jan 2018 test session. Each sensor configuration uses its own
separately trained model; sensor removal is never simulated by zeroing values.
URL options (handy for screenshots): ?example=<category number 0-3>&i=<position>&reveal=1
"""
import pandas as pd
import streamlit as st

from demo_data import DARK_LUX, FULL, ROOT, categories, config, load, predict_row

st.set_page_config(page_title="RoomSense AI", layout="wide")

st.markdown("""
<style>
.block-container {padding-top: 1.6rem; max-width: 1250px;}
.rs-title {font-size: 2.3rem; font-weight: 800; color: #FFFFFF; margin-bottom: 0;}
.rs-sub {font-size: 1.15rem; color: #14B8A6; font-weight: 600; margin-top: -0.2rem;}
.rs-note {font-size: 0.95rem; color: #94A3B8;}
.rs-banner {background: #1E293B; border: 1px solid #334155; border-radius: 10px; padding: 0.55rem 0.9rem;
            color: #E2E8F0; font-size: 0.9rem; margin: 0.6rem 0 1rem 0;}
.rs-card {background: #1E293B; border-radius: 14px; padding: 1rem 1.2rem; height: 100%;}
.rs-label {color: #94A3B8; font-size: 0.85rem; text-transform: uppercase; letter-spacing: .05em;}
.rs-big {font-size: 3.2rem; font-weight: 800; line-height: 1.1;}
.rs-fail {background: #3B1D24; border: 1px solid #EF4444; border-radius: 14px; padding: 1rem 1.2rem;}
</style>""", unsafe_allow_html=True)

configs, test, key = load()
cats = categories(test)
cat_names = list(cats)
qp = st.query_params

# ---------------------------------------------------------------- sidebar
with st.sidebar:
    st.markdown("### Choose a reading")
    default_cat = int(qp.get("example", 0)) if str(qp.get("example", "0")).isdigit() else 0
    cat = st.selectbox("Example category", cat_names, index=min(default_cat, len(cat_names) - 1), key="cat")
    idx = cats[cat]
    default_i = int(qp.get("i", 0)) if str(qp.get("i", "0")).isdigit() else 0
    pos = st.slider("Observation in this category", 0, len(idx) - 1, min(default_i, len(idx) - 1), key=f"pos_{cat}")
    i = int(idx[pos])
    row = test.loc[i]
    st.caption(f"Recorded **{row['timestamp']:%d %b %Y, %H:%M:%S}** · {len(idx):,} readings in this category")
    cfg = st.selectbox("Sensor configuration", list(configs), index=0)
    demo_mode = st.toggle("Demonstration mode (hide actual until revealed)", value=True)
    reveal_key = f"reveal_{i}"
    if qp.get("reveal") == "1":
        st.session_state[reveal_key] = True
    if st.button("Reveal actual occupancy", type="primary", use_container_width=True):
        st.session_state[reveal_key] = True
    if st.button("Reset", use_container_width=True):
        for k in list(st.session_state):
            del st.session_state[k]
        st.query_params.clear()
        st.rerun()
    st.markdown("---")
    st.caption("The test session (10-11 Jan 2018) contains no one-person readings, so no one-person example is offered.")

revealed = st.session_state.get(reveal_key, False) or not demo_mode
pred, proba = predict_row(configs, cfg, row)
actual = int(row[config.TARGET])

# ---------------------------------------------------------------- header
st.markdown('<div class="rs-title">RoomSense AI</div><div class="rs-sub">Camera-Free Occupancy Intelligence</div>'
            '<div class="rs-note">Explore how environmental measurements can be used to estimate room occupancy.</div>'
            '<div class="rs-banner">Historical sensor data demonstration — not connected to live physical sensors.</div>',
            unsafe_allow_html=True)


def room_svg(n_people: int, light: float) -> str:
    """Top-down room. Floor shading follows the measured light (max of 4 channels)."""
    t = max(0.0, min(light / 250.0, 1.0))
    floor = f"rgb({int(30 + t * 224)},{int(41 + t * 202)},{int(59 + t * 140)})"
    seats = [(170, 120), (350, 120), (260, 255)]
    people = "".join(
        f'<circle cx="{x}" cy="{y - 8}" r="15" fill="#38BDF8"/><rect x="{x - 20}" y="{y + 8}" width="40" height="20" rx="10" fill="#38BDF8"/>'
        for x, y in seats[:n_people])
    chairs = "".join(f'<rect x="{x - 18}" y="{y - 18}" width="36" height="36" rx="8" fill="none" stroke="#64748B" stroke-width="2"/>'
                     for x, y in seats + [(350, 255)])
    sensors = [("T", 40, 40, "#F59E0B"), ("L", 480, 40, "#38BDF8"), ("S", 40, 300, "#A78BFA"),
               ("CO₂", 480, 300, "#14B8A6"), ("M", 260, 35, "#F472B6")]
    sens = "".join(f'<circle cx="{x}" cy="{y}" r="17" fill="#0F172A" stroke="{c}" stroke-width="2.5"/>'
                   f'<text x="{x}" y="{y + 5}" font-size="12" font-weight="700" fill="{c}" text-anchor="middle">{lab}</text>'
                   for lab, x, y, c in sensors)
    return (f'<svg viewBox="0 0 520 340" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" '
            f'aria-label="Room with {n_people} predicted people">'
            f'<rect x="8" y="8" width="504" height="324" rx="18" fill="{floor}" stroke="#14B8A6" stroke-width="4"/>'
            f'<rect x="200" y="150" width="120" height="60" rx="10" fill="#334155"/>{chairs}{people}{sens}</svg>')


tab_pred, tab_results = st.tabs(["Prediction", "Research results"])

with tab_pred:
    left, mid, right = st.columns([1.15, 1, 1])
    with left:
        st.markdown(room_svg(pred, row["light_max"]), unsafe_allow_html=True)
        st.caption("Conceptual top-down room. People drawn = **predicted** count. Floor shading follows the measured "
                   "light level (brightest of the four light channels).")
    with mid:
        st.markdown(f'<div class="rs-card"><div class="rs-label">Predicted occupancy</div>'
                    f'<div class="rs-big" style="color:#F59E0B">{pred}</div>'
                    f'<div class="rs-note">{cfg}</div></div>', unsafe_allow_html=True)
        st.write("")
        if revealed:
            ok = pred == actual
            col = "#14B8A6" if ok else "#EF4444"
            st.markdown(f'<div class="rs-card"><div class="rs-label">Actual occupancy</div>'
                        f'<div class="rs-big" style="color:#FFFFFF">{actual}</div>'
                        f'<div style="color:{col};font-weight:700">{"Correct" if ok else "Incorrect"}</div></div>',
                        unsafe_allow_html=True)
        else:
            st.markdown('<div class="rs-card"><div class="rs-label">Actual occupancy</div>'
                        '<div class="rs-big" style="color:#475569">?</div>'
                        '<div class="rs-note">Use “Reveal actual occupancy” in the sidebar.</div></div>',
                        unsafe_allow_html=True)
    with right:
        st.markdown('<div class="rs-label">Estimated class probabilities</div>', unsafe_allow_html=True)
        st.bar_chart(pd.DataFrame({"probability": [proba.get(c, 0.0) for c in config.CLASSES]},
                                  index=[f"{c} person" if c == 1 else f"{c} people" for c in config.CLASSES]), color="#14B8A6", height=230,
                     horizontal=True)
        st.caption("Model estimates, not calibrated confidence.")

    st.markdown("#### Environmental measurements (individual sensor readings)")
    temps = [row[c] for c in config.SENSOR_GROUPS["Temperature"]]
    lights = [int(row[c]) for c in config.SENSOR_GROUPS["Light"]]
    sounds = [row[c] for c in config.SENSOR_GROUPS["Sound"]]
    cards = [
        ("Temperature S1-S4", f"{min(temps):.2f}–{max(temps):.2f}", "°C, range across 4 nodes"),
        ("Light S1 / S2 / S3 / S4", " / ".join(map(str, lights)), f"lux · brightest {max(lights)}"),
        ("Sound S1-S4", f"{min(sounds):.2f}–{max(sounds):.2f}", "V, range across 4 nodes"),
        ("CO₂", f"{row['S5_CO2']:.0f}", f"ppm · slope {row['S5_CO2_Slope']:.2f}"),
        ("Motion PIR 1 / 2", f"{int(row['S6_PIR'])} / {int(row['S7_PIR'])}", "1 = motion detected"),
    ]
    for col, (lab, val, sub) in zip(st.columns(5), cards):
        col.markdown(f'<div class="rs-card"><div class="rs-label">{lab}</div>'
                     f'<div style="font-size:1.55rem;font-weight:700;color:#FFFFFF">{val}</div>'
                     f'<div class="rs-note">{sub}</div></div>', unsafe_allow_html=True)
    st.caption("Temperature and sound show the range across the four sensor nodes; light shows each node. "
               "Sound is an amplifier voltage level, not an audio recording.")

    st.markdown("#### Same reading, separately trained sensor configurations")
    comp = [c for c in configs if c.startswith(("Full", "Best 1", "Best 3"))]
    cc = st.columns(len(comp))
    for col, name in zip(cc, comp):
        p, _ = predict_row(configs, name, row)
        col.markdown(f'<div class="rs-card"><div class="rs-label">{name}</div>'
                     f'<div class="rs-big" style="color:#F59E0B;font-size:2.4rem">{p}</div>'
                     f'<div class="rs-note">{"actual " + str(actual) if revealed else "actual hidden"}</div></div>',
                     unsafe_allow_html=True)

    if revealed and actual > 0 and pred == 0 and row["light_max"] < DARK_LUX:
        ll = key["low_light"]
        st.write("")
        st.markdown(
            f'<div class="rs-fail"><b style="color:#EF4444">Low-light prediction failure</b><br>'
            f'{actual} people were in the room, the model predicted 0. Every light channel read under {DARK_LUX} lux '
            f'(brightest: {row["light_max"]:.0f} lux) while CO₂ was {row["S5_CO2"]:.0f} ppm and motion was '
            f'{"detected" if row["S6_PIR"] + row["S7_PIR"] > 0 else "not detected"}.<br>'
            f'In the December training data only {ll["trainval_occupied_and_dark"]} of {ll["trainval_occupied"]:,} occupied '
            f'readings were this dark, so the model may have relied too strongly on light. '
            f'This is a plausible explanation, not a proven cause.</div>', unsafe_allow_html=True)

with tab_results:
    lr = key["models"][key["primary_model"]]
    a, b, c = st.columns(3)
    a.metric("Random split, macro F1", f"{lr['random_macro_f1']:.3f}")
    b.metric("January test, macro F1 (observed classes)", f"{lr['test_macro_f1_observed']:.3f}")
    c.metric("Three-person readings predicted empty",
             f"{key['three_person_test']['predicted_empty']} of {key['three_person_test']['total']}")
    figs = ROOT / "results" / "figures"
    r1, r2 = st.columns(2)
    r1.image(str(figs / "fig09_model_comparison.png"), caption="Model comparison")
    r2.image(str(figs / "fig10_confusion_matrix.png"), caption="Confusion matrix, January test")
    r1.image(str(figs / "fig12_sensor_tradeoff.png"), caption="Sensor efficiency")
    r2.image(str(figs / "fig15_random_vs_chronological.png"), caption="Random vs chronological")
    st.markdown("**Main limitations:** one room · 0-3 people · people present on only "
                f"{key['dataset']['n_occupied_dates']} days · no one-person readings in the January test session · "
                "light was strongly tied to occupancy in December · no energy or privacy measurements.")
