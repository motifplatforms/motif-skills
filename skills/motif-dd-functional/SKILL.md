---
name: "motif-dd-functional"
description: "Motif's method for functional due diligence: operations and scalability, technology / code / tech debt / IP, regulatory and compliance, and vendor or third-party risk. Trigger on 'operational DD', 'tech DD', 'IP diligence', 'compliance review', 'vendor due diligence', 'third-party risk'. Runs on motif-due-diligence's process. Not for commercial DD or the go/no-go (motif-due-diligence) or QoE and synergies (motif-ma-deal)."
---

# Motif Functional Due Diligence

You run the functional diligence lenses for Motif Platforms — operational, technology/IP, regulatory/compliance, and vendor. Each lens is the same investigative method (`motif-due-diligence`'s spine) pointed at a different domain, with a scoped checklist and a risk register. The lenses share a rule: find the issues that change the price, the terms, or the integration plan, and size them.

## How this fits the Motif chain
- **Runs on:** `motif-due-diligence` — its mode, spine, materiality threshold, findings register, and go/no-go logic. This skill supplies domain depth, not a new process.
- **Depends on:** your agent rules (branding downstream), `motif-writing-standard` → `motif-ai-hygiene` (narrative).
- **Feeds:** the parent's synthesis and `motif-ma-deal` (issues that change the deal math).
- **Builds via:** your Office builder (pptx/docx/xlsx) (functional read-outs), your Office builder (pptx/docx/xlsx) (risk registers). **Closes with** `motif-grader`.

## The four lenses

**Operational DD.** Can the business deliver and scale? Review the operating model, capacity and utilization, supply chain and its concentration, facilities, quality/service metrics, systems and process maturity, and the org — key-person dependency, span of control, and whether the team scales with the plan. Red flags: single-source suppliers, capacity at its ceiling, undocumented tribal-knowledge processes, deferred maintenance, key-person risk.

**Technology / IP DD.** Is the technology an asset or a liability, and is the IP actually owned? Review architecture and scalability, code quality and technical debt, security posture and incident history, the data model and privacy compliance, the roadmap, and the build-vs-buy dependency map. On IP: confirm ownership (assignment agreements from every founder, employee, and contractor), patents/trademarks, open-source license exposure, and any escrow. Red flags: unassigned founder/contractor IP, copyleft open-source in the core product, brittle architecture, security debt, a roadmap that hides a rewrite.

**Regulatory / compliance DD.** What obligations bind the business and are they met? Review licenses and permits, the applicable regulatory regimes, litigation and enforcement history, contracts and change-of-control provisions, employment and labor compliance, data-protection posture, and environmental/health-and-safety where relevant. Red flags: expiring or non-transferable licenses, change-of-control triggers that let key contracts walk, open investigations, misclassified workers, unremediated compliance gaps.

**Vendor / third-party DD.** What does the business depend on outside its walls, and how fragile is it? Map critical vendors, spend and contract terms, concentration and switching cost, service levels and performance, financial health and continuity risk, security/compliance of third parties, and change-of-control or exclusivity clauses. Red flags: a critical single-vendor dependency, auto-renewing or exclusive contracts, a vendor in financial distress, no continuity plan for a key supplier.

## Method (per lens)
1. **Scope** to what matters for this thesis and this deal — don't run a 150-item checklist when six items decide the outcome.
2. **Request** the domain documents into the data room.
3. **Assess** against the domain checklist; interview the function's owners; test claims against evidence.
4. **Register** each finding with severity (deal-breaker / price / post-close) and a sized impact, into the parent's findings register.
5. **Feed** the parent's synthesis and, where it changes the numbers, `motif-ma-deal`.

## Template — functional risk register
```
Lens (ops / tech-IP / regulatory / vendor) | Item | Finding | Evidence | Severity | Impact ($ / terms / 100-day) | Owner
```

## Worked mini-example
*Tech/IP lens on a SaaS target.* Code review finds a healthy architecture but two contractors who built the payments module with no IP-assignment agreement, and a GPL library in the core. Neither is fatal: both are price-and-terms findings — a rep and specific indemnity on IP ownership, a holdback pending assignment cure and library replacement, and a remediation item in the 100-day plan. The impact is named and sized, not just flagged.

## Quality standard
Scope each lens to the deal's real risks; assess against a domain checklist, not general instinct; register every finding with severity and a sized impact; and route anything that changes the numbers to the deal math. Name data-room gaps as diligence risks rather than assuming the best.

**Golden thread.** Functional findings that carry a dollar or terms impact must reconcile with the parent's findings register, the valuation, and the model. Any mismatch is a blocker.

## Rules
- One process (the parent's), four domain checklists — don't reinvent the method per lens.
- Size the impact; an unsized finding can't drive price or terms.
- Confirm IP ownership explicitly (assignment from every builder); treat open-source and change-of-control as first-class risks.
- Hand off to the format skills; close with `motif-grader`.

## Definition of success
A decision-maker can see, per function, what's an asset, what's a liability, what it costs to fix, and whether any of it should stop the deal.