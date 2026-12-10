"""Build the report charts (SVG) from the evidence data. Every number is read from the fact
register or the M4 data, never typed in. Text stays as text (svg.fonttype none) so the report's
fonts apply. Run: python make_charts.py  ->  02_report/charts/*.svg
"""
import sys
import textwrap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "01_evidence"))
from build_evidence_workbook import FACTS  # noqa: E402
import evidence_m4 as m4  # noqa: E402

F = {r[0]: r[4] for r in FACTS}
OUT = Path(__file__).parent / "charts"
OUT.mkdir(exist_ok=True)

INK, MUTED, GRID = "#191919", "#666666", "#e6e6e6"
HIGHLIGHT, BASE = "#b45309", "#a8a29e"  # amber = the point of the chart; warm grey = context
plt.rcParams.update({
    "svg.fonttype": "none", "font.family": ["Arial"],
    "font.size": 13, "text.color": INK, "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED,
    "axes.edgecolor": GRID, "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "figure.dpi": 100, "ytick.major.pad": 12, "savefig.bbox": "tight", "savefig.pad_inches": 0.12,
})


def wrap(text, n):
    return textwrap.fill(text, n)


def rounded_barh(ax, y, widths, colors, height=0.56):
    """Horizontal bars with a small rounded data end (anchored square at the baseline)."""
    for yi, w, c in zip(y, widths, colors):
        ax.barh(yi, w, height=height, color=c, linewidth=0)


def save(fig, name, width=7.0):
    """Fit the saved drawing to the report's text width so labels print at their real size (13pt)."""
    for _ in range(12):
        fig.canvas.draw()
        got = fig.get_tightbbox().width + 0.24
        fig.set_figwidth(max(1.5, fig.get_figwidth() + width - got))
    fig.savefig(OUT / f"{name}.svg", transparent=True)
    plt.close(fig)


# 1. the investment commitment ------------------------------------------------
labels = ["FY25 cash capex", "FY26 cash capex", "CY26 capex guidance", "Leases not yet started\n(begin FY27–FY33)"]
vals = [F["F010"], F["F009"], F["F030"], F["F120"]]
fig, ax = plt.subplots(figsize=(6.6, 2.5))
rounded_barh(ax, range(4)[::-1], vals, [BASE, BASE, BASE, HIGHLIGHT])
for y, v in zip(range(4)[::-1], vals):
    ax.text(v + 4, y, f"${v:,.1f}bn" if v != F["F030"] else f"~${v:,.0f}bn", va="center", fontsize=13, color=INK)
ax.set_yticks(range(4)[::-1], labels)
ax.tick_params(axis="y", length=0)
ax.set_xticks([])
ax.spines["bottom"].set_visible(False)
ax.set_xlim(0, max(vals) * 1.18)
save(fig, "01_commitments")

# 2. the cloud race (same calendar quarter, Jul–Sep 2026) -------------------
names = ["AWS", "Azure", "Google Cloud"]
rev = [F["F054"], F["F022"], F["F059"]]
gro = [F["F054"] / F["F055"] - 1, F["F022"] / F["F023"] - 1, F["F059"] / F["F060"] - 1]
fig, axs = plt.subplots(1, 2, figsize=(6.6, 2.1))
for ax, data, fmt, title in ((axs[0], rev, "${:,.1f}bn", "Quarterly revenue"), (axs[1], gro, "{:+.0%}", "Year-on-year growth")):
    rounded_barh(ax, range(3)[::-1], data, [HIGHLIGHT if n == "Azure" else BASE for n in names])
    for y, v in zip(range(3)[::-1], data):
        ax.text(v + max(data) * 0.03, y, fmt.format(v), va="center", fontsize=13)
    ax.set_yticks(range(3)[::-1], names if ax is axs[0] else [""] * 3)
    ax.tick_params(axis="y", length=0)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    ax.set_xlim(0, max(data) * 1.3)
    ax.set_title(title, loc="left", fontsize=13, color=MUTED, pad=4)
save(fig, "02_cloud_race")

# 3. Copilot attach scenario [S] ---------------------------------------------
seats, price = F["F037"], F["F050"]
pens = [F["F036"] / F["F037"], 0.15, 0.25]
rows = [("Today's attach (≈6.7%)", pens[0]), ("15% attach", pens[1]), ("25% attach", pens[2])]
vals = [seats * p * price * 12 / 1000 for _, p in rows]
fig, ax = plt.subplots(figsize=(6.6, 2.0))
rounded_barh(ax, range(3)[::-1], vals, [BASE, HIGHLIGHT, HIGHLIGHT])
for y, v in zip(range(3)[::-1], vals):
    ax.text(v + 0.8, y, f"~${v:.1f}bn a year", va="center", fontsize=13)
ax.set_yticks(range(3)[::-1], [r[0] for r in rows])
ax.tick_params(axis="y", length=0)
ax.set_xticks([])
ax.spines["bottom"].set_visible(False)
ax.set_xlim(0, max(vals) * 1.35)
save(fig, "03_copilot_scenario")

# 4. the rigour gradient -----------------------------------------------------
wk = F["F126"]
ev = [("GDS\nno control", F["F107"] * 5 / wk), ("DWP\ncomparison group", F["F109"] * 5 / wk),
      ("HMRC\nrandomised", F["F110"] / wk), ("DBT\ncontrol group", None)]
fig, ax = plt.subplots(figsize=(6.6, 3.2))
for i, (lab, v) in enumerate(ev):
    if v is None:
        ax.text(i, 0.004, "No evidence\nthat time saved\nbecame\nproductivity", ha="center", va="bottom", fontsize=13, color=HIGHLIGHT, style="italic")
        continue
    ax.bar(i, v, width=0.56, color=HIGHLIGHT if i == 2 else BASE, linewidth=0)
    ax.text(i, v + 0.0015, f"{v:.1%}", ha="center", va="bottom", fontsize=13, fontweight="bold")
ax.set_xticks(range(4), [e[0] for e in ev])
ax.set_xlim(-0.6, 3.75)
ax.tick_params(axis="x", length=0)
ax.set_yticks([])
ax.set_ylim(0, 0.075)
ax.annotate("", xy=(3.45, 0.068), xytext=(-0.45, 0.068), arrowprops=dict(arrowstyle="->", color=MUTED, lw=0.8))
ax.text(-0.45, 0.071, "More rigorous evaluation design →  smaller measured saving", fontsize=13, color=MUTED)
save(fig, "04_rigour_gradient")

# 5. options weighted scores --------------------------------------------------
osc = {(o, k): s for o, k, s, _ in m4.SCORES}
tot = {o[0]: sum(k[2] * osc[(o[0], k[0])] for k in m4.CRITERIA) for o in m4.OPTIONS}
mc = m4.monte_carlo()
order = sorted(m4.OPTIONS, key=lambda o: tot[o[0]])
fig, ax = plt.subplots(figsize=(6.6, 3.0))
rounded_barh(ax, range(len(order)), [tot[o[0]] for o in order], [HIGHLIGHT if o[0] == "O2" else BASE for o in order])
for y, o in enumerate(order):
    ax.text(tot[o[0]] + 0.05, y, f"{tot[o[0]]:.2f}  (first in {mc[o[0]][0]:.0%})", va="center", fontsize=13)
ax.set_yticks(range(len(order)), [f"{o[0]}  {wrap(o[1], 22)}" for o in order])
ax.tick_params(axis="y", length=0)
ax.set_xlim(1, 7.2)
ax.set_xticks([1, 2, 3, 4, 5])
ax.tick_params(axis="x", length=0, labelsize=13)
ax.xaxis.grid(True, color=GRID, lw=0.6)
ax.set_axisbelow(True)
ax.spines["bottom"].set_visible(False)
ax.set_xlabel("Weighted score (1–5), base-case weights", fontsize=13)
save(fig, "05_options")

# 6. roadmap Gantt ------------------------------------------------------------
cols = {"Short term": "#d97706", "Medium term": "#b45309", "Long term": "#78350f"}
rm = m4.ROADMAP
fig, ax = plt.subplots(figsize=(6.8, 6.6))
for i, (rid, hz, name, _a, s, e, _c, _k) in enumerate(rm):
    y = len(rm) - 1 - i
    ax.add_patch(FancyBboxPatch((s + 0.06, y - 0.3), e - s + 1 - 0.12, 0.6, boxstyle="round,pad=0,rounding_size=0.12",
                                color=cols[hz], linewidth=0))
    ax.text(-0.15, y, f"{rid}  {wrap(name, 28)}", ha="right", va="center", fontsize=13)
ax.set_xlim(0, len(m4.PERIODS))
ax.set_ylim(-0.7, len(rm) - 0.3)
ax.set_xticks([p + 1 for p in range(0, len(m4.PERIODS), 2)], [p.split()[1] for p in m4.PERIODS[::2]], fontsize=13)
ax.tick_params(length=0)
ax.set_yticks([])
for x in range(0, len(m4.PERIODS) + 1, 2):
    ax.axvline(x, color=GRID, lw=0.6, zorder=0)
ax.spines["bottom"].set_visible(False)
span = {"Short term": "0–12 months", "Medium term": "1–3 years", "Long term": "3–5 years"}
ax.legend([plt.Rectangle((0, 0), 1, 1, color=c) for c in cols.values()], [f"{h}\n({span[h]})" for h in cols], ncol=3, frameon=False,
          loc="lower right", bbox_to_anchor=(1, 1.0), fontsize=13, handlelength=1, handleheight=1, columnspacing=1.5)
save(fig, "06_roadmap")

# 7. risk matrix ---------------------------------------------------------------
fig, ax = plt.subplots(figsize=(5, 4.6))
for L in range(1, 6):
    for I in range(1, 6):
        s = L * I
        shade = "#fef3c7" if s < 10 else ("#fcd34d" if s < 15 else "#f59e0b")
        ax.add_patch(plt.Rectangle((L - 0.5, I - 0.5), 1, 1, facecolor=shade, edgecolor="white", lw=2))
cells = {}
for r in m4.RISKS:
    cells.setdefault((r[3], r[4]), []).append(r[0])
for (L, I), ids in cells.items():
    ax.text(L, I, "\n".join(ids), ha="center", va="center", fontsize=13, fontweight="bold", color=INK)
ax.set_xlim(0.5, 5.5)
ax.set_ylim(0.5, 5.5)
ax.set_xticks(range(1, 6))
ax.set_yticks(range(1, 6))
ax.tick_params(length=0, labelsize=13)
ax.set_xlabel("Likelihood", fontsize=13)
ax.set_ylabel("Impact", fontsize=13)
ax.spines["bottom"].set_visible(False)
ax.set_aspect("equal")
save(fig, "07_risk_matrix", width=5.2)

print("charts:", ", ".join(sorted(p.name for p in OUT.glob("*.svg"))))

# ---- numbers for the deck (so build_deck.js never retypes a figure) ----------
import json  # noqa: E402
from evidence_m2 import BENCHMARK, COMPANIES, RUBRIC  # noqa: E402

deck = {
    "capex": {"FY25 cash capex": F["F010"], "FY26 cash capex": F["F009"], "CY26 guidance": F["F030"], "Leases not yet started": F["F120"]},
    "capex_growth": F["F009"] / F["F010"] - 1, "capex_q1_pct": F["F025"] / F["F020"], "gm_fy25": F["F006"] / F["F002"], "gm_fy26": F["F005"] / F["F001"],
    "azure_growth": F["F022"] / F["F023"] - 1, "rpo": F["F028"], "leases_x_capex": F["F120"] / F["F009"],
    "cloud": [{"name": n, "rev": r, "growth": g} for n, r, g in zip(names, rev, gro)],
    "seats": F["F037"], "copilot": F["F036"], "attach": F["F036"] / F["F037"], "price": F["F050"],
    "scenario": [{"label": lab, "pen": p, "rev": seats * p * price * 12 / 1000} for (lab, p) in rows],
    "rigour": [{"label": lab.split("\n")[0], "design": lab.split("\n")[1], "share": v} for lab, v in ev],
    "breakeven_min": F["F050"] * 12 / F["F127"] / (F["F128"] * 5) * 60,
    "value_multiple_hmrc": (F["F110"] / wk) * (wk / 60) * F["F128"] * F["F127"] / (F["F050"] * 12),
    "benchmark": {"dims": [r[0] for r in RUBRIC], "companies": list(COMPANIES),
                  "scores": {c: [next(b[5] for b in BENCHMARK if b[0] == d[0] and b[1] == c) for d in RUBRIC] for c in COMPANIES},
                  "avg": {c: sum(b[5] for b in BENCHMARK if b[1] == c) / len(RUBRIC) for c in COMPANIES}},
    "criteria": [{"id": k[0], "name": k[1], "w": k[2]} for k in m4.CRITERIA],
    "options": [{"id": o[0], "name": o[1], "scores": [osc[(o[0], k[0])] for k in m4.CRITERIA], "total": tot[o[0]], "mc": mc[o[0]][0]} for o in m4.OPTIONS],
    "roadmap": [{"id": r[0], "hz": r[1], "name": r[2], "s": r[4], "e": r[5]} for r in m4.ROADMAP], "periods": m4.PERIODS,
    "kpis": [{"id": k[0], "name": k[1], "base": k[6], "target": k[7]} for k in m4.KPIS],
    "risks": sorted([{"id": r[0], "name": r[1], "L": r[3], "I": r[4], "mit": r[6]} for r in m4.RISKS], key=lambda r: -r["L"] * r["I"]),
}
(OUT / "deck_data.json").write_text(json.dumps(deck, indent=1, ensure_ascii=False))
print("deck data written")
