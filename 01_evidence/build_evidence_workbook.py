"""Build the Milestone 1 evidence workbook (source log, fact register, derived metrics, corrections).

Every number in Fact_Register is typed in from the cited source. Every number in
Derived_Metrics is an Excel formula over Fact_Register, so the workbook recalculates
if a fact is corrected. Run check_evidence_workbook.py after recalculation.
"""
from pathlib import Path

from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

OUT = Path(__file__).with_name("Microsoft_AI_Strategy_Evidence.xlsx")
ACCESSED = "2026-12-09"

# --------------------------------------------------------------------------- sources
# id, title, publisher, type, publication date, url, notes on what was read
SOURCES = [
    ("S01", "Annual Report 2026", "Microsoft", "Primary – company", "FY2026 (2026)", "https://www.microsoft.com/investor/reports/ar26/", "Shareholder letter, MD&A highlights, notes. Part of MD&A read via summary only (flagged per fact)."),
    ("S02", "Form 10-K, fiscal year ended 30 Jun 2026", "Microsoft / SEC EDGAR", "Primary – filing", "2026-07-29", "https://www.sec.gov/Archives/edgar/data/789019/000119312526323660/msft-20260630.htm", "Item 1 and part of Item 1A read verbatim."),
    ("S03", "Form 10-K, fiscal year ended 30 Jun 2025", "Microsoft / SEC EDGAR", "Primary – filing", "2025-07-30", "https://www.sec.gov/Archives/edgar/data/789019/000095017025100235/msft-20250630.htm", "Item 1 Human Capital read verbatim."),
    ("S04", "FY26 Q4 earnings press release", "Microsoft", "Primary – company", "2026-07-29", "https://www.microsoft.com/en-us/investor/earnings/FY-2026-Q4/press-release-webcast", "Full text and financial statements."),
    ("S05", "FY26 Q3 earnings press release", "Microsoft", "Primary – company", "2026-04-29", "https://www.microsoft.com/en-us/investor/earnings/FY-2026-Q3/press-release-webcast", "Full text."),
    ("S06", "FY26 Q2 earnings call transcript", "Microsoft", "Primary – company", "2026-01-28", "https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q2", "Prepared remarks verbatim."),
    ("S07", "FY26 Q3 earnings call transcript", "Microsoft", "Primary – company", "2026-04-29", "https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q3", "Prepared remarks verbatim."),
    ("S08", "FY26 Q4 earnings call transcript", "Microsoft", "Primary – company", "2026-07-29", "https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4", "Prepared remarks verbatim."),
    ("S09", "FY27 Q1 earnings press release", "Microsoft", "Primary – company", "2026-10-28", "https://www.microsoft.com/en-us/investor/earnings/FY-2027-Q1/press-release-webcast", "Full text and financial statements. New segments from Sept 2026."),
    ("S10", "FY27 Q1 earnings call transcript", "Microsoft", "Primary – company", "2026-10-28", "https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1", "Prepared remarks and Q&A."),
    ("S11", "FY27 Q1 investor metrics", "Microsoft", "Primary – company", "2026-10-28", "https://www.microsoft.com/en-us/investor/earnings/fy-2027-q1/metrics", "Metrics table."),
    ("S12", "The next chapter of the Microsoft–OpenAI partnership", "Microsoft Official Blog", "Primary – company", "2025-10-28", "https://blogs.microsoft.com/blog/2025/10/28/the-next-chapter-of-the-microsoft-openai-partnership/", "Full text."),
    ("S13", "Advancing Microsoft 365: new capabilities and pricing update", "Microsoft 365 Blog", "Primary – company", "2025-12-04 (updated 2026-03-18)", "https://www.microsoft.com/en-us/microsoft-365/blog/2025/12/04/advancing-microsoft-365-new-capabilities-and-pricing-update", "Text read; price table is an image and could not be read."),
    ("S14", "Microsoft 365 Copilot pricing page", "Microsoft", "Primary – company", f"Undated (accessed {ACCESSED})", "https://www.microsoft.com/en-us/microsoft-365-copilot/pricing", "Live page; prices can change."),
    ("S15", "Seven new world-class models at scalable price-performance (Ignite 2026)", "Microsoft AI", "Primary – company", "2026-11-17", "https://microsoft.ai/news/microsoft-ignite-2026/", "Full text."),
    ("S16", "Responsible AI Transparency Report 2026", "Microsoft", "Primary – company", "2026-09-01", "https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/Responsible-AI-Transparency-Report-2026.pdf", "Listed; to be read in M3 (governance section)."),
    ("S17", "Responsible AI in 2026: how we are adapting for what's ahead", "Microsoft On the Issues", "Primary – company", "2026-09-01", "https://blogs.microsoft.com/on-the-issues/2026/09/01/responsible-ai-in-2026-how-we-are-adapting-for-whats-ahead/", "Listed; to be read in M3."),
    ("S18", "Amazon Q3 2026 results (8-K Exhibit 99.1)", "Amazon / SEC EDGAR", "Primary – competitor filing", "2026-10-29", "https://www.sec.gov/Archives/edgar/data/1018724/000101872426000038/amzn-20260930xex991.htm", "Full release."),
    ("S19", "Alphabet Q3 2026 results (8-K Exhibit 99.1)", "Alphabet / SEC EDGAR", "Primary – competitor filing", "2026-10-28", "https://www.sec.gov/Archives/edgar/data/1652044/000165204426000080/googexhibit991q32026.htm", "Full release."),
    ("S20", "Microsoft's business software ecosystem (SMS investigation case page)", "UK CMA", "Primary – regulator", "2026-05-14 (updated 2026-12-02)", "https://www.gov.uk/cma-cases/microsofts-business-software-ecosystem", "Case timetable."),
    ("S21", "CMA takes first steps to ensure choice in business software", "UK CMA", "Primary – regulator", "2026-10-16", "https://www.gov.uk/government/news/cma-takes-first-steps-to-ensure-choice-in-business-software", "Proposed designation and roadmap areas. Roadmap PDF itself not readable."),
    ("S22", "CMA announces package of actions on business software and cloud services", "UK CMA", "Primary – regulator", "2026-03-31", "https://www.gov.uk/government/news/cma-announces-package-of-actions-on-business-software-and-cloud-services", "Full text."),
    ("S23", "Cloud services market investigation (case page)", "UK CMA", "Primary – regulator", "2025-07-31 (final decision)", "https://www.gov.uk/cma-cases/cloud-services-market-investigation", "Timetable and recommendation."),
    ("S24", "AI Omnibus enters into force", "European Commission", "Primary – regulator", "2026-07-27", "https://digital-strategy.ec.europa.eu/en/news/ai-omnibus-enters-force", "Application dates. EUR-Lex text not readable; regulation number not confirmed."),
    ("S25", "AI Act – regulatory framework for AI", "European Commission", "Primary – regulator", "Updated 2026-11-27", "https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai", "GPAI and enforcement dates."),
    ("S26", "Contents of the General-Purpose AI Code of Practice (signatories)", "European Commission", "Primary – regulator", "Updated 2026-12-07", "https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai", "Signatory list."),
    ("S27", "Microsoft to increase Office suite prices across the board starting July 2026", "Directions on Microsoft", "Independent analyst", "2025-12-04 (updated 2026-02-25)", "https://www.directionsonmicrosoft.com/microsoft-to-increase-office-suite-prices-across-the-board-starting-july-2026/", "Used for list prices the Microsoft blog shows only as an image."),
    ("S28", "Microsoft 365 boosts prices in 2026 … to pay for more AI and security", "The Register", "Press", "2025-12-05", "https://www.theregister.com/2025/12/05/microsoft_365_prices_up_2026", "Business-plan list prices."),
    ("S29", "Microsoft replaces OpenAI, Anthropic with own AI in some apps", "Bloomberg (via Bloomberg Law)", "Press", "2026-07-07", "https://news.bloomberglaw.com/tech-and-telecom-law/microsoft-replaces-openai-anthropic-with-own-ai-in-some-apps", "Paywalled; lead only. Single anonymous source."),
    ("S30", "Microsoft moving to internally developed AI models in Office apps", "Campus Technology", "Press", "2026-07-14", "https://campustechnology.com/articles/2026/07/14/microsoft-moving-to-internally-developed-ai-models-in-office-apps.aspx", "Relays S29; Microsoft declined to comment."),
    ("S31", "The state of AI in 2026: On the road to ROI", "McKinsey & Company", "Independent research", "2026", "https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai", "NOT READ (site timed out). Not citable until read."),
    ("S32", "The ROI of Gen AI and Agents 2026", "Omdia for Snowflake", "Independent research (vendor-sponsored)", "2026", "https://www.snowflake.com/en/lp/radical-roi-generative-ai/", "NOT READ (search snippet only). Not citable until read."),
    ("S33", "Business software and cloud services (publication page)", "UK CMA", "Primary – regulator", "2026-03-31 (updated 2026-11-19)", "https://www.gov.uk/government/publications/business-software-and-cloud-services", "Dated updates and call for evidence."),
]

# --------------------------------------------------------------------------- facts
# id, topic, claim, period, value, unit, label, source, status, note
V, VS, ANON, NV = "Verified – primary", "Verified – secondary", "Single anonymous source", "Not verified"
FACTS = [
    # Microsoft financials
    ("F001", "MSFT financials", "Revenue", "FY26", 331.839, "$bn", "F", "S04", V, "Release: 'Revenue was $331.8 billion and increased 18%'."),
    ("F002", "MSFT financials", "Revenue", "FY25", 281.724, "$bn", "F", "S04", V, "Prior-year column of FY26 Q4 release."),
    ("F003", "MSFT financials", "Operating income", "FY26", 155.237, "$bn", "F", "S04", V, "+21%."),
    ("F004", "MSFT financials", "Net income (GAAP)", "FY26", 133.749, "$bn", "F", "S04", V, "+31%; includes $4.96bn net OpenAI gain (non-GAAP excludes it)."),
    ("F005", "MSFT financials", "Gross margin ($)", "FY26", 225.465, "$bn", "F", "S04", V, "Income statement."),
    ("F006", "MSFT financials", "Gross margin ($)", "FY25", 193.893, "$bn", "F", "S04", V, "Income statement."),
    ("F007", "MSFT financials", "Microsoft Cloud revenue (+27%)", "FY26", 214.4, "$bn", "F", "S01", V, "AR MD&A: 'Microsoft Cloud revenue increased 27% to $214.4 billion.'"),
    ("F008", "MSFT financials", "Azure and other cloud services revenue growth; Azure 'surpassed $100 billion for the first time'", "FY26", 0.41, "% YoY", "F", "S01", V, "No exact full-year Azure dollar figure disclosed."),
    ("F009", "MSFT capex", "Additions to property and equipment (cash)", "FY26", 115.948, "$bn", "F", "S04", V, "Cash flow statement."),
    ("F010", "MSFT capex", "Additions to property and equipment (cash)", "FY25", 64.551, "$bn", "F", "S04", V, "Cash flow statement."),
    ("F011", "MSFT capex", "Finance lease right-of-use assets obtained in exchange for lease obligations", "FY26", 24.608, "$bn", "F", "S02", V, "10-K lease note (XBRL R23/R91); FY25 $20.5bn. Verified in M3."),
    ("F012", "MSFT backlog", "Commercial remaining performance obligation (+84%)", "30 Jun 2026", 678, "$bn", "F", "S04", V, "OpenAI share of RPO is NOT disclosed."),
    ("F013", "OpenAI", "Revenue from OpenAI, including revenue-share payments", "FY26", 24.1, "$bn", "F", "S01", V, "AR notes. Also: receivable $6.0bn; funding commitments $13.0bn of which $11.9bn funded."),
    ("F014", "OpenAI", "Microsoft interest in OpenAI, as-converted basis", "30 Jun 2026", 0.25, "%", "F", "S01", V, "AR: 'approximate 25% interest on an as-converted basis'. Different basis from F015."),
    ("F015", "OpenAI", "Microsoft stake, as-converted diluted incl. all owners (~$135bn)", "Oct 2025", 0.27, "%", "F", "S12", V, "Blog at recapitalisation."),
    ("F016", "OpenAI", "OpenAI incremental Azure services contracted", "Oct 2025", 250, "$bn", "F", "S12", V, "Microsoft gave up right of first refusal on compute; IP rights to 2032; API exclusivity to Azure until AGI verified."),
    ("F017", "MSFT workforce", "Full-time employees", "30 Jun 2026", 223000, "people", "F", "S02", V, "121,000 US / 102,000 international."),
    ("F018", "MSFT workforce", "Full-time employees", "30 Jun 2025", 228000, "people", "F", "S03", V, "125,000 US / 103,000 international."),
    ("F019", "MSFT AI", "AI business annual revenue run rate (+123% YoY)", "Q3 FY26", 37, "$bn", "F", "S05", V, "Not updated in Q4 FY26 or Q1 FY27 materials."),
    ("F020", "MSFT financials", "Revenue (+19%)", "Q1 FY27", 92.279, "$bn", "F", "S09", V, ""),
    ("F021", "MSFT financials", "Revenue", "Q1 FY26", 77.673, "$bn", "F", "S09", V, ""),
    ("F022", "MSFT financials", "Azure revenue (first dollar disclosure)", "Q1 FY27", 33.165, "$bn", "F", "S09", V, "Product and service offerings table."),
    ("F023", "MSFT financials", "Azure revenue", "Q1 FY26", 22.384, "$bn", "F", "S09", V, ""),
    ("F024", "MSFT financials", "Microsoft Cloud revenue (+30%); Microsoft Cloud gross margin 66%", "Q1 FY27", 63.9, "$bn", "F", "S09", V, ""),
    ("F025", "MSFT capex", "Capital expenditures including finance leases", "Q1 FY27", 45.2, "$bn", "F", "S10", V, "CFO on call; not in release."),
    ("F026", "MSFT capex", "Finance leases", "Q1 FY27", 7.4, "$bn", "F", "S10", V, "CFO on call."),
    ("F027", "MSFT capex", "Additions to property and equipment (cash)", "Q1 FY27", 39.367, "$bn", "F", "S09", V, "Cash flow statement."),
    ("F028", "MSFT backlog", "Commercial RPO (+73%); ~30% recognised in next 12 months; weighted duration 2.3 years", "30 Sep 2026", 677, "$bn", "F", "S10", V, ""),
    ("F029", "MSFT capex", "Q2 FY27 capex guidance: 'over $50 billion'", "Q2 FY27", 50, "$bn (floor)", "F", "S10", V, ""),
    ("F030", "MSFT capex", "Calendar 2026 capex: 'approximately $170 billion'", "CY2026", 170, "$bn", "F", "S10", V, "Company figure; preferred over any annualisation of my own."),
    ("F031", "MSFT segments", "Agents and Infra segment revenue (+25%)", "Q1 FY27", 76.795, "$bn", "F", "S09", V, "New segments announced Sept 2026 replace PBP / IC / MPC."),
    ("F032", "MSFT segments", "Devices and Consumer segment revenue (−3%)", "Q1 FY27", 15.484, "$bn", "F", "S09", V, ""),
    ("F033", "MSFT financials", "Operating income (+21%)", "Q1 FY27", 45.915, "$bn", "F", "S09", V, ""),
    # Copilot and pricing
    ("F034", "Copilot", "Paid Microsoft 365 Copilot seats", "Q2 FY26", 15, "m seats", "F", "S06", V, "'now have 15 million paid Microsoft 365 Copilot seats'."),
    ("F035", "Copilot", "Paid Microsoft 365 Copilot seats ('over')", "Q3 FY26", 20, "m seats", "F", "S07", V, ""),
    ("F036", "Copilot", "Paid Microsoft 365 Copilot seats ('over')", "Q4 FY26", 30, "m seats", "F", "S08", V, "No seat count disclosed in Q1 FY27."),
    ("F037", "Copilot", "Paid M365 commercial seats ('over')", "Q2 FY26", 450, "m seats", "F", "S06", V, "Only absolute count found; later quarters give growth only."),
    ("F038", "Copilot", "Paid M365 commercial seat growth", "Q1 FY27", 0.05, "% YoY", "F", "S11", V, "6% in Q2–Q4 FY26."),
    ("F039", "Copilot", "Copilot daily users growth QoQ ('nearly 50 percent'); >5x YoY", "Q1 FY27", 0.5, "% QoQ", "F", "S10", V, "Also: customers with >50,000 seats up >8x YoY; customers consuming usage-based credits +75% QoQ."),
    ("F040", "Platform", "Foundry customers ('over'); revenue more than tripled YoY", "Q1 FY27", 120000, "customers", "F", "S10", V, "100,000 in Q4 FY26."),
    ("F041", "Platform", "GitHub Copilot users", "Q4 FY26", 50, "m users", "F", "S08", V, ""),
    ("F042", "Copilot", "Accenture Copilot seats ('over'); 'largest Copilot win to date'", "Q3 FY26", 740000, "seats", "F", "S07", V, ""),
    ("F043", "Copilot", "E7 suite (Copilot + E5 + Entra + Agent 365): 'millions of seats' two months after launch", "Q4 FY26", None, "text", "F", "S08", V, "Launch date inferred as ~May 2026; E7 price not found on any official page."),
    ("F044", "Pricing", "Microsoft 365 E3 list price from 1 Jul 2026 (was $36)", "Jul 2026", 39, "$/user/month", "X", "S27", VS, "Microsoft blog confirms the 1 Jul 2026 change; price table is an image."),
    ("F045", "Pricing", "Microsoft 365 E5 list price from 1 Jul 2026 (was $57)", "Jul 2026", 60, "$/user/month", "X", "S27", VS, ""),
    ("F046", "Pricing", "Business Standard list price from 1 Jul 2026 (was $12.50)", "Jul 2026", 14, "$/user/month", "X", "S28", VS, ""),
    ("F047", "Pricing", "Business Basic list price from 1 Jul 2026 (was $6)", "Jul 2026", 7, "$/user/month", "X", "S28", VS, ""),
    ("F048", "Pricing", "Business Premium list price (unchanged)", "Jul 2026", 22, "$/user/month", "X", "S28", VS, ""),
    ("F049", "Pricing", "Microsoft 365 Copilot Business (list $21; promo $18 Jul–Dec 2026, annual)", "Dec 2026", 21, "$/user/month", "F", "S14", V, "Live page; 'Advanced AI … is billed as you use it.'"),
    ("F050", "Pricing", "Microsoft 365 Copilot (enterprise) add-on list price", "Dec 2025", 30, "$/user/month", "X", "S27", VS, "Analyst statement dated Dec 2025; not found on current official page. Used only as scenario input."),
    ("F051", "Pricing", "Security Copilot coming to all Microsoft 365 E5 customers; Defender for Office P1 added to E3", "Dec 2025", None, "text", "F", "S13", V, ""),
    # Models
    ("F052", "Models", "Microsoft AI announced seven models at Ignite (incl. MAI Code 2 in GitHub Copilot, Decision 1.1 router)", "2026-11-17", None, "text", "F", "S15", V, "Press reports of a separate seven-model launch at Build (June 2026) not confirmed on microsoft.ai."),
    ("F053", "Models", "Microsoft began replacing some OpenAI/Anthropic models with MAI models in Excel and Outlook", "Jul 2026", None, "text", "X", "S29", ANON, "Anonymous source; Microsoft declined to comment (S30). Cite only with this caveat."),
    # Competitors
    ("F054", "Competitors", "AWS net sales (+39.3%; $184bn annualised run rate)", "Q3 2026", 45.984, "$bn", "F", "S18", V, "Competitor primary filing."),
    ("F055", "Competitors", "AWS net sales", "Q3 2025", 33.006, "$bn", "F", "S18", V, ""),
    ("F056", "Competitors", "AWS operating income", "Q3 2026", 17.773, "$bn", "F", "S18", V, ""),
    ("F057", "Competitors", "Amazon purchases of property and equipment (gross)", "Q3 2026", 77.259, "$bn", "F", "S18", V, ""),
    ("F058", "Competitors", "Amazon 2026 cash capex guidance ('approximately')", "CY2026", 220, "$bn", "F", "S18", V, ""),
    ("F059", "Competitors", "Google Cloud revenue ('increased 103%')", "Q3 2026", 30.709, "$bn", "F", "S19", V, "Growth partly from TPU systems sales per release."),
    ("F060", "Competitors", "Google Cloud revenue", "Q3 2025", 15.157, "$bn", "F", "S19", V, ""),
    ("F061", "Competitors", "Google Cloud operating income", "Q3 2026", 11.121, "$bn", "F", "S19", V, ""),
    ("F062", "Competitors", "Alphabet purchases of property and equipment", "Q3 2026", 51.355, "$bn", "F", "S19", V, "No 2026 capex guidance in release."),
    ("F063", "Competitors", "Gemini app users", "Q3 2026", 1000, "m users", "F", "S19", V, "'reached one billion users'."),
    # Regulation
    ("F064", "Regulation", "CMA cloud services market investigation final decision; recommended SMS investigations into Microsoft and AWS", "2025-07-31", None, "date", "F", "S23", V, ""),
    ("F065", "Regulation", "CMA package of actions: Microsoft and AWS voluntary steps on egress fees and interoperability", "2026-03-31", None, "date", "F", "S22", V, "Voluntary, 'subject to ongoing review'; not formal undertakings."),
    ("F066", "Regulation", "CMA launches SMS investigation into Microsoft's business software ecosystem", "2026-05-14", None, "date", "F", "S20", V, "Under DMCC Act 2024 Part 1."),
    ("F067", "Regulation", "CMA proposes SMS designation across 5 areas (PC OS, productivity suites incl. Copilot, security, server OS, databases)", "2026-10-16", None, "date", "F", "S21", V, "Consultation 16 Oct–13 Nov 2026."),
    ("F068", "Regulation", "Statutory deadline for SMS decision notice", "2027-02-13", None, "date", "F", "S20", V, ""),
    ("F069", "Regulation", "CMA roadmap areas: choice of AI tools / level playing field with Copilot; security bundling; licence choice of cloud", "2026-10-16", None, "text", "F", "S21", V, "Indicative only; no formal conduct requirements yet."),
    ("F070", "Regulation", "EU AI Omnibus enters into force", "2026-07-27", None, "date", "F", "S24", V, "Regulation number not confirmed (EUR-Lex unreadable)."),
    ("F071", "Regulation", "Annex III high-risk AI obligations apply from", "2027-12-02", None, "date", "F", "S24", V, "Was 2 Aug 2026."),
    ("F072", "Regulation", "Annex I (AI in regulated products) obligations apply from", "2028-08-02", None, "date", "F", "S24", V, ""),
    ("F073", "Regulation", "GPAI obligations applicable 2 Aug 2025; AI Office enforcement incl. fines from 2 Aug 2026", "2025-08-02", None, "date", "F", "S25", V, ""),
    ("F074", "Regulation", "Microsoft is a signatory of the EU GPAI Code of Practice", "Dec 2026", None, "text", "F", "S26", V, "Signature date not shown."),
    ("F075", "MSFT risk", "AR: AI and cloud investments 'may decrease our operating margins'", "FY26", None, "text", "F", "S01", V, ""),
    # Not verified
    ("F076", "Adoption", "McKinsey 2026: 37% attribute any EBIT impact to AI; 80% report individual productivity gains", "2026", None, "text", "X", "S31", NV, "Search snippet only; source page timed out. Do not cite until read."),
    ("F077", "Adoption", "Omdia/Snowflake 2026: 92% of adopters report positive ROI; 32% have agents in production", "2026", None, "text", "X", "S32", NV, "Search snippet only; vendor-sponsored. Do not cite until read."),
]

# --------------------------------------------------------------------------- M2 additions
from evidence_m2 import BENCHMARK, COMPANIES, FACTS_M2, RUBRIC, SOURCES_M2  # noqa: E402
from evidence_m3 import CHALLENGES, FACTS_M3, SOURCES_M3  # noqa: E402
import evidence_m4 as m4  # noqa: E402

SOURCES += SOURCES_M2 + SOURCES_M3
FACTS += FACTS_M2 + FACTS_M3 + m4.FACTS_M4

# --------------------------------------------------------------------------- derived metrics
def f(fid):
    return f'INDEX(Fact_Register!$E$2:$E$200,MATCH("{fid}",Fact_Register!$A$2:$A$200,0))'

PCT, BN, NUM, USD = "0.0%", '#,##0.0" bn"', "#,##0", '"$"#,##0'
# id, metric, formula, format, label, interpretation
DERIVED = [
    ("D01", "FY26 revenue growth", f"={f('F001')}/{f('F002')}-1", PCT, "A", "Check against reported 18%."),
    ("D02", "FY26 gross margin %", f"={f('F005')}/{f('F001')}", PCT, "A", "Company does not state the %; calculated."),
    ("D03", "FY25 gross margin %", f"={f('F006')}/{f('F002')}", PCT, "A", "Compare with D02: margin dilution consistent with AR wording on AI infrastructure."),
    ("D04", "FY26 cash capex as % of revenue", f"={f('F009')}/{f('F001')}", PCT, "A", "Capital intensity."),
    ("D05", "FY26 cash capex growth", f"={f('F009')}/{f('F010')}-1", PCT, "A", ""),
    ("D06", "FY26 cash capex + finance-lease assets", f"={f('F009')}+{f('F011')}", BN, "A", "My sum. Not a Microsoft-stated total."),
    ("D07", "OpenAI revenue as % of FY26 revenue", f"={f('F013')}/{f('F001')}", PCT, "A", "Partner concentration measure in place of the undisclosed RPO share."),
    ("D08", "Copilot paid seats as % of paid M365 commercial seats", f"={f('F036')}/{f('F037')}", PCT, "A", "Upper bound: Q4 FY26 seats over the Q2 FY26 base, which has grown since."),
    ("D09", "Copilot seat growth Q2→Q4 FY26", f"={f('F036')}/{f('F034')}-1", PCT, "A", "Seats doubled in two quarters."),
    ("D10", "Headcount change FY25→FY26", f"={f('F017')}/{f('F018')}-1", PCT, "A", ""),
    ("D11", "Revenue per full-time employee FY26 ($)", f"={f('F001')}*1000000000/{f('F017')}", USD, "A", ""),
    ("D12", "Azure growth Q1 FY27 (check)", f"={f('F022')}/{f('F023')}-1", PCT, "A", "Check against reported 48%."),
    ("D13", "Q1 FY27 capex excl. finance leases", f"={f('F025')}-{f('F026')}", BN, "A", "Differs from cash additions (F027) because cash paid includes settlement of earlier accrued capex. Definitional, not an error."),
    ("D14", "Q1 FY27 capex (incl. leases) as % of revenue", f"={f('F025')}/{f('F020')}", PCT, "A", ""),
    ("D15", "AWS growth Q3 2026", f"={f('F054')}/{f('F055')}-1", PCT, "A", "Check against reported 39.3%."),
    ("D16", "AWS operating margin Q3 2026", f"={f('F056')}/{f('F054')}", PCT, "A", ""),
    ("D17", "Google Cloud growth Q3 2026", f"={f('F059')}/{f('F060')}-1", PCT, "A", "Confirms reported 103%."),
    ("D18", "Google Cloud operating margin Q3 2026", f"={f('F061')}/{f('F059')}", PCT, "A", ""),
    ("D19", "Azure Q1 FY27 revenue as % of AWS Q3 2026", f"={f('F022')}/{f('F054')}", PCT, "A", "Same calendar quarter (Jul–Sep 2026)."),
    ("D20", "Google Cloud as % of Azure, same quarter", f"={f('F059')}/{f('F022')}", PCT, "A", "Google Cloud includes Workspace; Azure excludes M365. Not like-for-like."),
    ("D21", "Microsoft CY2026 capex guide vs Amazon CY2026 guide", f"={f('F030')}/{f('F058')}", PCT, "A", "Microsoft figure includes finance leases; Amazon is cash capex. Indicative only."),
    ("D22", "Disclosed frontier-lab compute commitments to Azure (OpenAI + Anthropic)", f"={f('F016')}+{f('F083')}", BN, "A", "Different terms and durations; indicative of scale only."),
    ("D23", "Disclosed frontier-lab compute commitments to AWS (OpenAI + Anthropic)", f"={f('F089')}+{f('F090')}+{f('F086')}", BN, "A", "Anthropic figure is a floor ('more than'). Shows AWS has nearly matched Azure as the labs' compute host."),
    ("D24", "AWS lab commitments as % of Azure lab commitments", "=C24/C23", PCT, "A", "Erosion of Microsoft's former OpenAI exclusivity at the infrastructure layer."),
    ("D25", "IEA data-centre electricity growth 2024→2030 (Base Case)", f"={f('F100')}/{f('F099')}-1", PCT, "A", "Energy is a binding constraint on AI capacity build-out."),
    ("D26", "Depreciation, amortisation and other: FY26 growth", f"={f('F118')}/{f('F119')}-1", PCT, "A", "Capex is turning into P&L cost; servers depreciate over 2–6 years (F121)."),
    ("D27", "Leases not yet commenced as a multiple of FY26 cash capex", f"={f('F120')}/{f('F009')}", '0.0"x"', "A", "Scale of future data-centre commitments already signed."),
    ("D28", "GDS: self-reported time saved as % of working week", f"={f('F107')}*5/{f('F126')}", PCT, "S", "Uses 37-hour week assumption (F126). Self-reported, unrandomised."),
    ("D29", "DWP: estimated time saved as % of working week", f"={f('F109')}*5/{f('F126')}", PCT, "S", "Regression estimate with comparison group; self-reported."),
    ("D30", "HMRC: adjusted self-reported time saved as % of working week", f"={f('F110')}/{f('F126')}", PCT, "S", "Randomised allocation; ~20% downward adjustment. Matches HMRC's own 2–3% range."),
]

# Illustrative scenario (assumptions in blue; label S)
SCEN_PRICE = 30          # F050, list $/user/month (analyst-sourced)
SCEN_PENETRATION = [("Current (D08)", None), ("Scenario A", 0.15), ("Scenario B", 0.25)]

# --------------------------------------------------------------------------- corrections to the scoping draft
CORRECTIONS = [
    ("Capex 'more than $180bn a year' (my annualisation)", "Use Microsoft's own guide: CY2026 capex ~$170bn (F030). FY26 cash capex $115.9bn (F009); Q1 FY27 $45.2bn incl. leases (F025).", "Replace annualisation with company figure."),
    ("'A large share of demand comes from OpenAI' (implying RPO share)", "OpenAI's share of RPO is not disclosed. Disclosed: $24.1bn FY26 revenue from OpenAI = 7.3% of revenue (F013, D07); $250bn incremental Azure commitment (F016).", "Reword concentration argument around disclosed revenue."),
    ("Segments PBP / Intelligent Cloud / MPC", "From FY27 Microsoft reports 'Agents and Infra' and 'Devices and Consumer' (announced Sept 2026) (F031–F032).", "Use new segments for FY27; FY26 analysis may use old ones. The rename itself is strategic evidence."),
    ("Commercial RPO $677bn (+73%)", "Correct for 30 Sep 2026. At 30 Jun 2026 it was $678bn (+84%) (F012, F028).", "Show both; growth decelerating as the base rises."),
    ("CMA closed cloud investigation 31 Mar 2026", "Final decision was 31 Jul 2025 (F064). 31 Mar 2026 was the package of voluntary actions (F065).", "Correct the timeline."),
    ("Seven MAI models launched at Build June 2026; Excel/Outlook routing", "Official Microsoft AI post is Ignite, 17 Nov 2026 (F052). Build launch and Excel/Outlook routing rest on press reports; the routing claim has one anonymous source (F053).", "Cite Ignite post; treat routing as reported, not confirmed."),
    ("Google Cloud +103% flagged as possibly wrong", "Confirmed in Alphabet release: $30.7bn vs $15.2bn (F059–F060).", "Keep; note TPU systems sales contribution."),
    ("AWS backlog ~$578bn; Google Cloud backlog ~$561bn", "Not in either Q3 release.", "Dropped unless found in 10-Q filings in M2."),
    ("M365 E3/E5 prices; Copilot $30", "1 Jul 2026 change confirmed by Microsoft (S13); figures from analyst/press (F044–F048). $30 Copilot only from Dec 2025 analyst note (F050). E7 price not found.", "Label prices [X]; use $30 only in scenarios."),
    ("Microsoft owns ~27% of OpenAI", "27% on as-converted diluted basis at Oct 2025 (F015); AR says ~25% as-converted (F014).", "Cite both with basis."),
    ("McKinsey and Omdia statistics", "Neither page could be read.", "Excluded from citations until read."),
    ("Copilot seats at Q1 FY27", "No seat count disclosed; usage metrics instead (F039).", "Note the disclosure change."),
]

# --------------------------------------------------------------------------- writing helpers
FONT = "Arial"
HDR_FILL = PatternFill("solid", fgColor="1F2937")
HDR_FONT = Font(name=FONT, bold=True, color="FFFFFF")
BODY = Font(name=FONT, size=10)
BLUE = Font(name=FONT, size=10, color="0000FF")
BOLD = Font(name=FONT, size=10, bold=True)
THIN = Border(bottom=Side(style="thin", color="D1D5DB"))
WRAP = Alignment(wrap_text=True, vertical="top")
STATUS_FILL = {
    V: "DCFCE7", VS: "FEF9C3", ANON: "FFEDD5", NV: "FEE2E2", "Assumption": "DBEAFE",
}


def table(ws, headers, rows, widths):
    ws.append(headers)
    for c in ws[1]:
        c.fill, c.font, c.alignment = HDR_FILL, HDR_FONT, WRAP
    for r in rows:
        ws.append(list(r))
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.font, c.alignment, c.border = BODY, WRAP, THIN
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions


def arial_only(path):
    """openpyxl's stock styles and theme name Calibri, Cambria and Times New Roman: make every one Arial."""
    import re
    import zipfile
    with zipfile.ZipFile(path) as z:
        parts = {n: z.read(n) for n in z.namelist()}
    pat = re.compile(r'(?<=")(Calibri|Cambria|Times New Roman)(?=")')
    for n in ("xl/styles.xml", "xl/theme/theme1.xml"):
        parts[n] = pat.sub(FONT, parts[n].decode()).encode()
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for n, b in parts.items():
            z.writestr(n, b)


def match_deck_text(wb, size=14, title=28):
    """Arial everywhere, at the executive deck's sizes (body 14, title 28); columns widen to suit."""
    from copy import copy
    normal = wb._named_styles["Normal"].font
    normal.name, normal.scheme, normal.family = FONT, None, None
    for ws in wb:
        for row in ws.iter_rows():
            for c in row:
                f = copy(c.font)
                f.name, f.sz, f.scheme, f.family = FONT, size, None, None
                c.font = f
        if ws.title == "README":
            for row in ws.iter_rows():
                row[0].alignment = WRAP
            f = copy(ws["A1"].font)
            f.sz = title
            ws["A1"].font = f
            ws.column_dimensions["A"].width = 130
            continue
        for i in range(1, ws.max_column + 1):
            d = ws.column_dimensions[get_column_letter(i)]
            d.width = min(120, round(d.width * 1.45))


def build():
    wb = Workbook()

    # README
    ws = wb.active
    ws.title = "README"
    lines = [
        ("Microsoft: AI and Business Transformation Strategy — Evidence workbook", BOLD),
        ("Outside-in research from public sources only; no internal Microsoft data.", BODY),
        ("", BODY),
        ("Evidence labels", BOLD),
        ("F = published company fact · X = independent research or reporting · A = my analysis · R = my recommendation · S = assumption or illustrative scenario", BODY),
        ("", BODY),
        ("Verification status (Fact_Register column I)", BOLD),
        ("Verified – primary: read on the original company, filing or regulator page.", BODY),
        ("Verified – secondary: read on a named analyst or press page; primary unavailable or image-only.", BODY),
        ("Single anonymous source: reported, unconfirmed by the company. Cite only with caveat.", BODY),
        ("Not verified: source could not be read. Not to be cited.", BODY),
        ("Assumption: author's input for an illustrative [S] calculation; no external source.", BODY),
        ("", BODY),
        ("Sheets", BOLD),
        ("Source_Log — every source with URL, date and what was read.", BODY),
        ("Fact_Register — one row per claim; column E holds the number used by formulas.", BODY),
        ("Derived_Metrics — every figure is a formula over Fact_Register (edit a fact, metrics update).", BODY),
        ("Scenario_Copilot — illustrative list-price revenue at different penetration rates. Blue cells are assumptions [S].", BODY),
        ("Benchmark_Rubric / Benchmark_Matrix / Benchmark_Summary — Microsoft vs AWS vs Google on five strategic dimensions; verified facts kept separate from assessment and score.", BODY),
        ("Challenge_Register — the seven strategic challenges (Section 6) with evidence, impact x urgency priority and linked hypothesis.", BODY),
        ("Options_Criteria / Options_Matrix / Options_Summary / Options_Sensitivity — strategic options evaluation with weight sensitivity and Monte Carlo.", BODY),
        ("Roadmap / KPI_Framework / Risk_Register — implementation plan for the recommended strategy.", BODY),
        ("Scenario_Value — illustrative check of time-saving value against the licence price [S].", BODY),
        ("Corrections — what changed from the scoping draft and why.", BODY),
        ("", BODY),
        ("Currency is US$; 'bn' = billion. Microsoft fiscal year ends 30 June (Q1 FY27 = Jul–Sep 2026).", BODY),
    ]
    for text, font in lines:
        ws.append([text])
        ws.cell(ws.max_row, 1).font = font
    ws.column_dimensions["A"].width = 130

    # Source log
    ws = wb.create_sheet("Source_Log")
    table(ws, ["Source ID", "Title", "Publisher", "Type", "Publication date", "URL", "What was read / limits", "Accessed"],
          [s + (ACCESSED,) for s in SOURCES], [10, 46, 22, 22, 20, 60, 50, 12])
    for r in range(2, ws.max_row + 1):
        c = ws.cell(r, 6)
        if str(c.value).startswith("http"):
            c.hyperlink = c.value
        c.font = Font(name=FONT, size=10, color="0563C1", underline="single")

    # Fact register
    ws = wb.create_sheet("Fact_Register")
    table(ws, ["Fact ID", "Topic", "Claim (as stated by source)", "Period / date", "Value", "Unit", "Label", "Source ID", "Status", "Note"],
          FACTS, [9, 16, 60, 14, 12, 14, 7, 10, 22, 60])
    for r in range(2, ws.max_row + 1):
        val, unit = ws.cell(r, 5), ws.cell(r, 6).value
        val.font = BLUE
        if unit and unit.startswith("%"):
            val.number_format = PCT
        elif unit in ("people", "customers", "seats"):
            val.number_format = NUM
        else:
            val.number_format = "#,##0.000"
        status = ws.cell(r, 9)
        status.fill = PatternFill("solid", fgColor=STATUS_FILL[status.value])

    # Derived metrics
    ws = wb.create_sheet("Derived_Metrics")
    table(ws, ["Metric ID", "Metric", "Value", "Label", "Interpretation / caveat"],
          [(d[0], d[1], d[2], d[4], d[5]) for d in DERIVED], [10, 52, 16, 7, 80])
    for i, d in enumerate(DERIVED, start=2):
        ws.cell(i, 3).number_format = d[3]

    # Scenario
    ws = wb.create_sheet("Scenario_Copilot")
    ws["A1"] = "Illustrative only [S]: Microsoft 365 Copilot annual revenue at list price. Not a forecast and not a Microsoft figure; real prices are discounted and not disclosed."
    ws["A1"].font = BOLD
    ws["A3"], ws["B3"] = "Paid M365 commercial seats (m) — F037", f"={f('F037')}"
    ws["A4"], ws["B4"] = "List price ($/user/month) — assumption from F050", SCEN_PRICE
    ws["B4"].font = BLUE
    ws["B4"].comment = Comment("Assumption: $30 list price from Directions on Microsoft (Dec 2025), S27. Discounts not modelled.", "M1")
    ws["A6"], ws["B6"], ws["C6"], ws["D6"] = "Case", "Penetration", "Paid seats (m)", "Annual revenue at list ($bn)"
    for c in ws[6]:
        c.fill, c.font = HDR_FILL, HDR_FONT
    for i, (name, pen) in enumerate(SCEN_PENETRATION, start=7):
        ws.cell(i, 1, name)
        if pen is None:
            ws.cell(i, 2, "=Derived_Metrics!C9")  # D08 sits on row 9
        else:
            ws.cell(i, 2, pen).font = BLUE
        ws.cell(i, 3, f"=$B$3*B{i}")
        ws.cell(i, 4, f"=C{i}*$B$4*12/1000")
        ws.cell(i, 2).number_format = PCT
        ws.cell(i, 3).number_format = "#,##0.0"
        ws.cell(i, 4).number_format = "#,##0.0"
    ws["A11"] = "For scale: FY26 Microsoft revenue ($bn) — F001"
    ws["D11"] = f"={f('F001')}"
    ws["D11"].number_format = "#,##0.0"
    for col, w in zip("ABCD", (52, 14, 16, 26)):
        ws.column_dimensions[col].width = w
    blue_cells = {"B4", "B8", "B9"}  # assumption inputs
    for row in ws.iter_rows(min_row=3):
        for c in row:
            if c.row != 6:
                c.font = BLUE if c.coordinate in blue_cells else BODY

    # Benchmark rubric
    ws = wb.create_sheet("Benchmark_Rubric")
    table(ws, ["Dimension", "What it measures", "Scoring anchors (1–5)"], RUBRIC, [34, 70, 80])
    ws.append([])
    ws.append(["Scores are my assessment [A]. For 'Regulatory & ecosystem risk' a high score means LOW risk. Confidence reflects how much of the cell rests on verified facts."])
    ws.cell(ws.max_row, 1).font = BOLD

    # Benchmark matrix (long format: one row per dimension x company)
    ws = wb.create_sheet("Benchmark_Matrix")
    table(ws, ["Dimension", "Company", "Verified fact / metric [F/X]", "Fact / metric IDs", "Consultant assessment [A]", "Score 1–5 [A]", "Confidence"],
          BENCHMARK, [26, 12, 62, 22, 62, 10, 11])
    for r in range(2, ws.max_row + 1):
        ws.cell(r, 6).font = BLUE
        ws.cell(r, 6).alignment = Alignment(horizontal="center", vertical="top")

    # Benchmark summary: SUMIFS over the matrix, with editable dimension weights
    ws = wb.create_sheet("Benchmark_Summary")
    n = len(BENCHMARK) + 1
    ws.append(["Dimension", "Weight"] + COMPANIES)
    for c in ws[1]:
        c.fill, c.font = HDR_FILL, HDR_FONT
    for i, (dim, _, _) in enumerate(RUBRIC, start=2):
        ws.cell(i, 1, dim).font = BODY
        ws.cell(i, 2, 1).font = BLUE
        for j, co in enumerate(COMPANIES, start=3):
            col = get_column_letter(j)
            ws.cell(i, j, f'=SUMIFS(Benchmark_Matrix!$F$2:$F${n},Benchmark_Matrix!$A$2:$A${n},$A{i},Benchmark_Matrix!$B$2:$B${n},{col}$1)').font = BODY
    last = len(RUBRIC) + 1
    tot, wtd = last + 1, last + 2
    ws.cell(tot, 1, "Unweighted total (max 25)").font = BOLD
    ws.cell(wtd, 1, "Weighted average (1–5)").font = BOLD
    for j in range(3, 3 + len(COMPANIES)):
        col = get_column_letter(j)
        ws.cell(tot, j, f"=SUM({col}2:{col}{last})").font = BOLD
        ws.cell(wtd, j, f"=IFERROR(SUMPRODUCT($B$2:$B${last},{col}2:{col}{last})/SUM($B$2:$B${last}),0)").font = BOLD
        ws.cell(wtd, j).number_format = "0.00"
    ws.cell(wtd + 2, 1, "Weights (blue) are editable; default equal weights. Sensitivity of rankings to weights is tested in check_evidence_workbook.py and revisited in the M4 options analysis.").font = BODY
    for col, w in zip("ABCDE", (40, 9, 12, 12, 12)):
        ws.column_dimensions[col].width = w

    # Challenge register (Section 6)
    ws = wb.create_sheet("Challenge_Register")
    table(ws, ["ID", "Challenge", "Core evidence (verified) [F/X]", "Fact / metric IDs", "Why it matters [A]", "Impact 1–5 [A]", "Urgency 1–5 [A]", "Priority (I x U)", "Horizon", "Hypothesis"],
          [c[:7] + (None,) + c[7:] for c in CHALLENGES], [6, 30, 62, 24, 56, 9, 9, 10, 12, 10])
    for r in range(2, ws.max_row + 1):
        ws.cell(r, 6).font = ws.cell(r, 7).font = BLUE
        ws.cell(r, 8, f"=F{r}*G{r}").font = BOLD
        for col in (6, 7, 8):
            ws.cell(r, col).alignment = Alignment(horizontal="center", vertical="top")

    # ------------------------------------------------------------------ M4: options
    nC, nO = len(m4.CRITERIA), len(m4.OPTIONS)
    ws = wb.create_sheet("Options_Criteria")
    table(ws, ["ID", "Criterion", "Weight", "What it tests", "Evidence basis"], m4.CRITERIA, [6, 44, 9, 62, 28])
    for r in range(2, nC + 2):
        ws.cell(r, 3).font, ws.cell(r, 3).number_format = BLUE, PCT
    ws.cell(nC + 2, 2, "Total (must be 100%)").font = BOLD
    ws.cell(nC + 2, 3, f"=SUM(C2:C{nC + 1})").number_format = PCT
    ws.append([])
    ws.append([None, "Options described:"])
    ws.cell(ws.max_row, 2).font = BOLD
    for o in m4.OPTIONS:
        ws.append([o[0], o[1], None, o[2]])
        for c in ws[ws.max_row]:
            c.font, c.alignment = BODY, WRAP

    ws = wb.create_sheet("Options_Matrix")
    table(ws, ["Option", "Criterion", "Score 1–5 [A]", "Rationale [A]"], m4.SCORES, [8, 9, 11, 100])
    nS = len(m4.SCORES) + 1
    for r in range(2, nS + 1):
        ws.cell(r, 3).font = BLUE
        ws.cell(r, 3).alignment = Alignment(horizontal="center", vertical="top")

    ws = wb.create_sheet("Options_Summary")
    hdr = ["Option", "Name"] + [c[0] for c in m4.CRITERIA] + ["Weighted score", "Rank"]
    ws.append(hdr)
    for c in ws[1]:
        c.fill, c.font, c.alignment = HDR_FILL, HDR_FONT, WRAP
    for i, o in enumerate(m4.OPTIONS, start=2):
        ws.cell(i, 1, o[0]); ws.cell(i, 2, o[1])
        for j, c in enumerate(m4.CRITERIA, start=3):
            ws.cell(i, j, f'=SUMIFS(Options_Matrix!$C$2:$C${nS},Options_Matrix!$A$2:$A${nS},$A{i},Options_Matrix!$B$2:$B${nS},{get_column_letter(j)}$1)')
        # score x weight for each criterion (criterion in column j has its weight on Options_Criteria row j-1)
        ws.cell(i, 3 + nC, "=" + "+".join(f"{get_column_letter(j)}{i}*Options_Criteria!$C${j - 1}" for j in range(3, 3 + nC)))
        ws.cell(i, 3 + nC).number_format = "0.00"
        ws.cell(i, 4 + nC, f"=RANK({get_column_letter(3 + nC)}{i},${get_column_letter(3 + nC)}$2:${get_column_letter(3 + nC)}${nO + 1})")
        for c in ws[i]:
            c.font = BODY
        ws.cell(i, 3 + nC).font = BOLD
    ws.cell(nO + 3, 1, "Scores from Options_Matrix; weights from Options_Criteria. Edit either and the ranking updates.").font = BODY
    for col, w in zip("AB", (8, 36)):
        ws.column_dimensions[col].width = w

    ws = wb.create_sheet("Options_Sensitivity")
    ws.append(["Weight set"] + [c[0] for c in m4.CRITERIA] + ["Sum"] + [o[0] for o in m4.OPTIONS] + ["Top option"])
    for c in ws[1]:
        c.fill, c.font = HDR_FILL, HDR_FONT
    for i, (name, w) in enumerate(m4.WEIGHT_SETS.items(), start=2):
        ws.cell(i, 1, name).font = BODY
        for j, x in enumerate(w, start=2):
            ws.cell(i, j, x).font = BLUE
            ws.cell(i, j).number_format = PCT
        ws.cell(i, 2 + nC, f"=SUM(B{i}:{get_column_letter(1 + nC)}{i})").number_format = PCT
        for k in range(nO):
            srow = k + 2
            col = 3 + nC + k
            ws.cell(i, col, "=" + "+".join(f"{get_column_letter(j)}{i}*Options_Summary!{get_column_letter(j + 1)}{srow}" for j in range(2, 2 + nC)))
            ws.cell(i, col).number_format = "0.00"
        rng = f"{get_column_letter(3 + nC)}{i}:{get_column_letter(2 + nC + nO)}{i}"
        ws.cell(i, 3 + nC + nO, f"=INDEX(${get_column_letter(3 + nC)}$1:${get_column_letter(2 + nC + nO)}$1,MATCH(MAX({rng}),{rng},0))").font = BOLD
    r0 = len(m4.WEIGHT_SETS) + 3
    mc = m4.monte_carlo()
    ws.cell(r0, 1, f"Monte Carlo: {m4.MC_RUNS:,} random weight sets (uniform on the simplex), seed {m4.MC_SEED}. Static values computed by the build script.").font = BOLD
    ws.cell(r0 + 1, 1, "Option").font = BOLD
    ws.cell(r0 + 1, 2, "Share ranked first").font = BOLD
    ws.cell(r0 + 1, 3, "Mean rank").font = BOLD
    for k, o in enumerate(m4.OPTIONS, start=r0 + 2):
        ws.cell(k, 1, f"{o[0]} {o[1]}").font = BODY
        ws.cell(k, 2, mc[o[0]][0]).number_format = PCT
        ws.cell(k, 3, mc[o[0]][1]).number_format = "0.00"
    ws.column_dimensions["A"].width = 38

    # ------------------------------------------------------------------ M4: roadmap, KPIs, risks
    ws = wb.create_sheet("Roadmap")
    hdr = ["ID", "Horizon", "Initiative", "Key actions", "Challenges", "KPIs"] + m4.PERIODS
    ws.append(hdr)
    for c in ws[1]:
        c.fill, c.font, c.alignment = HDR_FILL, HDR_FONT, WRAP
    fills = {"Short term": "FFC900", "Medium term": "F59E0B", "Long term": "B45309"}
    for rid, hz, name, acts, a, b, ch, kp in m4.ROADMAP:
        ws.append([rid, hz, name, acts, ch, kp])
        r = ws.max_row
        for c in ws[r]:
            c.font, c.alignment = BODY, WRAP
        for p in range(a, b + 1):
            ws.cell(r, 7 + p).fill = PatternFill("solid", fgColor=fills[hz])
    for i, w in enumerate([6, 12, 30, 62, 12, 12] + [9] * len(m4.PERIODS), 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = "G2"

    ws = wb.create_sheet("KPI_Framework")
    table(ws, ["ID", "KPI", "Definition", "Data source", "Owner function", "Baseline ref", "Baseline", "Target logic [S]", "Cadence", "Challenge"],
          m4.KPIS, [6, 28, 46, 20, 20, 10, 30, 36, 11, 10])

    ws = wb.create_sheet("Risk_Register")
    table(ws, ["ID", "Risk", "Cause", "Likelihood 1–5 [A]", "Impact 1–5 [A]", "Score (L x I)", "Early-warning indicator", "Mitigation", "Owner"],
          [r[:5] + (None,) + r[5:] for r in m4.RISKS], [6, 30, 44, 11, 10, 10, 40, 50, 18])
    for r in range(2, ws.max_row + 1):
        ws.cell(r, 4).font = ws.cell(r, 5).font = BLUE
        ws.cell(r, 6, f"=D{r}*E{r}").font = BOLD

    # ------------------------------------------------------------------ M4: value-per-user scenario [S]
    ws = wb.create_sheet("Scenario_Value")
    ws["A1"] = "Illustrative only [S]: does measured time saving cover the Copilot licence? Not a Microsoft figure and not a forecast."
    ws["A1"].font = BOLD
    inputs = [("Licence price ($/user/month) — F050", f"={f('F050')}"),
              ("Loaded cost of an hour ($) — F127 [S]", f"={f('F127')}"),
              ("Working weeks per year — F128 [S]", f"={f('F128')}"),
              ("Working hours per week — F126 [S]", f"={f('F126')}/60")]
    for i, (lab, frm) in enumerate(inputs, start=3):
        ws.cell(i, 1, lab).font = BODY
        ws.cell(i, 2, frm).font = Font(name=FONT, size=10, color="008000")
    ws["A8"], ws["B8"] = "Annual licence cost ($)", "=B3*12"
    ws["A9"], ws["B9"] = "Break-even time saved (minutes per working day)", "=B8/B4/(B5*5)*60"
    ws["B9"].number_format = "0.0"
    hdr = ["Evaluation", "Time saved (% of week)", "Hours saved per year", "Value of time ($/yr)", "Value ÷ licence cost", "Share of saved time that must become output to break even"]
    for j, h in enumerate(hdr, start=1):
        c = ws.cell(11, j, h)
        c.fill, c.font, c.alignment = HDR_FILL, HDR_FONT, WRAP
    for k, (lab, drow) in enumerate([("GDS (unrandomised)", 29), ("DWP (comparison group)", 30), ("HMRC (randomised)", 31)], start=12):
        ws.cell(k, 1, lab).font = BODY
        ws.cell(k, 2, f"=Derived_Metrics!C{drow}").number_format = PCT
        ws.cell(k, 3, f"=B{k}*$B$6*$B$5").number_format = "0.0"
        ws.cell(k, 4, f"=C{k}*$B$4").number_format = '"$"#,##0'
        ws.cell(k, 5, f"=D{k}/$B$8").number_format = '0.0"x"'
        ws.cell(k, 6, f"=$B$8/D{k}").number_format = PCT
    ws["A16"] = "DBT (control group) found no evidence that time savings became productivity (F105): the last column is the open question."
    ws["A16"].font = BOLD
    for col, w in zip("ABCDEF", (52, 14, 14, 14, 14, 26)):
        ws.column_dimensions[col].width = w

    # Corrections
    ws = wb.create_sheet("Corrections")
    table(ws, ["Scoping-draft statement", "Verified position", "Action"], CORRECTIONS, [50, 80, 45])

    match_deck_text(wb)
    wb.calculation.fullCalcOnLoad = True  # Excel recomputes every formula on open
    wb.save(OUT)
    arial_only(OUT)
    return OUT


if __name__ == "__main__":
    print(build())
