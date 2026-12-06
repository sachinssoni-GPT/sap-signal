*SAP’s GitHub token breach changed source code—here’s what to check across your landscape first.*

## This week's Signal

**SAP investigates GitHub token breach that altered source code**

SAP opened an investigation after it “identified suspicious activity” and took protective measures on Nov. 30, 2026. Unknown attackers gained access to its GitHub environment and, using employees' authentication tokens, copied and changed source code. SAP says it has found no evidence of unauthorized access to customer business data so far.

**What it changes:** If source repositories or signing keys were altered, expect immediate costs for code audits, build-pipeline lockdowns, manual verification of libraries and possible rebuilds of affected deliverables — and pause automated dependency updates until verified.

Source: [ciodive.com](https://www.ciodive.com/news/sap-investigates-attack-source-code/875849/)

## The Architect's Take

### What to inspect after SAP's GitHub token breach

*What it means for your landscape · A practical, ordered checklist of systems, code and teams to triage after attackers altered SAP source code in GitHub.*

**Start with the supply chain and CI/CD that pulls SAP code**

Question first: where in your landscape do copies of SAP-owned source code land automatically?

Fact: SAP said unknown attackers gained access to its GitHub environment [2]. SAP also said attackers used employees’ authentication tokens to copy and modify SAP source code [3]. SAP says it is investigating and has implemented measures to protect customers and systems [1].

My read: anything that automatically pulls SAP-signed packages, repository mirrors or vendor libraries is the most likely route for altered code to reach your runtime.

Check these in the order an architect cares about coupling and blast radius:

• CI/CD pipelines and build agents that pull from GitHub or SAP-related feeds. Identify jobs that run unattended dependency updates or mirror repos into internal artifact stores.

• Artifact repositories (container registries, Maven, npm, NuGet) that may hold SAP packages or vendor artifacts. If pipelines ingest packages automatically, mark those pipelines high risk.

• Git integrations on SAP BTP, Cloud Foundry buildpacks or hosted runtimes that deploy from Git — they can propagate changed code to runtime fast.

• Integration middleware (PO, Integration Suite iFlows, ESBs) that reference SDKs or libraries sourced from SAP GitHub; a poisoned upstream library can change message handling or auth flows.

Fact-based action: Onapsis advised customers to pause automated supply updates and require manual review for SAP packages [5]. That is a sensible containment step while you verify integrity.

Judgement: pause is not the same as permanent lockdown. Pause buys time. The next step is to demand verifiable data from SAP (affected repo names, commit identifiers and artifact hashes) or from a trusted third party so you can match what you run against what was altered.

**Expand to transports, custom code, teams and contracts; two things for Monday**

Now widen from supply to control and people.

• Transport systems and change control (CTS, ChaRM). Audit recent imports and staged transports for unexpected entries.

• On-prem and cloud ABAP repositories and any vendor-supplied source you host. Compare recent commits and begin a checksum/signature verification sweep for imported artifacts.

• Integration touchpoints: RFC endpoints, OData services, IDoc receivers and adapters that could be affected by modified libraries or tools.

• Third parties and SIs: list vendors with automation that pulls SAP packages or who hold push permissions on your systems. Review the authorisations you’ve granted them.

Mobilise these roles immediately: CISO/security for token and log forensics; DevOps/CI owners to quarantine pipelines; Platform/BASIS to review transports and runtime; integration owners to validate adapters; and procurement/legal to review vendor rights and SLAs.

Fact: SAP said its investigation so far found no evidence of unauthorized access to customer business data [4]. That reduces immediate concern about data exfiltration, but it doesn’t remove the need to verify code integrity inside your stack.

Addressing operational risk (judgement): pausing automated updates can disrupt legitimate deliveries and emergency patches. Use a staged approach: pause automated ingestion for non-production first, require manual approval gates for production, and keep a small, reviewed emergency channel for critical security patches.

Demand from SAP (recommendation): publish a list of affected repositories, commits and artifact hashes and provide a remediation playbook with verification steps. If SAP won’t, insist a trusted third party or vendor transparency report produce those identifiers so you can validate your estate.

First two things to do on Monday:

1) Pause or block automated supply updates for SAP-sourced packages, require manual review and track approvals. Owner: CISO + Head of DevOps. Deadline: as soon as possible. Success criteria: no unattended package merges into production without an audit trail and manual sign-off.

2) Quarantine and rotate CI/CD credentials and tokens that access SAP repositories; audit recent pipeline runs and isolate jobs that pull SAP code. Owner: DevOps security. Success criteria: all tokens rotated, suspicious jobs disabled, and an initial checksum report begun for critical artifacts.

If you do nothing else, stop automated ingestion and start triaging pipelines. That limits blast radius while you verify integrity.

**What to watch**

- Public update from SAP on the investigation and any list of affected repositories or commits
- Further guidance from Onapsis or other supply-chain security firms on package verification best-practices

## 2 things that moved

**1. SAP to cut at least 10,000 jobs under AI restructuring**
*Ecosystem*

SAP is preparing to remove at least 10,000 positions as it reshapes its business for the AI era, Bloomberg reported on November 26. The reductions would equal at least 9% of staff worldwide. Germany’s workforce has protection through 2028, while ECC extended maintenance ends at the end of 2030.

**What it changes:** Expect nearer-term pressure on delivery capacity, retraining budgets and vendor contracts as SAP accelerates AI-driven productivity and shifts headcount versus prior voluntary-only programs.

Source: [ERP Today](https://erp.today/sap-reportedly-preparing-to-cut-at-least-10000-positions/)

**2. UKISUG: Extended support (extra 2%) softens ECC 6 2027 deadline**
*ECC exit & S/4HANA*

Paying for one-year extended maintenance at an extra 2% gives organisations more runway than the 31 December 2027 mainstream support deadline, alleviating the migration rush. UKISUG research shows 44% still predominantly run ECC, and the user-group chair says extended maintenance removes the 'cliff edge' while SAP AI agents can cut upgrade cycle time by up to 40%.

**What it changes:** Buy-a-year extended maintenance (≈+2%) lets you defer or pace an S/4HANA migration, reducing near-term capex on migration contractors but adding a modest recurring maintenance line to the budget.

Source: [Computer Weekly](https://www.computerweekly.com/podcast/SAP-ECC-6-support-A-Computer-Weekly-Downtime-Upload-podcast) · developing

## Deadline Radar

Dated SAP changes to plan around, soonest first.

- **31 Dec 2027** **NEW** · ECC 6 mainstream ends in 2027 · *SAP ECC 6.0 (EHP 6-8)* · in ~13 months ([source](https://www.computerweekly.com/podcast/SAP-ECC-6-support-A-Computer-Weekly-Downtime-Upload-podcast))
- **31 Dec 2027** · Mainstream maintenance ends for BW 7.5 · *SAP BW 7.5* · in ~13 months ([source](https://www.riministreet.com/blog/sap-end-of-mainstream-maintenance-deadlines-are-looming-for-gts-bobj-bpc-bw-hybris/))
- **31 Dec 2027** · Mainstream maintenance ends for ECC 6.0 (EHP 6-8) · *SAP ECC 6.0 / Business Suite 7* · in ~13 months ([source](https://www.dvwanalytics.com/blog/sap-ecc-end-of-support-a-practical-primer))
- **31 Dec 2027** · Mainstream maintenance ends for PI/PO 7.5 · *SAP Process Orchestration 7.5* · in ~13 months ([source](https://leverx.com/en-gb/blog/sap-pi-po-to-integration-suite-migration-uk))
- **31 Dec 2030** · Optional extended maintenance ends (2-point premium) · *SAP ECC 6.0 / Business Suite 7* · in ~4 years ([source](https://www.panorama-consulting.com/18-months-to-the-sap-ecc-cliff-and-half-of-customers-still-havent-moved/))
- **31 Dec 2030** · Optional extended maintenance ends for PI/PO 7.5 · *SAP Process Orchestration 7.5* · in ~4 years ([source](https://leverx.com/en-gb/blog/sap-pi-po-to-integration-suite-migration-uk))
- **31 Dec 2030** · SAP ends third-party database resale/support and Java support for Business Suite 7 · *SAP Business Suite 7 on third-party databases* · in ~4 years ([source](https://sapinsider.org/blogs/sap-sets-2030-cutoff-for-third-party-database-and-java-support/))
- **31 Dec 2030** **NEW** · extended maintenance ends 2030 · *General SAP operations* · in ~4 years ([source](https://erp.today/sap-reportedly-preparing-to-cut-at-least-10000-positions/))

## Sources for the Take

1. SAP said it is investigating suspicious activity and has implemented measures to protect customers and systems. ([ciodive.com](https://www.ciodive.com/news/sap-investigates-attack-source-code/875849/))
2. Unknown attackers gained access to SAP's GitHub environment. ([ciodive.com](https://www.ciodive.com/news/sap-investigates-attack-source-code/875849/))
3. Attackers used employees' authentication tokens to copy and modify SAP source code. ([ciodive.com](https://www.ciodive.com/news/sap-investigates-attack-source-code/875849/))
4. SAP said its investigation so far found no evidence of unauthorized access to customer business data. ([ciodive.com](https://www.ciodive.com/news/sap-investigates-attack-source-code/875849/))
5. Onapsis advised customers to pause automated supply updates and require manual review for SAP packages. ([ciodive.com](https://www.ciodive.com/news/sap-investigates-attack-source-code/875849/))

---

*SAP Signal* · Designed by Sachin · Curated with AI · Every story checked against its sources

*Views expressed are my own and do not represent my employer.*
