// Executive deck (12 slides, 16:9) built with pptxgenjs from charts/deck_data.json, so every
// figure comes from the evidence data. Run: node build_deck.js  ->  03_deliverables/*.pptx
const path = require("path");
const fs = require("fs");
const pptxgen = require("pptxgenjs");
const { applyTheme } = require(process.env.PPTX_SKILL + "/scripts/apply_theme.js");

const D = JSON.parse(fs.readFileSync(path.join(__dirname, "charts", "deck_data.json"), "utf8"));
const OUT = path.join(__dirname, "..", "03_deliverables", "Microsoft_AI_Strategy_Executive_Deck.pptx");

const THEME = {
  name: "AI Strategy",
  headFontFace: "Arial",
  bodyFontFace: "Arial",
  colors: {
    dk1: "191919", lt1: "FFFFFF", dk2: "08090B", lt2: "F5F5F4",
    accent1: "B45309", accent2: "A8A29E", accent3: "FFC900", accent4: "D97706", accent5: "78350F", accent6: "666666",
    hlink: "92400E", folHlink: "78350F",
  },
};
const HEX = THEME.colors;
const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.33 x 7.5 in
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = "Microsoft: AI and Business Transformation Strategy";
pres.author = "Dinesh Navaneethan";
const C = pres.SchemeColor;

const pct = (x, d = 1) => `${(x * 100).toFixed(d)}%`;
const bn = (x, d = 1) => `$${x.toFixed(d)}bn`;
const W = 13.333, M = 0.6;

// ---------------------------------------------------------------- layouts
pres.defineSlideMaster({
  title: "TITLE_DARK",
  background: { color: HEX.dk2 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: M, y: 2.0, w: 10.5, h: 2.2, fontSize: 44, bold: true, color: "F5F3EF", valign: "top", align: "left", margin: 0 }, text: "" } },
    { placeholder: { options: { name: "body", type: "body", x: M, y: 4.35, w: 10, h: 0.8, fontSize: 20, color: "C9C6BF", align: "left", margin: 0 }, text: "" } },
  ],
});
pres.defineSlideMaster({
  title: "CONTENT",
  background: { color: HEX.lt1 },
  margin: [0.5, 0.6, 0.6, 0.6],
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: M, y: 0.62, w: W - 2 * M, h: 1.0, fontSize: 28, bold: true, color: HEX.dk2, valign: "top", align: "left", margin: 0 }, text: "" } },
    { text: { text: "Microsoft: AI and Business Transformation Strategy  ·  Outside-in analysis, December 2026", options: { x: M, y: 7.08, w: 8, h: 0.25, fontSize: 10.5, color: "8A8A8A", margin: 0 } } },
  ],
  slideNumber: { x: W - M - 0.5, y: 7.08, w: 0.5, h: 0.25, fontSize: 10.5, color: "8A8A8A", align: "right" },
});

// ---------------------------------------------------------------- helpers
function content(section, kicker, title, source, notes) {
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: section });
  s.addText(kicker.toUpperCase(), { x: M, y: 0.3, w: 8, h: 0.25, fontSize: 11, bold: true, color: C.accent1, charSpacing: 2, margin: 0, isTextBox: true, objectName: "Kicker" });
  s.addText(title, { placeholder: "title" });
  if (source) s.addText(`Source: ${source}`, { x: M, y: 6.62, w: W - 2 * M, h: 0.4, valign: "bottom", fontSize: 10, color: "8A8A8A", margin: 0, isTextBox: true, objectName: "Source" });
  if (notes) s.addNotes(notes);
  return s;
}
function card(s, x, y, w, h, fill = C.background2) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, fill: { color: fill }, line: { type: "none" }, rectRadius: 0.08, objectName: "Card" });
}
function stat(s, x, y, w, big, label, color = C.accent1) {
  s.addText(big, { x, y, w, h: 0.75, fontSize: 36, bold: true, color, margin: 0, isTextBox: true, objectName: "Stat" });
  s.addText(label, { x, y: y + 0.78, w, h: 0.7, fontSize: 14, color: C.text1, margin: 0, valign: "top", isTextBox: true, objectName: "Stat label" });
}
function tag(s, x, y, text) { // evidence label pill, e.g. [S]
  s.addText(text, { x, y, w: 0.42, h: 0.26, fontSize: 10.5, bold: true, color: "6B5D48", fill: { color: "F1ECE2" }, align: "center", margin: 0, isTextBox: true, objectName: "Evidence tag" });
}
const barOpts = (extra) => Object.assign({
  barDir: "bar", catAxisLabelColor: "444444", catAxisLabelFontSize: 13, catAxisLabelFontFace: "+mn-lt", valAxisHidden: true,
  valGridLine: { style: "none" }, catGridLine: { style: "none" }, catAxisLineShow: false, showValue: true, dataLabelPosition: "outEnd",
  dataLabelColor: HEX.dk1, dataLabelFontSize: 13, dataLabelFontFace: "+mn-lt", dataLabelFontBold: true, showLegend: false, barGapWidthPct: 45,
}, extra);

// ---------------------------------------------------------------- 1. title
pres.addSection({ title: "Opening" });
let s = pres.addSlide({ masterName: "TITLE_DARK", sectionTitle: "Opening" });
s.addText("STRATEGY REPORT  ·  EXECUTIVE SUMMARY DECK", { x: M, y: 1.35, w: 9, h: 0.3, fontSize: 13, bold: true, color: C.accent3, charSpacing: 3, margin: 0, isTextBox: true });
s.addText("Microsoft: AI and Business Transformation Strategy", { placeholder: "title" });
s.addText("Building sustainable competitive advantage in the AI era", { placeholder: "body" });
s.addText("Dinesh Navaneethan",
  { x: M, y: 6.55, w: 12, h: 0.35, fontSize: 13, color: "8F8B83", margin: 0, isTextBox: true });
s.addNotes("Outside-in analysis using public filings, regulator documents and independent evaluations to 9 December 2026. Every figure traces to the evidence workbook. Labels: F company fact, X independent, A analysis, R recommendation, S scenario.");

// ---------------------------------------------------------------- 2. executive summary
pres.addSection({ title: "Summary" });
s = content("Summary", "Executive summary", "Microsoft should compete as the open, measured platform for enterprise AI work", null,
  "Answer first. Situation: huge, mostly locked-in infrastructure bet. Complication: that bet buys parity assets, while the rare asset (the work graph) is barely monetised, customers can't prove value, and regulators target bundling. Resolution: open, measured work platform.");
const cols = [
  ["Situation", "F", [`FY26 cash capex ${bn(D.capex["FY26 cash capex"])} (+${pct(D.capex_growth, 0)})`, `${bn(D.capex["Leases not yet started"])} of leases signed, not yet started`, `Azure +${pct(D.azure_growth, 0)}; gross margin ${pct(D.gm_fy25)} → ${pct(D.gm_fy26)}`]],
  ["Complication", "A", ["Infrastructure, models and silicon are parity assets", `The rare asset, the work graph, is only ≈${pct(D.attach)} monetised`, "Customers can't prove value; regulators target the bundle"]],
  ["Resolution", "R", ["Open the work graph to any model or agent", "Build customer-auditable value measurement in", "Shift pricing from bundles to consumption and outcomes"]],
];
cols.forEach(([head, lab, items], i) => {
  const x = M + i * 4.1, y = 1.85, w = 3.85, h = 3.65;
  card(s, x, y, w, h, i === 2 ? "FDF3E1" : C.background2);
  s.addText(head, { x: x + 0.3, y: y + 0.28, w: 2.8, h: 0.4, fontSize: 20, bold: true, color: i === 2 ? C.accent1 : C.text2, margin: 0, isTextBox: true });
  tag(s, x + w - 0.72, y + 0.33, lab);
  s.addText(items.map((t, k) => ({ text: t, options: { bullet: true, breakLine: k < items.length - 1 } })),
    { x: x + 0.3, y: y + 0.95, w: w - 0.55, h: h - 1.2, fontSize: 15, color: C.text1, valign: "top", paraSpaceAfter: 12, margin: 0, isTextBox: true });
});

s.addText([{ text: "First 12 months: ", options: { bold: true, color: C.accent1 } },
  { text: "prove value in-product, open Copilot to third-party models and agents, secure agents by default, and restore AI disclosure." }],
  { x: M, y: 5.75, w: W - 2 * M, h: 0.6, fontSize: 16, color: C.text1, margin: 0, isTextBox: true });

// ---------------------------------------------------------------- 3. the bet
pres.addSection({ title: "Diagnosis" });
s = content("Diagnosis", "The investment bet", `Microsoft's AI bet is already locked in: ${bn(D.capex["Leases not yet started"])} of data-centre leases are signed but not yet started`,
  "Microsoft FY26 10-K and earnings releases (F009, F010, F020, F025, F030, F120, F001–F006).",
  "Leases not yet commenced start between FY27 and FY33. Servers depreciate over 2–6 years, so capex flows into the P&L quickly.");
s.addChart(pres.charts.BAR, [{ name: "US$bn", labels: Object.keys(D.capex), values: Object.values(D.capex) }],
  barOpts({ x: M, y: 1.75, w: 7.6, h: 4.6, chartColors: [HEX.accent2, HEX.accent2, HEX.accent2, HEX.accent1], dataLabelFormatCode: '"$"0.0"bn"', valAxisMaxVal: 420,
    showTitle: true, title: "AI investment commitments, US$bn", titleFontSize: 13, titleColor: "444444", titleFontFace: "+mn-lt", catAxisOrientation: "maxMin" }));
stat(s, 8.75, 1.9, 4, `${D.leases_x_capex.toFixed(1)}x`, "signed leases versus FY26 cash capex");
stat(s, 8.75, 3.45, 4, pct(D.capex_q1_pct, 0), "of quarterly revenue spent on capex in Q1 FY27");
stat(s, 8.75, 5.0, 4, `+${pct(D.azure_growth, 0)}`, "Azure growth: the infrastructure side is working", C.text2);

// ---------------------------------------------------------------- 4. parity
s = content("Diagnosis", "Competitive position", "But infrastructure is a parity asset: AWS is larger and Google Cloud is growing twice as fast",
  "Company filings, Jul–Sep 2026 quarter (F022–F023, F054–F055, F059–F060); VRIO analysis, report Section 3.1.",
  "Same calendar quarter for all three. VRIO: Microsoft's sustained advantages are the work graph, channel and GitHub; Azure, models and silicon are parity.");
const cl = D.cloud;
s.addChart(pres.charts.BAR, [{ name: "Revenue", labels: cl.map(c => c.name), values: cl.map(c => c.rev) }],
  barOpts({ x: M, y: 1.75, w: 4.1, h: 3.2, chartColors: cl.map(c => c.name === "Azure" ? HEX.accent1 : HEX.accent2), dataLabelFormatCode: '"$"0.0"bn"', valAxisMaxVal: 60, catAxisOrientation: "maxMin",
    showTitle: true, title: "Quarterly revenue", titleFontSize: 13, titleColor: "444444", titleFontFace: "+mn-lt" }));
s.addChart(pres.charts.BAR, [{ name: "Growth", labels: cl.map(c => c.name), values: cl.map(c => c.growth) }],
  barOpts({ x: 4.85, y: 1.75, w: 3.9, h: 3.2, chartColors: cl.map(c => c.name === "Azure" ? HEX.accent1 : HEX.accent2), dataLabelFormatCode: '+0%', valAxisMaxVal: 1.35, catAxisOrientation: "maxMin",
    showTitle: true, title: "Year-on-year growth", titleFontSize: 13, titleColor: "444444", titleFontFace: "+mn-lt" }));
card(s, 9.1, 1.85, 3.63, 4.55);
s.addText("Which assets are rare? (VRIO)", { x: 9.35, y: 2.05, w: 3.2, h: 0.4, fontSize: 15, bold: true, color: C.text2, margin: 0, isTextBox: true });
s.addText([
  { text: "Sustained", options: { bold: true, color: C.accent1, breakLine: true } },
  { text: "Enterprise work graph", options: { breakLine: true } }, { text: "Sales and partner channel", options: { breakLine: true } }, { text: "GitHub", options: { breakLine: true } },
  { text: " ", options: { breakLine: true, fontSize: 8 } },
  { text: "Parity", options: { bold: true, color: "6B6B6B", breakLine: true } },
  { text: "Azure infrastructure", options: { breakLine: true } }, { text: "Model weights", options: { breakLine: true } }, { text: "Custom silicon", options: { breakLine: true } },
  { text: " ", options: { breakLine: true, fontSize: 8 } },
  { text: "Temporary", options: { bold: true, color: "6B6B6B", breakLine: true } },
  { text: "OpenAI rights (to 2030–32)" },
], { x: 9.35, y: 2.55, w: 3.2, h: 3.7, fontSize: 14, color: C.text1, valign: "top", margin: 0, isTextBox: true });
s.addText("Microsoft's heaviest spending buys assets rivals can match. Its lasting edge is where work happens.",
  { x: M, y: 5.25, w: 8.1, h: 0.9, fontSize: 15, italic: true, color: C.text2, margin: 0, isTextBox: true });

// ---------------------------------------------------------------- 5. under-monetised
s = content("Diagnosis", "Monetisation", `Microsoft's rare asset, the enterprise work graph, is only ≈${pct(D.attach)} monetised through paid Copilot`,
  "Microsoft earnings (F036, F037); list price from analyst source (F050). Scenario is illustrative [S], at list price before discounts, not a forecast.",
  "30m+ paid Copilot seats against 450m+ paid M365 commercial seats. Microsoft stopped disclosing the seat count in Q1 FY27.");
card(s, M, 1.85, 4.0, 4.55);
s.addText(pct(D.attach), { x: M + 0.3, y: 2.15, w: 3.5, h: 1.2, fontSize: 64, bold: true, color: C.accent1, margin: 0, isTextBox: true });
s.addText(`of ${D.seats}m+ paid Microsoft 365 seats carry a paid Copilot licence (${D.copilot}m+)`, { x: M + 0.3, y: 3.4, w: 3.45, h: 1.0, fontSize: 15, color: C.text1, margin: 0, valign: "top", isTextBox: true });
s.addText("Seat count no longer disclosed from Q1 FY27", { x: M + 0.3, y: 5.4, w: 3.45, h: 0.7, fontSize: 14, italic: true, color: "6B6B6B", margin: 0, valign: "top", isTextBox: true });
s.addChart(pres.charts.BAR, [{ name: "Revenue", labels: D.scenario.map(r => r.label), values: D.scenario.map(r => r.rev) }],
  barOpts({ x: 5.0, y: 1.75, w: 7.7, h: 4.0, chartColors: [HEX.accent2, HEX.accent1, HEX.accent1], dataLabelFormatCode: '"~$"0.0"bn"', valAxisMaxVal: 50, catAxisOrientation: "maxMin",
    showTitle: true, title: `Illustrative annual Copilot revenue at $${D.price} list price, US$bn`, titleFontSize: 13, titleColor: "444444", titleFontFace: "+mn-lt" }));
tag(s, 12.3, 1.8, "S");
s.addText("The prize is depth, not reach: every point of attach is worth about $1.6bn a year at list price.",
  { x: 5.15, y: 5.85, w: 7.5, h: 0.6, fontSize: 14, italic: true, color: C.text2, margin: 0, isTextBox: true });

// ---------------------------------------------------------------- 6. value proof
s = content("Diagnosis", "Customer value", "Customers can't yet prove value: the more rigorous the study, the smaller the measured saving",
  "UK government evaluations GDS, DWP, HMRC, DBT (F105–F110) [X]; % of a 37-hour week (D28–D30). Break-even [S]: $30 licence, $50/hour, 46 weeks.",
  "None of the four evaluations assessed value for money. DBT, with a control group, found no evidence that time savings became productivity.");
const rg = D.rigour.filter(r => r.share !== null);
s.addChart(pres.charts.BAR, [{ name: "Time saved", labels: rg.map(r => `${r.label}: ${r.design}`), values: rg.map(r => r.share) }],
  barOpts({ x: M, y: 1.75, w: 7.4, h: 3.6, barDir: "col", chartColors: [HEX.accent2, HEX.accent2, HEX.accent1], dataLabelFormatCode: "0.0%",
    showTitle: true, title: "Time saved as % of the working week", titleFontSize: 13, titleColor: "444444", titleFontFace: "+mn-lt" }));
s.addText("DBT (control group): no evidence that time saved became productivity", { x: M, y: 5.5, w: 7.4, h: 0.6, fontSize: 14, bold: true, color: C.accent1, margin: 0, isTextBox: true });
card(s, 8.6, 1.85, 4.13, 4.55, "FDF3E1");
tag(s, 12.1, 2.0, "S");
s.addText(`~${D.breakeven_min.toFixed(1)} min`, { x: 8.9, y: 2.2, w: 3.5, h: 0.9, fontSize: 44, bold: true, color: C.accent1, margin: 0, isTextBox: true });
s.addText("saved per working day pays for the licence", { x: 8.9, y: 3.1, w: 3.6, h: 0.6, fontSize: 15, color: C.text1, margin: 0, valign: "top", isTextBox: true });
s.addText(`Even the randomised HMRC result implies time worth ~${D.value_multiple_hmrc.toFixed(1)}x the licence. Price is probably not the barrier; proof is.`,
  { x: 8.9, y: 4.05, w: 3.6, h: 1.9, fontSize: 14, color: C.text2, margin: 0, valign: "top", isTextBox: true });

// ---------------------------------------------------------------- 7. regulation
s = content("Diagnosis", "Regulation", "Regulators are targeting the bundle that carries Microsoft's AI distribution",
  "European Commission DMA decisions (F078–F082); UK CMA SMS proposal and roadmap (F066–F069); EU AI Act timeline (F070–F074).",
  "The CMA roadmap names a level playing field with Copilot, security bundling and cloud licensing. The DMA brings interoperability and anti-self-preferencing obligations to Azure.");
const events = [
  ["Aug 2026", "EU AI Act: AI Office fines apply", false],
  ["8 Dec 2026", "Azure designated a DMA gatekeeper", true],
  ["13 Feb 2027", "CMA final SMS decision due (incl. Copilot)", true],
  ["May 2027", "DMA cloud fitness report", false],
  ["~Jun 2027", "Azure DMA compliance due", true],
  ["Dec 2027", "AI Act high-risk obligations (Annex III)", false],
];
const tx0 = M + 1.0, tx1 = W - M - 1.0, ty = 3.3, step = (tx1 - tx0) / (events.length - 1);
s.addShape(pres.shapes.LINE, { x: tx0, y: ty, w: tx1 - tx0, h: 0, line: { color: "BDBDBD", width: 1.5 } });
events.forEach(([d, t, hot], i) => {
  const x = tx0 + i * step;
  s.addShape(pres.shapes.OVAL, { x: x - 0.13, y: ty - 0.13, w: 0.26, h: 0.26, fill: { color: hot ? HEX.accent1 : HEX.accent2 }, line: { color: "FFFFFF", width: 2 } });
  s.addText(d, { x: x - 1.0, y: ty - 0.85, w: 2.0, h: 0.4, fontSize: 15, bold: true, color: hot ? C.accent1 : C.text2, align: "center", margin: 0, isTextBox: true });
  s.addText(t, { x: x - 1.0, y: ty + 0.3, w: 2.0, h: 1.0, fontSize: 14, color: C.text1, align: "center", valign: "top", margin: 0, isTextBox: true });
});
card(s, M, 4.95, W - 2 * M, 1.5);
s.addText([
  { text: "What they target: ", options: { bold: true, color: C.accent1 } },
  { text: "packaging and distribution — bundles, defaults, security add-ons and cloud licensing — not just model behaviour. That is the same link between suite, identity and cloud that gives Microsoft its distribution edge." },
], { x: M + 0.3, y: 5.15, w: W - 2 * M - 0.6, h: 1.1, fontSize: 15, color: C.text1, valign: "middle", margin: 0, isTextBox: true });

// ---------------------------------------------------------------- 8. benchmark
s = content("Diagnosis", "Benchmarking", `Microsoft leads on only one of five dimensions, and it is the one under regulatory pressure`,
  "Consultant assessment [A], 1–5 scale; regulatory row: high score = low risk. * Low confidence. Full matrix with verified facts: workbook Benchmark_Matrix.",
  "Equal weights: Google 3.80, Microsoft 3.40, AWS 3.20. Microsoft only draws level with Google when distribution is weighted double.");
const B = D.benchmark;
const shade = v => ({ 5: "B45309", 4: "E9A15B", 3: "F5D9B5", 2: "F3EEE8", 1: "FFFFFF" }[v]);
const hdr = ["Dimension", ...B.companies].map((t, i) => ({ text: t, options: { bold: true, color: "FFFFFF", fill: { color: HEX.dk2 }, align: i ? "center" : "left" } }));
const body = B.dims.map((d, r) => [
  { text: d, options: { color: HEX.dk1 } },
  ...B.companies.map(c => {
    const v = B.scores[c][r];
    const low = r === 3 && c !== "Microsoft";
    return { text: `${v}${low ? "*" : ""}`, options: { align: "center", bold: true, color: v === 5 ? "FFFFFF" : HEX.dk1, fill: { color: shade(v) } } };
  }),
]);
body.push([{ text: "Average (equal weights)", options: { bold: true } }, ...B.companies.map(c => ({ text: B.avg[c].toFixed(2), options: { bold: true, align: "center" } }))]);
s.addTable([hdr, ...body], { x: M, y: 1.85, w: 8.0, colW: [3.8, 1.4, 1.4, 1.4], rowH: 0.62, fontSize: 14, fontFace: "Arial", border: { type: "solid", color: "FFFFFF", pt: 2 }, valign: "middle" });
card(s, 9.0, 1.85, 3.73, 4.55);
s.addText([
  { text: "Leads: ", options: { bold: true, color: C.accent1 } }, { text: "distribution (450m+ paid seats)", options: { breakLine: true } },
  { text: " ", options: { breakLine: true, fontSize: 8 } },
  { text: "Trails: ", options: { bold: true, color: C.accent1 } }, { text: "infrastructure (AWS), models (Google)", options: { breakLine: true } },
  { text: " ", options: { breakLine: true, fontSize: 8 } },
  { text: "Most exposed: ", options: { bold: true, color: C.accent1 } }, { text: "regulation — the same bundle seen from the other side" },
], { x: 9.3, y: 2.1, w: 3.2, h: 4.0, fontSize: 15, color: C.text1, valign: "top", margin: 0, isTextBox: true });

// ---------------------------------------------------------------- 9. options
pres.addSection({ title: "Options and recommendation" });
s = content("Options and recommendation", "Strategic options", "Of five options, an open, measured work platform ranks first under every weighting tested",
  "Consultant scoring [A], 1–5 per criterion, base-case weights. Workbook sheets Options_Matrix and Options_Sensitivity.",
  "Criteria K1–K3 come straight from the evidence: closing the value-measurement gap, improving unit economics, earning without bundling. If every O2 score were one point lower, O3 (the same idea applied by industry) would win.");
const shortCrit = ["Value proof", "Unit econ.", "Reg. resilience", "VRIO fit", "Value potential", "Feasibility", "Downside"];
const oh = [{ text: "Option", options: { bold: true, color: "FFFFFF", fill: { color: HEX.dk2 } } },
  ...D.criteria.map((k, i) => ({ text: `${shortCrit[i]}\n${pct(k.w, 0)}`, options: { bold: true, color: "FFFFFF", fill: { color: HEX.dk2 }, align: "center", fontSize: 12 } })),
  { text: "Score", options: { bold: true, color: "FFFFFF", fill: { color: HEX.dk2 }, align: "center" } },
  { text: "First in", options: { bold: true, color: "FFFFFF", fill: { color: HEX.dk2 }, align: "center" } }];
const orows = [...D.options].sort((a, b) => b.total - a.total).map(o => {
  const win = o.id === "O2";
  const f = win ? { fill: { color: "FDF3E1" } } : {};
  return [{ text: `${o.id}  ${o.name}`, options: Object.assign({ bold: win }, f) },
    ...o.scores.map(v => ({ text: String(v), options: Object.assign({ align: "center" }, f) })),
    { text: o.total.toFixed(2), options: Object.assign({ align: "center", bold: true, color: win ? HEX.accent1 : HEX.dk1 }, f) },
    { text: pct(o.mc, 0), options: Object.assign({ align: "center", bold: win }, f) }];
});
s.addTable([oh, ...orows], { x: M, y: 1.85, w: W - 2 * M, colW: [3.35, 0.95, 0.95, 1.05, 0.95, 1.0, 1.2, 1.15, 0.85, 0.68], rowH: [0.72, 0.6, 0.6, 0.6, 0.6, 0.6],
  fontSize: 14, fontFace: "Arial", color: HEX.dk1, border: { type: "solid", color: "E7E7E7", pt: 1 }, valign: "middle" });
s.addText("“First in” = share of 10,000 random weight sets in which the option ranks first.", { x: M, y: 5.75, w: 8, h: 0.3, fontSize: 12, italic: true, color: "6B6B6B", margin: 0, isTextBox: true });
s.addText(`Robust: first in all five weight sets tested and ${pct(D.options.find(o => o.id === "O2").mc)} of random weightings.`,
  { x: M, y: 6.1, w: W - 2 * M, h: 0.45, fontSize: 15, bold: true, color: C.accent1, margin: 0, isTextBox: true });

// ---------------------------------------------------------------- 10. recommendation
s = content("Options and recommendation", "Recommendation", "Lead with the open platform, prove value in industry suites, fund it through cost, pace capacity to demand",
  "Recommendation [R], report Section 8.1. Nothing here implies Microsoft has adopted these recommendations.",
  "Why: it tackles the binding constraint (turning usage into measured, paid value regulators accept), plays to the one sustained VRIO asset, gets ahead of CMA/DMA remedies, and protects margins through routing.");
card(s, 4.17, 1.85, 5.0, 1.75, HEX.dk2);
s.addText([{ text: "LEAD  ·  O2", options: { fontSize: 13, bold: true, color: C.accent3, charSpacing: 2, breakLine: true } },
  { text: "Open, measured work platform", options: { fontSize: 22, bold: true, color: "FFFFFF", breakLine: true } },
  { text: "Any model or agent on the governed work graph; value measured in-product", options: { fontSize: 14, color: "D6D3CC" } }],
  { x: 4.45, y: 1.98, w: 4.5, h: 1.5, valign: "middle", margin: 0, isTextBox: true });
const roles = [
  ["DELIVER FIRST  ·  O3", "Vertical outcome suites", "Healthcare, public sector, finance: domains where value is measurable"],
  ["FUND  ·  O4", "Own models and silicon", "Route work to the cheapest model that meets a quality bar"],
  ["PACE  ·  O1", "Infrastructure to demand", "Gate lease start-ups and builds on utilisation"],
  ["PHASE DOWN  ·  O0", "Bundle-led growth", "Keep bundles optional; stop relying on them for AI revenue"],
];
roles.forEach(([k, h, t], i) => {
  const x = M + i * 3.07, y = 4.0, w = 2.87;
  card(s, x, y, w, 2.45, i === 3 ? "F3F3F3" : C.background2);
  s.addText(k, { x: x + 0.22, y: y + 0.2, w: w - 0.4, h: 0.3, fontSize: 12, bold: true, color: i === 3 ? "8A8A8A" : C.accent1, charSpacing: 1, margin: 0, isTextBox: true });
  s.addText(h, { x: x + 0.22, y: y + 0.55, w: w - 0.4, h: 0.5, fontSize: 16, bold: true, color: C.text2, margin: 0, isTextBox: true });
  s.addText(t, { x: x + 0.22, y: y + 1.12, w: w - 0.4, h: 1.2, fontSize: 14, color: C.text1, valign: "top", margin: 0, isTextBox: true });
});
s.addShape(pres.shapes.LINE, { x: 6.67, y: 3.6, w: 0, h: 0.4, line: { color: HEX.accent2, width: 1.5 } });

// ---------------------------------------------------------------- 11. roadmap
pres.addSection({ title: "Implementation" });
s = content("Implementation", "Roadmap", "Four moves in the first 12 months, then outcome pricing, vertical suites and an open agent platform",
  "Recommended roadmap [R], half-years H1 2027–H2 2031. Workbook sheet Roadmap; every challenge C1–C7 is addressed by at least one initiative.",
  "Short term: Value Assurance, open interoperability, secure-by-default agents, restored disclosure. Medium: outcome pricing pilots, vertical suites, routing, capacity discipline. Long: neutral governed agent platform, post-2030 model access, climate-aligned capacity.");
const gx = 5.0, gw = W - M - gx, gy = 2.4, rh = 0.33, np = D.periods.length, pw = gw / np;
const hzCol = { "Short term": HEX.accent4, "Medium term": HEX.accent1, "Long term": HEX.accent5 };
D.periods.forEach((p, i) => {
  s.addText(p.replace(" ", "\n"), { x: gx + i * pw, y: 1.85, w: pw, h: 0.5, fontSize: 10, color: "6B6B6B", align: "center", margin: 0, isTextBox: true });
  if (i % 2 === 0) s.addShape(pres.shapes.RECTANGLE, { x: gx + i * pw, y: gy - 0.05, w: pw * 2, h: rh * D.roadmap.length + 0.1, fill: { color: "FAFAF9" }, line: { type: "none" } });
});
D.roadmap.forEach((r, i) => {
  const y = gy + i * rh;
  s.addText(`${r.id}  ${r.name}`, { x: M, y, w: gx - M - 0.15, h: rh, fontSize: 13, color: C.text1, valign: "middle", margin: 0, isTextBox: true, bold: r.hz === "Short term" });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: gx + r.s * pw + 0.04, y: y + 0.07, w: (r.e - r.s + 1) * pw - 0.08, h: rh - 0.14, fill: { color: hzCol[r.hz] }, line: { type: "none" }, rectRadius: 0.05 });
});
Object.entries({ "Short term (0–12 months)": hzCol["Short term"], "Medium term (1–3 years)": hzCol["Medium term"], "Long term (3–5 years)": hzCol["Long term"] }).forEach(([t, c], i) => {
  const x = gx + i * 2.65;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 6.18, w: 0.3, h: 0.2, fill: { color: c }, line: { type: "none" }, rectRadius: 0.04 });
  s.addText(t, { x: x + 0.4, y: 6.12, w: 2.4, h: 0.32, fontSize: 12, color: C.text1, margin: 0, isTextBox: true });
});

// ---------------------------------------------------------------- 12. KPIs and risks
s = content("Implementation", "KPIs and risks", "Track value, margin and trust; the biggest risk is that measurement confirms small gains",
  "Baselines are published figures; targets are illustrative [S], not forecasts. Risk scores = likelihood × impact [A]. Workbook sheets KPI_Framework and Risk_Register.",
  "Why still measure if results may be small: customers are already measuring without Microsoft (four UK evaluations). Better that Microsoft owns the method and uses the results to fix products.");
const pick = ["KP1", "KP2", "KP3", "KP6", "KP9", "KP11"];
const kh = ["KPI", "Baseline", "Illustrative target [S]"].map(t => ({ text: t, options: { bold: true, color: "FFFFFF", fill: { color: HEX.dk2 } } }));
const kr = pick.map(id => D.kpis.find(k => k.id === id)).map(k => [{ text: k.name, options: { bold: true } }, { text: k.base }, { text: (t => t.charAt(0).toUpperCase() + t.slice(1))(k.target.replace(/^Illustrative: /, "").replace(/ \[S\]$/, "")) }]);
s.addTable([kh, ...kr], { x: M, y: 1.85, w: 7.75, colW: [2.55, 2.45, 2.75], fontSize: 13, fontFace: "Arial", color: HEX.dk1, border: { type: "solid", color: "E7E7E7", pt: 1 }, valign: "middle", rowH: 0.6 });
card(s, 8.65, 1.85, 4.08, 4.55);
s.addText("Top risks (L × I)", { x: 8.9, y: 2.02, w: 3.6, h: 0.4, fontSize: 15, bold: true, color: C.text2, margin: 0, isTextBox: true });
const top = D.risks.slice(0, 4);
s.addText(top.flatMap((r, i) => [
  { text: `${r.L * r.I}  `, options: { bold: true, color: C.accent1 } },
  { text: r.name, options: { bold: true, breakLine: true } },
  { text: r.mit, options: { fontSize: 13, color: "555555", breakLine: i < top.length - 1, paraSpaceAfter: 9 } },
]), { x: 8.9, y: 2.5, w: 3.6, h: 3.8, fontSize: 14, color: C.text1, valign: "top", margin: 0, isTextBox: true });

// ---------------------------------------------------------------- write
(async () => {
  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  // PowerPoint's stock theme lists Times New Roman as the fallback for some scripts: make it Arial too.
  const JSZip = require("jszip");
  const zip = await JSZip.loadAsync(fs.readFileSync(OUT));
  for (const n of Object.keys(zip.files).filter((f) => /^ppt\/theme\/.*\.xml$/.test(f))) {
    zip.file(n, (await zip.file(n).async("string")).replace(/typeface="Times New Roman"/g, 'typeface="Arial"'));
  }
  fs.writeFileSync(OUT, await zip.generateAsync({ type: "nodebuffer", compression: "DEFLATE" }));
  console.log(OUT);
})();
