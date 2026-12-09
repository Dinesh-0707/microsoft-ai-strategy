"""Milestone 2 additions to the evidence base: sources, facts and the competitor benchmarking matrix.

Imported by build_evidence_workbook.py. Same conventions as M1: every fact names a logged
source and a verification status; every benchmark row separates the verified fact/metric
(with Fact IDs) from my assessment and score.
"""
V, VS, ANON, NV = "Verified – primary", "Verified – secondary", "Single anonymous source", "Not verified"

SOURCES_M2 = [
    ("S34", "DMA gatekeepers portal", "European Commission", "Primary – regulator", "Accessed 2026-12-09", "https://digital-markets-act.ec.europa.eu/gatekeepers_en", "Microsoft CPS list."),
    ("S35", "Commission designates Amazon's and Microsoft's cloud services under the DMA", "European Commission", "Primary – regulator", "2026-12-08", "https://digital-markets-act.ec.europa.eu/commission-designates-amazons-and-microsofts-cloud-services-under-digital-markets-act-2026-12-08_en", "News article read; full press release (IP/26/2704) not rendered."),
    ("S36", "Preliminary position: Amazon's and Microsoft's cloud services should be designated", "European Commission", "Primary – regulator", "2026-06-25", "https://digital-markets-act.ec.europa.eu/commission-reaches-preliminary-position-amazons-and-microsofts-market-leading-cloud-services-should-2026-06-25_en", "Lede read."),
    ("S37", "Commission launches market investigations on cloud computing services under the DMA", "European Commission", "Primary – regulator", "2025-11-18", "https://digital-markets-act.ec.europa.eu/commission-launches-market-investigations-cloud-computing-services-under-digital-markets-act-2025-11-18_en", "Lede read."),
    ("S38", "Microsoft, NVIDIA and Anthropic announce strategic partnerships", "Microsoft Official Blog", "Primary – company", "2025-11-18", "https://blogs.microsoft.com/blog/2025/11/18/microsoft-nvidia-and-anthropic-announce-strategic-partnerships/", "Full text."),
    ("S39", "Anthropic and Amazon expand collaboration for up to 5 gigawatts of new compute", "Anthropic", "Primary – company", "2026-04-20", "https://www.anthropic.com/news/anthropic-amazon-compute", "Full text."),
    ("S40", "Expanding our use of Google Cloud TPUs and Services", "Anthropic", "Primary – company", "2025-10-23", "https://www.anthropic.com/news/expanding-our-use-of-google-cloud-tpus-and-services", "Full text."),
    ("S41", "Maia 200: the AI accelerator built for inference", "Microsoft Official Blog", "Primary – company", "2026-01-26", "https://blogs.microsoft.com/blog/2026/01/26/maia-200-the-ai-accelerator-built-for-inference/", "Full text; performance comparisons are vendor claims."),
    ("S42", "Deep dive into Azure Maia 300 architecture", "Microsoft Azure Blog", "Primary – company", "2026-10-12", "https://azure.microsoft.com/en-us/blog/deep-dive-into-azure-maia-300-architecture/", "Full text."),
    ("S43", "Azure Cobalt 200 VMs now available", "Microsoft Azure Blog", "Primary – company", "2026-11-17", "https://azure.microsoft.com/en-us/blog/azure-cobalt-200-vms-now-available-proven-on-real-workloads-and-built-for-the-agentic-era/", "Full text."),
    ("S44", "AWS and OpenAI announce multi-year strategic partnership", "OpenAI", "Primary – company", "2025-11-03", "https://openai.com/index/aws-and-openai-partnership/", "Full text."),
    ("S45", "OpenAI and Amazon announce strategic partnership", "Amazon", "Primary – company", "2026-02-27", "https://www.aboutamazon.com/news/aws/amazon-open-ai-strategic-partnership-investment", "Full text."),
    ("S46", "SFI progress report, July 2026", "Microsoft", "Primary – company", "2026-07", "https://www.microsoft.com/en-us/trust-center/security/secure-future-initiative/sfi-progress-report-july-2026", "Web page read; PDF not parsed (engineer count not found)."),
    ("S47", "CSRB Review of the Summer 2023 Microsoft Exchange Online Intrusion", "US Cyber Safety Review Board (CISA/DHS)", "Primary – government", "2024-03-20 (released 2024-04-02)", "https://www.cisa.gov/resources-tools/resources/CSRB-Review-Summer-2023-MEO-Intrusion", "Report landing page (old PDF link returns 404). DHS release: https://www.dhs.gov/news/2024/04/02/cyber-safety-review-board-releases-report-microsoft-online-exchange-incident-summer. Findings from release text via search extract; full report not read."),
    ("S48", "Energy and AI — executive summary", "International Energy Agency", "Independent research (intergovernmental)", "2025-04", "https://www.iea.org/reports/energy-and-ai/executive-summary", "Site refuses automated fetch (403); figures from iea.org search extracts."),
    ("S49", "Key questions on energy and AI — executive summary", "International Energy Agency", "Independent research (intergovernmental)", "2026", "https://iea.org/reports/key-questions-on-energy-and-ai/executive-summary", "Updated projections; from iea.org search extract."),
    ("S50", "Environmental Sustainability Report 2026 (web summary)", "Microsoft", "Primary – company", "2026", "https://www.microsoft.com/en-us/corporate-responsibility/sustainability/report", "Landing page read; full PDF >10 MB not read (emissions vs 2020 baseline not yet verified)."),
    ("S51", "Alphabet Form 10-Q, quarter ended 30 Sep 2026", "Alphabet / SEC EDGAR", "Primary – competitor filing", "2026-10-29", "https://www.sec.gov/Archives/edgar/data/1652044/000165204426000084/goog-20260930.htm", "Revenue note read via summary only."),
    ("S52", "Amazon Form 10-Q, quarter ended 30 Sep 2026", "Amazon / SEC EDGAR", "Primary – competitor filing", "2026-10-30", "https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm", "Unearned revenue note read via summary only."),
    ("S53", "Commission hosted stakeholder roundtable on cloud computing services under the DMA", "European Commission", "Primary – regulator", "2026-07-01", "https://digital-markets-act.ec.europa.eu/commission-hosted-stakeholder-roundtable-cloud-computing-services-under-digital-markets-act-2026-07-01_en", "Fitness-investigation timetable."),
]

FACTS_M2 = [
    # Regulation (EU DMA)
    ("F078", "Regulation", "Microsoft designated DMA gatekeeper for Windows PC OS and LinkedIn", "2023-09-06", None, "date", "F", "S34", V, "Six gatekeepers designated that day; Azure was not on the list before Dec 2026."),
    ("F079", "Regulation", "Commission designates Microsoft (Azure) and Amazon (AWS) as DMA gatekeepers for cloud computing; six months to comply", "2026-12-08", None, "date", "F", "S35", V, "Qualitative route (Art. 17): size, lock-in and switching costs. Compliance due ~June 2027 (my arithmetic)."),
    ("F080", "Regulation", "Commission's preliminary view that AWS and Azure should be designated", "2026-06-25", None, "date", "F", "S36", V, ""),
    ("F081", "Regulation", "DMA market investigations into AWS and Azure opened, plus a third on whether DMA obligations fit cloud", "2025-11-18", None, "date", "F", "S37", V, ""),
    ("F082", "Regulation", "DMA cloud fitness investigation report due 'within 18 months … (May 2027)'", "2027-05", None, "date", "F", "S53", V, "Could add new cloud obligations."),
    # Model suppliers and compute
    ("F083", "Models", "Anthropic committed to purchase Azure compute capacity", "2025-11-18", 30, "$bn", "F", "S38", V, "Plus up to 1 GW additional; Claude models in Foundry and across the Copilot family."),
    ("F084", "Models", "Microsoft commitment to invest in Anthropic ('up to')", "2025-11-18", 5, "$bn", "F", "S38", V, "NVIDIA up to $10bn."),
    ("F085", "Models", "Amazon investment in Anthropic: $8bn previously plus $5bn in Apr 2026 (up to $20bn more possible)", "2026-04-20", 13, "$bn", "F", "S39", V, "13 = 8 + 5 committed to date; my sum."),
    ("F086", "Models", "Anthropic commits 'more than $100 billion over the next ten years to AWS technologies'", "2026-04-20", 100, "$bn (floor)", "F", "S39", V, "AWS named 'primary training and cloud provider'; >1m Trainium2 chips in use."),
    ("F087", "Models", "Customers running Claude on Amazon Bedrock ('over')", "2026-04-20", 100000, "customers", "F", "S39", V, ""),
    ("F088", "Models", "Anthropic to use up to one million Google TPUs; >1 GW online in 2026", "2025-10-23", None, "text", "F", "S40", V, "'Tens of billions of dollars'."),
    ("F089", "Models", "OpenAI–AWS compute agreement", "2025-11-03", 38, "$bn", "F", "S44", V, "Seven years; NVIDIA GB200/GB300 on EC2."),
    ("F090", "Models", "OpenAI–AWS agreement expanded 'by $100 billion over 8 years'; ~2 GW Trainium", "2026-02-27", 100, "$bn", "F", "S45", V, "AWS 'exclusive third-party cloud distribution provider for OpenAI Frontier'."),
    ("F091", "Models", "Amazon to invest in OpenAI ($15bn initial, then $35bn)", "2026-02-27", 50, "$bn", "F", "S45", V, ""),
    ("F092", "Silicon", "Maia 200 inference accelerator in production; serves GPT-5.2 for Foundry and M365 Copilot", "2026-01-26", None, "text", "F", "S41", V, "Performance comparisons with Trainium/TPU are Microsoft claims."),
    ("F093", "Silicon", "Maia 300 (third generation) announced", "2026-10-12", None, "text", "F", "S42", V, ""),
    ("F094", "Silicon", "Cobalt 200 Arm CPU VMs generally available ('up to 50% better performance than Cobalt 100')", "2026-11-17", None, "text", "F", "S43", V, ""),
    ("F095", "Competitors", "Google first-party model APIs process 'nearly 32 billion tokens per minute', >4x YoY", "Q3 2026", 32, "bn tokens/min", "F", "S19", V, ""),
    ("F096", "Competitors", "'Gemini 4 Argon and Carbon are now leading at the frontier'", "Q3 2026", None, "text", "F", "S19", V, "Company claim, not independent benchmark."),
    # Security and governance
    ("F097", "Security", "CSRB: Microsoft intrusion resulted from a 'cascade of security failures'; culture that deprioritised security", "2024-04-02", None, "text", "F", "S47", VS, "Government finding; taken from DHS release via search extract. Read PDF before quoting at length."),
    ("F098", "Security", "SFI fourth progress report: phishing-resistant MFA covers 99.97% of users and devices", "2026-07", 0.9997, "%", "F", "S46", V, "3 of 18 objectives at target state, 3 nearing, 12 'significant progress'."),
    # Energy
    ("F099", "Energy", "Data-centre electricity use (~1.5% of global electricity)", "2024", 415, "TWh", "X", "S48", VS, "IEA; from iea.org extract."),
    ("F100", "Energy", "Data-centre electricity use, IEA Base Case projection", "2030", 945, "TWh", "X", "S48", VS, "AI-optimised data-centre demand to more than quadruple."),
    ("F101", "Energy", "IEA update: 485 TWh in 2025 rising to ~950 TWh in 2030 (~3% of global demand)", "2025→2030", 950, "TWh", "X", "S49", VS, ""),
    ("F102", "Energy", "Microsoft PPA with Constellation supports restart of Crane Clean Energy Center (ex-Three Mile Island 1)", "2026", None, "text", "F", "S50", V, "Plus 250 MW solar and 335 MW wind PPAs named."),
    # Backlogs (10-Q, summary-level)
    ("F103", "Competitors", "Google Cloud share of Alphabet remaining performance obligations", "30 Sep 2026", 560.8, "$bn", "F", "S51", VS, "10-Q revenue note read via summary; total RPO $567.7bn."),
    ("F104", "Competitors", "Amazon commitments not yet recognised, primarily AWS (6.1-year weighted life)", "30 Sep 2026", 578, "$bn", "F", "S52", VS, "10-Q note read via summary. Longer duration than Microsoft's 2.3 years: not like-for-like."),
]

# ---------------------------------------------------------------------- benchmarking matrix
# Score = strength of competitive position on the dimension, 1 (weak) – 5 (strong).
# For 'Regulatory & ecosystem risk' a HIGH score means LOW risk.
RUBRIC = [
    ("Enterprise productivity distribution", "Ability to put AI in front of knowledge workers inside daily workflow: installed base, identity and data hooks, paid AI attach.", "5 = dominant installed base with paid AI attach; 3 = strong reach but challenger in enterprise suites; 1 = no direct channel to end users."),
    ("Cloud & AI infrastructure", "Scale, growth, profitability and control of compute (including custom silicon) and contracted demand.", "5 = largest/most profitable with proven custom silicon; 3 = scaled but trailing on one of scale, margin or silicon; 1 = sub-scale."),
    ("Foundation model strategy", "Access to frontier models (own or partner), control over that access, and model cost position.", "5 = owns frontier models and serves them at scale; 3 = strong partner access but limited own capability or control; 1 = dependent on others without preferential rights."),
    ("Enterprise governance & security", "Credibility of security posture and AI governance with enterprise and public-sector buyers.", "5 = clean public record plus deep governance tooling; 3 = strong tooling with material public lapses; 1 = weak tooling and record."),
    ("Regulatory & ecosystem risk", "Exposure of the AI business model to competition regulation and to partner/supplier dependence (inverse scale).", "5 = low exposure; 3 = material but contained; 1 = core AI go-to-market directly targeted."),
]

# dimension, company, verified fact / metric, fact ids, assessment, score, confidence
BENCHMARK = [
    ("Enterprise productivity distribution", "Microsoft",
     "450m+ paid M365 commercial seats; 30m+ paid Copilot seats (≈6.7%); E7 'millions of seats'; GitHub Copilot 50m users.",
     "F037, F036, D08, F043, F041",
     "Unmatched installed base with identity (Entra) and work-data hooks. The constraint is depth of monetisation, not reach: >93% of paid seats carry no Copilot licence.", 5, "High"),
    ("Enterprise productivity distribution", "Google",
     "Gemini app 1bn users; Gemini Enterprise sold standalone (no suite prerequisite). Workspace paying-customer count not verified.",
     "F063",
     "Strong consumer reach and a lower-friction standalone agent offer, but a challenger in large-enterprise suites. Threat is to new AI budgets rather than to M365 renewals.", 3, "Medium"),
    ("Enterprise productivity distribution", "AWS",
     "No productivity suite. 100,000+ customers run Claude on Bedrock; AWS is OpenAI Frontier's exclusive third-party cloud distributor.",
     "F087, F090",
     "Reaches developers and IT buyers, not knowledge workers. Relies on partners (Anthropic, OpenAI) for the application layer.", 2, "High"),

    ("Cloud & AI infrastructure", "Microsoft",
     "Azure $33.2bn, +48.2% (Jul–Sep 2026); CY2026 capex ~$170bn; RPO $677bn (2.3-year duration); Maia 200 in production, Maia 300 announced; Cobalt 200 GA.",
     "F022, D12, F030, F028, F092, F093, F094",
     "Fastest-growing of the two scaled clouds and capacity-constrained. Custom silicon is now in production but less proven at external scale than TPU or Trainium.", 4, "High"),
    ("Cloud & AI infrastructure", "AWS",
     "AWS $46.0bn, +39.3%, 38.7% operating margin; Amazon 2026 capex ~$220bn; ~$578bn commitments (6.1-year life); Anthropic runs >1m Trainium2 chips.",
     "F054, D15, D16, F058, F104, F086",
     "Largest and most profitable, re-accelerating, with custom silicon proven by the leading independent lab.", 5, "High"),
    ("Cloud & AI infrastructure", "Google",
     "Google Cloud $30.7bn, +102.6%, 36.2% operating margin; Alphabet Q3 capex $51.4bn; Google Cloud RPO $560.8bn; Anthropic up to 1m TPUs.",
     "F059, D17, D18, F062, F103, F088",
     "Smallest of the three but growing twice as fast as Azure, with the most mature in-house accelerator line. Includes Workspace, so not like-for-like.", 4, "Medium"),

    ("Foundation model strategy", "Microsoft",
     "~27% of OpenAI; OpenAI IP rights to 2032 and Azure API exclusivity until AGI; OpenAI $250bn Azure commitment; Anthropic $30bn Azure commitment and up to $5bn investment; seven MAI models (Ignite 2026).",
     "F015, F016, F083, F084, F052",
     "Broadest portfolio (OpenAI + Anthropic + MAI), but exclusivity is eroding (right of first refusal gone; OpenAI now on AWS) and own frontier capability is unproven.", 3, "Medium"),
    ("Foundation model strategy", "AWS",
     "Anthropic: $13bn invested, >$100bn AWS commitment over 10 years; OpenAI: $38bn + $100bn compute and $50bn Amazon investment; own Nova models (details thin).",
     "F085, F086, F089, F090, F091",
     "Has secured both leading independent labs as anchor tenants, which neutralises Microsoft's former OpenAI exclusivity at the infrastructure layer. Own models are not a differentiator.", 3, "Medium"),
    ("Foundation model strategy", "Google",
     "Own Gemini frontier family (company claim of frontier lead); first-party APIs ~32bn tokens/min, >4x YoY; also supplies TPUs to Anthropic.",
     "F096, F095, F088",
     "Only one of the three that owns a frontier model family end to end (research, silicon, serving), which gives it the best model cost and control position.", 5, "Medium"),

    ("Enterprise governance & security", "Microsoft",
     "CSRB (2024): 'cascade of security failures'; SFI July 2026: 99.97% phishing-resistant MFA coverage; Security Copilot added to E5; third Responsible AI Transparency Report; GPAI Code signatory.",
     "F097, F098, F051, S16, F074",
     "Deepest security and compliance portfolio in enterprise software, and the most scrutinised security record. Trust is both moat and vulnerability.", 3, "Medium"),
    ("Enterprise governance & security", "AWS",
     "No comparable government incident review found in this research; governance evidence collected is limited.",
     "—",
     "No verified lapse of comparable scale, but tooling and governance metrics were not verified either. Not scored above Microsoft without evidence; provisional.", 3, "Low"),
    ("Enterprise governance & security", "Google",
     "No comparable government incident review found in this research; governance evidence collected is limited.",
     "—",
     "As for AWS: provisional pending evidence. Likely a smaller enterprise compliance footprint than Microsoft in regulated sectors (assessment, not verified).", 3, "Low"),

    ("Regulatory & ecosystem risk", "Microsoft",
     "DMA gatekeeper for Windows and LinkedIn (2023) and now Azure (8 Dec 2026, comply by ~Jun 2027); CMA proposed SMS across 5 areas incl. Copilot, with roadmap on Copilot level playing field and security bundling; OpenAI = 7.3% of revenue and multi-sourcing compute.",
     "F078, F079, F067, F069, D07, F090",
     "Most exposed of the three: regulators in the UK and EU are targeting the exact bundle (suite + identity + security + cloud licensing) that carries Microsoft's AI distribution, while its key model partner diversifies.", 2, "High"),
    ("Regulatory & ecosystem risk", "AWS",
     "DMA cloud gatekeeper (8 Dec 2026); CMA accepted voluntary steps and opened no SMS case on AWS.",
     "F079, F065",
     "Cloud now regulated in the EU, but no productivity bundle under review and two diversified model partners.", 3, "Medium"),
    ("Regulatory & ecosystem risk", "Google",
     "Google Cloud not designated in the DMA cloud decisions; Alphabet's DMA exposure sits in other services.",
     "F079",
     "Enterprise AI business relatively less exposed; Alphabet-level regulatory risk is concentrated outside cloud (not analysed here).", 4, "Medium"),
]

COMPANIES = ["Microsoft", "AWS", "Google"]
