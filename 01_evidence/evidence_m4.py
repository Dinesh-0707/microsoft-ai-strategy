"""Milestone 4: strategic options, evaluation criteria and scores, roadmap, KPI framework, risk register.

Everything here is my analysis [A] or a labelled assumption [S]. Evidence references point to the
fact register (F###), derived metrics (D###) and challenge register (C#). Imported by
build_evidence_workbook.py and checked by check_evidence_workbook.py.
"""

# ---------------------------------------------------------------------- options
# id, name, description
OPTIONS = [
    ("O0", "Bundle-led status quo (baseline)",
     "Keep monetising AI mainly through suite price rises and premium bundles (E3/E5 increases, E7), with Copilot as a per-seat add-on."),
    ("O1", "Infrastructure scale-first",
     "Maximise Azure AI capacity and act as a neutral host for every model provider; monetise mainly through consumption of compute."),
    ("O2", "Open, measured work platform",
     "Make the enterprise work graph (M365, Entra identity, Graph data, Purview, Agent 365) the governed system on which any model or agent runs. Build value measurement into the product and shift pricing towards consumption and outcomes."),
    ("O3", "Vertical outcome solutions",
     "Package industry agent suites (e.g. healthcare via Dragon Copilot, public sector, financial services) delivered with partners on shared-risk, outcome-linked contracts."),
    ("O4", "Model and silicon self-sufficiency",
     "Accelerate MAI models and Maia/Cobalt silicon to cut inference cost and reduce dependence on OpenAI and Anthropic."),
]

# ---------------------------------------------------------------------- criteria (weights sum to 1)
# id, name, weight, what it tests, evidence basis
CRITERIA = [
    ("K1", "Closes the value-measurement gap", 0.20, "Does it let customers prove AI value at renewal?", "C3; H1; F105, D28–D30"),
    ("K2", "Improves AI unit economics", 0.15, "Does it lower cost per unit of AI work or raise price per unit?", "C1; H2; F123, D26"),
    ("K3", "Regulatory resilience (monetises without bundling)", 0.20, "Does it still work under DMA/CMA remedies on bundling, defaults and licensing?", "C5; H3; F069, F079"),
    ("K4", "Builds on sustained advantages (VRIO fit)", 0.15, "Does it exploit the work graph, channel and GitHub rather than parity assets?", "Section 3.1 VRIO"),
    ("K5", "Revenue and value potential", 0.15, "Size of the AI revenue and customer value it could unlock", "D08; Scenario sheets"),
    ("K6", "Implementation feasibility", 0.10, "Complexity, time and capability needed (5 = easiest)", "Section 4.7"),
    ("K7", "Downside risk (5 = lowest)", 0.05, "Severity of what goes wrong if assumptions fail", "C1, C6"),
]

# ---------------------------------------------------------------------- scores 1–5 with rationale
# (option, criterion, score, rationale)
SCORES = [
    # O0 bundle-led status quo
    ("O0", "K1", 1, "Bundles hide AI value inside a suite price; does nothing for measurement."),
    ("O0", "K2", 2, "Price rises lift revenue per seat, but inference cost grows with usage that the bundle does not price."),
    ("O0", "K3", 1, "Directly in the CMA roadmap's sights (Copilot level playing field, security bundling)."),
    ("O0", "K4", 4, "Uses the installed base and channel fully."),
    ("O0", "K5", 3, "Near-term revenue is reliable; growth limited by ≈6.7% attach and buyer resistance to price rises."),
    ("O0", "K6", 5, "Already in place."),
    ("O0", "K7", 2, "Regulatory remedies or buyer pushback could unwind it abruptly."),
    # O1 infrastructure scale-first
    ("O1", "K1", 1, "Infrastructure says nothing about whether customers get value from work tools."),
    ("O1", "K2", 2, "Scale helps purchasing, but capacity is locked in ($329.1bn leases) while assets depreciate in 2–6 years."),
    ("O1", "K3", 3, "Neutral hosting fits DMA cloud obligations; regulated but not bundling-dependent."),
    ("O1", "K4", 2, "Azure is a parity asset (VRIO); AWS larger, Google faster."),
    ("O1", "K5", 4, "Large consumption market; demand currently exceeds supply."),
    ("O1", "K6", 3, "Capability exists; constrained by power, chips and capital."),
    ("O1", "K7", 2, "Highest exposure if AI demand or pricing softens."),
    # O2 open, measured work platform
    ("O2", "K1", 5, "Built-in, customer-verifiable measurement addresses the gap all four UK evaluations left open."),
    ("O2", "K2", 3, "Consumption and outcome pricing tie revenue to usage; model-neutral routing can lower cost per task."),
    ("O2", "K3", 4, "Opening the platform to third-party models and agents turns a likely remedy into a positioning choice."),
    ("O2", "K4", 5, "Exploits the one asset VRIO rates as sustained: the enterprise work graph."),
    ("O2", "K5", 4, "Raises attach across 450m+ seats and opens agent consumption revenue."),
    ("O2", "K6", 2, "Hard: product, pricing and partner-model changes at once; outcome pricing untested."),
    ("O2", "K7", 3, "Risk of cannibalising bundle revenue and helping rivals reach M365 data."),
    # O3 vertical outcome solutions
    ("O3", "K1", 4, "Narrow domains (clinical notes, case handling) have measurable outputs."),
    ("O3", "K2", 3, "Outcome contracts price value directly; delivery costs are higher."),
    ("O3", "K3", 4, "Sold on outcomes, not bundles."),
    ("O3", "K4", 3, "Uses channel and partners; industry depth uneven outside healthcare."),
    ("O3", "K5", 3, "Attractive margins but slower to scale than horizontal products."),
    ("O3", "K6", 2, "Requires industry expertise, partner delivery and regulatory approvals per sector."),
    ("O3", "K7", 3, "Losses are contained to individual verticals."),
    # O4 model and silicon self-sufficiency
    ("O4", "K1", 1, "Cheaper models do not tell customers what value they get."),
    ("O4", "K2", 5, "The most direct cost lever (Maia, MAI routing)."),
    ("O4", "K3", 3, "Neutral to bundling rules."),
    ("O4", "K4", 2, "Models and silicon are parity assets today."),
    ("O4", "K5", 2, "Protects margin rather than creating new revenue."),
    ("O4", "K6", 2, "Frontier model capability is unproven; silicon roadmaps are long."),
    ("O4", "K7", 2, "Quality regressions if routing outruns model capability; high R&D spend."),
]

# Alternative weight sets for sensitivity (each sums to 1)
WEIGHT_SETS = {
    "Base case": [c[2] for c in CRITERIA],
    "Equal weights": [1 / 7] * 7,
    "Financial lens": [0.10, 0.25, 0.10, 0.10, 0.30, 0.10, 0.05],
    "Regulatory lens": [0.15, 0.10, 0.35, 0.10, 0.10, 0.10, 0.10],
    "Execution lens": [0.15, 0.15, 0.15, 0.10, 0.10, 0.25, 0.10],
}
MC_SEED, MC_RUNS = 20261209, 10000

# ---------------------------------------------------------------------- roadmap
PERIODS = ["H1 2027", "H2 2027", "H1 2028", "H2 2028", "H1 2029", "H2 2029", "H1 2030", "H2 2030", "H1 2031", "H2 2031"]
# id, horizon, initiative, key actions, start idx, end idx, challenges addressed, KPI ids
ROADMAP = [
    ("R1", "Short term", "Copilot Value Assurance",
     "Build in-product measurement: randomised rollout cohorts, baselines and task-level outcome telemetry customers can audit; publish the method.", 0, 2, "C3, C2", "KP2, KP3"),
    ("R2", "Short term", "Open agent and model interoperability",
     "Admit third-party models and agents to Copilot and Agent 365 on equal terms, with published interfaces; meet Azure DMA obligations by ~Jun 2027 and engage the CMA on conduct requirements.", 0, 1, "C5, C7", "KP10, KP11"),
    ("R3", "Short term", "Secure-by-default agents",
     "Default agent identities, least-privilege tool permissions and action logging; oversharing remediation before Copilot rollout.", 0, 1, "C4, C3", "KP12, KP13"),
    ("R4", "Short term", "Restore AI disclosure",
     "Report paid Copilot attach and a measured-value metric each quarter.", 0, 0, "C2", "KP1, KP2"),
    ("R5", "Medium term", "Outcome-based pricing pilots",
     "Pilot outcome pricing in Dynamics 365 (cases resolved) and Security (incidents triaged); scale what holds margin.", 2, 5, "C2, C5", "KP4, KP5"),
    ("R6", "Medium term", "Vertical outcome suites with partners",
     "Healthcare (Dragon Copilot), public sector and financial services agent suites on shared-risk contracts.", 2, 6, "C3, C2", "KP4, KP3"),
    ("R7", "Medium term", "Cost-optimal inference routing",
     "Route Copilot work to the cheapest model meeting a quality bar (MAI on Maia where possible), with published quality guardrails.", 1, 5, "C1, C6", "KP6, KP7"),
    ("R8", "Medium term", "Capacity and energy discipline",
     "Gate lease commencements and new builds on utilisation and contracted demand; long-term clean power contracts.", 1, 7, "C1", "KP8, KP14"),
    ("R9", "Long term", "Neutral governed platform for enterprise agents",
     "Position the work graph as the identity, permission, audit and measurement layer for any vendor's agents, monetised by consumption and outcomes.", 4, 9, "C7, C5, C2", "KP1, KP10"),
    ("R10", "Long term", "Prepare for post-2030 model access",
     "Secure frontier capability before OpenAI research rights end (2030) and IP rights end (2032): own models, multiple suppliers.", 4, 9, "C6", "KP9"),
    ("R11", "Long term", "Align AI capacity with 2030 climate goal",
     "Tie capacity plans to carbon-free power availability and report AI-related emissions.", 3, 7, "C1", "KP14"),
]

# ---------------------------------------------------------------------- KPI framework
# id, KPI, definition, data source, owner function, baseline ref, baseline text, target logic [S], cadence, challenge
KPIS = [
    ("KP1", "Paid Copilot attach rate", "Paid M365 Copilot seats ÷ paid M365 commercial seats", "Company disclosure", "Microsoft 365 business", "D08", "≈6.7% (Q4 FY26, upper bound)", "Illustrative: 15% by FY28, 25% by FY30 [S]", "Quarterly", "C2"),
    ("KP2", "Value-assured customer share", "Share of Copilot customers with an active, auditable value baseline (R1)", "New product telemetry", "Customer success", "—", "Not measured today", "Illustrative: 50% of enterprise Copilot customers within 18 months [S]", "Quarterly", "C3"),
    ("KP3", "Measured time saving (randomised cohorts)", "Time saved as % of working time in randomised cohorts, not self-report", "Value Assurance telemetry", "Product research", "D30", "2.7% (HMRC randomised, adjusted)", "Track; target is credibility, not a fixed number [S]", "Semi-annual", "C3"),
    ("KP4", "Outcome-priced share of AI revenue", "AI revenue from consumption or outcome contracts ÷ total AI revenue", "Finance", "CFO office", "F039", "Usage-billing customers +75% QoQ (no revenue split disclosed)", "Illustrative: rising share each year [S]", "Quarterly", "C2"),
    ("KP5", "Copilot net revenue retention", "Year-on-year Copilot revenue from the same customer cohort", "Finance", "CFO office", "—", "Not disclosed", "Illustrative: >110% [S]", "Quarterly", "C2"),
    ("KP6", "Microsoft Cloud gross margin", "As reported", "Company disclosure", "CFO office", "F123", "66% (FY26)", "Illustrative: stabilise at or above 66% [S]", "Quarterly", "C1"),
    ("KP7", "Inference cost per Copilot task", "Fully loaded serving cost per completed task; share served by MAI/Maia", "Internal telemetry", "Microsoft AI / Azure", "—", "Not disclosed", "Illustrative: falling year on year [S]", "Monthly", "C1"),
    ("KP8", "Capex intensity", "Capex incl. finance leases ÷ revenue", "Company disclosure", "CFO office", "D14", "49% (Q1 FY27)", "Illustrative: declining as utilisation rises [S]", "Quarterly", "C1"),
    ("KP9", "Partner concentration", "Revenue from OpenAI ÷ total revenue; share of Copilot tokens from any one model supplier", "Company disclosure / telemetry", "Corporate strategy", "D07", "7.3% (FY26)", "Illustrative: no single supplier >50% of Copilot tokens by 2030 [S]", "Annual", "C6"),
    ("KP10", "Third-party agents and models live", "Count of third-party agents/models available in Copilot and Agent 365 on equal terms", "Product catalogue", "Platform team", "—", "Not disclosed", "Illustrative: growing; parity of access verified [S]", "Quarterly", "C5"),
    ("KP11", "Regulatory milestones met", "DMA Azure obligations and CMA conduct requirements delivered on time", "Compliance office", "Legal / CELA", "F079", "Azure designated 8 Dec 2026; comply by ~Jun 2027", "100% on time [S]", "Monthly", "C5"),
    ("KP12", "Critical AI security vulnerabilities", "Count of critical (CVSS ≥9) vulnerabilities in Copilot/agents; time to remediate", "MSRC", "Security (SFI)", "F113", "EchoLeak CVSS 9.3 (2025)", "Illustrative: zero exploited in the wild [S]", "Monthly", "C4"),
    ("KP13", "Security as an adoption barrier", "Share of non-adopting users citing security/privacy (customer surveys)", "Customer research", "Customer success", "F111", "46% (HMRC non-users)", "Illustrative: halve within 2 years [S]", "Annual", "C4"),
    ("KP14", "Emissions trajectory", "Total emissions vs 2020 baseline and 2030 carbon-negative goal", "Sustainability report", "Sustainability office", "F124", "+25% YoY (FY25)", "On the published 2030 pathway [S]", "Annual", "C1"),
]

# ---------------------------------------------------------------------- risk register (risks of the recommended strategy)
# id, risk, cause, likelihood 1–5, impact 1–5, early-warning indicator, mitigation, owner
RISKS = [
    ("RK1", "Bundle revenue cannibalised", "Opening the platform and outcome pricing reduce what customers pay for suites", 3, 4, "Suite ARPU growth slows faster than outcome revenue grows", "Phase changes by segment; keep bundles optional; price outcome contracts with floors", "CFO office"),
    ("RK2", "Measurement shows low value", "Value Assurance confirms small gains for some workloads", 3, 4, "Randomised cohorts below customer expectations", "Target measurement at high-value tasks first; use results to redesign products, not hide them", "Product research"),
    ("RK3", "Rivals gain access to the work graph", "Equal-terms interoperability lets Google or labs' agents use M365 data", 4, 3, "Share of agent actions by third parties rises without consumption revenue", "Charge platform consumption for all agents (own and third-party); compete on governance", "Platform team"),
    ("RK4", "Outcome pricing destabilises revenue", "Outcome definitions disputed; revenue less predictable", 3, 3, "Contract disputes; forecast variance", "Hybrid contracts (base + outcome); standard outcome definitions per vertical", "Commercial"),
    ("RK5", "Regulatory remedies go further than planned", "CMA/DMA impose unbundling or licensing changes beyond voluntary steps", 3, 4, "CMA final decision (Feb 2027); DMA fitness report (May 2027)", "Move first on interoperability; build options that work unbundled", "Legal / CELA"),
    ("RK6", "Agent security incident", "Prompt injection or permission misuse at scale", 3, 5, "Critical vulnerabilities; abnormal agent actions", "Secure-by-default agents (R3); red teaming; kill switches", "Security (SFI)"),
    ("RK7", "Routing degrades quality", "Cheaper models used where quality falls short", 3, 3, "User satisfaction and task-completion drop by route", "Published quality bar; automatic fallback to frontier models", "Microsoft AI"),
    ("RK8", "Capacity overbuild", "Demand or prices soften while lease commitments start", 2, 5, "Utilisation below plan; falling price per token", "Gate commencements on utilisation (R8); sell surplus as neutral capacity", "Azure / CFO office"),
    ("RK9", "OpenAI relationship weakens further", "OpenAI shifts more enterprise distribution to AWS", 3, 3, "OpenAI revenue share falls; AWS distribution wins", "Multi-supplier model strategy (R7, R10); own models", "Corporate strategy"),
]

# ---------------------------------------------------------------------- scenario assumptions [S]
FACTS_M4 = [
    ("F127", "Assumption", "Fully loaded cost of a knowledge worker's hour (US$)", "—", 50, "$/hour", "S", "S63", "Assumption", "Illustrative; varies widely by role and country."),
    ("F128", "Assumption", "Working weeks per year", "—", 46, "weeks", "S", "S63", "Assumption", "Net of leave and holidays."),
]


def monte_carlo(runs=MC_RUNS, seed=MC_SEED):
    """Share of random weight sets (uniform on the simplex) under which each option ranks first, and mean rank."""
    import random
    rng = random.Random(seed)
    score = {(o, k): s for o, k, s, _ in SCORES}
    opts, crits = [o[0] for o in OPTIONS], [c[0] for c in CRITERIA]
    first = dict.fromkeys(opts, 0)
    rank_sum = dict.fromkeys(opts, 0)
    for _ in range(runs):
        g = [rng.gammavariate(1, 1) for _ in crits]
        w = [x / sum(g) for x in g]
        tot = {o: sum(wi * score[(o, k)] for wi, k in zip(w, crits)) for o in opts}
        order = sorted(opts, key=lambda o: -tot[o])
        first[order[0]] += 1
        for r, o in enumerate(order, 1):
            rank_sum[o] += r
    return {o: (first[o] / runs, rank_sum[o] / runs) for o in opts}
