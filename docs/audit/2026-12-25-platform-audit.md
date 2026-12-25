# CaseHub Platform Audit — December 2026

> **Scope:** Platform-wide capabilities, API evolution, and adoption opportunities.
> Covers Oct–Dec 2026 changes across all 31 repos. Applicable to every application repo.
>
> **Companion:** [devtown-audit.md](2026-12-25-devtown-audit.md) for devtown-specific findings.

---

## 1. Major Platform Shifts

These changes touched multiple repos and alter how app repos consume the platform.

### 1.1 ChatModel Migration (universal)

The single biggest cross-cutting change. Platform discovered that LangChain4j had
Anthropic cache support all along, invalidating the custom `AgentProvider`/`AgentBackend`
abstraction. Result: **3,300 lines of custom vendor backend code deleted.**

| What changed | Detail |
|---|---|
| `AgentProvider` → `ChatModel` | Consumers inject LangChain4j `ChatModel` and call `.chat(ChatRequest)` |
| New types | `RoutingChatModel` (model-registry routing), `ObservingChatModel` (timing/token enrichment), `CasehubTokenUsage` (thinking tokens shim), `ChatMemorySession` (multi-turn over ChatModel) |
| `@ChatTimeout` | Per-call timeout decorator, `casehub.platform.agent.chat-timeout` config (default PT2M) |
| `TimeoutChatModel` | Wraps outermost in decorator chain |
| Benchmark | ChatModel 4.5× faster than CLI subprocess backends at 50 concurrent agents |

**Migration status across repos:**

| Repo | Status | Notes |
|------|--------|-------|
| platform | Done | New infrastructure shipped |
| engine | Done | Planning/runtime LLM strategies migrated |
| agency | Done | StructuredAgentInvoker updated |
| devtown | Partial | `LlmAgentBase` migrated, `DescriptorDrivenCodeAnalysisAgent` still references `AgentProvider` |
| aml, clinical, life, soc, fsitrading, drafthouse | Done | — |

**What app repos should verify:**
1. No dead `AgentProvider` references remain
2. `TimeoutChatModel` wrapping is active
3. `modelName` wired into `ChatRequest.builder()`

Refs: platform#1205, engine blog "noosproto" series (Dec 20–24)

### 1.2 coordination-api Extraction

226 coordination types extracted from `engine-api` into a new `casehub-coordination-api`
module. Agency now depends on `coordination-api` instead of `engine-api`.

**Why it matters:** Repos that need task decomposition and coordination primitives
(`DecompositionStrategy`, `DagPlan`, `TaskNode`) no longer need the full engine on the
classpath.

**What app repos should do:** Evaluate whether they can depend on `coordination-api`
instead of `engine-api` for coordination types. Parent BOM already updated.

Refs: engine blog "noosproto" series, parent commit f527b626

### 1.3 Governance Corpus (qhorus)

Qhorus can now detect, extract, validate, and hot-load governance acts at runtime.
`IntentNormaliser` integration with 5 extraction layers and feedback adapters.
151 MCP tool methods annotated with playbook step shapes, 129 active playbook steps.

**What app repos should do:** Evaluate `IntentNormaliser` for domain-specific intent
dispatch (life already has issue #157 for this).

**Cross-cutting pattern: reflex → playbook dispatch.** The chain
`IntentNormaliser` → `ReflexEvaluator` → playbook runtime is a reusable pattern
any app repo can adopt. Recognized commands bypass LLM entirely — pattern matching
dispatches to YAML playbook steps with no LLM call on the happy path. This saves
cost, reduces latency, and provides a strong demo surface. The intent normaliser
learns per-user phrasing patterns over time, so the happy path gets wider with use.

Refs: qhorus#564–#567

### 1.4 EigenTrust as Bayesian Prior (ledger)

Ledger trust scoring now uses network position as a Bayesian prior, not a separate
score. Independence cap for anti-collusion attestation.

**Impact:** Trust scores may compute differently. App repos with trust-weighted routing
should verify scores under the new model.

### 1.5 Identity-at-the-Gate (work)

Work no longer accepts actor identity from query params. `CurrentPrincipal` injection
throughout. Any code passing actor identity via REST query params must be updated.

### 1.6 PlanItemStore → PlanModelStore Rename (engine)

Already propagated to all consumer repos. Verify no stale references remain.

Refs: engine#1395

---

## 2. New Capabilities — Ready to Adopt

Stable, documented, proven in at least one app repo.

### 2.1 Platform

#### Operation Confirmation Gates
`@RequiresConfirmation` annotation on SPI methods enforces human-in-the-loop before
sensitive operations. Fail-closed: no provider = `ConfirmationRequiredException`.
Works with YAML playbook steps too.

**App repo use cases:** Payment approvals, destructive operations, privilege escalation,
merge operations, force-push decisions, branch deletions.

Module: `casehub-platform` `confirmation/`

#### Service Connections
`ServiceConnectionProvider` reuses OAuth tokens from social login to call provider APIs
on behalf of users. Transparent token refresh. Incremental consent for missing scopes.
`@RequiresScopes` annotation auto-registers needed scopes.

**App repo use cases:** GitHub API calls, Slack API calls, calendar sync — any external
API that the user has already authenticated with.

#### Notification Pipeline (full stack)
Complete pipeline: subscription engine (alpha network matching), delivery tracking
(guaranteed delivery with retry), digest batching (interval/daily/weekly), engagement
tracking, modular targets. 15+ modules covering in-memory and JPA backends.

**App repo use cases:** Replaces ad-hoc notification mechanisms. SLA breach alerts,
status updates, outcome notifications.

#### Simulation Framework
Generated `@Decorator` wrappers for `@SimulationEligible` SPIs. Five data population
paths (inline, seed, LLM-generated, random, captured). `SimulationVerifier` replaces
`Mockito.verify()`. YAML-driven corpus. Temporal simulation drivers.

**App repo use cases:** Test infrastructure modernisation. Any SPI test using Mockito
mocks for platform SPIs could switch to simulation.

#### Secrets Management
`secrets-vault`: Vault KV reader (AppRole, K8s, JWT auth). `secrets-cache`: caching
decorator with audit and event API. Both Quarkus and Spring wiring.

**App repo use cases:** Production credential management. Replaces env vars for API keys,
tokens, and other secrets.

#### Access Control Lists
Resource-level ACL with hierarchy, group-based grants, deny entries. JPA production
backend with recursive CTE. Admin REST API with `@RolesAllowed("admin")`.

Modules: `acl-inmem/` (test), `acl-jpa/` (production)

**App repo use cases:** Repository-scoped permissions, fine-grained data access beyond
role-based endpoint access.

#### Intent Normalisation
NLP reflex pipeline for structured intent dispatch. Band promotion/demotion, confirmation
history, politeness normalisation, conjunction vocabulary.

Module: `casehub-platform` `intent-normaliser/`

**App repo use cases:** Natural language command parsing (approve, merge, escalate, etc.)

#### YAML Playbooks + Step Runtime
Declarative multi-step execution with deadline propagation, barrier/quorum steps, CSP
channel selection, agent session steps. YAML-driven with APT-generated step plugins.

Modules: `playbook-*`, `yaml-step-*`

**App repo use cases:** Workflow automation, review orchestration, merge queue sequencing.

#### Rule Language
DRL-style rule engine with variation corpus integration. MCP-normalised action mode.
`SequenceParser` maps structural sequences to typed `EventSequence`.

Modules: `rule-language-*`

**App repo use cases:** Routing rules, policy evaluation, review criteria matching.

#### Reflex Actions + Intent Normaliser (NLP pipeline)

A complete NLP command pipeline with learning capabilities:

**Intent Normaliser** (`intent-normaliser/`):
- **Band promotion/demotion** — intents graduate from CANDIDATE → PROMOTED → CONFIRMED
  based on usage evidence. Trust decay for inactive intents.
- **Per-principal calibration** — `CalibrationStore` learns per-user intent patterns
- **Variation seeding** — auto-generates phrasing variants on intent registration
- **LLM variation generation** — `LlmVariationGenerator` in agency for promoted intents
- **Politeness normalisation** — `PolitenessDegree` score adjustment strips social
  framing to find intent
- **Multi-intent decomposition** — `DecomposingIntentNormaliser` cascade decorator handles
  compound utterances ("approve PR 42 and merge queue batch 3")
- **Composed resolution** — `IntentResolution.Composed` permit, `ClauseResolution`,
  `LlmInvoker` SPI for multi-clause parsing
- **Corpus health** — `CorpusHealthReportProvider`, `CorpusHealthSnapshotter` with ring
  buffer, miss tracking, coverage score, four-outcome `IntentMetrics`
- **Parameterised templates** — derived from confirmed intents automatically
- **Conjunction vocabulary** — English patterns extracted into `ConjunctionVocabulary`

**Reflex System** (`ReflexDecision`, `ReflexEvaluator`):
- Fast-path action execution where recognised intents bypass the full case lifecycle
- `ComposedExecute` for compound reflex actions
- `evaluateComposed()` on `ReflexEvaluator` for multi-intent reflex dispatch
- Integrated into qhorus via `AgentEvent.ReflexResolved`

**Governance Act Detection** (qhorus integration):
- Governance corpus registered as IntentNormaliser intents
- `GovernanceExtractionLayer`, `GovernanceFeedbackAdapter`, `GovernanceLayerResolver`
- Structured declarations with mismatch detection
- `ConfidenceScore` SPI for match scoring
- `TextNormaliser` SPI replacing ad-hoc normalisation
- First-class `governanceLayers` YAML property with bootstrap and drift detection

**Template Registry NLP** (`template-registry-nlp-svo/`):
- SVO (Subject-Verb-Object) structured template matching

**App repo use cases:**
- Natural language command parsing (approve, merge, escalate, reject, request changes)
- Learning user-specific phrasing patterns over time
- Governance act detection in multi-agent conversations
- Fast-path reflex execution for routine operations
- Corpus health monitoring and drift detection
- **Reflex → playbook dispatch** — reflex actions can trigger YAML playbooks, creating a
  voice/text command → intent → reflex → playbook chain. Combined with the avatar speech
  pipeline (STT/TTS), this gives any app repo a voice-activated orchestration path. Example:
  a trader says "handle the flash crash" → IntentNormaliser resolves → reflex fires the
  flash-crash-response playbook with its full step sequence. Routine operations execute
  directly via reflex; high-risk operations route through `@RequiresConfirmation` first.
  Every app repo with YAML playbooks can adopt this pattern.

### 2.2 Agency

#### Deliberation Protocols

Three reusable channel projection patterns composing with qhorus:

**ConversationProjection** — Structured multi-agent conversation management.
- `CommonGroundAnalyser` — partitions discussion into established/pending/disputed
- `ConvergenceAnalyser` — detects PROGRESSING/CONVERGING/CONSENSUS/DEADLOCK/DIMINISHING_RETURNS
- `ConversationOrchestrator` — autonomous loop with pluggable `TurnPolicy`, `PromptAssembler`, `TerminationCondition`
- 4 turn policies: RoundRobin, Addressed, PointAddressed, Free
- 4 termination conditions: AllAgreed, Supervisor, ContestedEscalation, Composite

**NegotiationProjection** — Proposal/counter-proposal exchange. Bilateral and multilateral.
Configurable acceptance policies (Unanimous, Majority, Threshold).

**JudgmentProjection** — Quorum-based approval gates. Reviewers submit DONE (approve)
or DECLINE (reject). Configurable `JudgmentAgreementPolicy` (unanimous, majority, threshold).
ESCALATED outcome for orchestrator override.

**App repo use cases:** Multi-reviewer approval, structured debate, negotiation workflows.

#### Canonical PatternModel

Three front ends (YAML, annotations, Java DSL) all compile to `PatternModel` sealed
record hierarchy, then to `ExecutionModel` via `PatternModelCompiler`. `PatternModelValidator`
catches errors that used to be NPEs.

```java
PatternModel model = PatternModels.debate()
    .agents(AgentModel.worker("analyst"), AgentModel.worker("reviewer"))
    .judge(AgentModel.worker("arbiter"))
    .maxRounds(5)
    .build();
```

This is the **right way** to define multi-agent orchestration going forward.

#### Decision Narrative Pipeline

Two-level architecture: L1 heuristic accumulation (no LLM), L2 LLM synthesis.
`DecisionSignal` sealed interface with 6 permits: RoutingDecision, CbrRetrieval,
TrustAssessment, DeliberationOutcome, StepOutcome, ModelSelection.

**App repo use cases:** Human-readable explanations of routing decisions, compliance
evidence, audit trail narratives.

#### Normative Conflict Resolution

5 resolution strategies: Priority, Specificity, Recency, MostRestrictive, Escalation.
`NormSpecificity` levels: UNIVERSAL → DOMAIN → TENANT → CASE_TYPE → INSTANCE.

**App repo use cases:** Resolving competing policy rules at different scopes.

#### Advanced Routing

Five `RoutingSignalProvider` implementations:
- `PlanCompositionAnalyser` — scores by case-level outcomes
- `PredecessorAnalyser` — scores by predecessor context
- `CoordinationSignalProvider` — scores by team composition outcomes
- `DispositionAwareRouting` — personality/disposition matching
- `CbrRoutingPromptSection` — CBR outcomes for LLM routing prompts

Plus `LlmAgentRoutingStrategy` and `CbrAgentRoutingStrategy` as `AgentRoutingStrategy`
implementations.

#### Summarisation Framework

Significantly evolved since extraction from quarkmind:
- `StatefulSummariser` — framework-managed per-partition state
- `EmissionPolicy` — state-aware emission gating with composition
- `TieredContentSummariser` — volume-adaptive (verbatim/grouped/LLM)
- `KeyedSummarisationRunner` — per-key grouped summarisation

### 2.3 Neocortex

#### CBR Overhaul (typed features, similarity, adaptation)

Major rewrite of CBR primitives:

**Typed feature values** — `FeatureValue` sealed hierarchy replacing `Map<String, Object>`.
9 field types with built-in similarity: Categorical, Numeric, Text, CategoricalList,
NumericList, NestedObject, ObjectList, TimeSeries, DiscreteSequence.

**Temporal similarity** — DTW (Dynamic Time Warping) and edit distance for TimeSeries
and DiscreteSequence fields. `WarpingConstraint` sealed interface.

**Weighted scoring** — `CbrSimilarityScorer` with three-level precedence
(caller override > field spec > type default).

**Plan adaptation** — `CbrPlanAdapter` SPI + `AdaptedPlan`. Closes the CBR Reuse gap.
`CbrPlanEnsembleAnalyzer` for cross-plan structural consensus/divergence.

**Trust-weighted retrieval** — Decorator modulating scores by source trust.

**Hierarchical scoping** — `ScopeDecay` for scope-distance scoring.

**Temporal decay** — `TemporalDecay` for recency decay.

**Outcome feedback** — `recordOutcome(CbrOutcome)` with EMA confidence adjustment.
CloudEvent wiring.

Adopted by: devtown, aml, clinical, life, iot, desiredstate (6+ repos)

Refs: neocortex#84, #85, #91, #92, #131, #137, #148, #152, #153, #154

#### RAG Improvements

- **Configurable fusion** — `FusionStrategy` enum (RRF/DBSF/CC) with per-query weights
- **Corrective RAG** — `rag-crossencoder` module, `RelevanceEvaluator` SPI
- **Query expansion** — `rag-expansion` module (HyDE, step-back, multi-query fan-out)
- **Retrieval tracking** — `rag-tracking` with SQLite persistence, retention scheduling
- **Retrieval analytics** — `RetrievalAnalyzer` for quality signals, correlation graphs
- **Pre-ingestion dedup** — `DedupEmbeddingIngestor` decorator (cosine threshold 0.95)
- **Matryoshka embeddings** — truncation decorator for dimension reduction
- **BgeM3 embedder** — dense + sparse + ColBERT from single ONNX model run
- **Corpus management** — MCP domain, web capture, curation, annotations

#### Agent Memory

- **MemoryEmitter** — fire-and-forget wrapper, adopted by 5+ repos
- **Reactive tier deleted** — everything blocking now (virtual thread alignment)
- **Confidence-based retention** — `MemoryRetentionPurger` on schedule
- **SALIENCE ordering** — recency × confidence at query time
- **7 backends** — in-memory, JPA/PostgreSQL, SQLite, Mem0, Graphiti, Qdrant

#### MindMap / Knowledge Graph

`Thing` API (zero-dep entity interface) with `is()`/`as()` JDK Proxy typed access.
`MindMapStore` SPI with SQLite backend (FTS5). Dynamic type system via `TypeRegistry`.
7 built-in trait interfaces: `Personable`, `Projectlike`, `Organisational`, `Eventlike`,
`Locatable`, `Reviewable`, `Temporal`. Confidence decay, derived edges, graph analytics.

#### Entity Tokenisation

`{{entity_id:variant:surface_form}}` inline token format. Aho-Corasick surface form
scanner (`SurfaceFormTrie`). Rewrites memory text into entity tokens at store time.
CDI lifecycle with hot-reload, merge/erasure handlers.

### 2.4 Pages (UI framework)

#### Auth Infrastructure (pages-auth)
Complete authentication/credential management UI layer, migrated from mosaic:
- `AuthController` — wires components to platform OAuth + WebAuthn REST endpoints
- `SessionBridge` — auth success → tokenFn lifecycle, exponential backoff retry
- `SiteOptions.auth` — declarative session gating in YAML page definitions
- Named OAuth connections — 1..N credentials per provider per user
- Credential management — unified component merging OAuth + static credentials
- Provider admin — OAuth configuration UI
- Server-query credential injection — routes credentials through browser-fetch paths

**App repo use cases:** OAuth integration for external APIs (GitHub, Slack, etc.)

#### Graph Editor
Full visual diagram editor stack:
- `graph-core` — domain-agnostic model, stencil grammar, edit ops, persistence SPI,
  runtime overlays (badges, heatmap, highlight)
- `graph-renderer` — React Flow 12 Lit bridge, ELK layout, smart-edge routing,
  EditPolicy SPI, drag-to-splice, SVG/PNG export
- `pages-diagram-palette` — draggable stencil palette with search
- 4 domain stencils: case, HTN, SWF, org

**App repo use cases:** Workflow/case flow visualization, dependency graphs.

#### Playbook Runtime + Viewer
- `playbook-runtime` — Java backend for executing YAML playbooks
- `pages-step-viewer` — visual step progression component
- `pages-step-wizard` — horizontal progression wizard
- IntelliJ preview — JCEF split-view playbook preview with bidirectional sync
- Playbook TCK — conformance levels, shared fixtures

**App repo use cases:** Orchestration step display, review workflow progression.

#### Module Federation Plugins (Tier 2)
Three-tier plugin architecture for runtime-loaded UI extensions:
- Tier 1: Direct imports (build-time)
- Tier 2: Module Federation 2.0 (runtime, 15KB vs 500KB)
- Tier 3: Iframes (full isolation)

**App repo use cases:** Pluggable domain visualizations without build-time coupling.

#### Push Protocol Maturation
- JDBC EventStore — durable push events
- Redis EventStore — alternative durable backend
- TopicRegistry — wildcard-aware segment-trie connection tracking
- EventBroadcaster — store + fan-out to subscribed sessions

#### Data Pipeline (14 DataSource types)
rest, mutable-rest, SSE, WS, CSV, inline, join, postMessage, serverQuery, composite,
simulated, replay, recording, plus factory. Server-side pagination. CRUD via
MutableDataSource. Push-triggered re-fetch via WebSocket.

#### Editor Infrastructure
- `pages-markdown-editor` — Milkdown/ProseMirror, WYSIWYG/source/split
- `pages-document-diff` — LCS line diff, word-level highlights, minimap, heading nav
- `pages-code-editor` — CodeMirror 6, YAML/JSON/markdown
- `pages-lsp` — Language Server Protocol support
- `pages-editor-core` — shared EditableText with 16 MCP tools for LLM interaction

#### Grid Layout System (replaced rows/columns)
Coordinate-based layout model replacing the old hierarchical rows/columns structure.
384 commits. All YAML page definitions migrated from `rows:` to `grid:` format.
Old `RowNode`/`ColumnNode` types fully removed (#674).

Key capabilities:
- **Coordinate-based items** — grid items placed by (x, y, w, h) coordinates, not nested
  row/column containers. CSS Grid rendering.
- **Nested grids** — grid items can contain child grids. Cross-grid drag-and-drop with
  proportional column scaling. Pinned panels solve the displacement-chasing problem
  (item-position-based, not cursor-based).
- **Grid editing** — compaction (gravity after remove/merge/move, live during drag),
  transactional operations (atomic undo), resize handles, merge targets, split operations.
- **Fixed-width columns** — `fixedWidth` support in `GridPlacement` for items that need
  exact pixel widths regardless of grid column count.
- **Nested grid path routing** — all edit operations route through `gridPath` for correct
  targeting in arbitrarily nested grid hierarchies.

**App repo use cases:** Dashboard layouts, review workbench panels, any structured UI
composition. Replaces the old row/column model everywhere — the type system no longer
exports row/column types.

#### Workbench Primitives
- `split()` — resizable panel layouts
- `dockBar()` — IntelliJ-style tool window docking
- `hostPanel()` — registered Web Component hosting
- `FloatingWorkspace` — i3-style container tree compositor, detachable windows

#### UI Tokens + Components
- `pages-ui-tokens` — OKLCH 12-step design token system (72 colour tokens)
- `pages-ui-components` — standalone Lit components (Input, Select, Button, Badge, etc.)
- `pages-primitives` — a11y mixins (FocusTrap, RovingTabindex, KeyboardShortcut)
- `pages-schema` — schema-driven forms with nested objects, arrays, $ref, custom renderers

### 2.5 Mosaic (66 domain components)

66 domain components across 12 categories — up from the 60 cited in the platform brief.

**Key component categories:**

| Category | Count | Key components |
|---|---|---|
| Work items | 5 | work-item-inbox, work-item-detail, work-item-workbench |
| Agent configuration | 7 | agent-catalog (~120 variants), agent-personality-workbench, agent-profile |
| Trust & compliance | 7 | trust-score-panel, trust-workbench, routing-rationale, approval-gate, compliance-summary |
| Case & diagrams | 9 | casehub-diagram, case-explorer, case-dependency-graph |
| Agency & orchestration | 6 | agency-dag-viewer, execution-monitor, orchestration-workbench |
| Channel & conversation | 4 | channel-activity, conversation-viewer, commitment-viz |
| Audit & events | 5 | audit-trail-viewer, event-trail, narrative-timeline |
| Notifications & SLA | 4 | notification-inbox, sla-indicator, kpi-metric-row |
| Layout & generic | 5 | split-workbench, list-pane, detail-pane, preferences-editor |
| Evolution | 2 | evolution-config, evolution-workbench |
| Infrastructure & ops | 4 | topology-viewer, reconciliation-status, cluster-panel |
| Document review | 1 | document-workbench (9 internal panels) |
| Contributor | 3 | project-dashboard, contributor-workbench, completeness-matrix |

**Recent additions:**
- Action cards in avatar transcript (#303) — inline domain actions in conversation
- Avatar streaming rewrite (#307) — delta accumulation, EventStream + REST split transport
- PatternSource + PatternClient (#294) — orchestration pattern data projection
- YAML↔diagram scroll sync (#299) — bidirectional sync between YAML editor and visual

**Migration notes:**
- Auth UI moved to `pages-auth` (mosaic auth packages removed)
- diagram-core moved to `pages-diagram-core`
- UI primitives (event helpers, a11y mixins, SchemaForm) migrated from mosaic-core to pages
- `split-workbench` replaces the old `work-item-workbench` pattern

---

## 3. Capabilities Worth Evaluating

New but limited adoption so far.

### Platform

| Capability | Module | What it does |
|---|---|---|
| Social login + provider management | `authn-*` | JWT client secrets, device linking, multi-credential, tenant-scoped config |
| User registration | `registration-*` | Self-signup, invitations, Argon2id, HIBP breach detection |
| DecisionModel integration | epic #1144 | Typed judgment protocol, uncertainty algebra |
| Provider configuration lifecycle | connectors `provider-config-api` | Discover/configure/validate external service connections |

### Agency

| Capability | What it does |
|---|---|
| Swarm + Multi-Swarm coordination | LLM-driven team formation, experience replay, Bayesian junction tree scoring |
| Stigmergic LLM interpretation | Event-driven LLM layer alongside engine tick loop |
| Avatar speech pipeline | Full voice-interactive avatar (WebSocket, STT, TTS, endpoint detection) |

### Neocortex

| Capability | What it does |
|---|---|
| Knowledge pipeline | SQLite spatial cache, cross-source entity resolution, multi-session research |
| Cognitive index | Temporal aggregation, social comparison, domain activation |
| Entity tokenisation | Inline entity tokens in memory text, Aho-Corasick scanning |

---

## 4. Future / Experimental

| Capability | Repo | Status |
|---|---|---|
| Cognitive architecture (briefed + emergent characters) | neocortex | Active research. CAPS engine, gestation pipeline, BioML, OCC emotions |
| Cognitive TCK | neocortex | Model validation framework, grid design. Active (Dec 2026) |
| Adaptive intent pipeline | platform #1122 | Learning loop, graduated autonomy. XL/High |
| StreamingChatModel | platform #1210 | Speech integration path |
| Composed execution orchestration | platform #1155 | Sequential data flow, partial failure. M/High |

---

## 5. Cross-Repo Activity Summary (Oct–Dec 2026)

| Repo | Commits | Key themes |
|------|---------|------------|
| neocortex | 2,306 | Cognitive TCK, grid design, fitness sweep, gestation model |
| engine | 1,881 | coordination-api extraction, ChatModel migration, DataStore, durable scheduler |
| platform | 1,519 | LangChain4j alignment, provider discovery, timeout annotation, credential management |
| pages | 888 | OAuth credential flow, provider-scoped token forwarding, named connections |
| agency | 839 | ChatModel migration, deliberation protocols, stigmergy, PatternModel |
| connectors | 695 | Provider config API, fixture cleanup, ChatPlatform SPI |
| desiredstate | 564 | Plugin requires, cascade recompilation, rollback proofs |
| mosaic | 436 | Doc/CI maintenance |
| eidos | 360 | Personality, A2A cards, behavioral signals, capability specialization |
| claudony | 352 | PlanModelStore rename, fleet stabilization |
| qhorus | 289 | Governance corpus, IntentNormaliser, playbook step shapes |
| ops | 281 | Deployment topology testing, rollback resilience |
| ledger | 226 | EigenTrust-as-prior, independence cap, relevance pipeline |
| langchain4j | 140 | Doc/CI maintenance |
| quarkmind | 1,349 | SC2 physics replication (walking rules across 8 platforms) |
| devtown | 142 | ChatModel migration, evolution workers, review intelligence |
| life | 85 | ChatModel migration, CDI fixes |
| aml | 72 | ChatModel migration |
| clinical | 62 | ChatModel migration |
| fsitrading | 59 | ChatModel migration |
| soc | 57 | ChatModel migration |
| chat-app | 57 | Doc/CI |
| drafthouse | 52 | ChatModel migration, composable facets |
| scaffold | 74 | Topology catalogue, deploy-to-containers |
| openclaw | 37 | Doc/CI |
| workers | 23 | Scenario worker |
| ras | 31 | Doc/CI |
| iot | 69 | Test fixes |

**4,122 blog entries** across all repos in this period — massive institutional knowledge.

---

## 6. Known Gaps and Open Issues

| Gap | Owner | Tracking |
|-----|-------|----------|
| Implementation routing (competing TaskDefinitions) | engine | Untracked — needs issue |
| `OversightGateService` extraction to engine-api | openclaw | openclaw#31 |
| `@Version` optimistic locking for CaseInstance | engine | engine#1461 |
| Persist pendingActionGate in JPA | engine | engine#1460 |
| reachedGoalNames not persisted | engine | engine#1458, #1459 |
| Quartz multi-node clustering config | engine | engine#1457 |
| ExtractionParityTest broken by ChatModel migration | neocortex | neocortex#1462 |
| AutoForm agent-to-agent messaging | agency | agency#620 |
| Score JudgeConvergence (not boolean) | agency | agency#619 |
| EffectiveAgentResolver migration | agency | agency#599 |
| RBAC adoption | devtown | devtown#71 |

---

## 7. Recommended Adoption Priority (all app repos)

**Immediate (next session):**
1. Verify ChatModel migration is complete — no dead `AgentProvider` references
2. Verify PlanModelStore rename — no stale `PlanItemStore` references
3. Evaluate `@ChatTimeout` wrapping on all LLM calls

**Short-term (next 1–2 epics):**
4. Adopt `@RequiresConfirmation` for destructive/sensitive operations
5. Adopt Decision Narrative Pipeline for routing audit trails
6. Adopt CBR typed features (`FeatureValue` sealed hierarchy) if using CBR
7. Adopt `MemoryEmitter` if using agent memory (replaces boilerplate)

**Medium-term (next quarter):**
8. Adopt JudgmentProjection for multi-reviewer approval workflows
9. Adopt ConversationProjection for structured multi-agent coordination
10. Evaluate Notification Pipeline to replace ad-hoc notifications
11. Evaluate ACL for resource-level permissions
12. Evaluate Service Connections for OAuth-authenticated API calls
13. Evaluate Canonical PatternModel for orchestration definitions

**When ready:**
14. Evaluate MindMap/Knowledge Graph for domain entity modeling
15. Evaluate Normative Conflict Resolution for policy hierarchies
16. Evaluate Simulation Framework for test modernisation
