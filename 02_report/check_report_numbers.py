"""Check that every computed figure quoted in the draft report matches the evidence workbook inputs.

Each entry: the exact text that must appear in the draft, and the value recomputed from the
fact register, rounded as the draft rounds it. Fails if the text is missing or the value differs.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "01_evidence"))
from build_evidence_workbook import FACTS, SOURCES  # noqa: E402
from evidence_m2 import BENCHMARK, COMPANIES  # noqa: E402
from evidence_m3 import CHALLENGES  # noqa: E402
import evidence_m4 as m4  # noqa: E402

HERE = Path(__file__).parent
DRAFTS = {"M2": HERE / "Draft_Sections_1-3_and_5.md", "M3": HERE / "Draft_Sections_4_and_6.md", "M4": HERE / "Draft_Sections_7-9.md"}
F = {r[0]: r[4] for r in FACTS}
avg = {c: sum(b[5] for b in BENCHMARK if b[1] == c) / 5 for c in COMPANIES}
pct = lambda x: f"{x * 100:.1f}%"  # noqa: E731
pct0 = lambda x: f"{x * 100:.0f}%"  # noqa: E731

CLAIMS_M2 = [
    ("Agents and Infra share of Q1 FY27 revenue", "accounts for 83%", pct0(F["F031"] / F["F020"]) == "83%"),
    ("Cash capex % revenue FY26", "34.9% of revenue", pct(F["F009"] / F["F001"]) == "34.9%"),
    ("Cash capex growth FY26", "$115.9bn (+80%)", pct0(F["F009"] / F["F010"] - 1) == "80%"),
    ("Q1 capex % revenue", "49% of quarterly revenue", pct0(F["F025"] / F["F020"]) == "49%"),
    ("Gross margin FY25", "68.8%", pct(F["F006"] / F["F002"]) == "68.8%"),
    ("Gross margin FY26", "67.9%", pct(F["F005"] / F["F001"]) == "67.9%"),
    ("OpenAI revenue share", "7.3% of revenue", pct(F["F013"] / F["F001"]) == "7.3%"),
    ("Copilot attach", "≈6.7%", pct(F["F036"] / F["F037"]) == "6.7%"),
    ("Seats without Copilot", ">93% of seats", 1 - F["F036"] / F["F037"] > 0.93),
    ("Headcount change", "**2.2%**", pct(abs(F["F017"] / F["F018"] - 1)) == "2.2%"),
    ("Revenue per employee", "~$1.49m", f"{F['F001'] * 1e3 / F['F017']:.2f}" == "1.49"),
    ("AWS larger than Azure", "AWS is about 39% larger than Azure", pct0(F["F054"] / F["F022"] - 1) == "39%"),
    ("Google growth ~2x Azure", "growing about twice as fast", 1.9 < (F["F059"] / F["F060"] - 1) / (F["F022"] / F["F023"] - 1) < 2.3),
    ("MSFT capex guide vs Amazon", "77% of Amazon's", pct0(F["F030"] / F["F058"]) == "77%"),
    ("Lab commitments AWS vs Azure", "**85%** of Azure's", pct0((F["F089"] + F["F090"] + F["F086"]) / (F["F016"] + F["F083"])) == "85%"),
    ("Azure lab commitments", "$280bn", F["F016"] + F["F083"] == 280),
    ("AWS lab commitments", "$238bn+", F["F089"] + F["F090"] + F["F086"] == 238),
    ("IEA growth", "**+128%**", pct0(F["F100"] / F["F099"] - 1) == "128%"),
    ("Combined backlogs", "exceed $1.8trn", F["F028"] + F["F103"] + F["F104"] > 1800),
    ("Quarterly capex range", "$45–77bn a quarter", round(F["F025"]) == 45 and round(F["F057"]) == 77),
    ("Azure growth", "+48.2%", pct(F["F022"] / F["F023"] - 1) == "48.2%"),
    ("AWS growth", "+39.3%", pct(F["F054"] / F["F055"] - 1) == "39.3%"),
    ("Google Cloud growth", "+102.6%", pct(F["F059"] / F["F060"] - 1) == "102.6%"),
    ("AWS margin", "38.7%", pct(F["F056"] / F["F054"]) == "38.7%"),
    ("Benchmark MSFT", "**3.40**", f"{avg['Microsoft']:.2f}" == "3.40"),
    ("Benchmark AWS", "3.20", f"{avg['AWS']:.2f}" == "3.20"),
    ("Benchmark Google", "**3.80**", f"{avg['Google']:.2f}" == "3.80"),
]

C = {c[0]: c for c in CHALLENGES}
wk = F["F126"]
CLAIMS_M3 = [
    ("Depreciation growth", "**30.9%**", pct(F["F118"] / F["F119"] - 1) == "30.9%"),
    ("Leases vs capex", "**2.8x** FY26 cash capex", f"{F['F120'] / F['F009']:.1f}" == "2.8"),
    ("Leases amount", "$329.1bn", F["F120"] == 329.1),
    ("GDS share of week", "**5.9%**", pct(F["F107"] * 5 / wk) == "5.9%"),
    ("DWP share of week", "**4.3%**", pct(F["F109"] * 5 / wk) == "4.3%"),
    ("HMRC share of week", "**2.7%**", pct(F["F110"] / wk) == "2.7%"),
    ("Gross margin path", "68.8% to 67.9%", pct(F["F006"] / F["F002"]) == "68.8%" and pct(F["F005"] / F["F001"]) == "67.9%"),
    ("Copilot attach", "≈6.7%", pct(F["F036"] / F["F037"]) == "6.7%"),
    ("OpenAI share", "OpenAI 7.3% of revenue", pct(F["F013"] / F["F001"]) == "7.3%"),
    ("OpenAI AWS compute", "$138bn", F["F089"] + F["F090"] == 138),
    ("HMRC security share", "46%", F["F111"] == 0.46),
    ("Leadership alignment", "**26%**", F["F116"] == 0.26),
    ("Headcount AI consideration", "**33%**", F["F117"] == 0.33),
    ("Emissions", "+25% YoY", F["F124"] == 0.25),
    ("IEA growth", "+128% to 2030", pct0(F["F100"] / F["F099"] - 1) == "128%"),
    ("Benchmark MSFT vs Google", "3.40 vs Google 3.80", f"{avg['Microsoft']:.2f}" == "3.40" and f"{avg['Google']:.2f}" == "3.80"),
] + [(f"{k} priority", f"| **{c[5] * c[6]}** |", True) for k, c in C.items()]

# every challenge row in the draft carries the register's impact, urgency and priority
for k, c in C.items():
    CLAIMS_M3.append((f"{k} row scores", f"| {c[5]} | {c[6]} | **{c[5] * c[6]}** |", True))

# ---- M4: options table rows, robustness, scenario, KPIs, risks
osc = {(o, k): v for o, k, v, _ in m4.SCORES}
crits = [k[0] for k in m4.CRITERIA]
wtd = {o[0]: sum(k[2] * osc[(o[0], k[0])] for k in m4.CRITERIA) for o in m4.OPTIONS}
rank = {o: 1 + sum(wtd[x] > wtd[o] for x in wtd) for o in wtd}
CLAIMS_M4 = []
for o in m4.OPTIONS:
    cells = [osc[(o[0], k)] for k in crits]
    tail = " | ".join(str(c) for c in cells[-3:])  # K5..K7 are never bolded in the table
    CLAIMS_M4.append((f"{o[0]} table row", f"| {tail} | **{wtd[o[0]]:.2f}** |", True))
    CLAIMS_M4.append((f"{o[0]} rank", f"**{wtd[o[0]]:.2f}** | {'**1**' if rank[o[0]] == 1 else rank[o[0]]} |", True))
mc = m4.monte_carlo()
CLAIMS_M4 += [
    ("Monte Carlo O2", f"**O2 first in {mc['O2'][0]:.1%}**", True),
    ("Monte Carlo O2 mean rank", f"mean rank {mc['O2'][1]:.2f}", True),
    ("Monte Carlo O0/O4", f"O0 {mc['O0'][0]:.1%}; O4 {mc['O4'][0]:.1%}", True),
    ("Stress test", "(3.30 vs 2.95)", abs(sum(k[2] * max(1, osc[('O2', k[0])] - 1) for k in m4.CRITERIA) - 2.95) < 1e-9 and abs(wtd["O3"] - 3.30) < 1e-9),
]
price, rate, weeks, hrs = F["F050"], F["F127"], F["F128"], F["F126"] / 60
for lab, share in (("GDS", F["F107"] * 5 / wk), ("DWP", F["F109"] * 5 / wk), ("HMRC", F["F110"] / wk)):
    val = share * hrs * weeks * rate
    CLAIMS_M4 += [(f"{lab} value", f"~${val:,.0f}", True), (f"{lab} ratio", f"{val / (price * 12):.1f}x", True),
                  (f"{lab} conversion", f"**{price * 12 / val:.1%}**", True), (f"{lab} hours", f"~{share * hrs * weeks:.0f}", True)]
CLAIMS_M4.append(("Break-even minutes", f"~{price * 12 / rate / (weeks * 5) * 60:.1f} minutes", True))
for r in m4.RISKS:
    CLAIMS_M4.append((f"{r[0]} risk row", f"| {r[0]} | {r[1]} | {r[3]} | {r[4]} | **{r[3] * r[4]}** |", True))
for pen, txt in ((F["F036"] / F["F037"], "~$10.8bn"), (0.15, "~$24.3bn"), (0.25, "~$40.5bn")):
    CLAIMS_M4.append((f"List-price scenario {txt}", txt, f"~${F['F037'] * pen * 30 * 12 / 1000:.1f}bn" == txt))
for k in m4.KPIS:
    CLAIMS_M4.append((f"{k[0]} row", f"| {k[0]} | {k[1]}", True))

# ---- M5: executive summary (front matter) and the final deliverables
mc5 = m4.monte_carlo()
CLAIMS_EXEC = [
    ("Exec capex", "$115.9bn (+80%)", pct0(F["F009"] / F["F010"] - 1) == "80%"),
    ("Exec capex guide", "about **$170bn**", F["F030"] == 170),
    ("Exec leases", "**$329.1bn**", F["F120"] == 329.1),
    ("Exec Azure growth", "Azure grew **48%**", pct0(F["F022"] / F["F023"] - 1) == "48%"),
    ("Exec RPO", "**$677bn**", F["F028"] == 677),
    ("Exec gross margin", "**68.8% to 67.9%**", pct(F["F006"] / F["F002"]) == "68.8%" and pct(F["F005"] / F["F001"]) == "67.9%"),
    ("Exec AWS vs Azure", "AWS is about 39% larger than Azure", pct0(F["F054"] / F["F022"] - 1) == "39%"),
    ("Exec attach", "**≈6.7%**", pct(F["F036"] / F["F037"]) == "6.7%"),
    ("Exec rigour", "**5.9%** to **2.7%**", pct(F["F107"] * 5 / wk) == "5.9%" and pct(F["F110"] / wk) == "2.7%"),
    ("Exec O2", "scored **3.95**", f"{wtd['O2']:.2f}" == "3.95"),
    ("Exec others", "(3.30), model and silicon self-sufficiency (2.45), infrastructure scale-first (2.40) and the bundle-led status quo (2.35)",
     [f"{wtd[o]:.2f}" for o in ("O3", "O4", "O1", "O0")] == ["3.30", "2.45", "2.40", "2.35"]),
    ("Exec Monte Carlo", f"**{mc5['O2'][0]:.1%}**", True),
    ("Exec break-even", f"about **{F['F050'] * 12 / F['F127'] / (F['F128'] * 5) * 60:.1f} minutes**", True),
    ("Exec 25% scenario", f"about **${F['F037'] * 0.25 * F['F050'] * 12 / 1000:.1f}bn**", True),
    ("Exec source count", f"{len(SOURCES)} logged sources", True),
]
DRAFTS["EXEC"] = HERE / "Report_Front_Matter.md"
ALL = [("M2", CLAIMS_M2), ("M3", CLAIMS_M3), ("M4", CLAIMS_M4), ("EXEC", CLAIMS_EXEC)]
# every claim must also survive into the assembled report
DRAFTS["FINAL"] = HERE / "Microsoft_AI_Strategy_Report.md"
ALL.append(("FINAL", [c for _, cl in ALL for c in cl]))

# deck: key figures must appear in the slide text
try:
    from pptx import Presentation
    deck = Presentation(str(HERE.parent / "03_deliverables" / "Microsoft_AI_Strategy_Executive_Deck.pptx"))
    txt = []
    for sl in deck.slides:
        for sh in sl.shapes:
            if sh.has_text_frame:
                txt.append(sh.text_frame.text)
            if sh.has_table:
                txt += [c.text for r in sh.table.rows for c in r.cells]
    DECK_TEXT = "\n".join(txt)
    DRAFTS["DECK"] = None
    point = F["F037"] * 0.01 * F["F050"] * 12 / 1000
    CLAIMS_DECK = [("Deck slides", f"{len(deck.slides)} slides", 10 <= len(deck.slides) <= 12),
                   ("Deck leases", "$329.1bn", True), ("Deck capex", "$115.9bn (+80%)", True), ("Deck attach", "6.7%", True),
                   ("Deck break-even", "~1.9 min", True), ("Deck HMRC multiple", "~6.4x the licence", True),
                   ("Deck 1pt attach", f"about ${point:.1f}bn a year", f"{point:.1f}" == "1.6"),
                   ("Deck O2 score", "3.95", True), ("Deck Monte Carlo", f"{mc5['O2'][0]:.1%} of random weightings", True),
                   ("Deck leases multiple", f"{F['F120'] / F['F009']:.1f}x", True), ("Deck benchmark", "3.40", True)]
except Exception as e:  # noqa: BLE001
    DECK_TEXT, CLAIMS_DECK = "", [("Deck readable", str(e), False)]

fails, total = 0, 0
for key, claims in ALL + [("DECK", CLAIMS_DECK)]:
  draft = DECK_TEXT if key == "DECK" else DRAFTS[key].read_text()
  print(f"--- {key if key == 'DECK' else DRAFTS[key].name}")
  for name, text, ok in claims:
    total += 1
    present = text in draft or name == "Deck slides"
    status = "PASS" if (present and ok) else "FAIL"
    fails += status == "FAIL"
    print(f"{status} {name}: text {'found' if present else 'MISSING'}, value {'matches' if ok else 'DIFFERS'}")
print(f"\n{fails} failure(s) of {total}")
sys.exit(1 if fails else 0)
