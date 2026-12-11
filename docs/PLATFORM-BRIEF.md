# CaseHub Platform Brief

> **Purpose:** Complete platform overview for LLM consumption. Read this single document
> to understand what CaseHub is, what it can do, how the pieces fit together, and where
> to find detail on any capability.
>
> **Audience:** Any LLM session that needs to understand the platform without reading
> 400+ files across 31 repos.

---

## What CaseHub Is

CaseHub is a production-grade infrastructure stack for building multi-agent AI systems
on Quarkus. It is designed for regulated deployments that require tamper-evident audit,
human oversight gates, and compliance evidence (EU AI Act Art.12, GDPR Art.17/22).

The core idea: agents don't just chat — they enter **accountable commitments**. Every
interaction is a speech act (command, query, response, done, failure) that creates an
obligation, gets recorded in a tamper-evident ledger, and can be attested by peers.
This gives multi-agent systems the formal accountability that regulated industries need.

CaseHub is **not** a framework for building LLMs or training models. It is infrastructure
that sits between LLM agents and production workloads, providing the governance,
orchestration, audit, and trust machinery that turns raw LLM capabilities into deployable
agent systems.

**Technology stack:** Java 21+ on Quarkus, with TypeScript/Lit for frontend. Dual-framework
support (Quarkus + Spring Boot) for most foundation modules. ONNX Runtime for local
inference. LangChain4j for LLM integration.

---

## Architecture — Four Tiers

```
┌─────────────────────────────────────────────────────────────┐
│  APPLICATION TIER                                           │
│  Domain apps: AML, Clinical, DevTown, SOC, Trading, Life,  │
│  Drafthouse, QuarkMind                                      │
│  Each brings domain logic + case definitions + risk rules   │
├─────────────────────────────────────────────────────────────┤
│  INTEGRATION TIER                                           │
│  Agency (orchestration patterns), Claudony (LLM fleet),     │
│  Workers (7 transport backends), OpenClaw, Ops, Chat App    │
├─────────────────────────────────────────────────────────────┤
│  ORCHESTRATION TIER                                         │
│  Engine — hybrid choreography + blackboard case management  │
├─────────────────────────────────────────────────────────────┤
│  FOUNDATION TIER                                            │
│  Platform, Ledger, Work, Qhorus, Eidos, Neocortex,         │
│  Connectors, Worker, RAS, DesiredState, IoT, Pages, Mosaic  │
└─────────────────────────────────────────────────────────────┘
```

**Dependency rule:** Source code dependencies may only point inward (down). Domain logic
never depends on infrastructure. Application repos use foundation primitives as-is — they
bring their domain, use the platform, modify nothing below.

---

## Complete Capability Catalog

### Identity & Access

| Capability | What It Does | Owner Repo |
|------------|-------------|------------|
| Identity & tenancy | Multi-tenant actor identity, groups, OIDC, CurrentPrincipal | platform |
| Access control | Resource ACL with hierarchy, deny entries, bulk operations | platform |
| Credentials | Outbound endpoint credential resolution (Vault, Cloud KMS, static) | platform |
| Agent identity | Structured 4-layer agent descriptors, capability health probing | eidos |
| Agent registry | Discovery, A2A Agent Cards, capability-based lookup | eidos |
| System prompt rendering | Template-driven prompt generation from agent descriptors | eidos |

### Orchestration & Case Management

| Capability | What It Does | Owner Repo |
|------------|-------------|------------|
| Case lifecycle | YAML DSL for multi-step adaptive case plans (CMMN-inspired blackboard) | engine |
| Planning strategies | GOAP, HTN, DAG planning for case execution | engine |
| Worker dispatch | Automated task routing with capability matching | engine |
| Oversight gates | Human-in-the-loop approval for high-risk actions | engine + agency |
| Goal expressions | Declarative goal achievement criteria | engine |
| Evolution conductor | Gated improvement streams with safety validation | engine |

### Human Tasks

| Capability | What It Does | Owner Repo |
|------------|-------------|------------|
| Work items | 12-status lifecycle inbox with claim, delegate, escalate | work |
| SLA enforcement | Deadline tracking, breach policies, automatic escalation | work |
| M-of-N quorum | Multi-approver completion with group scoring | work |
| Progress tracking | Structured progress reporting on long-running tasks | work |
| Saga compensation | Rollback chains for failed multi-step workflows | work |

### Agent Communication

| Capability | What It Does | Owner Repo |
|------------|-------------|------------|
| Speech acts | 11-type message taxonomy (query, command, response, status, decline, handoff, done, failure, propose, judgment, event) | qhorus |
| Channels | Typed channels with 6 semantics (append, collect, barrier, ephemeral, last-write, broadcast) | qhorus |
| Commitments | Obligation tracking with deadline enforcement and delegation | qhorus |
| Protocol enforcement | Pluggable channel protocols (request-response, task-completion, round-robin, contribution-required) | qhorus |
| Governance acts | Corpus-based governance act detection with structured declarations | qhorus |
| Spaces | Hierarchical organisational containers for channels | qhorus |
| Presence | Ephemeral agent presence tracking with heartbeat | qhorus |
| A2A protocol bridge | Google A2A protocol with governance layer, push notifications | qhorus |
| EU AI Act compliance | 8 report types with property verification and digital signing | qhorus |
| Communication watchdogs | 11 pathology detectors (loop, stall, echo chamber, obligation fan-out, circular delegation, context pressure, delivery lag) | qhorus |
| Cluster coordination | Multi-node mesh with hash ring, heartbeat, write routing, quorum enforcement | qhorus |
| Channel delivery | AT_LEAST_ONCE delivery pump with per-participant retry and health tracking | qhorus |

### Audit & Trust

| Capability | What It Does | Owner Repo |
|------------|-------------|------------|
| Tamper-evident audit | Merkle MMR append-only ledger with hash chain verification | ledger |
| Peer attestation | ENDORSED/CHALLENGED verdicts on agent outputs with credibility scoring | ledger + qhorus |
| EigenTrust reputation | Multi-dimensional Bayesian trust scoring (Beta distribution) | ledger |
| Document signing | EU DSS 6.2 digital signatures, per-tenant keystores, 4 cloud KMS providers | platform |
| GDPR erasure | Art.17 right-to-erasure with cryptographic receipts | ledger |

### AI & Knowledge

| Capability | What It Does | Owner Repo |
|------------|-------------|------------|
| ONNX inference | Local NLI, classification, reranking, SPLADE sparse encoding | neocortex |
| RAG pipelines | 3-leg hybrid search (dense + sparse + reranking), corrective RAG, query expansion | neocortex |
| CBR | Case-based reasoning with typed features, trend detection, plan adaptation | neocortex |
| Agent memory | 7 storage backends, salience ordering, GDPR erasure | neocortex |
| Knowledge graph | Thing model with dynamic types, confidence, PAD | neocortex |
| Cognitive architecture | Goal cognition (5 phases), OCC emotions, progressive attention, personality calibration | neocortex |
| Expression engines | JQ + MVEL3 + JEXL3 with config/secret injection | platform |

### Agentic Patterns

| Capability | What It Does | Owner Repo |
|------------|-------------|------------|
| Orchestration topologies | 8 patterns: supervisor, sequence, loop, parallel, voting, debate, HTN, conditional | agency |
| Conversation protocol | Epistemic common ground, convergence detection, structured deliberation | agency |
| Social cognition | 90+ types: mood, drives, narrative identity, goals, emergence — all rendering as prompt sections | agency |
| BDI intelligence | Beliefs, intentions, coalitions, judgment framework | agency |
| Agent routing | Trust-weighted + LLM + CBR-evidence agent selection with 5 signal providers | agency |
| Prompt optimisation | Variant generation, few-shot injection, runtime customisation | agency |
| Decision narratives | Raw platform signals → human-readable accountability explanations | agency |

### Integration & Connectors

| Capability | What It Does | Owner Repo |
|------------|-------------|------------|
| Chat platforms | Slack, Discord, Teams, SMS, WhatsApp, Signal, email, Google Calendar | connectors |
| Worker runtimes | 7 transport backends: HTTP, Camel, MCP Streamable HTTP, K8s Job, GitHub Actions, Script, Scenario | workers |
| Multi-transport faults | Transport-specific fault classification converging into unified retry pipeline | workers |
| LLM fleet management | Declarative agent pools with auto-scaling, eviction SPI, Micrometer metrics | claudony |
| Remote terminal orchestration | tmux-based fleet federation, circuit breaker, crash recovery | claudony |
| OpenClaw bridge | @McpDomain tri-channel (REST + GraphQL + MCP), structural completion signaling | openclaw |
| IoT devices | Matter-aligned device abstraction, Home Assistant + OpenHAB providers | iot |
| LangChain4j extensions | CBR memory, simulation framework, template system, adaptive registry | casehub-langchain4j |

### Situational Awareness & Operations

| Capability | What It Does | Owner Repo |
|------------|-------------|------------|
| Situation detection | 5 ganglion types including meta-situations (situations watching situations) | ras |
| Signal architecture | 7 sealed ChainMode variants for composable signal routing | ras |
| Missed detection | Per-ganglion recall measurement, drift classification | ras |
| Desired state reconciliation | Domain-agnostic reconciliation with human-in-the-loop, YAML plugins | desiredstate |
| Self-managing platform | Engine case model operating against own infrastructure | ops |
| Container lifecycle | Podman SPI quad, K8s lifecycle with fabric8 | ops |

### UI & Frontend

| Capability | What It Does | Owner Repo |
|------------|-------------|------------|
| Web component framework | Data pipelines, push protocol (JDBC + Redis), OKLCH design tokens | pages |
| Scenario automation | ARIA-based hierarchical composition, MCP domain, virtual clock | pages |
| Data visualisation | 15 chart types (heatmap, density, treemap, timeline, etc.) | pages |
| Domain components | 60 shared components: work items, trust, SLA, channel activity, agent personality | mosaic |

### Data & Configuration

| Capability | What It Does | Owner Repo |
|------------|-------------|------------|
| Preferences | Scope-hierarchical business config with schema validation | platform |
| DataSource alpha network | Rete-style event routing, tenant-scoped registries | platform |
| Notifications | Full delivery pipeline: subscriptions, dispatch, digest batching, delivery tracking | platform |
| Simulation framework | Generated CDI decorators, corpus strategies, temporal events, verification | platform |
| YAML processing | Truthiness, VariableResolver, CsvParser, ForEachExpander | platform |
| PDF generation | HTML-to-PDF with PDF/A-2b conformance | platform |

---

## Application Domains

CaseHub proves its harness pattern across 8 regulated and unregulated domains:

| Application | Domain | What It Demonstrates |
|-------------|--------|---------------------|
| **AML** | Anti-money laundering | FinCEN-compliant investigation, SAR workflow, adaptive paths, GDPR erasure |
| **Clinical** | Clinical trials | GCP/FDA compliance, multi-site sub-cases, adverse event escalation, IND deadlines |
| **DevTown** | Software engineering | PR review, merge queue (batch composition/bisection), trust-weighted reviewer routing |
| **Life** | Personal automation | 6 case hubs (appointments, home, travel, care, contractors, finance), household RBAC |
| **Drafthouse** | Contract review | Multi-LLM debate, 17 MCP tools, Eidos reviewer registry, document workbench |
| **SOC** | Security operations | Multi-agent cyber incident response, trust-weighted triage, CBR-based correlation |
| **FSI Trading** | Financial services | Trading automation, overnight bot management, MiFID II/Dodd-Frank compliance |
| **QuarkMind** | StarCraft II AI | Living lab for millisecond-granularity harness patterns: 8 game platforms (SC2, Ville, Minecraft, Evennia, Sonaria, Godot, chat) |

Each application follows the same pattern: bring your domain logic, define case models in
YAML, implement risk classifiers for oversight gates, and use foundation primitives unchanged.

---

## How the Pieces Fit Together — A Typical Flow

1. **External event arrives** (Slack message, API call, sensor reading, scheduled trigger)
2. **RAS evaluates** whether the event constitutes a situation requiring a response
3. **Engine creates a case** from a YAML case definition, activating the case plan model
4. **Workers are dispatched** — automated tasks via HTTP/MCP/K8s, human tasks via work items
5. **Agents communicate** through qhorus channels with typed speech acts and commitment tracking
6. **Agency patterns orchestrate** multi-agent collaboration (supervisor, debate, voting, etc.)
7. **Every action is audited** — ledger entries with Merkle hash chains, peer attestations
8. **Trust scores update** — Bayesian reputation adjusts based on attestation outcomes
9. **Oversight gates fire** when risk classifiers flag consequential actions for human review
10. **Neocortex provides intelligence** — RAG retrieval, CBR case matching, ONNX inference
11. **UI surfaces state** — pages/mosaic components render case status, work items, trust scores
12. **Compliance evidence accumulates** — EU AI Act reports, GDPR erasure receipts, audit trails

---

## Repository Quick Reference

### Foundation (domain-agnostic, independently embeddable)

| Repo | Modules | One-liner |
|------|---------|-----------|
| **platform** | 260 | Shared SPIs: identity, preferences, notifications, expressions, ACL, credentials, agent infra, simulation |
| **ledger** | 23 | Tamper-evident Merkle MMR audit, EigenTrust reputation, GDPR erasure, cloud KMS signing |
| **work** | 32 | Human task lifecycle (12 statuses), SLA, delegation, M-of-N quorum, saga compensation |
| **worker** | 3 | Worker/Capability/WorkerFunction primitives |
| **qhorus** | 45 | Agent communication mesh: 11 speech acts, channels, commitments, governance, A2A, clustering |
| **eidos** | 15 | Agent identity: descriptors, registry, capability health, system prompt rendering, A2A cards |
| **neocortex** | 113 | ONNX inference, RAG (hybrid search), CBR, agent memory, cognitive architecture |
| **connectors** | 78 | Slack/Discord/Teams/SMS/email/Calendar, ChatPlatform SPI, notification bridge |
| **ras** | 8 | Situational awareness: ganglions, composable signals, missed detection |
| **desiredstate** | 29 | Reconciliation runtime, YAML plugins, CBR fault learning |
| **iot** | 14 | Matter-aligned device abstraction, Home Assistant + OpenHAB |
| **pages** | 37 TS + 25 Java | Web component framework, data pipelines, push protocol, design tokens |
| **mosaic** | 10 pkgs | 60 shared domain UI components |

### Orchestration

| Repo | Modules | One-liner |
|------|---------|-----------|
| **engine** | 76 | Hybrid choreography + blackboard case management, YAML DSL, planning, worker dispatch |

### Integration

| Repo | Modules | One-liner |
|------|---------|-----------|
| **agency** | 20 | Agentic orchestration (8 topologies), social cognition, conversation protocol, BDI |
| **workers** | 9 | 7 transport backends (HTTP, Camel, MCP, K8s, GitHub Actions, Script, Scenario) |
| **claudony** | 4 | LLM fleet management, remote terminal orchestration, browser workspace |
| **openclaw** | 3 | CaseHub-OpenClaw bridge, @McpDomain tri-channel |
| **ops** | 12 | Self-managing platform, container lifecycle (Podman, K8s), topology tests |
| **langchain4j** | 30 | LangChain4j enterprise extensions: CBR memory, simulation, templates |
| **chat-app** | 1 | Chat workbench (qhorus + H2) |

### Application

| Repo | Modules | Domain |
|------|---------|--------|
| **devtown** | 7 | PR review, merge queue, GitHub integration |
| **aml** | 2 | AML investigation, SAR workflow |
| **clinical** | 2 | Clinical trial coordination, adverse events |
| **life** | 2 | Personal automation, household management |
| **drafthouse** | 3 | Document review, multi-LLM debate |
| **soc** | 2 | Security operations, alert triage |
| **fsitrading** | 2 | Trading automation, regulatory compliance |
| **quarkmind** | 8 | StarCraft II AI, multi-game platforms |
| **scaffold** | 1 | Reference deployment template |

---

## Key Design Decisions

1. **Speech acts, not chat.** Agent messages are typed obligations (11 types from FIPA ACL reduction), not unstructured text. This enables formal commitment tracking, automated compliance evidence, and reproducible agent accountability.

2. **Blackboard, not DAG.** The engine uses CMMN-inspired blackboard choreography, not fixed DAG workflows. Cases adapt to changing conditions — plan items activate reactively based on state, not on predecessor completion.

3. **Trust is computed, not declared.** Agent reputation comes from Bayesian Beta distribution scoring over peer attestation outcomes, not from static role assignments. Trust evolves as agents demonstrate competence (or don't).

4. **Selective event sourcing.** The audit ledger is event-sourced (append-only, hash-chained). Current case state is JPA entities. This gives compliance without the query complexity of full event sourcing.

5. **Hexagonal architecture enforced by Maven modules.** SPI interfaces live in pure-Java `api/` modules with zero framework dependencies. Adapters (JPA, Quarkus, REST) are in separate modules. The dependency rule is structural, not aspirational.

6. **Domain apps know nothing about each other.** If a capability is useful to multiple apps, it moves to the foundation. Apps bring domain logic and plug into platform SPIs — they never reference or depend on each other.

---

## For Deep Dives

| Topic | Document |
|-------|----------|
| Full capability index with RAG-optimized chunks | [capabilities.md](capabilities.md) |
| Consumer guide (app builders) | [consumer-index.md](consumer-index.md) |
| Contributor guide (platform builders) | [contributor-index.md](contributor-index.md) |
| Architecture patterns and rationale | [ARCHITECTURE.md](ARCHITECTURE.md) |
| Application tier details | [APPLICATIONS.md](APPLICATIONS.md) |
| Lifecycle state machines | [LIFECYCLE.md](LIFECYCLE.md) |
| Channel taxonomy (FIPA ACL mapping) | [CHANNELS.md](CHANNELS.md) |
| Platform topic chunks (21 self-contained topics) | [platform/](platform/) |
| API type signatures (1,673 types across 19 repos) | [api/INDEX.md](api/INDEX.md) |
| Per-repo consumer guides | [repos/*/consumer-guide.md](repos/) |
| Per-repo contributor guides | [repos/*/contributor-guide.md](repos/) |
