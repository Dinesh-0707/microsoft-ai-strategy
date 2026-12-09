"""Milestone 3 additions: adoption and value evidence, security and governance, workforce, investment commitments.

Imported by build_evidence_workbook.py. Same conventions as M1/M2.
"""
V, VS, ANON, NV = "Verified – primary", "Verified – secondary", "Single anonymous source", "Not verified"

SOURCES_M3 = [
    ("S54", "The Evaluation of the M365 Copilot Pilot in the Department for Business and Trade", "UK Department for Business and Trade", "Independent evaluation (government customer)", "2025-08-28", "https://www.gov.uk/government/publications/microsoft-365-copilot-pilot-dbt-evaluation-report", "Executive summary read from PDF; blog summary also read."),
    ("S55", "Microsoft 365 Copilot experiment: cross-government findings report", "UK Government Digital Service", "Independent evaluation (government customer)", "2025-06-02", "https://www.gov.uk/government/publications/microsoft-365-copilot-experiment-cross-government-findings-report/microsoft-365-copilot-experiment-cross-government-findings-report-html", "Full text."),
    ("S56", "An evaluation of DWP's Microsoft 365 Copilot trial", "UK Department for Work and Pensions", "Independent evaluation (government customer)", "2026-01-29", "https://www.gov.uk/government/publications/an-evaluation-of-dwps-microsoft-copilot-365-trial/an-evaluation-of-dwps-microsoft-365-copilot-trial", "First ~40% verbatim; remainder via summary (flagged per fact)."),
    ("S57", "Evaluating the impact of Microsoft Copilot in HMRC (Phase III)", "HM Revenue & Customs", "Independent evaluation (government customer)", "2026-07-09", "https://www.gov.uk/government/publications/evaluation-report-phase-3-trial-of-microsoft-copilot/evaluating-the-impact-of-microsoft-copilot-in-hmrc", "Full text."),
    ("S58", "Generative AI at Work (Brynjolfsson, Li & Raymond), QJE 140(2)", "Quarterly Journal of Economics", "Academic (peer-reviewed)", "2025-02-04", "https://academic.oup.com/qje/article/140/2/889/8243000", "Abstract/first section read; headline figures via summary. Check before quoting."),
    ("S59", "EchoLeak: the first real-world zero-click prompt injection exploit in a production LLM system", "arXiv (Aim Security researchers)", "Independent research", "2025-09", "https://arxiv.org/abs/2509.10540v1", "Severity and fix details via search extracts; MSRC page is script-rendered and unreadable."),
    ("S60", "2025: The year the Frontier Firm is born (Work Trend Index)", "Microsoft WorkLab", "Company research (survey by Edelman DXI)", "2025-04-23", "https://www.microsoft.com/en-us/worklab/work-trend-index/2025-the-year-the-frontier-firm-is-born", "31,000 workers, 31 countries. Vendor research: treat as company-sourced."),
    ("S61", "Agents, human agency and the opportunity for every organization (Work Trend Index 2026)", "Microsoft WorkLab", "Company research (survey by Edelman DXI + telemetry)", "2026-05-05", "https://www.microsoft.com/en-us/worklab/work-trend-index/agents-human-agency-and-the-opportunity-for-every-organization", "20,000 AI users, 10 markets. Vendor research."),
    ("S62", "Responsibly building the AI future", "Microsoft On the Issues", "Primary – company", "2026-07-09", "https://blogs.microsoft.com/on-the-issues/2026/07/09/responsibly-building-the-ai-future/", "Sustainability report launch post; full report PDF not read."),
    ("S63", "Author assumption", "This project", "Assumption", "2026-12-09", "—", "No external source: labelled [S] inputs only."),
]

FACTS_M3 = [
    # Independent Copilot evaluations (government customers)
    ("F105", "Adoption", "DBT: 'did not find evidence that time savings have led to improved productivity'; hallucinations observed; VfM not assessed", "Oct–Dec 2024 pilot", None, "text", "X", "S54", V, "1,000 licences (~70% volunteers, ~30% random); no counterfactual; control group saw no productivity change."),
    ("F106", "Adoption", "DBT diary-study respondents satisfied with M365 Copilot", "2025", 0.72, "%", "X", "S54", V, "From DBT blog summary of the report."),
    ("F107", "Adoption", "GDS cross-government: self-reported time saved per day using Copilot (minutes)", "Sep–Dec 2024", 26, "minutes/day", "X", "S55", V, "~20,000 licences, 12 organisations, 7,115 survey responses; not randomised; no comparison group."),
    ("F108", "Adoption", "GDS: users agreeing Copilot 'provided good value to the organisation' (perception, not cost analysis)", "Sep–Dec 2024", 0.85, "%", "X", "S55", V, "Satisfaction 7.7/10. Report notes Copilot 'may highlight issues when users have access to files they shouldn't'."),
    ("F109", "Adoption", "DWP: time saved per day across 8 routine tasks (minutes, regression estimate)", "Oct 2024–Mar 2025", 19, "minutes/day", "X", "S56", V, "3,549 licences, first-come-first-served; comparison group survey; 'not a randomised controlled trial'; self-reported."),
    ("F110", "Adoption", "HMRC: self-reported time saved (~2–3% of working week), after ~20% downward adjustment (minutes per week)", "Sep–Dec 2024", 60, "minutes/week", "X", "S57", V, "3,000 licences allocated randomly; 1,364 survey responses; satisfaction 7.1/10; £50m capacity estimate has no stated method."),
    ("F111", "Adoption", "HMRC: non-users citing security and data privacy concerns as the main reason", "Sep–Dec 2024", 0.46, "%", "X", "S57", V, "Use restricted to material below Official-Sensitive."),
    ("F112", "Adoption", "Generative-AI assistant raised customer-support productivity on average (issues resolved/hour)", "Study period 2020–21", 0.15, "%", "X", "S58", VS, "5,172 agents; ~30% gain for least experienced. Figures via summary — verify before quoting."),
    # Security and governance
    ("F113", "Security", "EchoLeak (CVE-2025-32711): zero-click prompt-injection data exfiltration in M365 Copilot; rated Critical (CVSS 9.3); fixed server-side; no customer action", "Jun 2025", 9.3, "CVSS", "X", "S59", VS, "No known customer compromise reported."),
    ("F114", "Governance", "Responsible AI Standard re-engineered by stack layer (models, platform, applications); controls on agent identities, tool permissions, monitoring; ISO 42001 incl. M365 Copilot", "2026-09-01", None, "text", "F", "S17", V, "Blog read; transparency report PDF too large to fetch."),
    # Workforce and organisation (company research)
    ("F115", "Workforce", "Active agents in the Microsoft 365 ecosystem grew 15x YoY (18x in large enterprises)", "Mar 2025–Mar 2026", 15, "x YoY", "F", "S61", V, "No absolute counts disclosed."),
    ("F116", "Workforce", "Share of AI users saying leadership is 'clearly and consistently aligned on AI'", "2026", 0.26, "%", "F", "S61", V, "Organisational factors explain 67% of AI impact vs 32% individual (Microsoft analysis)."),
    ("F117", "Workforce", "Leaders considering using AI to reduce headcount", "2025", 0.33, "%", "F", "S60", V, "47% prioritise AI upskilling; 82% expect to use digital labour within 12–18 months."),
    # Investment commitments (10-K, via XBRL statement views)
    ("F118", "MSFT capex", "Depreciation, amortisation and other", "FY26", 38.534, "$bn", "F", "S02", V, "Cash flow statement (XBRL R6)."),
    ("F119", "MSFT capex", "Depreciation, amortisation and other", "FY25", 29.433, "$bn", "F", "S02", V, ""),
    ("F120", "MSFT capex", "Leases not yet commenced, 'primarily for datacenters', commencing FY27–FY33, terms 1–20 years", "30 Jun 2026", 329.1, "$bn", "F", "S02", V, "Lease note (XBRL R23). Some arrangements subject to contractual conditions."),
    ("F121", "MSFT capex", "Estimated useful life of servers and network equipment: 'two to six years'", "FY26", None, "text", "F", "S02", V, "Accounting policies note."),
    ("F122", "MSFT financials", "Dynamics 365 revenue growth", "FY26", 0.18, "% YoY", "F", "S02", V, "LinkedIn +11%."),
    ("F123", "MSFT financials", "Microsoft Cloud gross margin % 'decreased to 66% driven by continued investments in AI infrastructure and growing AI product usage'", "FY26", 0.66, "%", "F", "S02", V, "FY25 comparative not read."),
    ("F124", "Energy", "Microsoft total emissions (Scopes 1–3) 'increased 25% year over year'", "FY25", 0.25, "% YoY", "F", "S62", V, "Change vs 2020 baseline not yet verified. Scope 2 now 13% of total."),
    ("F125", "Energy", "Goal to be carbon negative, water positive and zero waste by 2030", "Stated FY26", None, "text", "F", "S02", V, "10-K Item 1."),
    # Assumption
    ("F126", "Assumption", "Working week used to express time savings as a share of working time (minutes; 37 hours)", "—", 2220, "minutes/week", "S", "S63", "Assumption", "Assumption (UK civil service standard outside London is 37 hours; not verified here)."),
]

# ---------------------------------------------------------------------- challenge register (Section 6)
# Impact and urgency are my assessment [A], 1 (low) – 5 (high). Priority = impact x urgency.
# id, challenge, core evidence (verified), fact / metric ids, why it matters [A], impact, urgency, horizon, linked hypothesis
CHALLENGES = [
    ("C1", "AI infrastructure and investment requirements",
     "CY2026 capex ~$170bn; $329.1bn of data-centre leases signed but not commenced (2.8x FY26 cash capex); depreciation +30.9%; servers depreciate over 2–6 years; data-centre power demand +128% to 2030; Microsoft emissions +25% YoY against a 2030 carbon-negative goal.",
     "F030, F120, D27, D26, F121, D25, F124, F125",
     "Commitments are largely locked in for years while the assets they buy age in 2–6 years. If AI demand or pricing softens, fixed costs stay. Energy and carbon constraints limit how fast capacity can be added.", 5, 4, "Now–2030", "H2"),
    ("C2", "Monetisation of AI products",
     "Copilot attach ≈6.7% of paid M365 seats; seat count not disclosed in Q1 FY27; E3/E5 list prices +$3 with AI and security bundled; shift to seat-plus-consumption (usage-billing customers +75% QoQ).",
     "D08, F036, F044, F045, F039",
     "Growth in usage is not yet growth in paid attach. The current main levers (bundle-led price rises and consumption add-ons) are the ones regulators and cost-sensitive buyers resist.", 5, 4, "Now–2028", "H1, H3"),
    ("C3", "Enterprise adoption and customer value",
     "Measured time savings shrink as evaluation rigour rises (GDS 5.9% → DWP 4.3% → HMRC 2.7% of working week); DBT found no evidence of productivity improvement; no evaluation assessed value for money; only 26% of AI users see aligned leadership.",
     "D28, D29, D30, F105, F108, F116",
     "Buyers cannot yet prove ROI at renewal. Without measured value, wider rollouts stall at pilot stage and price rises invite pushback.", 4, 5, "Now–2027", "H1"),
    ("C4", "Data privacy and cybersecurity",
     "CSRB (2024) 'cascade of security failures'; EchoLeak zero-click prompt injection in M365 Copilot (CVSS 9.3, fixed); 46% of HMRC non-users cite security and privacy; GDS notes oversharing exposure; SFI at 99.97% phishing-resistant MFA.",
     "F097, F113, F111, F108, F098",
     "Agents that act across mail, files and systems widen the attack surface. A serious agent-driven breach would hit the trust that underpins Microsoft's enterprise position.", 5, 3, "Ongoing", "H1"),
    ("C5", "Responsible AI and regulatory risk",
     "Azure DMA gatekeeper (comply by ~Jun 2027); CMA proposed SMS incl. Copilot, final decision by 13 Feb 2027; AI Act high-risk duties Dec 2027/Aug 2028; RAI Standard re-engineered for agents; ISO 42001 certification.",
     "F079, F067, F068, F071, F072, F114",
     "Regulation now targets how Microsoft packages and distributes AI, not only how models behave. Remedies could constrain bundling, defaults and licensing across the UK and EU.", 4, 5, "2027–2028", "H3"),
    ("C6", "Dependence on strategic partnerships",
     "OpenAI = 7.3% of revenue; Microsoft gave up its right of first refusal on compute; OpenAI–AWS $138bn compute plus $50bn Amazon investment; AWS is exclusive third-party distributor of OpenAI Frontier; Microsoft's IP rights run to 2032; Anthropic is on all three clouds.",
     "D07, F016, F089, F090, F091, F083",
     "The partner that gave Microsoft its AI lead now has alternatives and a direct enterprise channel through AWS. Microsoft's rights are contractual and time-limited.", 4, 3, "2026–2032", "H2"),
    ("C7", "Long-term competitive sustainability",
     "Benchmark: Microsoft 3.40 vs Google 3.80 (equal weights); VRIO shows infrastructure, models and silicon at parity; Google owns a frontier model family and grows cloud ~2x Azure's rate.",
     "D17, D12, F096",
     "Microsoft's lead rests on the enterprise work graph. If that advantage is regulated open or matched by standalone agent platforms, its spending on parity assets earns parity returns.", 5, 2, "2028–2032", "H1, H2, H3"),
]
