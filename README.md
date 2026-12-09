# Microsoft: AI and Business Transformation Strategy

An independent, outside-in strategy analysis of how Microsoft can get the most long-term value from AI while keeping its competitive advantage, customer trust and responsible governance. It is built only from public information (63 sources, to 9 December 2026). **Not commissioned by or affiliated with Microsoft**, and nothing here implies Microsoft has adopted any recommendation.

**Read it:** [web report](https://dinesh-0707.github.io/portfolio/microsoft-ai-strategy/) · [report PDF](03_deliverables/Microsoft_AI_Strategy_Report.pdf) · [executive deck PDF](03_deliverables/Microsoft_AI_Strategy_Executive_Deck.pdf) · [evidence workbook](01_evidence/Microsoft_AI_Strategy_Evidence.xlsx)

## The answer in brief
Microsoft is spending at huge scale on AI infrastructure ($115.9bn cash capex in FY26, $329.1bn of leases signed but not yet started), but mostly on assets rivals can match. Its rare asset, the enterprise work graph (Microsoft 365, Entra, Graph data), is only about 6.7% monetised through paid Copilot. Independent UK government evaluations find modest time savings that shrink as studies get more rigorous, and regulators (UK CMA, EU DMA) are targeting the bundling Microsoft relies on. The recommended strategy is an **open, measured work platform**: value measurement built into the product, third-party models and agents on equal terms, and pricing moved from bundles to consumption and outcomes. It ranked first of five options under every weighting tested.

## Deliverables
| Deliverable | Where |
|---|---|
| Consulting report (25 pages) | `03_deliverables/Microsoft_AI_Strategy_Report.pdf` (and `.html`) |
| Executive deck (12 slides) | `03_deliverables/Microsoft_AI_Strategy_Executive_Deck.pptx` / `.pdf` |
| Competitor benchmarking matrix | Workbook sheets `Benchmark_*`; report Section 5 |
| Strategic options evaluation matrix | Workbook sheets `Options_*`; report Section 7 |
| AI transformation roadmap | Workbook sheet `Roadmap`; report Section 8.3 |
| KPI and implementation framework, risk register | Workbook sheets `KPI_Framework`, `Risk_Register`; report Section 9 |

## How the evidence works
- **Fact register:** every number has an ID (F###) with its source, date, exact claim and verification status. Derived metrics are live Excel formulas.
- **Labels:** every claim in the report is marked [F] company fact, [X] independent evidence, [A] analysis, [R] recommendation or [S] illustrative scenario. Scenarios are not forecasts.
- **Automated checks:** 159 workbook checks recompute every derived figure, score and sensitivity test. Another 261 check that every number quoted in the report and deck matches the evidence.

## Repository layout
```
00_scope/        scoping proposal and research plan
01_evidence/     workbook build script, fact/source data (evidence_m*.py), checks, M1 fact sheet
02_report/       section drafts (the single source of text), charts, report and deck builders, number checks
03_deliverables/ final report, deck and README
```

## Rebuild
Python 3 with `openpyxl formulas markdown matplotlib pymupdf python-pptx`; Node with `pptxgenjs`; Google Chrome (report PDF); PowerPoint (deck PDF export).
```
python 01_evidence/build_evidence_workbook.py && python 01_evidence/check_evidence_workbook.py
python 02_report/make_charts.py && python 02_report/build_report.py
node 02_report/build_deck.js
python 02_report/check_report_numbers.py
```
`build_deck.js` expects `PPTX_SKILL` to point to a folder providing `scripts/apply_theme.js` (applies the deck's theme colours).

## Limitations
Outside-in view with no confidential data; public-sector evaluations of 2024–25 Copilot versions; some figures verified from secondary summaries (flagged in the workbook); scores and weights are judgements, with sensitivity tests showing which conclusions depend on them.

Fonts: Inter and Space Grotesk, SIL Open Font Licence (`02_report/fonts/`).
