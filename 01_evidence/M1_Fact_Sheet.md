# Milestone 1: Verified fact sheet

Evidence cut-off: **9 December 2026**. Every figure here traces to a row in [Microsoft_AI_Strategy_Evidence.xlsx](Microsoft_AI_Strategy_Evidence_M1.xlsx) (Fact ID **F###** or derived metric **D###**). Labels: **[F]** company fact, **[X]** independent or press, **[A]** my analysis, **[S]** scenario.

Workbook QA: `check_evidence_workbook.py` recomputes all 21 derived metrics and 3 scenario values independently and checks that recomputed growth rates match the companies' reported rates. **37/37 checks pass.** 28 of 33 source URLs answer an automated request. The SEC (4) and Snowflake (1) refuse automated clients, but all four SEC filings were read during verification. McKinsey timed out.

---

## 1. What the verified evidence says

### Scale and growth
| Metric | Value | Ref |
|---|---|---|
| FY26 revenue | $331.8bn, +17.8% (reported 18%) | F001, D01 [F] |
| FY26 operating income | $155.2bn, +21% | F003 [F] |
| Microsoft Cloud revenue FY26 | $214.4bn, +27% | F007 [F] |
| Azure FY26 | +41%; "surpassed $100 billion for the first time" (no exact figure) | F008 [F] |
| Q1 FY27 revenue | $92.3bn, +19% | F020 [F] |
| Q1 FY27 Azure | **$33.2bn, +48%** (first dollar disclosure) | F022, D12 [F] |
| Q1 FY27 Microsoft Cloud | $63.9bn, +30%; cloud gross margin 66% | F024 [F] |
| **New segments (from Sept 2026)** | **Agents and Infra** $76.8bn (+25%); Devices and Consumer $15.5bn (−3%) | F031–F032 [F] |

### Investment and margins
| Metric | Value | Ref |
|---|---|---|
| FY26 cash capex | $115.9bn, +79.6% YoY; **34.9% of revenue** | F009, D04–D05 [F/A] |
| FY26 cash capex + finance-lease assets | ~$140.6bn (my sum) | D06 [A] |
| Q1 FY27 capex incl. leases | $45.2bn = **49% of quarterly revenue** | F025, D14 [F/A] |
| Calendar 2026 capex guidance | **~$170bn** (Q2 FY27 >$50bn) | F029–F030 [F] |
| Gross margin % | 68.8% (FY25) → 67.9% (FY26) | D02–D03 [A] |
| Company's own risk wording | AI investments "may decrease our operating margins" | F075 [F] |

### Copilot: the application layer
| Metric | Value | Ref |
|---|---|---|
| Paid M365 Copilot seats | 15m (Q2 FY26) → 20m+ (Q3) → **30m+ (Q4)**: doubled in two quarters | F034–F036, D09 [F] |
| Paid M365 commercial seats | 450m+ (Q2 FY26; later quarters give growth only, +5% in Q1 FY27) | F037–F038 [F] |
| Copilot penetration | **≈6.7%** (upper bound) | D08 [A] |
| Q1 FY27 disclosure | **No seat count**; daily users +~50% QoQ; usage-billing customers +75% QoQ | F039 [F] |
| Pricing model | "per-seat to per-seat-plus-consumption" (Nadella, Q4 FY26) | S08 [F] |
| E7 suite (Copilot + E5 + Entra + Agent 365) | "millions of seats" ~2 months after launch; price not published | F043 [F] |
| Suite price rises 1 Jul 2026 | E3 $36→$39, E5 $57→$60; Security Copilot added to E5 | F044–F045 [X], F051 [F] |

### Partners and models
| Metric | Value | Ref |
|---|---|---|
| **Revenue from OpenAI FY26** | **$24.1bn = 7.3% of Microsoft revenue** | F013, D07 [F/A] |
| OpenAI's Azure commitment | incremental $250bn; Microsoft lost right of first refusal on compute | F016 [F] |
| Microsoft's stake | ~27% diluted (Oct 2025) / ~25% as-converted (AR) | F014–F015 [F] |
| Own models | Seven models at Ignite, 17 Nov 2026 (MAI Code 2 in GitHub Copilot; Decision 1.1 router) | F052 [F] |
| MAI replacing partner models in Excel/Outlook | Reported by one anonymous source; Microsoft declined to comment | F053 [X, low confidence] |

### Competitors (Jul–Sep 2026, same calendar quarter)
| | Revenue | Growth | Op. margin | Quarterly capex |
|---|---|---|---|---|
| AWS | $46.0bn | +39.3% | 38.7% | $77.3bn (Amazon total; 2026 guide ~$220bn) |
| Azure | $33.2bn | +48.2% | n/d | $45.2bn incl. leases (Microsoft total) |
| Google Cloud | $30.7bn | **+102.6%** | 36.2% | $51.4bn (Alphabet total) |

F054–F062, D15–D21. Google Cloud includes Workspace; Azure excludes M365. Gemini app: 1bn users (F063).

### Regulation
| Date | Event | Ref |
|---|---|---|
| 31 Jul 2025 | CMA cloud market investigation final decision; recommends SMS investigations into Microsoft and AWS | F064 |
| 31 Mar 2026 | Microsoft and AWS voluntary steps on egress fees and interoperability | F065 |
| 14 May 2026 | CMA SMS investigation into Microsoft's business software ecosystem | F066 |
| 16 Oct 2026 | **Proposed SMS designation** across PC OS, productivity suites (incl. Copilot), security, server OS, databases. Roadmap areas: **level playing field with Copilot**, security bundling, cloud licensing | F067, F069 |
| 13 Feb 2027 | Statutory deadline for final decision | F068 |
| 2 Aug 2025 / 2 Aug 2026 | EU GPAI obligations / AI Office enforcement and fines | F073 |
| 27 Jul 2026 | EU AI Omnibus in force; high-risk (Annex III) moved to **2 Dec 2027**, Annex I to 2 Aug 2028 | F070–F072 |
| — | Microsoft is a signatory of the EU GPAI Code of Practice | F074 |

---

## 2. Corrections to the scoping draft

Twelve items changed (full list in the workbook's *Corrections* sheet). The ones that matter for the argument:

1. **Capex:** my ">$180bn a year" annualisation is replaced by Microsoft's own **~$170bn for calendar 2026**.
2. **OpenAI concentration:** OpenAI's share of the $677bn backlog is **not disclosed**, so I no longer imply it. The disclosed measure is stronger anyway: **$24.1bn, 7.3% of revenue**.
3. **Segments:** Microsoft now reports **"Agents and Infra"**. The company has reorganised its reporting around the exact thesis of this project.
4. **CMA timeline:** the cloud investigation ended **31 Jul 2025**, not 31 Mar 2026.
5. **MAI models:** cite the official Ignite (Nov 2026) post. The Excel/Outlook routing story is single-sourced.
6. **Not citable yet:** the McKinsey and Omdia statistics (pages unreadable), AWS/Google backlog figures (not in releases), the E7 price, and a current official $30 Copilot price.

---

## 3. Does the problem statement survive?

**Yes, and the verified evidence makes it sharper.** The revised statement:

> Microsoft has committed about **$170bn of capex in calendar 2026** (49% of Q1 FY27 revenue) and now reports its business as **"Agents and Infra"**. Infrastructure returns are strong: Azure +48%. But this is the layer where AWS is still about 39% larger and Google Cloud is growing twice as fast, and where one partner, OpenAI, already accounts for **7.3% of Microsoft revenue** and has gained the freedom to buy compute elsewhere. Microsoft's most defensible asset is its enterprise workflow position. Copilot seats doubled in two quarters, yet still cover only **~7% of paid M365 seats**, and Microsoft **stopped disclosing the seat count** in Q1 FY27. The two monetisation levers it is now pulling, suite price rises with AI bundled in (E3/E5, E7) and a move to seats plus consumption, run directly into the CMA's proposed roadmap, which names a **"level playing field" with Copilot** and **security bundling**.

Effect on the hypotheses:
- **H1 (value gap):** still open. Stronger usage metrics (daily users +50% QoQ) argue against a pure demand problem. Independent ROI evidence still needs a readable source; I'll look for alternatives in M2 (for example peer-reviewed productivity studies).
- **H2 (margin):** supported. Gross margin fell ~0.9 points with Microsoft attributing it to AI infrastructure. MAI plus a routing model (Decision 1.1) is a disclosed cost lever.
- **H3 (regulatory ceiling):** **materially strengthened.** The CMA's 16 Oct 2026 roadmap names Copilot and security bundling explicitly.

---

## 4. Open items carried into M2
- Re-check the FY26 finance-lease figure (F011) in the 10-K lease note.
- Find readable independent evidence on enterprise AI ROI (retry McKinsey; academic sources).
- Look for AWS and Google Cloud backlog in their Q3 10-Qs.
- Read the CMA roadmap and proposed-decision PDFs directly (the download tool could not parse them).
- Read the Responsible AI Transparency Report 2026 (needed for workstream D).

## How to rebuild
```bash
python build_evidence_workbook.py && python check_evidence_workbook.py
```
Requires `openpyxl` and `formulas`. The workbook is set to recalculate fully when opened in Excel.
