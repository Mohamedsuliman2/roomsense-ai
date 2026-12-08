// Builds slides/RoomSense_AI_Final_Presentation.pptx. Every number is read from results/key_numbers.json.
// Optional, not part of run_all.py. Needs Node.js with pptxgenjs, react, react-dom, react-icons and sharp:
//   npm install pptxgenjs react react-dom react-icons sharp   (once)
//   node slides/build_slides.js
const path = require("path");
const fs = require("fs");
const pptxgen = require("pptxgenjs");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa");

const ROOT = path.resolve(__dirname, "..");
const K = JSON.parse(fs.readFileSync(path.join(ROOT, "results", "key_numbers.json"), "utf8"));
const FIG = (n) => path.join(ROOT, "results", "figures", n + ".png");
const SHOT = path.join(ROOT, "docs", "img", "dashboard_slide_crop.png"); // cropped from the real screenshot
const OUT = path.join(__dirname, "RoomSense_AI_Final_Presentation.pptx");
const APPLY_THEME = process.env.PPTX_APPLY_THEME; // optional: path to an apply_theme.js helper

// ---------- numbers (single source)
const f3 = (x) => Number(x).toFixed(3);
const pct = (x, d = 1) => (100 * Number(x)).toFixed(d) + "%";
const LR = K.models[K.primary_model];
const S = K.sensor;
const LL = K.low_light;
const TP = K.three_person_test;
const EXA = K.examples["A: well lit"], EXB = K.examples["B: low light"];
const sp = Object.fromEntries(K.split.map((r) => [r.partition, r]));
const n0 = (x) => Number(x).toLocaleString("en-US");
const hhmm = (ts) => ts.slice(11, 16);

const THEME = {
  name: "RoomSense", headFontFace: "Calibri", bodyFontFace: "Calibri",
  colors: { dk1: "0F172A", lt1: "FFFFFF", dk2: "1E293B", lt2: "E2E8F0", accent1: "14B8A6", accent2: "38BDF8",
    accent3: "F59E0B", accent4: "A78BFA", accent5: "F472B6", accent6: "64748B", hlink: "38BDF8", folHlink: "A78BFA" },
};
const H = { navy: "0F172A", panel: "1E293B", panel2: "273449", teal: "14B8A6", blue: "38BDF8", amber: "F59E0B",
  white: "FFFFFF", gray: "E2E8F0", slate: "94A3B8", red: "EF4444", purple: "A78BFA", pink: "F472B6", warm: "FEF3C7" };

async function icon(Comp, color, size = 256) {
  const svg = ReactDOMServer.renderToStaticMarkup(React.createElement(Comp, { color: "#" + color, size: String(size) }));
  return "image/png;base64," + (await sharp(Buffer.from(svg)).png().toBuffer()).toString("base64");
}
const imgSize = async (f) => { const m = await sharp(f).metadata(); return [m.width, m.height]; };

(async () => {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9"; // 10 x 5.625 in
  pres.title = "RoomSense AI";
  pres.author = "Mohamed Suliman";
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  const C = pres.SchemeColor;

  const footer = [
    { text: { text: "RoomSense AI · Mohamed Suliman", options: { x: 0.5, y: 5.22, w: 5, h: 0.28, fontSize: 10, color: H.slate } } },
  ];
  pres.defineSlideMaster({
    title: "TITLE_DARK", background: { color: H.navy },
    objects: [{ placeholder: { options: { name: "title", type: "title", x: 0.6, y: 1.2, w: 5.0, h: 1.0, fontSize: 48,
      bold: true, color: C.accent1, valign: "bottom", align: "left", margin: 0 }, text: "" } }],
  });
  pres.defineSlideMaster({
    title: "CONTENT", background: { color: H.navy }, margin: [0.5, 0.5, 0.5, 0.5],
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.25, w: 9.0, h: 0.7, fontSize: 30,
        bold: true, color: C.background1, valign: "middle", align: "left", margin: 0 }, text: "" } },
      ...footer,
    ],
    slideNumber: { x: 9.0, y: 5.22, w: 0.5, h: 0.28, fontSize: 10, color: H.slate, align: "right" },
  });

  const ic = {
    temp: await icon(fa.FaThermometerHalf, H.amber), light: await icon(fa.FaLightbulb, H.blue),
    sound: await icon(fa.FaVolumeUp, H.purple), co2: await icon(fa.FaWind, H.teal), motion: await icon(fa.FaWalking, H.pink),
    cam: await icon(fa.FaVideo, H.red), camOff: await icon(fa.FaVideoSlash, H.teal), arrow: await icon(fa.FaArrowRight, H.slate),
    base: await icon(fa.FaEquals, H.slate), lr: await icon(fa.FaBalanceScale, H.teal), dt: await icon(fa.FaSitemap, H.blue),
    rf: await icon(fa.FaTree, H.blue), gb: await icon(fa.FaLayerGroup, H.blue), check: await icon(fa.FaCheckCircle, H.teal),
    cross: await icon(fa.FaTimesCircle, H.red), user: await icon(fa.FaUser, H.blue), userT: await icon(fa.FaUser, H.teal),
    plus: await icon(fa.FaPlusCircle, H.teal), minus: await icon(fa.FaMinusCircle, H.amber),
  };
  const SENS = [["Temperature", ic.temp, H.amber], ["Light", ic.light, H.blue], ["Sound", ic.sound, H.purple],
    ["CO₂", ic.co2, H.teal], ["Motion", ic.motion, H.pink]];

  let n = 0;
  const nm = (s) => `${s}_${++n}`;
  const card = (s, x, y, w, h, fill = H.panel, line) => s.addShape(pres.shapes.ROUNDED_RECTANGLE,
    { x, y, w, h, rectRadius: 0.12, fill: { color: fill }, line: { color: line || fill, width: line ? 1.5 : 0.75 }, objectName: nm("card") });
  const T = (s, t, o) => s.addText(t, { isTextBox: true, margin: 0, fontSize: 16, color: H.white, valign: "top", objectName: nm("text"), ...o });
  const circ = (s, x, y, d, img, ring) => {
    s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: H.panel }, line: { color: ring, width: 2 }, objectName: nm("iconCircle") });
    const p = d * 0.24;
    s.addImage({ data: img, x: x + p, y: y + p, w: d - 2 * p, h: d - 2 * p, objectName: nm("icon") });
  };
  async function fig(s, file, x, y, w, h, pad = 0.1) {
    card(s, x, y, w, h, H.white);
    const [iw, ih] = await imgSize(file);
    const bw = w - 2 * pad, bh = h - 2 * pad, k = Math.min(bw / iw, bh / ih);
    s.addImage({ path: file, x: x + pad + (bw - iw * k) / 2, y: y + pad + (bh - ih * k) / 2, w: iw * k, h: ih * k,
      altText: path.basename(file), objectName: nm("figure") });
  }
  const add = (sec, m = "CONTENT") => pres.addSlide({ masterName: m, sectionTitle: sec });

  // ===================== 1
  pres.addSection({ title: "Question" });
  let s = add("Question", "TITLE_DARK");
  s.addText("RoomSense AI", { placeholder: "title" });
  T(s, "Can AI tell how many people are in a room without a camera?", { x: 0.6, y: 2.35, w: 4.9, h: 1.0, fontSize: 22, bold: true });
  T(s, "Camera-free occupancy estimation", { x: 0.6, y: 3.45, w: 4.9, h: 0.35, fontSize: 15, color: H.teal });
  T(s, "Mohamed Suliman", { x: 0.6, y: 4.1, w: 4.9, h: 0.35, fontSize: 16, bold: true });
  T(s, "Project 2", { x: 0.6, y: 4.45, w: 4.9, h: 0.3, fontSize: 12, color: H.slate });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 5.8, y: 0.55, w: 3.7, h: 4.5, rectRadius: 0.22, fill: { color: H.panel },
    line: { color: H.teal, width: 2.5 }, objectName: nm("room") });
  [[5.95, 0.7], [8.75, 0.7], [5.95, 4.3], [8.75, 4.3], [7.35, 0.62]].forEach(([x, y], i) => circ(s, x, y, 0.62, SENS[i][1], SENS[i][2]));
  [[6.45, 1.55], [8.15, 1.55], [7.3, 3.55]].forEach(([x, y]) => s.addImage({ data: ic.user, x, y, w: 0.55, h: 0.55, objectName: nm("person") }));
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 6.75, y: 2.15, w: 1.8, h: 1.25, rectRadius: 0.12, fill: { color: H.panel2 },
    line: { color: H.panel2 }, objectName: nm("question") });
  T(s, "?", { x: 6.75, y: 2.12, w: 1.8, h: 0.8, fontSize: 44, bold: true, align: "center", valign: "middle" });
  T(s, "How many people are inside?", { x: 6.8, y: 2.85, w: 1.7, h: 0.5, fontSize: 11, align: "center", color: H.gray });
  s.addNotes(`PURPOSE: hook the audience.
ASK: "Without looking inside, could you tell how many people are in this room from temperature, light, sound level, CO2 and motion readings?"
SAY: the five circles are the five sensor types; there is no camera.
Course and professor not supplied; add if required.
TRANSITION: "Why would we want to count people without watching them?"`);

  // ===================== 2
  s = add("Question");
  s.addText("Counting people without watching them", { placeholder: "title" });
  card(s, 0.5, 1.15, 4.35, 2.75); card(s, 5.15, 1.15, 4.35, 2.75, H.panel, H.teal);
  circ(s, 0.75, 1.35, 0.75, ic.cam, H.red); circ(s, 5.4, 1.35, 0.75, ic.camOff, H.teal);
  T(s, "Camera-based monitoring", { x: 1.65, y: 1.5, w: 3.1, h: 0.45, fontSize: 18, bold: true });
  T(s, "Environmental sensors", { x: 6.3, y: 1.5, w: 3.1, h: 0.45, fontSize: 18, bold: true, color: H.teal });
  T(s, [{ text: "Records images of people", options: { bullet: true, breakLine: true } },
    { text: "Privacy concerns", options: { bullet: true } }], { x: 0.8, y: 2.35, w: 3.9, h: 1.3, fontSize: 17, color: H.gray, paraSpaceAfter: 10 });
  T(s, [{ text: "Numbers only — no images", options: { bullet: true, breakLine: true } },
    { text: "Sound = a voltage level, not audio", options: { bullet: true } }], { x: 5.45, y: 2.35, w: 3.9, h: 1.3, fontSize: 17, color: H.gray, paraSpaceAfter: 10 });
  T(s, "Potential applications (not measured in this project)", { x: 0.5, y: 4.1, w: 9, h: 0.3, fontSize: 13, color: H.slate, italic: true });
  ["Study-room availability", "Smart classrooms", "Building management"].forEach((t, i) => {
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.5 + i * 3.05, y: 4.48, w: 2.85, h: 0.5, rectRadius: 0.25,
      fill: { color: H.panel }, line: { color: H.slate, width: 1 }, objectName: nm("chip") });
    T(s, t, { x: 0.5 + i * 3.05, y: 4.48, w: 2.85, h: 0.5, fontSize: 15, align: "center", valign: "middle" });
  });
  s.addNotes(`PURPOSE: the real-world problem.
SAY: environmental sensors produce numbers, not pictures, so they may give occupancy information without recording images.
LIMIT: these applications are possibilities; the project did not measure energy savings, cost or privacy.
LIKELY QUESTION: "Does this guarantee privacy?" — No; it avoids images, but no formal privacy analysis was done.
TRANSITION: "So how much information does the AI really need?"`);

  // ===================== 3
  s = add("Question");
  s.addText("How much information does AI actually need?", { placeholder: "title" });
  SENS.forEach(([lab, img, col], i) => {
    const x = 0.85 + i * 1.75;
    circ(s, x + 0.2, 1.2, 1.05, img, col);
    T(s, lab, { x, y: 2.32, w: 1.45, h: 0.35, fontSize: 15, bold: true, align: "center", color: col });
  });
  card(s, 0.5, 2.95, 4.35, 1.95); card(s, 5.15, 2.95, 4.35, 1.95);
  T(s, "1", { x: 0.75, y: 3.1, w: 0.5, h: 0.6, fontSize: 30, bold: true, color: H.teal });
  T(s, "Can fewer sensor types give nearly the same performance?", { x: 1.3, y: 3.15, w: 3.35, h: 1.5, fontSize: 18, bold: true });
  T(s, "2", { x: 5.4, y: 3.1, w: 0.5, h: 0.6, fontSize: 30, bold: true, color: H.amber });
  T(s, "Will the model stay reliable when conditions change?", { x: 5.95, y: 3.15, w: 3.35, h: 1.5, fontSize: 18, bold: true });
  s.addNotes(`PURPOSE: the two research questions.
SAY: a "sensor type" (modality) is a group of measurements, e.g. four light sensors count as one modality.
HYPOTHESES (optional): trees beat Logistic Regression; light and CO2 are useful; 2-3 types come close to all five; a random split looks better than a chronological one.
TRANSITION: "Here is the data we used."`);

  // ===================== 4
  pres.addSection({ title: "Method" });
  s = add("Method");
  s.addText(`${n0(K.dataset.rows)} measurements. One room.`, { placeholder: "title" });
  const st = [[n0(K.dataset.rows), "observations", H.teal], [String(K.dataset.modalities), "sensor modalities", H.blue],
    [String(K.dataset.sensor_columns), "measurement columns", H.purple], [String(K.dataset.classes.length), "classes: 0, 1, 2, 3 people", H.amber]];
  st.forEach(([b, l, c], i) => {
    const x = 0.5 + (i % 2) * 2.1, y = 1.15 + Math.floor(i / 2) * 1.2;
    T(s, b, { x, y, w: 2.0, h: 0.6, fontSize: 36, bold: true, color: c, valign: "bottom" });
    T(s, l, { x, y: y + 0.62, w: 2.0, h: 0.4, fontSize: 13, color: H.gray });
  });
  card(s, 0.5, 3.6, 4.0, 1.3, H.panel, H.amber);
  T(s, pct(K.dataset.empty_share), { x: 0.7, y: 3.7, w: 1.6, h: 0.7, fontSize: 34, bold: true, color: H.amber, valign: "middle" });
  T(s, "of readings are an empty room — accuracy alone would mislead", { x: 2.3, y: 3.72, w: 2.1, h: 1.1, fontSize: 13, color: H.gray, valign: "middle" });
  await fig(s, FIG("fig01_occupancy_distribution"), 4.8, 1.1, 4.7, 3.2);
  T(s, `People present on ${K.dataset.n_occupied_dates} of ${K.dataset.unique_dates} recording dates · one reading about every 30 s`,
    { x: 4.8, y: 4.4, w: 4.7, h: 0.5, fontSize: 13, color: H.gray });
  T(s, "Singh & Chaudhari (2018), Room Occupancy Estimation, UCI ML Repository, doi:10.24432/C5P605, CC BY 4.0",
    { x: 4.8, y: 4.88, w: 4.7, h: 0.3, fontSize: 10, color: H.slate });
  s.addNotes(`PURPOSE: the data.
NUMBERS: ${n0(K.dataset.rows)} readings; 5 modalities; 16 columns; 4 classes; ${pct(K.dataset.empty_share)} empty; people present on ${K.dataset.n_occupied_dates} dates (22 Dec, 23 Dec, 10 Jan).
TERM — class imbalance: one class dominates. Always guessing "empty" already gives ${pct(K.primary_test.always_empty_accuracy)} accuracy on the test session, so we use macro F1, which weights every class equally.
TRANSITION: "How does the system turn these numbers into a head count?"`);

  // ===================== 5
  s = add("Method");
  s.addText("From environmental signals to occupancy", { placeholder: "title" });
  [["Sensor measurements", "16 numbers every ~30 s", H.teal], ["Data preprocessing", "Sorted by time; no timestamps as inputs", H.blue],
    ["Machine learning", "Learns from past labelled readings", H.purple], ["Occupancy prediction", "How many people?", H.amber]].forEach(([h, d, c], i) => {
    const x = 0.5 + i * 2.35;
    card(s, x, 1.3, 1.95, 2.0);
    T(s, String(i + 1), { x: x + 0.2, y: 1.45, w: 0.6, h: 0.55, fontSize: 28, bold: true, color: c });
    T(s, h, { x: x + 0.2, y: 2.0, w: 1.6, h: 0.6, fontSize: 16, bold: true, fit: "shrink" });
    T(s, d, { x: x + 0.2, y: 2.6, w: 1.6, h: 0.65, fontSize: 13, color: H.gray });
    if (i < 3) s.addImage({ data: ic.arrow, x: x + 2.02, y: 2.15, w: 0.28, h: 0.28, objectName: nm("arrow") });
  });
  ["0", "1", "2", "3"].forEach((c, i) => {
    const x = 2.8 + i * 1.15;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 3.75, w: 0.95, h: 0.95, rectRadius: 0.12, fill: { color: H.panel },
      line: { color: H.amber, width: 1.5 }, objectName: nm("class") });
    T(s, c, { x, y: 3.78, w: 0.95, h: 0.6, fontSize: 28, bold: true, align: "center", valign: "middle", color: H.amber });
    T(s, c === "1" ? "person" : "people", { x, y: 4.35, w: 0.95, h: 0.3, fontSize: 11, align: "center", color: H.gray });
  });
  s.addNotes(`PURPOSE: the pipeline in plain words (no code).
SAY: readings go in, are cleaned and ordered by time, a model trained on past labelled readings predicts 0, 1, 2 or 3.
TERM — supervised learning: learning from examples where the answer is known.
LIKELY QUESTION: "Why not use the time of day?" — the model could memorise when people were present, which says nothing about a new day.
TRANSITION: "The most important design choice was how to test it."`);

  // ===================== 6
  s = add("Method");
  s.addText("A good test should resemble the future", { placeholder: "title" });
  await fig(s, FIG("fig08_chronological_split"), 0.5, 1.1, 5.9, 2.75);
  card(s, 6.65, 1.1, 2.85, 1.3);
  T(s, "Random shuffle", { x: 6.85, y: 1.2, w: 2.5, h: 0.35, fontSize: 16, bold: true, color: H.blue });
  T(s, "Readings 30 s apart land in both training and test — near-twins", { x: 6.85, y: 1.58, w: 2.5, h: 0.8, fontSize: 12.5, color: H.gray });
  card(s, 6.65, 2.55, 2.85, 1.3, H.panel, H.amber);
  T(s, "Chronological", { x: 6.85, y: 2.65, w: 2.5, h: 0.35, fontSize: 16, bold: true, color: H.amber });
  T(s, "Train on December, test on the later 10–11 Jan session", { x: 6.85, y: 3.03, w: 2.5, h: 0.8, fontSize: 12.5, color: H.gray });
  T(s, [{ text: `Train ${n0(sp.train.rows)} · validation ${n0(sp.val.rows)} · test ${n0(sp.test.rows)} readings (10-minute gap)`, options: { bullet: true, breakLine: true } },
    { text: "The January test session has no one-person readings", options: { bullet: true, breakLine: true, color: H.amber } },
    { text: "Random and chronological results differ for several reasons, not only leakage", options: { bullet: true } }],
  { x: 0.5, y: 4.05, w: 9, h: 1.1, fontSize: 14, color: H.gray, paraSpaceAfter: 3 });
  s.addNotes(`PURPOSE: the strongest technical point.
NUMBERS: train ${n0(sp.train.rows)} (22 Dec – 23 Dec 14:00), validation ${n0(sp.val.rows)} (23–26 Dec), test ${n0(sp.test.rows)} (10–11 Jan); 18 readings dropped as a 10-minute gap.
TERM — temporal dependence: readings close in time are almost identical.
WHY NOT 60/20/20 BY ROW ORDER: validation would contain 2,007 empty and 19 three-person readings only.
LIMIT: no one-person readings exist in the January session, so one-person performance cannot be tested there.
TRANSITION: "Which models did we compare?"`);

  // ===================== 7
  s = add("Method");
  s.addText("Five approaches to the same problem", { placeholder: "title" });
  const models = [["Baseline", "Always guesses the most common answer", ic.base, "Baseline"],
    ["Logistic Regression", "Weighs each sensor and adds them up", ic.lr, "Logistic Regression"],
    ["Decision Tree", "A flowchart of yes/no questions", ic.dt, "Decision Tree"],
    ["Random Forest", "100 trees vote together", ic.rf, "Random Forest"],
    ["Gradient Boosting", "Each tree fixes earlier mistakes", ic.gb, "Gradient Boosting"]];
  models.forEach(([h, d, img, key], i) => {
    const x = 0.5 + i * 1.84, sel = key === K.primary_model;
    card(s, x, 1.15, 1.66, 3.1, sel ? "134E4A" : H.panel, sel ? H.teal : undefined);
    s.addImage({ data: img, x: x + 0.2, y: 1.35, w: 0.48, h: 0.48, objectName: nm("modelIcon") });
    T(s, h, { x: x + 0.15, y: 1.95, w: 1.4, h: 0.7, fontSize: 15, bold: true, color: sel ? H.teal : H.white });
    T(s, d, { x: x + 0.15, y: 2.65, w: 1.4, h: 0.85, fontSize: 12.5, color: H.gray });
    T(s, f3(K.models[key].val_macro_f1), { x: x + 0.15, y: 3.5, w: 1.4, h: 0.4, fontSize: 20, bold: true, color: sel ? H.teal : H.slate });
    T(s, "validation macro F1", { x: x + 0.15, y: 3.88, w: 1.4, h: 0.3, fontSize: 10, color: H.slate });
  });
  T(s, `Chosen on validation: ${K.primary_model}. The simplest learner won — more complexity is not automatically better.`,
    { x: 0.5, y: 4.45, w: 9, h: 0.5, fontSize: 15, bold: true, color: H.teal });
  s.addNotes(`PURPOSE: the models, one sentence each.
NUMBERS (validation macro F1): ${models.map(([h, , , k]) => `${h} ${f3(K.models[k].val_macro_f1)}`).join("; ")}.
TERM — hyperparameters: settings chosen before training (tree depth, regularisation strength). We tried a small grid of them, chosen on validation only.
WHY THE SIMPLE MODEL WON: the main signal (bright vs dark, CO2 level) is close to linear; flexible models fitted details of the training period that did not carry over.
TRANSITION: "Then came the first surprise."`);

  // ===================== 8
  pres.addSection({ title: "Findings" });
  s = add("Findings");
  s.addText("Excellent benchmark performance did not transfer", { placeholder: "title" });
  T(s, `${K.primary_model} · macro F1 over the classes present in each test set`, { x: 0.5, y: 1.05, w: 9, h: 0.35, fontSize: 14, color: H.slate });
  [[0.5, "Random split", "test covers classes 0–3", LR.random_macro_f1, H.blue], [5.15, "Later session (10–11 Jan)", "test covers classes 0, 2, 3", LR.test_macro_f1_observed, H.amber]].forEach(([x, h, sub, v, c]) => {
    card(s, x, 1.55, 4.35, 2.5);
    T(s, h, { x: x + 0.3, y: 1.72, w: 3.8, h: 0.4, fontSize: 18, bold: true, color: H.gray });
    T(s, f3(v), { x: x + 0.3, y: 2.12, w: 3.8, h: 0.95, fontSize: 60, bold: true, color: c, valign: "middle" });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: x + 0.3, y: 3.15, w: 3.75, h: 0.22, rectRadius: 0.11, fill: { color: H.panel2 }, line: { color: H.panel2 }, objectName: nm("track") });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: x + 0.3, y: 3.15, w: 3.75 * v, h: 0.22, rectRadius: 0.11, fill: { color: c }, line: { color: c }, objectName: nm("bar") });
    T(s, sub, { x: x + 0.3, y: 3.5, w: 3.8, h: 0.35, fontSize: 13, color: H.slate });
  });
  T(s, "A model can do very well on familiar data and struggle when conditions change.", { x: 0.5, y: 4.25, w: 9, h: 0.4, fontSize: 17, bold: true });
  T(s, `Fixed four-class macro F1 on the later session: ${f3(LR.test_macro_f1_fixed4)}. Random split inside December only: ${f3(LR.dec_random_macro_f1)} (vs ${f3(LR.val_macro_f1)} chronological).`,
    { x: 0.5, y: 4.68, w: 9, h: 0.45, fontSize: 12, color: H.slate });
  s.addNotes(`PURPOSE: the first surprise.
NUMBERS: random split ${f3(LR.random_macro_f1)} vs January session ${f3(LR.test_macro_f1_observed)} (observed-class macro F1). Fixed four-class: ${f3(LR.test_macro_f1_fixed4)}.
SAY: this is macro F1, not accuracy.
NUANCE (likely question "is it all leakage?"): within December, a random split gives ${f3(LR.dec_random_macro_f1)} vs ${f3(LR.val_macro_f1)} chronological, so near-twin readings explain only a small part. The random training set also contains ${n0(K.random_split_info.january_rows_in_random_train)} January readings, including ${K.random_split_info.low_light_occupied_in_random_train} of the ${K.random_split_info.low_light_occupied_total} low-light occupied ones, and the test classes differ.
TRANSITION: "Second question: do we need all five sensor types?"`);

  // ===================== 9
  s = add("Findings");
  s.addText("Five sensor types. Thirty-one combinations.", { placeholder: "title" });
  SENS.forEach(([lab, img, col], i) => {
    circ(s, 0.6 + i * 0.95, 1.2, 0.78, img, col);
    T(s, lab, { x: 0.45 + i * 0.95, y: 2.03, w: 1.08, h: 0.3, fontSize: 12, align: "center", color: col });
  });
  T(s, "Each sensor type is either in or out", { x: 0.6, y: 2.65, w: 4.6, h: 0.4, fontSize: 17, color: H.gray });
  T(s, "31", { x: 0.6, y: 3.05, w: 1.6, h: 1.1, fontSize: 66, bold: true, color: H.teal, valign: "middle" });
  T(s, "possible combinations, each trained and scored the same way", { x: 2.2, y: 3.25, w: 2.9, h: 0.8, fontSize: 15, color: H.gray });
  [["1 type", 5], ["2 types", 10], ["3 types", 10], ["4 types", 5], ["All 5", 1]].forEach(([l, v], i) => {
    const y = 1.15 + i * 0.68;
    card(s, 5.5, y, 4.0, 0.56);
    T(s, l, { x: 5.7, y, w: 1.3, h: 0.56, fontSize: 16, bold: true, valign: "middle" });
    s.addShape(pres.shapes.RECTANGLE, { x: 7.05, y: y + 0.16, w: 0.2 * v, h: 0.24, fill: { color: H.teal }, line: { color: H.teal }, objectName: nm("bar") });
    T(s, String(v), { x: 7.15 + 0.2 * v, y, w: 0.5, h: 0.56, fontSize: 16, valign: "middle", color: H.teal });
  });
  T(s, "The best combination of each size was chosen on validation data, then tested once.", { x: 0.6, y: 4.6, w: 9, h: 0.4, fontSize: 14, color: H.slate, italic: true });
  s.addNotes(`PURPOSE: the sensor experiment.
SAY: five types, each in or out: 2 x 2 x 2 x 2 x 2 = 32, minus "no sensors" = 31.
METHOD: same model (${K.primary_model}) and settings for all 31; the best of each size chosen on validation; criterion = within 0.03 macro F1 (absolute) of all five.
TERM — sensor ablation: removing sensor types to see what is lost.
TRANSITION: "Here is what we found."`);

  // ===================== 10
  s = add("Findings");
  s.addText("Light alone nearly matched all five sensor types", { placeholder: "title" });
  [[1.1, "A · Light only", S.light_only_val, S.light_only_test, H.blue], [2.85, "B · All five modalities", S.full_val, S.full_test, H.teal]].forEach(([y, h, v, t, c]) => {
    card(s, 0.5, y, 3.6, 1.6);
    T(s, h, { x: 0.7, y: y + 0.12, w: 3.2, h: 0.35, fontSize: 16, bold: true, color: c });
    T(s, f3(v), { x: 0.7, y: y + 0.5, w: 1.5, h: 0.6, fontSize: 30, bold: true, valign: "middle" });
    T(s, "validation", { x: 0.7, y: y + 1.1, w: 1.5, h: 0.3, fontSize: 12, color: H.slate });
    T(s, f3(t), { x: 2.3, y: y + 0.5, w: 1.6, h: 0.6, fontSize: 30, bold: true, color: H.amber, valign: "middle" });
    T(s, "later session", { x: 2.3, y: y + 1.1, w: 1.6, h: 0.3, fontSize: 12, color: H.slate });
  });
  await fig(s, FIG("fig12_sensor_tradeoff"), 4.35, 1.1, 5.15, 3.35);
  T(s, "Fewer sensor types kept nearly the same performance here, but both configurations performed poorly in the later session.",
    { x: 0.5, y: 4.6, w: 9, h: 0.5, fontSize: 14, bold: true });
  s.addNotes(`PURPOSE: the central sensor result.
NUMBERS: light only ${f3(S.light_only_val)} validation -> ${f3(S.light_only_test)} later session; all five ${f3(S.full_val)} -> ${f3(S.full_test)}. ${S.n_meeting} of 31 combinations met the 0.03 criterion. Removing light from the full set: ${f3(S.without_light_val)} on validation.
SAY: "light only" still uses four light columns — one modality, not one sensor.
DO NOT SAY: light is enough in general. The honest conclusion: in this dataset light kept nearly the same performance, but neither configuration generalised to the later session.
TRANSITION: "Why was light so powerful?"`);

  // ===================== 11
  s = add("Findings");
  s.addText("The model depended heavily on light", { placeholder: "title" });
  await fig(s, FIG("fig11_sensor_group_importance"), 0.5, 1.1, 5.6, 3.2);
  const gi = K.group_importance;
  T(s, `−${f3(gi.Light)}`, { x: 6.4, y: 1.1, w: 3.1, h: 0.75, fontSize: 40, bold: true, color: H.blue, valign: "bottom" });
  T(s, "drop in validation macro F1 when the light readings were shuffled", { x: 6.4, y: 1.9, w: 3.1, h: 0.6, fontSize: 14, color: H.gray });
  T(s, `CO₂ −${f3(gi.CO2)} · temperature −${f3(gi.Temperature)}`, { x: 6.4, y: 2.65, w: 3.1, h: 0.4, fontSize: 14, color: H.teal });
  T(s, "Correlated sensors share information, and importance shows what the model used, not what causes occupancy.",
    { x: 6.4, y: 3.2, w: 3.1, h: 1.1, fontSize: 12.5, color: H.slate });
  T(s, "When light information was disrupted, performance fell sharply.", { x: 0.5, y: 4.5, w: 9, h: 0.45, fontSize: 15, bold: true });
  s.addNotes(`PURPOSE: interpretability.
NUMBERS: shuffling light drops validation macro F1 by ${f3(gi.Light)}; CO2 ${f3(gi.CO2)}; temperature ${f3(gi.Temperature)}; sound and motion close to 0.
TERM — permutation importance: scramble a sensor type and measure how much the score drops.
LIMIT: not proof of cause; correlated sensors cover for each other.
TRANSITION: "That dependence explains our biggest discovery."`);

  // ===================== 12
  s = add("Findings");
  s.addText("Three people inside. AI predicted zero.", { placeholder: "title" });
  function room(x, bright, ex, okColor) {
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 1.1, w: 3.0, h: 2.15, rectRadius: 0.15, fill: { color: bright ? H.warm : H.panel },
      line: { color: bright ? H.amber : H.slate, width: 2 }, objectName: nm("roomIllustration") });
    if (bright) s.addShape(pres.shapes.OVAL, { x: x + 0.55, y: 1.25, w: 1.9, h: 1.9, fill: { color: "FDE68A", transparency: 35 }, line: { color: "FDE68A", transparency: 100 }, objectName: nm("glow") });
    s.addShape(pres.shapes.OVAL, { x: x + 1.38, y: 1.2, w: 0.24, h: 0.24, fill: { color: bright ? H.amber : "475569" }, line: { color: bright ? H.amber : "475569" }, objectName: nm("lamp") });
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: x + 1.0, y: 1.85, w: 1.0, h: 0.6, rectRadius: 0.06, fill: { color: bright ? "CBD5E1" : "334155" }, line: { color: bright ? "CBD5E1" : "334155" }, objectName: nm("table") });
    [[x + 0.35, 1.85], [x + 2.2, 1.85], [x + 1.25, 2.55]].forEach(([px, py]) => s.addImage({ data: bright ? ic.userT : ic.user, x: px, y: py, w: 0.5, h: 0.5, objectName: nm("person") }));
    T(s, `Actual ${ex.actual} · Predicted ${ex.predicted}`, { x, y: 3.32, w: 3.0, h: 0.42, fontSize: 18, bold: true, align: "center", color: okColor });
    T(s, `${ex.timestamp.slice(8, 10)} Jan ${hhmm(ex.timestamp)} · light ${ex.light.join("/")} lux · CO₂ ${ex.co2} ppm · motion ${ex.pir[0] + ex.pir[1] > 0 ? "yes" : "no"}`,
      { x, y: 3.75, w: 3.0, h: 0.5, fontSize: 11, align: "center", color: H.gray });
  }
  room(0.5, true, EXA, H.teal);
  room(3.7, false, EXB, H.red);
  card(s, 6.95, 1.1, 2.55, 3.15, H.panel, H.red);
  T(s, `${TP.predicted_empty} of ${TP.total}`, { x: 7.1, y: 1.25, w: 2.3, h: 0.7, fontSize: 34, bold: true, color: H.red, valign: "middle" });
  T(s, `three-person readings predicted as empty (${pct(TP.predicted_empty / TP.total)})`, { x: 7.1, y: 1.95, w: 2.3, h: 0.65, fontSize: 13, color: H.gray });
  T(s, `All in low light, 10 Jan ${hhmm(LL.test_dark_occupied_time_range[0])}–${hhmm(LL.test_dark_occupied_time_range[1])}. December: only ${LL.trainval_occupied_and_dark} of ${n0(LL.trainval_occupied)} occupied readings were that dark.`,
    { x: 7.1, y: 2.65, w: 2.3, h: 1.5, fontSize: 12.5, color: H.gray });
  T(s, "The model relied on a lighting pattern that changed.", { x: 0.5, y: 4.4, w: 6.3, h: 0.4, fontSize: 15, bold: true });
  T(s, "Conceptual illustrations of the recorded conditions, not photographs. Low light = brightest of 4 light channels < 100 lux.",
    { x: 0.5, y: 4.8, w: 9, h: 0.3, fontSize: 10, color: H.slate, italic: true });
  s.addNotes(`PURPOSE: the most memorable slide.
OBSERVED: ${TP.predicted_empty} of ${TP.total} three-person readings (${pct(TP.predicted_empty / TP.total)}) in the later session were predicted as empty. All occurred 10 Jan ${hhmm(LL.test_dark_occupied_time_range[0])}–${hhmm(LL.test_dark_occupied_time_range[1])}, when every light channel read under 100 lux; CO2 rose ${LL.test_dark_occupied_co2_start_end[0]} -> ${LL.test_dark_occupied_co2_start_end[1]} ppm and ${pct(LL.test_dark_occupied_share_with_motion)} of readings had motion.
LEFT example: ${EXA.timestamp}, light ${EXA.light.join("/")} lux, CO2 ${EXA.co2} -> predicted ${EXA.predicted}. RIGHT: ${EXB.timestamp}, light ${EXB.light.join("/")} lux, CO2 ${EXB.co2} -> predicted ${EXB.predicted}.
INTERPRETATION (plausible, not proven): in December occupied meant bright (${LL.trainval_occupied_and_dark} of ${n0(LL.trainval_occupied)} exceptions), so the model learned "light on = people". This is a spurious correlation exposed by distribution shift.
CAREFUL: the dataset does not say the lights were switched off — say "low light".
LIKELY QUESTION: "What evidence would prove the cause?" — more occupied low-light recordings, notes on lamp use, retraining with such data.
TRANSITION: "Let me show it in the dashboard."`);

  // ===================== 13
  pres.addSection({ title: "Wrap-up" });
  s = add("Wrap-up");
  s.addText("See RoomSense AI in action", { placeholder: "title" });
  await fig(s, SHOT, 0.5, 1.05, 5.9, 3.95, 0.05);
  T(s, [{ text: "Pick a real January reading", options: { bullet: { type: "number" }, breakLine: true } },
    { text: "See the sensor values", options: { bullet: { type: "number" }, breakLine: true } },
    { text: "Audience guesses", options: { bullet: { type: "number" }, breakLine: true } },
    { text: "Reveal actual occupancy", options: { bullet: { type: "number" }, breakLine: true } },
    { text: "Compare sensor configurations", options: { bullet: { type: "number" } } }],
  { x: 6.65, y: 1.1, w: 2.85, h: 2.4, fontSize: 15, color: H.gray, paraSpaceAfter: 7 });
  card(s, 6.65, 3.6, 2.85, 1.4);
  T(s, "Backup if the app fails", { x: 6.8, y: 3.7, w: 2.6, h: 0.3, fontSize: 13, bold: true, color: H.amber });
  T(s, `${EXA.timestamp.slice(11)} → predicted ${EXA.predicted}, actual ${EXA.actual}\n${EXB.timestamp.slice(11)} → predicted ${EXB.predicted}, actual ${EXB.actual}\npython demo/cli_demo.py`,
    { x: 6.8, y: 4.02, w: 2.6, h: 0.95, fontSize: 11.5, color: H.gray });
  T(s, "Real screenshot (cropped) · historical data, not live sensors", { x: 0.5, y: 5.0, w: 5.9, h: 0.22, fontSize: 9, color: H.slate, italic: true });
  s.addNotes(`PURPOSE: a one-minute demo.
STEPS: streamlit run demo/app.py -> category "Correct occupied-room prediction" -> reveal -> category "Low-light prediction failure" -> reveal -> point at the three configuration cards (all predict 0).
SAY: this replays historical readings; it is not connected to live sensors.
FALLBACK: use this screenshot and the backup box, or run python demo/cli_demo.py.
TRANSITION: "So what worked, and what didn't?"`);

  // ===================== 14
  s = add("Wrap-up");
  s.addText("Promising idea. Important limitations.", { placeholder: "title" });
  card(s, 0.5, 1.1, 4.35, 3.05); card(s, 5.15, 1.1, 4.35, 3.05);
  s.addImage({ data: ic.plus, x: 0.75, y: 1.28, w: 0.4, h: 0.4, objectName: nm("worked") });
  s.addImage({ data: ic.minus, x: 5.4, y: 1.28, w: 0.4, h: 0.4, objectName: nm("didnt") });
  T(s, "What worked", { x: 1.3, y: 1.28, w: 3.3, h: 0.4, fontSize: 19, bold: true, color: H.teal, valign: "middle" });
  T(s, "What did not", { x: 5.95, y: 1.28, w: 3.3, h: 0.4, fontSize: 19, bold: true, color: H.amber, valign: "middle" });
  T(s, [{ text: "Sensor readings carried occupancy information", options: { bullet: true, breakLine: true } },
    { text: "Light alone ≈ all five sensor types", options: { bullet: true, breakLine: true } },
    { text: "Realistic testing exposed a hidden failure", options: { bullet: true } }],
  { x: 0.75, y: 1.9, w: 3.9, h: 2.1, fontSize: 15, color: H.gray, paraSpaceAfter: 8 });
  T(s, [{ text: "Did not generalise to the later session", options: { bullet: true, breakLine: true } },
    { text: "Low-light occupied rooms called empty", options: { bullet: true, breakLine: true } },
    { text: "No one-person readings in the test session", options: { bullet: true, breakLine: true } },
    { text: `One room, 0–3 people, ${K.dataset.n_occupied_dates} dates with people`, options: { bullet: true } }],
  { x: 5.4, y: 1.9, w: 3.9, h: 2.1, fontSize: 15, color: H.gray, paraSpaceAfter: 8 });
  card(s, 0.5, 4.35, 9.0, 0.7, H.panel2);
  T(s, "Next step: collect more varied occupancy examples across rooms and lighting conditions.", { x: 0.75, y: 4.35, w: 8.6, h: 0.7, fontSize: 15, bold: true, valign: "middle" });
  s.addNotes(`PURPOSE: honest scope.
NUMBERS: empty rooms were all recognised (false-occupied ${pct(K.primary_test.false_occupied_rate)}), but ${pct(K.primary_test.false_empty_rate)} of occupied readings were called empty, so the model is not ready for room availability.
OTHER LIMITS: fixed sensor placement; no energy, privacy or deployment measurement; the test set was also inspected in a labelled post-hoc check.
LIKELY QUESTION: "Would it work in another building?" — not shown; it already failed when conditions changed in the same room.
TRANSITION: "To wrap up."`);

  // ===================== 15
  s = add("Wrap-up", "TITLE_DARK");
  T(s, "AI can learn from a room — but it can also learn the wrong thing", { x: 0.6, y: 0.55, w: 8.8, h: 1.0, fontSize: 28, bold: true, color: H.teal, valign: "middle" });
  [["Camera-free occupancy estimation was feasible under familiar conditions", H.teal],
    ["Light-only modeling nearly matched the complete sensor system", H.blue],
    ["Changing lighting conditions exposed a major generalisation weakness", H.red]].forEach(([t, c], i) => {
    const x = 0.6 + i * 3.0;
    card(s, x, 1.85, 2.8, 1.75);
    T(s, String(i + 1), { x: x + 0.2, y: 1.98, w: 0.6, h: 0.6, fontSize: 30, bold: true, color: c });
    T(s, t, { x: x + 0.2, y: 2.6, w: 2.45, h: 0.95, fontSize: 14 });
  });
  T(s, "github.com/Mohamedsuliman2/roomsense-ai", { x: 0.6, y: 3.95, w: 8.8, h: 0.35, fontSize: 13, color: H.slate });
  T(s, "Thank you — Questions?", { x: 0.6, y: 4.4, w: 8.8, h: 0.7, fontSize: 32, bold: true });
  s.addNotes(`PURPOSE: answer both research questions with evidence.
Q1: yes under familiar conditions (${f3(LR.val_macro_f1)} validation), and one sensor type (light, ${f3(S.light_only_val)}) was enough in this data.
Q2: not reliably — ${f3(LR.test_macro_f1_observed)} on the later session; ${TP.predicted_empty} of ${TP.total} three-person readings called empty in low light.
KEY LESSON: finding out why a model fails can be worth more than an impressive accuracy score.
TODO: replace the GitHub line with the real public URL; add a QR code only after the URL works.`);

  await pres.writeFile({ fileName: OUT });
  if (APPLY_THEME && fs.existsSync(APPLY_THEME)) await require(APPLY_THEME).applyTheme(OUT, THEME);
  console.log("wrote", OUT);
})();
