![Microsoft: AI and Business Transformation Strategy: How to turn AI investment into measured, trusted long-term value](docs/assets/banner.svg)

# Microsoft: AI and Business Transformation Strategy

**How to turn AI investment into measured, trusted long-term value**

![Strategy](https://img.shields.io/badge/Strategy-0D1B2E?style=flat-square) ![Python](https://img.shields.io/badge/Python-0D1B2E?style=flat-square&logo=python&logoColor=22D3EE) ![Excel](https://img.shields.io/badge/Excel-0D1B2E?style=flat-square) ![PowerPoint](https://img.shields.io/badge/PowerPoint-0D1B2E?style=flat-square)

**[Read the web report](https://dinesh-0707.github.io/portfolio/microsoft-ai-strategy/)** · [Report PDF](03_deliverables/Microsoft_AI_Strategy_Report.pdf) · [Executive deck](03_deliverables/Microsoft_AI_Strategy_Executive_Deck.pdf) · [Evidence workbook](01_evidence/Microsoft_AI_Strategy_Evidence.xlsx)

> Independent, outside-in analysis from public information (63 sources, to 9 December 2026). **Not commissioned by or affiliated with Microsoft**, and not paid consulting work.

| At a glance |  |
|---|---|
| **What it is** | A consulting-style strategy report, executive deck and evidence workbook. |
| **Why it matters** | Very large AI spending only creates value if customers adopt it, measure it and trust it. |
| **Skills shown** | Strategic analysis, evidence grading, options evaluation, roadmap and risk design. |
| **What was achieved** | Five options scored; the recommended one ranked first under all five weight sets and in 90.4% of 10,000 random weightings. |

## Strategic context

**Question:** how can Microsoft get the most long-term value from AI while keeping competitive advantage, customer trust and responsible governance?

## Key findings

- FY26 cash capital expenditure was $115.9bn, with $329.1bn of leases signed but not started, mostly on assets rivals can match.
- The rarer asset, the enterprise work graph, is only about 6.7% monetised through paid Copilot (an upper-bound estimate).
- UK government evaluations find modest time savings that shrink as studies become more rigorous.
- Regulators (UK CMA, EU DMA) are targeting bundling that Microsoft relies on.

![Strategic options](02_report/charts/05_options.svg)

## Recommendation

An **open, measured work platform**: value measurement built into the product, third-party models and agents on equal terms, and pricing moved from bundles towards consumption and outcomes.

## Implementation considerations

First 12 months: Copilot value assurance, open interoperability, secure-by-default agents and restored disclosure. A single executive owner and phase gates govern delivery. The highest-rated risks are an agent security incident and cannibalisation of the bundle.

![Roadmap](02_report/charts/06_roadmap.svg)

## Method

```mermaid
flowchart TD
  A[Public sources] --> B[Fact register in workbook]
  B --> C[Benchmarking and options scoring]
  C --> D[Sensitivity tests]
  D --> E[Recommendation, roadmap and risks]
  E --> F[Report and deck with automated number checks]
```

- **Fact register:** every number has an ID (F###) with its source, date, exact claim and verification status. Derived metrics are live Excel formulas.
- **Labels:** every claim in the report is marked [F] company fact, [X] independent evidence, [A] analysis, [R] recommendation or [S] illustrative scenario. Scenarios are not forecasts.
- **Automated checks:** 159 workbook checks recompute every derived figure, score and sensitivity test. Another 261 check that every number quoted in the report and deck matches the evidence.

## Deliverables

| Deliverable | Where |
|---|---|
| Consulting report (25 pages) | `03_deliverables/Microsoft_AI_Strategy_Report.pdf` (and `.html`) |
| Executive deck (12 slides) | `03_deliverables/Microsoft_AI_Strategy_Executive_Deck.pptx` / `.pdf` |
| Competitor benchmarking matrix | Workbook sheets `Benchmark_*`; report Section 5 |
| Strategic options evaluation matrix | Workbook sheets `Options_*`; report Section 7 |
| AI transformation roadmap | Workbook sheet `Roadmap`; report Section 8.3 |
| KPI and implementation framework, risk register | Workbook sheets `KPI_Framework`, `Risk_Register`; report Section 9 |

## Business value

**Delivered:** a traceable argument in which every number links to a source. **Potential use:** a framework for weighing platform strategy options. No organisation has adopted or tested it.

## Repository structure

```
00_scope/        scoping proposal and research plan
01_evidence/     workbook build script, fact/source data (evidence_m*.py), checks, M1 fact sheet
02_report/       section drafts (the single source of text), charts, report and deck builders, number checks
03_deliverables/ final report, deck and README
```

## Rebuild the deliverables

Python 3 with `openpyxl formulas markdown matplotlib pymupdf python-pptx`; Node with `pptxgenjs`; Google Chrome (report PDF); PowerPoint (deck PDF export).
```
python 01_evidence/build_evidence_workbook.py && python 01_evidence/check_evidence_workbook.py
python 02_report/make_charts.py && python 02_report/build_report.py
node 02_report/build_deck.js
python 02_report/check_report_numbers.py
```
`build_deck.js` expects `PPTX_SKILL` to point to a folder providing `scripts/apply_theme.js` (applies the deck's theme colours).

## Limitations and assumptions

Outside-in view with no confidential data; public-sector evaluations of 2024–25 Copilot versions; some figures verified from secondary summaries (flagged in the workbook); scores and weights are judgements, with sensitivity tests showing which conclusions depend on them.

Fonts: Arial throughout (report, charts and deck).

## Skills demonstrated

- Structuring an open strategic question.
- Separating facts, analysis, recommendations and illustrative scenarios.
- Weighted options scoring with sensitivity analysis.
- Executive communication.

## Author

**Dinesh Navaneethan**<br>
MSc Artificial Intelligence with Business Strategy — Aston University

[Portfolio](https://dinesh-0707.github.io/portfolio/) · [LinkedIn](https://www.linkedin.com/in/dineshnavaneethan/)
