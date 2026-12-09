"""Assemble the final report from the reviewed drafts and typeset it to PDF with headless Chrome.

The drafts stay the single source of truth for Sections 1–9; this script reorders them, drops
draft-only wording, adds the front matter, charts, consolidated limitations and the source list,
then writes 03_deliverables/Microsoft_AI_Strategy_Report.{html,pdf}.
Run: python build_report.py
"""
import base64
import html
import re
import subprocess
import sys
from pathlib import Path

import markdown

HERE = Path(__file__).parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "01_evidence"))
from build_evidence_workbook import SOURCES  # noqa: E402

OUT = ROOT / "03_deliverables"
OUT.mkdir(exist_ok=True)
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
DATE = "9 December 2026"


def sections(path):
    """Split a draft into its level-2 sections, dropping the draft header and limitations note."""
    text = path.read_text()
    text = re.split(r"\n---\n\n### Limitations", text)[0]
    parts = re.split(r"\n(?=## )", text)
    return {p.split("\n", 1)[0][3:].split(".")[0].strip(): p.strip().rstrip("-").strip() for p in parts[1:]}


d1 = sections(HERE / "Draft_Sections_1-3_and_5.md")
d2 = sections(HERE / "Draft_Sections_4_and_6.md")
d3 = sections(HERE / "Draft_Sections_7-9.md")
body_parts = [d1["1"], d1["2"], d1["3"], d2["4"], d1["5"],
              d2["6"] + "\n\n" + d2["Hypothesis tests"].replace("## Hypothesis tests", "### 6.3 Hypothesis tests"),
              d3["7"], d3["8"], d3["9"]]
body = "\n\n".join(body_parts)

# draft-only wording -> final wording
EDITS = [
    ("The rest of this draft tests", "The rest of this report tests"),
    ("(goal and emissions trend to be confirmed against the 2026 sustainability report)", "(FY25 emissions rose 25% year on year, F124)"),
    ("(sensitivity test in `check_evidence_workbook.py`)", "(sensitivity test in the workbook checks)"),
    ("**What this means for Milestone 4 [A]:**", "**What this means for the options [A]:**"),
    ("These three tests come straight from the evidence and will be weighted criteria in the options matrix.",
     "These three tests come straight from the evidence and are weighted criteria in the options matrix (Section 7)."),
    ("Three criteria come straight from the hypothesis tests in Milestone 3.", "Three criteria come straight from the hypothesis tests in Section 6.3."),
]
for old, new in EDITS:
    assert body.count(old) == 1, f"edit target not found exactly once: {old}"
    body = body.replace(old, new)
assert "Milestone" not in body and "this draft" not in body.lower(), "draft wording left in the report"

FIGS = [  # (insert before this exact text, chart file, figure caption)
    ("### 1.4 Diagnosis", "01_commitments", "Microsoft's AI investment commitments. Signed leases not yet started are 2.8x FY26 cash capex. Sources: F009, F010, F030, F120 [F]."),
    ("**Findings [A]:**\n1. **Time savings", "04_rigour_gradient", "Measured Copilot time savings as a share of a 37-hour week, ordered by evaluation rigour. Sources: F105–F110 [X]; D28–D30 [S]."),
    ("### 5.2 Verified fact", "02_cloud_race", "Cloud revenue and growth in the same calendar quarter (Jul–Sep 2026). Azure is Microsoft's first dollar disclosure. Sources: F022–F023, F054–F055, F059–F060 [F]."),
    ("### 7.4 How robust", "05_options", "Weighted option scores (base case) and share of 10,000 random weight sets in which each option ranks first. Source: workbook sheets Options_Summary and Options_Sensitivity [A]."),
    ("**Short term (0–12 months)**", "06_roadmap", "Implementation roadmap by half-year, H1 2027–H2 2031 [R]. Source: workbook sheet Roadmap."),
    ("### 9.2 Implementation framework", "03_copilot_scenario", "Illustrative annual Copilot revenue at $30 list price across 450m paid seats, before undisclosed discounts [S]. Not a forecast."),
    ("**The risk I'd watch most closely", "07_risk_matrix", "Risk heat map for the recommended strategy (likelihood × impact) [A]. Source: workbook sheet Risk_Register."),
]
for n, (anchor, chart, cap) in enumerate(FIGS, 1):
    assert body.count(anchor) == 1, f"figure anchor not unique: {anchor}"
    svg = (HERE / "charts" / f"{chart}.svg").read_text()
    svg = re.sub(r"^.*?(<svg)", r"\1", svg, flags=re.S)
    fig = f'<figure class="chart">{svg}<figcaption><b>Figure {{n}}.</b> {html.escape(cap)}</figcaption></figure>'
    body = body.replace(anchor, f"@@FIG{n}@@\n\n{anchor}")
    FIGS[n - 1] = (f"@@FIG{n}@@", fig)
# number figures in reading order
order = sorted(FIGS, key=lambda f: body.index(f[0]))
FIG_HTML = {tok: fig.replace("{n}", str(i)) for i, (tok, fig) in enumerate(order, 1)}

LIMITATIONS = """## Limitations and further work

**Evidence limits.**
- This is an outside-in view from public information to 9 December 2026. No confidential Microsoft data was used, and Microsoft may already be pursuing parts of these recommendations internally.
- The four UK government evaluations are public-sector, mostly self-reported, and cover 2024–25 versions of Copilot. Private-sector results and newer versions may differ. The Australian DTA evaluation could not be read and is excluded.
- Some figures were read from secondary summaries and are flagged in the workbook (status "Verified – secondary"): the IEA projections, Brynjolfsson et al., the CSRB finding and EchoLeak's severity score. The Copilot list price comes from an analyst source.
- Competitor backlogs differ in definition and duration from Microsoft's commercial RPO, so they are used only at summary level.

**Judgement limits.**
- Benchmark, challenge, option and risk scores are my judgements. The workbook makes every score and weight editable, and the sensitivity tests in Sections 5.3 and 7.4 show which conclusions depend on them.
- AWS and Google governance scores are low-confidence: comparable verified evidence was not collected, so they are scored level with Microsoft rather than above it.
- KPI targets and scenarios are illustrative [S], not calibrated to internal data, and not forecasts.

**Still to verify.** Google Workspace user counts; Microsoft's emissions against its 2020 baseline; the full CSRB report text; the current official Copilot list price; any 2027 CMA or DMA remedy decisions, which could change the regulatory assessment materially.
"""

src_rows = "\n".join(
    f"| {s[0]} | {s[1].replace('|', '/')} | {s[2]} | {s[4]} | " + (f"[link]({s[5]})" if s[5].startswith("http") else "Author assumption") + " |"
    for s in SOURCES)
APPENDIX = f"""## Appendix A. Sources

All {len(SOURCES)} sources in the evidence log, with access or publication date. Each fact in the workbook names its source, the exact claim and a verification status.

| ID | Source | Publisher | Date | Link |
|---|---|---|---|---|
{src_rows}

## Appendix B. Evidence workbook

`Microsoft_AI_Strategy_Evidence.xlsx`. Inputs are blue; every derived figure is a live formula. Rebuilt and checked by script (`build_evidence_workbook.py`, `check_evidence_workbook.py`).

| Sheet | Contents |
|---|---|
| Source_Log, Fact_Register | Sources and the facts taken from them, with exact claims and verification status |
| Derived_Metrics | Ratios and growth rates calculated by formula from the fact register |
| Benchmark_Rubric, Benchmark_Matrix, Benchmark_Summary | Competitor benchmarking matrix, verified fact vs consultant assessment, editable weights |
| Challenge_Register | Seven strategic challenges with impact × urgency scoring |
| Options_Criteria, Options_Matrix, Options_Summary, Options_Sensitivity | Strategic options evaluation matrix, weight sets and Monte Carlo test |
| Roadmap, KPI_Framework, Risk_Register | Implementation roadmap, KPI framework and risk register |
| Scenario_Copilot, Scenario_Value | Illustrative scenarios [S] |
| Corrections | What changed from the scoping draft and why |
"""

front = (HERE / "Report_Front_Matter.md").read_text()
md_all = front + "\n\n" + body + "\n\n" + LIMITATIONS + "\n\n" + APPENDIX
(HERE / "Microsoft_AI_Strategy_Report.md").write_text(
    "# Microsoft: AI and Business Transformation Strategy\n\n*Assembled by build_report.py — edit the drafts, not this file.*\n\n" + md_all)

def blank_before_blocks(md):
    """Python-Markdown needs a blank line before a list or table that follows a paragraph line."""
    out = []
    for line in md.split("\n"):
        prev = out[-1] if out else ""
        starts_list = re.match(r"(- |\d+\. )", line)
        prev_list = re.match(r"\s*(- |\d+\. )", prev)
        if prev.strip() and ((starts_list and not prev_list) or (line.startswith("|") and not prev.startswith("|"))):
            out.append("")
        out.append(line)
    return "\n".join(out)


md_all = blank_before_blocks(md_all)
html_body = markdown.markdown(md_all, extensions=["tables", "sane_lists"])
for tok, fig in FIG_HTML.items():
    html_body = html_body.replace(f"<p>{tok}</p>", fig)
assert "@@FIG" not in html_body
# evidence labels as small tags
html_body = re.sub(r"\[((?:F|X|A|R|S)(?:/(?:F|X|A|R|S))*)\]", r'<span class="tag">\1</span>', html_body)
# section breaks: only the major divisions start a new page
for h in ("About this report", "1. Situation", "Limitations and further work", "Appendix A"):
    html_body = html_body.replace(f"<h2>{h}", f'<h2 class="newpage">{h}', 1)
html_body = html_body.replace("<hr />", "")
html_body = re.sub(r"<table>", '<div class="tw"><table>', html_body).replace("</table>", "</table></div>")
# open source links in a new tab
html_body = html_body.replace('<a href="http', '<a target="_blank" rel="noopener" href="http')

toc = [h for h in re.findall(r"<h2[^>]*>(.*?)</h2>", html_body)]
toc_html = "".join(f"<li>{re.sub('<.*?>', '', t)}</li>" for t in toc)

CSS = (HERE / "report.css").read_text()
FONTS = "".join(  # embedded so the HTML and PDF are self-contained (SIL Open Font Licence)
    f'@font-face{{font-family:"{fam}";src:url(data:font/ttf;base64,{base64.b64encode((HERE / "fonts" / f).read_bytes()).decode()}) format("truetype");font-weight:300 800;}}'
    for fam, f in (("Inter", "Inter.ttf"), ("Space Grotesk", "SpaceGrotesk.ttf")))
page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>Microsoft: AI and Business Transformation Strategy</title>
<style>{FONTS}{CSS}</style></head><body>
<section class="cover">
  <div class="kicker">Strategy report · Outside-in analysis</div>
  <h1>Microsoft: AI and Business Transformation Strategy</h1>
  <p class="sub">Building sustainable competitive advantage in the AI era</p>
  <div class="meta"><div><span>Prepared by</span>Dinesh Navaneethan</div><div><span>Date</span>{DATE}</div>
  <div><span>Evidence cut-off</span>{DATE}</div><div><span>Status</span>Independent portfolio analysis. Not commissioned by or affiliated with Microsoft.</div></div>
</section>
<section class="toc"><h2 class="nonum">Contents</h2><ol>{toc_html}</ol></section>
<main>{html_body}</main>
</body></html>"""
(OUT / "Microsoft_AI_Strategy_Report.html").write_text(page)

pdf = OUT / "Microsoft_AI_Strategy_Report.pdf"
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=15000",
                f"--print-to-pdf={pdf}", (OUT / "Microsoft_AI_Strategy_Report.html").as_uri()],
               check=True, capture_output=True, timeout=180)
print(pdf, f"{pdf.stat().st_size / 1e3:.0f} kB")
