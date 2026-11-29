*A development-environment breach, GitHub token access and mass AI-driven restructuring together change where SAP customers must focus security, governance and architecture controls.*

## This week's Signal

**SAP detects Project Granite development-environment breach**

SAP detected suspicious activity in its software-development environment and opened an investigation on November 27, 2026, in an episode reported as Project Granite. DER SPIEGEL reported attackers stole employee authentication tokens and copied and altered GitHub source code, but SAP "has not confirmed the token theft, the code copying, the code alteration" and says it sees no indication of customer-data access so far.

**What it changes:** A confirmed compromise of a vendor development environment forces immediate supply-chain actions: audit/rebuild pipelines, mandatory code reviews, release freezes or reruns and likely unplanned security and remediation costs.

Source: [shattered.io](https://shattered.io/sap-project-granite-cyberattack-github-tokens-source-code-five-claims-unconfirmed-nov-27/)

## The Architect's Take

### Re-thinking developer access after Project Granite

*Connecting the dots · Three incidents this week — a development breach, stolen GitHub token reports, and SAP’s AI-driven cuts — force customers to redesign access, pipelines and governance.*

**What happened — the facts to file under 'investigate'**

Question first: if attackers can move code inside a large vendor’s development environment, what does that say about how you give developers and automation access? Let’s start with the verified facts.

SAP detected suspicious activity in its software-development environment and opened an investigation. [1]

DER SPIEGEL reported attackers allegedly stole SAP employees' authentication tokens and used them to copy and alter source code on GitHub. [2]

SAP has been naming the incident internally 'Project Granite'. [3]

Public reporting and SAP statements are inconsistent on specifics. SAP has not confirmed token theft, code copying or code alteration; those details remain unverified. [4]

SAP confirmed a security incident after the reports and has said its probe found no evidence of unauthorized access to customer business data; the company reiterated that position in comments to media on 27 Nov 2026. [5] [6]

SAP reportedly restricted GitHub access, suspended automated development operations and replaced signing keys as containment measures. [7]

It remains unknown whether altered code reached customer releases or whether proprietary code was accessed. [8]

At the same time SAP is reportedly preparing to cut at least 10,000 positions and tie efficiency plans to AI, citing targets and reported productivity gains using its Joule tools; SAP had 113,076 full-time equivalents on 30 September. [9] [10] [12] [13] [11]

**The pattern — why the breach, token reports and job cuts are one problem**

Here’s the link I want you to see: a development-environment incident, alleged credential theft and a public push to centralise and automate work under AI together change the failure modes of software supply chains. [1] [2] [7] [9] [12] [13]

Fact: SAP took containment steps that included restricting developer tooling and rotating keys. [7]

My judgement: that reaction is textbook for a privilege-concentration failure. If organisations reduce headcount and lean into centralised, AI-driven pipelines, you end up with fewer human gatekeepers and more high-privilege machine identities. Those identities — tokens, CI service accounts, signing keys — become amplified single points of failure. (Judgement — I flag this as interpretation, not a confirmed causal chain.)

Counterpoint and uncertainty: the most serious technical allegations (token theft, code alteration, whether customers were affected) remain unverified in public reporting. Treat that uncertainty as a constraint: plan for the risk, but don’t assert the worst as fact. [4] [8] [5]

**What SAP customers should change now — specific controls and governance**

Keep it practical: align actions to the facts and to the remaining uncertainties.

1) Segment and shorten credentials. Treat human and CI/CD identities differently: enforce least privilege, require short-lived credentials and use just-in-time elevation for code pushes. (Judgement: the alleged token story makes this urgent.) [2] [7]

2) Add immutable provenance in your pipeline. Require signed, auditable build artifacts and independent verification gates before any customer-facing release. If whether altered code reached releases is unknown, make verification mandatory. [8]

3) Compensate for centralisation. If you centralise development or cut roles, enforce multi-party approvals for changes to pipelines, automate key rotation, and deploy anomaly detection on developer and CI activity. (Judgement: centralisation without compensating controls increases systemic risk.) [9] [12] [13]

I’m not asserting SAP has definitively suffered the worst alleged outcomes — the facts are mixed and still emerging. [4] [5] [6] But the combination of a development-environment incident plus an explicit AI-first efficiency push should be enough for every SAP customer to re-examine who holds the keys, who can change code, and how you prove a build is safe.

**What to watch**

- SAP's public investigation findings and any final incident report
- Disclosure if altered or proprietary code reached customer releases
- Details and timeline of SAP's workforce reduction and restructuring plans

## 2 things that moved

**1. SAP plans 10,000-plus job cuts to remake for AI**
*Ecosystem*

SAP is preparing a plan to cut at least 10,000 positions, a move reported on Thursday, November 26, 2026, as it reshapes for AI. The reduction would be at least 9% of headcount against 113,076 full-time equivalents on September 30. Management cites AI-driven productivity gains and targets an efficiency run rate of more than €2 billion by end of 2028.

**What it changes:** Expect pressure to re-scope headcounted licence models, accelerate retraining and redeployment budgets, and factor a €2bn efficiency target into near-term workforce and transformation costs.

Source: [startupfortune.com](https://startupfortune.com/sap-reportedly-plans-at-least-10000-job-cuts-to-remake-itself-for-ai/) · vendor source, not independently confirmed

**2. SAP confirms security incident after alleged GitHub token access**
*Licensing & commercials*

SAP confirmed a security incident after reports that attackers used stolen employee authentication tokens to copy and alter source code on GitHub. SAP told BleepingComputer it has found "no evidence of unauthorized access to customer business data" (27 Nov 2026), while reportedly restricting GitHub access, suspending automated operations and replacing signing keys. Whether altered code reached customer releases remains unknown.

**What it changes:** You must assume potential integrity and supply-chain risk in development pipelines, budget for emergency code audits and signing-key rotations, and temporarily restrict automated deployments until internal verification completes.

Source: [digg.com](https://digg.com/tech/ktp73f7p) · vendor source, not independently confirmed

## Deadline Radar

Dated SAP changes to plan around, soonest first.

- **31 Dec 2027** · Mainstream maintenance ends for BW 7.5 · *SAP BW 7.5* · in ~13 months ([source](https://www.riministreet.com/blog/sap-end-of-mainstream-maintenance-deadlines-are-looming-for-gts-bobj-bpc-bw-hybris/))
- **31 Dec 2027** · Mainstream maintenance ends for ECC 6.0 (EHP 6-8) · *SAP ECC 6.0 / Business Suite 7* · in ~13 months ([source](https://www.dvwanalytics.com/blog/sap-ecc-end-of-support-a-practical-primer))
- **31 Dec 2027** · Mainstream maintenance ends for PI/PO 7.5 · *SAP Process Orchestration 7.5* · in ~13 months ([source](https://leverx.com/en-gb/blog/sap-pi-po-to-integration-suite-migration-uk))
- **31 Dec 2030** · Optional extended maintenance ends (2-point premium) · *SAP ECC 6.0 / Business Suite 7* · in ~4 years ([source](https://www.panorama-consulting.com/18-months-to-the-sap-ecc-cliff-and-half-of-customers-still-havent-moved/))
- **31 Dec 2030** · Optional extended maintenance ends for PI/PO 7.5 · *SAP Process Orchestration 7.5* · in ~4 years ([source](https://leverx.com/en-gb/blog/sap-pi-po-to-integration-suite-migration-uk))
- **31 Dec 2030** · SAP ends third-party database resale/support and Java support for Business Suite 7 · *SAP Business Suite 7 on third-party databases* · in ~4 years ([source](https://sapinsider.org/blogs/sap-sets-2030-cutoff-for-third-party-database-and-java-support/))
- **Dec 2033** · ERP private edition transition option ends (selected RISE customers) · *SAP ERP, private edition, transition option* · in ~7 years ([source](https://sapinsider.org/blogs/what-erp-support-deadlines-actually-mean-for-companies/))

## Sources for the Take

1. SAP detected suspicious activity in its software-development environment and opened an investigation. ([shattered.io](https://shattered.io/sap-project-granite-cyberattack-github-tokens-source-code-five-claims-unconfirmed-nov-27/))
2. DER SPIEGEL reported attackers allegedly stole SAP employees' authentication tokens and used them to copy and alter source code on GitHub. ([shattered.io](https://shattered.io/sap-project-granite-cyberattack-github-tokens-source-code-five-claims-unconfirmed-nov-27/))
3. The incident has been reported internally under the name 'Project Granite'. ([shattered.io](https://shattered.io/sap-project-granite-cyberattack-github-tokens-source-code-five-claims-unconfirmed-nov-27/))
4. SAP has not confirmed token theft, code copying or code alteration; those details remain unverified. ([shattered.io](https://shattered.io/sap-project-granite-cyberattack-github-tokens-source-code-five-claims-unconfirmed-nov-27/))
5. SAP confirmed a security incident after reports attackers used stolen employee authentication tokens to copy and alter source code on GitHub. ([digg.com](https://digg.com/tech/ktp73f7p))
6. SAP said its investigation has found no evidence of unauthorized access to customer business data (statement to BleepingComputer, 27 Nov 2026). ([digg.com](https://digg.com/tech/ktp73f7p))
7. SAP reportedly restricted GitHub access, suspended automated development operations and replaced signing keys as protective measures. ([digg.com](https://digg.com/tech/ktp73f7p))
8. It remains unknown whether altered code reached customer releases or whether proprietary code was accessed. ([digg.com](https://digg.com/tech/ktp73f7p))
9. SAP is preparing to cut at least 10,000 positions to reshape for AI. ([startupfortune.com](https://startupfortune.com/sap-reportedly-plans-at-least-10000-job-cuts-to-remake-itself-for-ai/))
10. The proposed cuts would equal at least 9% of SAP's global workforce. ([startupfortune.com](https://startupfortune.com/sap-reportedly-plans-at-least-10000-job-cuts-to-remake-itself-for-ai/))
11. SAP had 113,076 full-time equivalents on September 30. ([startupfortune.com](https://startupfortune.com/sap-reportedly-plans-at-least-10000-job-cuts-to-remake-itself-for-ai/))
12. SAP targets an AI-driven efficiency run rate of more than €2 billion by end of 2028. ([startupfortune.com](https://startupfortune.com/sap-reportedly-plans-at-least-10000-job-cuts-to-remake-itself-for-ai/))
13. Management reports seeing roughly 20% productivity gains in central functions using Joule. ([startupfortune.com](https://startupfortune.com/sap-reportedly-plans-at-least-10000-job-cuts-to-remake-itself-for-ai/))

---

*SAP Signal* is curated and signed off by Sachin. Public sources only.

*Views expressed are my own and do not represent my employer.*
