# Deliverables

| File | Deliverable |
|---|---|
| `Microsoft_AI_Strategy_Report.pdf` | Consulting report (cover, executive summary, Sections 1–9, limitations, sources) |
| `Microsoft_AI_Strategy_Report.html` | Same report as a self-contained web page |
| `Microsoft_AI_Strategy_Executive_Deck.pptx` / `.pdf` | 12-slide executive deck (PDF exported from PowerPoint) |
| `../01_evidence/Microsoft_AI_Strategy_Evidence.xlsx` | Evidence workbook: benchmarking matrix, options evaluation matrix, roadmap, KPI framework, risk register, scenarios |

Rebuild from source (Python with openpyxl, formulas, markdown, matplotlib, pymupdf, python-pptx; Node with pptxgenjs; Google Chrome; PowerPoint for the deck PDF):

```
python 01_evidence/build_evidence_workbook.py && python 01_evidence/check_evidence_workbook.py
python 02_report/make_charts.py && python 02_report/build_report.py
node 02_report/build_deck.js
python 02_report/check_report_numbers.py
```

Edit the drafts in `02_report/`, never the assembled report. Outside-in analysis of public information; not affiliated with Microsoft.
