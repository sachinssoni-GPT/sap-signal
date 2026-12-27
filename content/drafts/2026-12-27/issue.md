*SAP plans to make Pigment its planning platform of choice while keeping SAP Analytics Cloud and Integrated Business Planning core offerings.*

## This week's Signal

**SAP enters exclusive talks to acquire planning platform Pigment**

SAP and Pigment have entered exclusive discussions for SAP to acquire the AI-native enterprise planning platform; closing is expected in the first half of 2027, subject to consultation and approvals, and terms were not disclosed. SAP intends Pigment to become its planning platform of choice after completion, while keeping SAP Analytics Cloud and SAP Integrated Business Planning as core offerings.

**What it changes:** SAP planning roadmaps should account for a potential Pigment integration while retaining existing SAP planning tools.

Source: [PR Newswire](https://www.prnewswire.com/news-releases/entering-into-exclusive-negotiations-with-pigment-shareholders-sap-to-acquire-pigment-to-deliver-autonomous-enterprise-planning-302973412.html)

## The Architect's Take

### Pigment Is Not Yet a Mandate to Replace SAP Planning

*The contrarian take · SAP’s intended acquisition signals a planning direction, but customers need product-level commitments before replacing SAP Analytics Cloud or Integrated Business Planning.*

**Direction is not a replacement decision**

Do not replace SAP Analytics Cloud or Integrated Business Planning because of the Pigment announcement.

The conventional reading is understandable: SAP says it intends Pigment to become its enterprise planning platform of choice after the transaction is completed. SAP also says the acquisition is designed to connect planning across finance, supply chain, HR, spend and sales, as well as financial consolidation, on one AI-native platform integrated into SAP Autonomous Suite and SAP Business AI Platform.

That is a direction worth taking seriously. It is not yet a migration instruction.

SAP also says SAP Analytics Cloud and SAP Integrated Business Planning will continue to be core parts of its enterprise planning solutions. The company has given customers a direction for Pigment and a continuing role for the two existing products. My reading is that neither statement, on its own, tells an architect which planning processes should move, when they should move, or what the transition would cost.

There is also a transaction to complete. SAP says the plan is subject to consultation with Pigment’s works council and customary closing conditions, including regulatory approvals; under those conditions, closing can be expected in the first half of 2027. I would not turn an intended acquisition into an approved replacement programme.

**Follow the planning process, not the platform label**

A platform decision becomes real at the level of a planning process. For each candidate, I would ask: where does the plan get its data, who changes it, who approves it, and where does the result go? Then I would map the dependencies around that process: interfaces, calculations, permissions, reconciliation and operational ownership.

Those questions matter because a replacement is more than a new planning screen. If a team changes where a forecast is calculated, it also needs to decide how that forecast is checked against the numbers used elsewhere. If an interface moves, someone must own its failures and reconciliation. If a planning model is rebuilt, the business needs to validate the output before relying on it.

Waiting has a cost too. If a planning process needs to change now, I would evaluate Pigment alongside other options rather than postpone the decision until a complete migration path appears. A workload-specific change could be justified where its benefits, integration needs, validation and commercial terms stand up on their own—even without a broader replacement roadmap.

This is where I would push both SAP and implementation partners for specificity. Show the process that moves, the capability it needs, the integration pattern, the validation approach and the contract implications. An SI’s presentation that labels an entire planning landscape ‘future Pigment’ is not enough. Equally, a comforting statement that existing products remain core is not a substitute for a roadmap.

**The evidence that would change my mind**

I would change my judgement for a particular workload if SAP published a clear product roadmap and migration path showing that Pigment will meet that workload’s requirements, with credible timelines, support commitments, integration details and commercial terms. I would then want to see the proposed process validated against the existing model and its downstream dependencies.

That would still be a workload-by-workload decision, not an instruction to replace both products everywhere. A strong case for one planning process does not establish one for another.

Until then, my position is to protect the options: document the planning dependencies, challenge new long-term commitments for workloads under review, and keep any proposed replacement separate from the acquisition announcement. The right architecture decision should survive a closer look at the process, not depend on a platform-of-choice headline.

**What to watch**

- The planned transaction’s consultation, regulatory approvals and closing, which SAP says can be expected in the first half of 2027 under the stated conditions.
- A product roadmap defining the respective roles of Pigment, SAP Analytics Cloud and SAP Integrated Business Planning.
- Published migration paths, support commitments and commercial terms for specific planning workloads.

## 2 things that moved

**1. SAP’s free Joule Studio runtime offer ends after December 2026**
*Licensing & commercials*

Free access to SAP’s managed Joule Studio runtime for customer-built agents ends after December 2026 for select customers, SAP said at TechEd; build and test tools remain free within fair-use limits. In 2026, SAP-delivered agents cost 0.02 AI Units—SAP’s usage currency—per action; an expert service offers usage forecasting for customers that have activated its new Joule assistants and agents.

**What it changes:** SAP teams should separate agent development from operating costs in their budgets and forecast usage with finance.

Source: [ERP Today](https://erp.today/sap-free-joule-studio-runtime-ends-december-ai-units/) · developing

**2. SAP completes TechWolf acquisition, expects TechWolf to become an intelligent core of the SuccessFactors portfolio**
*Ecosystem*

SAP has completed its acquisition of TechWolf, an AI work intelligence platform provider, and expects it to become a core part of the SuccessFactors HR portfolio. The company plans to use TechWolf’s context graph—a way to connect information about work and skills—to ground AI agent queries, and says this will lower workforce-agent deployment costs through more efficient token use.

**What it changes:** SAP HR teams should factor the planned TechWolf integration into their AI roadmap, while treating the projected deployment-cost savings as an expectation rather than a budget commitment.

Source: [SAP](https://news.sap.com/2026/11/sap-completes-acquisition-of-techwolf/) · developing

## Deadline Radar

Dated SAP changes to plan around, soonest first.

- **Dec 2026** **NEW** · No-cost Joule Studio runtime access ends · *SAP Joule Studio runtime* · in 4 days ([source](https://erp.today/sap-free-joule-studio-runtime-ends-december-ai-units/))
- **31 Dec 2027** **NEW** · End of mainstream maintenance · *SAP ECC 6.0 (EHP 6-8)* · in ~12 months ([source](https://www.computerweekly.com/podcast/SAP-ECC-6-support-A-Computer-Weekly-Downtime-Upload-podcast))
- **31 Dec 2027** · Mainstream maintenance ends for BW 7.5 · *SAP BW 7.5* · in ~12 months ([source](https://www.riministreet.com/blog/sap-end-of-mainstream-maintenance-deadlines-are-looming-for-gts-bobj-bpc-bw-hybris/))
- **31 Dec 2027** · Mainstream maintenance ends for ECC 6.0 (EHP 6-8) · *SAP ECC 6.0 / Business Suite 7* · in ~12 months ([source](https://www.dvwanalytics.com/blog/sap-ecc-end-of-support-a-practical-primer))
- **31 Dec 2027** · Mainstream maintenance ends for PI/PO 7.5 · *SAP Process Orchestration 7.5* · in ~12 months ([source](https://leverx.com/en-gb/blog/sap-pi-po-to-integration-suite-migration-uk))
- **31 Dec 2030** · Optional extended maintenance ends (2-point premium) · *SAP ECC 6.0 / Business Suite 7* · in ~4 years ([source](https://www.panorama-consulting.com/18-months-to-the-sap-ecc-cliff-and-half-of-customers-still-havent-moved/))
- **31 Dec 2030** · Optional extended maintenance ends for PI/PO 7.5 · *SAP Process Orchestration 7.5* · in ~4 years ([source](https://leverx.com/en-gb/blog/sap-pi-po-to-integration-suite-migration-uk))
- **31 Dec 2030** · SAP ends third-party database resale/support and Java support for Business Suite 7 · *SAP Business Suite 7 on third-party databases* · in ~4 years ([source](https://sapinsider.org/blogs/sap-sets-2030-cutoff-for-third-party-database-and-java-support/))

## Sources for the Take

- The planned transaction is subject to consultation with Pigment's works council and customary closing conditions, including regulatory approvals; closing can be expected in the first half of 2027. Terms of the planned transaction were not disclosed. ([SAP](https://news.sap.com/2026/12/sap-to-acquire-pigment-deliver-autonomous-enterprise-planning/) · [tech.eu](https://tech.eu/2026/12/22/sap-enters-exclusive-talks-to-acquire-french-enterprise-planning-company-pigment/))
- SAP said the planned acquisition is designed to connect enterprise planning disciplines—including finance, supply chain, HR, spend and sales—and financial consolidation on a single AI-native platform integrated into SAP Autonomous Suite and SAP Business AI Platform. ([SAP](https://news.sap.com/2026/12/sap-to-acquire-pigment-deliver-autonomous-enterprise-planning/))
- SAP said that, following completion of the transaction, Pigment is intended to become SAP's enterprise planning platform of choice, while Pigment's portfolio will remain available to its customers. ([SAP](https://news.sap.com/2026/12/sap-to-acquire-pigment-deliver-autonomous-enterprise-planning/) · [PR Newswire](https://www.prnewswire.com/news-releases/entering-into-exclusive-negotiations-with-pigment-shareholders-sap-to-acquire-pigment-to-deliver-autonomous-enterprise-planning-302973412.html))
- SAP said its SAP Analytics Cloud and SAP Integrated Business Planning products will continue to be core parts of its enterprise planning solutions. ([SAP](https://news.sap.com/2026/12/sap-to-acquire-pigment-deliver-autonomous-enterprise-planning/))

---

*SAP Signal* · Designed by Sachin · Curated with AI · Every story checked against its sources

*Views expressed are my own and do not represent my employer.*
