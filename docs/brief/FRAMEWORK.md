# Business Brief Framework

> How briefs, guides, and platform docs work together as one system.

---

## The Problem

The brief suite describes CaseHub's capabilities in business-readable language.
The consumer/contributor guides describe the same capabilities in technical detail.
When one changes and the other doesn't, they contradict each other. Module counts
drift, capability descriptions diverge, new features appear in guides but not in
briefs.

This framework makes briefs **living documents** — part of the same documentation
lifecycle as consumer/contributor guides, with declared relationships that make
drift detectable and auditable.

---

## Architecture — Single Source of Truth

Every fact in a brief has exactly one **authoritative source**. The brief
derives from that source — it doesn't duplicate it. When the source changes,
the brief must be checked.

| Fact Type | Authoritative Source | Brief Role |
|-----------|---------------------|------------|
| Module counts | `pom.xml` files (auto-counted) | Quote or omit — never hand-maintain |
| Capability descriptions | Per-repo `consumer-guide.md` | Summarise in business language |
| Architecture patterns | `ARCHITECTURE.md` | Contextualise for the audience |
| Key type names | API docs (generated from source) | Reference, never enumerate |
| Domain descriptions | `APPLICATIONS.md` | Expand with use-case narrative |
| Positioning narrative | `00-positioning.md` | **IS** the source (not derived) |
| Vision | `23-vision.md` | **IS** the source (not derived) |

**Convention:** Briefs that derive from other docs include a `Sources:` line in
each major section linking to the authoritative document. This makes audit
mechanical: check each `Sources:` link, verify the brief's summary matches.

---

## Audience Briefs

Different audiences need different views of the same platform. Each brief
type has a declared audience, purpose, and relationship to the technical docs.

### Brief Types

| Brief | Audience | Purpose | Source Documents |
|-------|----------|---------|-----------------|
| **Positioning** (`00-positioning.md`) | Executives, investors | What + why + differentiators | Self-sourced — narrative authority |
| **Capability Areas** (`01`-`09`) | Technical evaluators | What each area does, depth, differentiation | Consumer guides + platform topic chunks |
| **Applications** (`10-applications.md`) | Domain experts | Domain showcases, what you can build | `APPLICATIONS.md` + per-app consumer guides |
| **Use Cases** (`10`-`13`) | Business analysts | Concrete regulated-domain scenarios | Per-app consumer + contributor guides |
| **Platform Brief** (`PLATFORM-BRIEF.md`) | LLM sessions | Complete capability catalog for RAG | All consumer guides + capabilities.md |
| **Drilldowns** (`14`-`22`) | Deep evaluators | Technical detail per capability area | Contributor guides + platform topic chunks |
| **Vision** (`23-vision.md`) | Strategists | Trajectory and roadmap | Self-sourced — narrative authority |
| **YAML Walkthrough** (`01-yaml-walkthrough.md`) | Domain experts | Annotated YAML examples | DSL-STYLE-GUIDE.md + per-repo YAML schemas |

### When to Create a New Brief

Add a new brief when:
- A distinct audience needs a view that existing briefs don't serve
- An existing brief has grown past its audience's attention span
- A new capability area emerges that cross-cuts existing briefs

Don't create a new brief when:
- A consumer/contributor guide already serves the need
- The audience is "everyone" (that's what INDEX.md is for)
- The content is a single repo's capability (that's the consumer guide)

---

## Integration with Documentation Lifecycle

### When Technical Docs Change → Check Briefs

The existing documentation workflow has these trigger points where briefs
should be checked:

| Trigger | What to check |
|---------|---------------|
| Consumer guide updated (new SPI, new capability) | Does the matching capability area brief (`01`-`09`) mention this? Does `PLATFORM-BRIEF.md` list it? |
| Contributor guide updated (new module, structural change) | Does the matching drilldown (`14`-`22`) reflect the structure? |
| `APPLICATIONS.md` updated (new app, status change) | Does `10-applications.md` match? Do use-case briefs need updating? |
| New repo added to ecosystem | Add to `PLATFORM-BRIEF.md` repo table. Add to relevant capability area brief. Update drilldown. |
| `ARCHITECTURE.md` updated | Check positioning differentiators and capability area intros. |

### implementation-doc-sync Integration

The `implementation-doc-sync` skill runs after significant changes. Add
briefs to its scope:

```
After syncing guides → check relevant brief sections:
  1. Find which capability area brief covers the changed repo
  2. Verify the brief's capability claims match the guide
  3. If the guide added a new capability, add it to the brief
  4. Update PLATFORM-BRIEF.md capability table if needed
```

### Structural Anchors for Automated Drift Detection

Each brief section can declare structural anchors — class names, SPI names,
module names — that the `doc-freshness-check-ci.py` script verifies exist
in the codebase. When a referenced class is renamed or deleted, CI flags the
brief for update.

Format (YAML frontmatter at the top of each brief):
```yaml
---
anchors:
  - class: io.casehub.qhorus.api.message.MessageType
  - class: io.casehub.engine.api.model.CaseDefinition
  - module: casehub-agency
  - spi: WorkerProvisioner
---
```

---

## Brief ↔ Guide Cross-Reference Convention

### In Briefs: Link to Source

Each capability area brief section should end with a source pointer:

```markdown
*Source: [engine consumer guide](../repos/casehub-engine/consumer-guide.md) §Case Lifecycle*
```

This makes audit mechanical: open the source, compare, update if diverged.

### In Consumer Guides: Link to Brief

Each consumer guide can include a brief reference in its header:

```markdown
> **Business context:** [Enterprise Execution brief](../../brief/04-enterprise-execution.md)
> explains what this capability area means for the platform as a whole.
```

This gives a contributor updating the guide a natural prompt to check the brief.

### In PLATFORM-BRIEF.md: Link to Everything

Each row in the capability table links to both the brief section and the
consumer guide:

```markdown
| Case lifecycle | YAML DSL for multi-step adaptive case plans | engine |
```

The repo column links to the consumer guide. The capability name links to
the capability area brief section.

---

## Audit Procedure — Keeping Briefs Current

### Quick Audit (every session that touches guides)

1. Run `grep -c 'Sources:' docs/brief/*.md` — every capability section
   should have a source pointer
2. For each changed guide, find the matching brief:
   - engine guide → `04-enterprise-execution.md` + `PLATFORM-BRIEF.md`
   - qhorus guide → `02-agentic-orchestration.md` + `PLATFORM-BRIEF.md`
   - etc.
3. Verify the brief's claims match the guide

### Full Audit (quarterly or on request)

1. For each brief, read every `Sources:` pointer and verify
2. Check module counts against `pom.xml` (or remove them)
3. Check all structural anchors resolve
4. Verify `PLATFORM-BRIEF.md` capability table is complete
5. Verify no consumer guide mentions capabilities absent from briefs

### Brief ↔ Repo Mapping

| Brief | Primary Repos | Fallback: check these guides |
|-------|---------------|------------------------------|
| 01 Declaration Surface | engine, platform | DSL-STYLE-GUIDE.md, yaml-dsl-conventions.md |
| 02 Agentic Orchestration | agency, qhorus, claudony | consumer-guide.md for each |
| 03 AI Knowledge & Learning | neocortex, langchain4j, eidos | consumer-guide.md for each |
| 04 Enterprise Execution | engine, work, worker | consumer-guide.md for each |
| 05 Accountability & Governance | ledger, qhorus | consumer-guide.md for each |
| 06 Convergence & Situational Awareness | desiredstate, ras, ops | consumer-guide.md for each |
| 07 Agent Identity & Cognition | eidos, neocortex | consumer-guide.md for each |
| 08 Shared Foundation | platform | contributor-guide.md |
| 09 Application Surface | pages, mosaic, connectors | consumer-guide.md for each |
| 10 Applications | all app repos | consumer-guide.md for each |
| PLATFORM-BRIEF | ALL repos | consumer-index.md |

---

## Naming and File Conventions

```
docs/brief/
├── FRAMEWORK.md                           ← this file
├── README.md                              ← brief suite entry point
├── PLATFORM-BRIEF.md                      ← LLM-optimised capability catalog
├── 00-positioning.md                      ← Layer 0: executive
├── 01-declaration-surface.md              ← Layer 1: capability areas
├── 01-yaml-walkthrough.md                 ←   appendix
├── 02-agentic-orchestration.md
├── 03-ai-knowledge-learning.md
├── 04-enterprise-execution.md
├── 05-accountability-governance.md
├── 06-convergence-situational-awareness.md
├── 07-agent-identity-cognition.md
├── 08-shared-foundation.md
├── 09-application-surface.md
├── 10-applications.md                     ← Layer 2: application portfolio
├── 10-usecase-regulated-investigation.md  ←   use cases
├── 11-usecase-clinical-trial-safety.md
├── 12-usecase-cyber-incident-response.md
├── 13-usecase-trading-incident-response.md
├── 14-drilldown-declaration-surface.md    ← Layer 3: drilldowns
├── ...through 22...
├── 23-vision.md                           ← Layer 4: vision
└── images/                                ← SVG diagrams
```

New audience briefs follow the same numbering convention:
- `24-partner-integration-guide.md` — for technology partners
- `25-compliance-officer-brief.md` — for GRC teams
- `26-developer-experience-brief.md` — for the first-day developer

---

## What This Framework Does NOT Do

- **Replace consumer/contributor guides.** Briefs summarise; guides contain
  the detail. If you need to know HOW to implement something, read the guide.
- **Auto-generate briefs.** Positioning and narrative require human judgment.
  The framework makes drift detectable, not impossible.
- **Enforce a writing style.** Each brief has its own voice appropriate to
  its audience. The framework enforces relationships, not prose.
