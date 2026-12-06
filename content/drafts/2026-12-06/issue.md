*A breached GitHub environment that altered SAP source code forces a developer-access and CI/CD reset across landscapes.*

## This week's Signal

**SAP investigates GitHub breach that altered source code**

SAP is investigating a breach in which attackers gained access to its GitHub environment and used employee authentication tokens to copy and change source code. SAP said its investigation so far has found "no evidence of unauthorized access to customer business data" and Onapsis is monitoring and advising customers to pause automated updates like Dependabot or Renovate.

**What it changes:** Expect immediate effort and budget reallocation for code integrity audits, CI/CD lockdowns and manual review controls to validate SAP-delivered libraries and prevent supply-chain tampering.

Source: [ciodive.com](https://www.ciodive.com/news/sap-investigates-attack-source-code/875849/)

## The Architect's Take

### What to check after SAP’s GitHub breach

*What it means for your landscape · Walks your SAP landscape through the specific checks across developer access, CI/CD and provenance you must run now.*

**If attackers used employee tokens at SAP, what do you check first?**

What would you do if an attacker copied and altered source in a vendor's GitHub using employee tokens? SAP says it is investigating access to its GitHub environment [1]. The company also says attackers used employee authentication tokens to copy and change SAP source code [2].

Fact: SAP’s investigation so far shows no evidence of unauthorized access to customer business data [3]. I flag that as important context but not a reason to relax controls. Fact and judgment are different axes here: code provenance and CI integrity are risks even when customer data hasn’t been accessed.

My judgment: the attack pattern reported—abuse of developer and CI credentials—maps directly to a tactical checklist every SAP architect should run across repos, pipelines and delivery automation.

**What we know, what we don’t, and the risk pathways to map**

Knowns: attackers gained access to SAP’s GitHub and used employee tokens to copy and change source [1] [2]. Onapsis is monitoring and has published mitigation advice aimed at SAP customers [4]. They specifically advise pausing automated delivery updates like Dependabot and Renovate and requiring manual review [5].

Unknowns important to you: token scopes and lifetimes in your environment; whether the altered SAP source ever reached builds used by customers; whether CI runners in your landscape trust upstream artifacts without signature checks. These are the precise gaps an attacker leverages.

Risk pathways to map now: (1) compromised personal access tokens or service-account tokens that can push/merge, (2) CI/CD runners with stored secrets that perform deploys or create transports, (3) automated dependency bots that can introduce changes upstream and auto-merge, and (4) third-party vendors or SIs with repo or pipeline privileges.

My judgment: treat each pathway as independently exploitable until you can prove otherwise with logs, token inventories and artifact provenance.

**The ordered checklist an architect should run today (with owners and verification)**

1) Inventory credentials and tokens (Owner: DevSecOps lead). Fact-action: list all active PATs, OAuth apps, SSH keys and service-account tokens that can push, merge or run CI for SAP-adjacent repos. Verification: produce an exported list with last-used timestamps and scopes.

2) Lock down CI/CD runners and secrets (Owner: Security Ops). Fact-action: require re-authentication for runners, rotate any secrets stored in pipelines, and treat any pipeline-stored token as compromised until proven clean. Verification: a signed change record showing rotated secrets and a test job that runs with rotated credentials.

3) Pause automated dependency merges (Owner: Release Manager). Onapsis has advised pausing Dependabot/Renovate and requiring manual review; apply that immediately for repos that can auto-merge or auto-deploy [5] [4]. Verification: dependency automation disabled and an approval gate added to PR merges.

4) Audit artifact provenance and build logs (Owner: Build/Release engineer). Fact-action: verify signatures or hashes for builds that create transports, containers or deployment artifacts; record identities that triggered each build step. Verification: a provenance log for the last N builds and a signed attestation for transport-creating jobs.

5) Call vendors and SI teams (Owner: IT Sourcing/PMO). Fact-action: require proof of token rotation, pipeline audit summaries, and a remediation timeline. Verification: written evidence and an updated access control list.

**First two things to do on Monday — decisive, owned, measurable**

1) Revoke and rotate all high-privilege developer and CI tokens. Owner: DevSecOps lead. Measurable: produce the rotated-token inventory and run a CI job that proves workflows succeed with the new credentials. My judgment: short-lived credentials materially shrink the attack window.

2) Pause automated dependency delivery and enforce manual PR reviews for any change that can reach build or deploy steps. Owner: Release Manager. Measurable: Dependabot/Renovate disabled or set to notify-only, and an approval gate enforced for merges to main branches. This follows Onapsis mitigation advice while you triage [5] [4].

If you want to change my view, show me a recent, queryable provenance history for all transport-creating jobs and a tested, documented playbook that revokes and verifies secrets within one business hour.

**What to watch**

- SAP’s investigation updates about the GitHub access and root cause
- Any expanded technical guidance from Onapsis with concrete, versioned steps
- Notices from vendors and SIs confirming token and pipeline rotations

## 2 things that moved

**1. SAP preparing to cut at least 10,000 positions**
*Ecosystem*

SAP is assembling a plan to eliminate at least 10,000 roles, about 9% of its workforce, as it shifts the business for AI productivity gains. The company plans to begin reporting AI-related revenue as a separate measure in January, grouping AI use, transformation tools and Business Data Cloud. This follows a similar 2024 program that cost about €3 billion.

**What it changes:** Expect downward pressure on headcount and partner staffing models, potential short-term restructuring costs near prior €3 billion levels, and clearer separation of AI-driven revenue that will make labor-related savings visible in future P&L lines.

Source: [ERP Today](https://erp.today/sap-reportedly-preparing-to-cut-at-least-10000-positions/)

**2. UKISUG: Extended maintenance removes ECC 6 2027 cliff edge**
*ECC exit & S/4HANA*

SAP ECC 6's mainstream support moves to extended options, removing the sharp migration deadline: mainstream support ends 31 December 2027, but organisations can pay an extra 2% for one-year extended maintenance. UKISUG research found 44% still predominantly use ECC, and SAP says new AI agents can cut upgrade cycle time by up to 40%. The user-group chair calls the deadline "not a cliff edge" because extended maintenance exists.

**What it changes:** You can budget a marginal 2% maintenance extension to buy time for S/4HANA, cloud and AI decisions, reducing immediate migration headcount and contractor peak demand.

Source: [Computer Weekly](https://www.computerweekly.com/podcast/SAP-ECC-6-support-A-Computer-Weekly-Downtime-Upload-podcast) · developing

## Deadline Radar

Dated SAP changes to plan around, soonest first.

- **31 Dec 2027** **NEW** · End of mainstream maintenance · *SAP ECC 6.0 (EHP 6-8)* · in ~13 months ([source](https://www.computerweekly.com/podcast/SAP-ECC-6-support-A-Computer-Weekly-Downtime-Upload-podcast))
- **31 Dec 2027** · Mainstream maintenance ends for BW 7.5 · *SAP BW 7.5* · in ~13 months ([source](https://www.riministreet.com/blog/sap-end-of-mainstream-maintenance-deadlines-are-looming-for-gts-bobj-bpc-bw-hybris/))
- **31 Dec 2027** · Mainstream maintenance ends for ECC 6.0 (EHP 6-8) · *SAP ECC 6.0 / Business Suite 7* · in ~13 months ([source](https://www.dvwanalytics.com/blog/sap-ecc-end-of-support-a-practical-primer))
- **31 Dec 2027** · Mainstream maintenance ends for PI/PO 7.5 · *SAP Process Orchestration 7.5* · in ~13 months ([source](https://leverx.com/en-gb/blog/sap-pi-po-to-integration-suite-migration-uk))
- **31 Dec 2030** · Optional extended maintenance ends (2-point premium) · *SAP ECC 6.0 / Business Suite 7* · in ~4 years ([source](https://www.panorama-consulting.com/18-months-to-the-sap-ecc-cliff-and-half-of-customers-still-havent-moved/))
- **31 Dec 2030** · Optional extended maintenance ends for PI/PO 7.5 · *SAP Process Orchestration 7.5* · in ~4 years ([source](https://leverx.com/en-gb/blog/sap-pi-po-to-integration-suite-migration-uk))
- **31 Dec 2030** · SAP ends third-party database resale/support and Java support for Business Suite 7 · *SAP Business Suite 7 on third-party databases* · in ~4 years ([source](https://sapinsider.org/blogs/sap-sets-2030-cutoff-for-third-party-database-and-java-support/))
- **Dec 2033** · ERP private edition transition option ends (selected RISE customers) · *SAP ERP, private edition, transition option* · in ~7 years ([source](https://sapinsider.org/blogs/what-erp-support-deadlines-actually-mean-for-companies/))

## Sources for the Take

1. SAP is investigating after attackers gained access to its GitHub environment. ([ciodive.com](https://www.ciodive.com/news/sap-investigates-attack-source-code/875849/))
2. Attackers used employee authentication tokens to copy and change SAP source code. ([ciodive.com](https://www.ciodive.com/news/sap-investigates-attack-source-code/875849/))
3. SAP says its investigation so far shows no evidence of unauthorized access to customer business data. ([ciodive.com](https://www.ciodive.com/news/sap-investigates-attack-source-code/875849/))
4. Onapsis is monitoring the situation and has published specific mitigation advice for SAP customers. ([ciodive.com](https://www.ciodive.com/news/sap-investigates-attack-source-code/875849/))
5. Onapsis specifically advised pausing automated delivery updates (Dependabot, Renovate) and requiring manual review. ([ciodive.com](https://www.ciodive.com/news/sap-investigates-attack-source-code/875849/))

---

*SAP Signal* · Designed by Sachin · Curated with AI · Every story checked against its sources

*Views expressed are my own and do not represent my employer.*
