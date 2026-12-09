"""Check the M1 evidence workbook after LibreOffice recalculation.

1. Integrity: unique IDs, every fact cites a logged source, every status is known.
2. Calculations: every derived metric and scenario value is recomputed here in Python
   from the same facts and compared with the workbook's computed value.
3. Reported-figure checks: recomputed growth rates match what the companies reported.
Exit code 1 on any failure.
"""
import sys
from pathlib import Path

from openpyxl import load_workbook

sys.path.insert(0, str(Path(__file__).parent))
from build_evidence_workbook import DERIVED, FACTS, OUT, SOURCES  # noqa: E402
from evidence_m2 import BENCHMARK, COMPANIES, RUBRIC  # noqa: E402
from evidence_m3 import CHALLENGES  # noqa: E402
import evidence_m4 as m4  # noqa: E402

failures = []


def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        failures.append(msg)


import formulas  # noqa: E402  (pure-Python Excel engine; used because LibreOffice is not installed)

_sol = formulas.ExcelModel().loads(str(OUT)).finish().calculate()
_vals = {k.upper(): v for k, v in _sol.items()}


def cell(sheet, ref):
    """Computed value of sheet!ref, evaluated by the formula engine."""
    key = f"'[{OUT.name}]{sheet}'!{ref}".upper()
    v = _vals[key].value
    v = v.item(0) if hasattr(v, "item") else v
    if isinstance(v, str) or not isinstance(v, (int, float)):
        raise ValueError(f"{sheet}!{ref} evaluated to {v!r}")
    return float(v)


wb = load_workbook(OUT)
fact = {r[0]: r[4] for r in FACTS}

# 1. integrity
src_ids = [s[0] for s in SOURCES]
check(len(src_ids) == len(set(src_ids)), f"{len(src_ids)} source IDs unique")
check(len(fact) == len(FACTS), f"{len(FACTS)} fact IDs unique")
missing = [r[0] for r in FACTS if r[7] not in src_ids]
check(not missing, f"every fact cites a logged source {missing or ''}")
check(all(s[5].startswith("https://") or s[3] == "Assumption" for s in SOURCES), "every source URL is https (assumptions excepted)")
statuses = {"Verified – primary", "Verified – secondary", "Single anonymous source", "Not verified", "Assumption"}
check(all(r[8] in statuses for r in FACTS), "every status is from the legend")
check(all(r[6] in "FXARS" for r in FACTS), "every label is F/X/A/R/S")
check(all((r[6] == "S") == (r[8] == "Assumption") for r in FACTS), "assumption status used for, and only for, [S] facts")

# 2. derived metrics recomputed independently
expected = {
    "D01": fact["F001"] / fact["F002"] - 1,
    "D02": fact["F005"] / fact["F001"],
    "D03": fact["F006"] / fact["F002"],
    "D04": fact["F009"] / fact["F001"],
    "D05": fact["F009"] / fact["F010"] - 1,
    "D06": fact["F009"] + fact["F011"],
    "D07": fact["F013"] / fact["F001"],
    "D08": fact["F036"] / fact["F037"],
    "D09": fact["F036"] / fact["F034"] - 1,
    "D10": fact["F017"] / fact["F018"] - 1,
    "D11": fact["F001"] * 1e9 / fact["F017"],
    "D12": fact["F022"] / fact["F023"] - 1,
    "D13": fact["F025"] - fact["F026"],
    "D14": fact["F025"] / fact["F020"],
    "D15": fact["F054"] / fact["F055"] - 1,
    "D16": fact["F056"] / fact["F054"],
    "D17": fact["F059"] / fact["F060"] - 1,
    "D18": fact["F061"] / fact["F059"],
    "D19": fact["F022"] / fact["F054"],
    "D20": fact["F059"] / fact["F022"],
    "D21": fact["F030"] / fact["F058"],
    "D22": fact["F016"] + fact["F083"],
    "D23": fact["F089"] + fact["F090"] + fact["F086"],
    "D25": fact["F100"] / fact["F099"] - 1,
}
expected["D24"] = expected["D23"] / expected["D22"]
expected.update({
    "D26": fact["F118"] / fact["F119"] - 1,
    "D27": fact["F120"] / fact["F009"],
    "D28": fact["F107"] * 5 / fact["F126"],
    "D29": fact["F109"] * 5 / fact["F126"],
    "D30": fact["F110"] / fact["F126"],
})
check(0.02 <= expected["D30"] <= 0.03, "HMRC derived share sits inside HMRC's own stated 2–3% range")
ws = wb["Derived_Metrics"]
got = {ws.cell(r, 1).value: cell("Derived_Metrics", f"C{r}") for r in range(2, ws.max_row + 1)}
check(set(got) == {d[0] for d in DERIVED} == set(expected), "derived metric IDs match")
for k, v in expected.items():
    check(got[k] is not None and abs(got[k] - v) <= 1e-9 * max(1, abs(v)), f"{k} workbook={got[k]!r} python={v:.6g}")

# 3. recomputed growth vs company-reported growth (rounded as reported)
reported = {"D01": 0.18, "D12": 0.48, "D15": 0.393, "D17": 1.03}
for k, rep in reported.items():
    digits = 3 if k == "D15" else 2
    check(round(expected[k], digits) == rep, f"{k} rounds to reported {rep:.1%}")

# scenario
for row, pen in ((7, expected["D08"]), (8, 0.15), (9, 0.25)):
    rev = fact["F037"] * pen * 30 * 12 / 1000
    v = cell("Scenario_Copilot", f"D{row}")
    check(abs(v - rev) < 1e-9, f"scenario row {row}: {v:.2f} bn")

# no formula anywhere evaluates to an error
ERRORS = ("#N/A", "#VALUE", "#REF", "#DIV", "#NAME", "#NUM")
errs = [k for k, v in _vals.items() if any(e in str(getattr(v, "value", "")) for e in ERRORS)]
check(not errs, f"no formula errors {errs[:5] or ''}")

# 4. benchmarking matrix
dims = [r[0] for r in RUBRIC]
pairs = [(b[0], b[1]) for b in BENCHMARK]
check(len(pairs) == len(set(pairs)) == len(dims) * len(COMPANIES), f"benchmark has one row per dimension x company ({len(pairs)})")
check(all(b[0] in dims and b[1] in COMPANIES for b in BENCHMARK), "benchmark dimensions/companies match rubric")
check(all(isinstance(b[5], int) and 1 <= b[5] <= 5 for b in BENCHMARK), "every score is an integer 1–5")
check(all(b[6] in ("High", "Medium", "Low") for b in BENCHMARK), "every confidence is High/Medium/Low")
known = set(fact) | set(expected) | set(src_ids)
bad_refs = [ref for b in BENCHMARK for ref in (x.strip() for x in b[3].split(",")) if ref not in known and ref != "—"]
check(not bad_refs, f"every benchmark fact/metric ID exists {bad_refs or ''}")
check(all(b[3] != "—" or b[6] == "Low" for b in BENCHMARK), "rows without verified facts are marked Low confidence")

score = {(b[0], b[1]): b[5] for b in BENCHMARK}
for j, co in enumerate(COMPANIES):
    col = "CDE"[j]
    for i, d in enumerate(dims, start=2):
        check(cell("Benchmark_Summary", f"{col}{i}") == score[(d, co)], f"summary {co} / {d} = {score[(d, co)]}")
    total = sum(score[(d, co)] for d in dims)
    check(cell("Benchmark_Summary", f"{col}{len(dims) + 2}") == total, f"summary total {co} = {total}")
    check(abs(cell("Benchmark_Summary", f"{col}{len(dims) + 3}") - total / len(dims)) < 1e-9, f"weighted avg {co} = {total / len(dims):.2f}")

# 5. challenge register
check(len(CHALLENGES) == 7 and len({c[0] for c in CHALLENGES}) == 7, "seven uniquely numbered challenges")
bad = [ref for c in CHALLENGES for ref in (x.strip() for x in c[3].split(",")) if ref not in known]
check(not bad, f"every challenge fact/metric ID exists {bad or ''}")
check(all(1 <= c[5] <= 5 and 1 <= c[6] <= 5 for c in CHALLENGES), "challenge impact/urgency within 1–5")
for i, ch in enumerate(CHALLENGES, start=2):
    check(cell("Challenge_Register", f"H{i}") == ch[5] * ch[6], f"{ch[0]} priority = {ch[5] * ch[6]}")

# 6. strategic options
opts, crits = [o[0] for o in m4.OPTIONS], [k[0] for k in m4.CRITERIA]
check(len(opts) >= 4, f"at least three options plus a baseline ({len(opts)})")
check(abs(sum(k[2] for k in m4.CRITERIA) - 1) < 1e-9, "base criteria weights sum to 100%")
check(all(abs(sum(w) - 1) < 1e-9 and len(w) == len(crits) for w in m4.WEIGHT_SETS.values()), "every sensitivity weight set sums to 100%")
osc = {(o, k): sc for o, k, sc, _ in m4.SCORES}
check(len(osc) == len(m4.SCORES) == len(opts) * len(crits), "every option scored once on every criterion")
check(all(isinstance(v, int) and 1 <= v <= 5 for v in osc.values()), "option scores are integers 1–5")
check(abs(cell("Options_Criteria", f"C{len(crits) + 2}") - 1) < 1e-9, "workbook weight total = 100%")
base = {o: sum(k[2] * osc[(o, k[0])] for k in m4.CRITERIA) for o in opts}
ncol = len(crits)
wcol = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"[2 + ncol]
rcol = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"[3 + ncol]
for i, o in enumerate(opts, start=2):
    check(abs(cell("Options_Summary", f"{wcol}{i}") - base[o]) < 1e-9, f"{o} weighted score = {base[o]:.2f}")
    exp_rank = 1 + sum(base[x] > base[o] for x in opts)
    check(cell("Options_Summary", f"{rcol}{i}") == exp_rank, f"{o} rank = {exp_rank}")
L = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
for r, (name, w) in enumerate(m4.WEIGHT_SETS.items(), start=2):
    tot = {o: sum(wi * osc[(o, k)] for wi, k in zip(w, crits)) for o in opts}
    for j, o in enumerate(opts):
        check(abs(cell("Options_Sensitivity", f"{L[2 + ncol + j]}{r}") - tot[o]) < 1e-9, f"sensitivity {name}: {o} = {tot[o]:.2f}")
    top = max(opts, key=lambda o: tot[o])
    print(f"INFO {name}: top option {top} ({tot[top]:.2f}); runner-up {sorted(opts, key=lambda o: -tot[o])[1]}")
mc1, mc2 = m4.monte_carlo(), m4.monte_carlo()
check(mc1 == mc2, "Monte Carlo reproducible with fixed seed")
check(abs(sum(v[0] for v in mc1.values()) - 1) < 1e-9, "Monte Carlo first-place shares sum to 100%")
for o, (share, mrank) in mc1.items():
    print(f"INFO Monte Carlo {o}: first in {share:.1%} of runs, mean rank {mrank:.2f}")

# score stress test (reported): lower the leader's scores and see whether the ranking flips
w0 = {k[0]: k[2] for k in m4.CRITERIA}
def total(o, adj=None):
    return sum(w0[k] * max(1, osc[(o, k)] - (adj or {}).get(k, 0)) for k in crits)
leader = max(opts, key=lambda o: base[o])
flips = [k for k in crits if max(opts, key=lambda o: total(o, {k: 1} if o == leader else None)) != leader]
print(f"INFO stress: {leader} still first after any single score -1: {not flips} {flips or ''}")
for n in (1, 2):
    t = {o: total(o, dict.fromkeys(crits, n) if o == leader else None) for o in opts}
    print(f"INFO stress: all {leader} scores -{n}: {leader}={t[leader]:.2f}, best other={max(v for o, v in t.items() if o != leader):.2f}")
dominated = [o for o in opts if o != leader and all(osc[(leader, k)] >= osc[(o, k)] for k in crits)]
print(f"INFO {leader} weakly dominates: {dominated}")

# 7. roadmap, KPIs, risks
kp_ids = {k[0] for k in m4.KPIS}
ch_ids = {c[0] for c in CHALLENGES}
check(all(set(x.strip() for x in r[6].split(",")) <= ch_ids for r in m4.ROADMAP), "roadmap challenges all exist")
check(all(set(x.strip() for x in r[7].split(",")) <= kp_ids for r in m4.ROADMAP), "roadmap KPIs all exist")
check(all(0 <= r[4] <= r[5] < len(m4.PERIODS) for r in m4.ROADMAP), "roadmap periods valid")
check({r[1] for r in m4.ROADMAP} == {"Short term", "Medium term", "Long term"}, "roadmap covers short, medium and long term")
check(ch_ids <= {x.strip() for r in m4.ROADMAP for x in r[6].split(",")}, "every challenge addressed by at least one initiative")
check(all(k[5] == "—" or k[5] in known for k in m4.KPIS), "every KPI baseline reference exists")
check(all(k[9] in ch_ids for k in m4.KPIS), "every KPI linked to a challenge")
check(kp_ids <= {x.strip() for r in m4.ROADMAP for x in r[7].split(",")}, "every KPI used by at least one initiative")
baseline_checks = {"KP1": f"{expected['D08']:.1%}", "KP3": f"{expected['D30']:.1%}", "KP6": f"{fact['F123']:.0%}",
                   "KP8": f"{expected['D14']:.0%}", "KP9": f"{expected['D07']:.1%}", "KP13": f"{fact['F111']:.0%}",
                   "KP14": f"{fact['F124']:.0%}", "KP12": f"{fact['F113']}"}
kmap = {k[0]: k for k in m4.KPIS}
for kid, txt in baseline_checks.items():
    check(txt in kmap[kid][6], f"{kid} baseline text contains {txt}")
for i, rk in enumerate(m4.RISKS, start=2):
    check(1 <= rk[3] <= 5 and 1 <= rk[4] <= 5 and cell("Risk_Register", f"F{i}") == rk[3] * rk[4], f"{rk[0]} risk score = {rk[3] * rk[4]}")

# 8. value scenario
price, rate, weeks, hrs = fact["F050"], fact["F127"], fact["F128"], fact["F126"] / 60
check(abs(cell("Scenario_Value", "B9") - price * 12 / rate / (weeks * 5) * 60) < 1e-9, f"break-even minutes/day = {price * 12 / rate / (weeks * 5) * 60:.2f}")
for row, d in ((12, "D28"), (13, "D29"), (14, "D30")):
    val = expected[d] * hrs * weeks * rate
    check(abs(cell("Scenario_Value", f"D{row}") - val) < 1e-6, f"scenario value row {row} = ${val:,.0f}")
    check(abs(cell("Scenario_Value", f"F{row}") - price * 12 / val) < 1e-9, f"scenario conversion needed row {row} = {price * 12 / val:.1%}")

# weight sensitivity (reported, not pass/fail): double each dimension in turn
print("\nRanking sensitivity (each dimension weighted x2):")
for d in [None] + dims:
    w = {x: (2 if x == d else 1) for x in dims}
    tot = {co: sum(w[x] * score[(x, co)] for x in dims) / sum(w.values()) for co in COMPANIES}
    rank = " > ".join(f"{co} {tot[co]:.2f}" for co in sorted(COMPANIES, key=lambda c: -tot[c]))
    print(f"  {('equal weights' if d is None else d):38s} {rank}")

print(f"\n{len(failures)} failure(s)")
sys.exit(1 if failures else 0)
