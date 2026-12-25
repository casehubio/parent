# DevTown Audit — December 2026

> **Scope:** Devtown-specific findings — broken code, stale patterns, and adoption
> opportunities tailored to the PR review / merge queue / trust-weighted routing domain.
>
> **Companion:** [platform-audit.md](2026-12-25-platform-audit.md) for platform-wide findings
> applicable to all app repos.

---

## 1. Current State

**Modules:** 7 — domain, review, queue, merge, github, app, templates/pr-review

**SPI implementations:** 40 — rich set covering risk classification, trust routing,
exclusion policy, SLA breach, improvement evaluation, worker selection, memory emission,
message observation, and domain-specific port interfaces.

**Open issues:** 1 actionable:
- #177: Federated contributor trust — cross-org score sharing (L/High)
- ~~#200: Engine GOAP / LLM decomposition~~ — punted, no practical approach found

**Recent themes (Oct–Dec 2026):** ChatModel migration, evolution workers (calibration,
routing, SLA, gate, queue), Review Intelligence Workbench, code review audit (12+ issues
fixed), foundation SPI wiring (triage, playbooks, sub-case), GitHub write-back observers.

**Blog entries:** 73 entries (May–Nov 2026). Last entry Nov 1 — foundation SPI wiring
narrative.

---

## 2. Broken / Stale Code

### 2.1 Half-finished ChatModel migration (Critical)

`LlmAgentBase` was migrated from `AgentProvider` to `ChatModel` (commit 5986c80), but
two classes still reference the old API:

| Class | Problem |
|-------|---------|
| `DescriptorDrivenCodeAnalysisAgent` | Still imports `AgentProvider`, has `agentProvider()` override, calls `invokeWithRetry(config, MAX_RETRIES, ...)` with `AgentSessionConfig` — but `LlmAgentBase.invokeWithRetry` now takes `(systemPrompt, userPrompt, maxRetries, responseType)`. **Likely doesn't compile.** |
| `DescriptorDrivenReviewerAgentProducer` | Passes `agentProvider` to `new DescriptorDrivenReviewerAgent(agentProvider, ...)` but constructor now expects `ChatModel`. **Likely doesn't compile.** |
| `LlmReviewerAgentTest` | Still creates `AgentProvider` instances. |

**Action:** Complete the migration. File as issue, fix immediately.

### 2.2 Stale ARC42STORIES.MD

| Field | In ARC42STORIES.MD | Actual |
|-------|-------------------|--------|
| Quarkus version | 3.32.2 | 3.39.3 |
| Artifact version | `0.2-SNAPSHOT` | `0.4-SNAPSHOT` |
| Adapter module name | `casehub-work-engine-adapter` | `casehub-engine-work-adapter` |

**Action:** Update version references and module names.

### 2.3 RBAC adoption still pending

devtown#71 tracks first adoption of `@RolesAllowed` enforcement. The infrastructure
is fully built in platform (`casehub-platform-oidc`). Annotations are inert without
the OIDC module on classpath — devtown has `casehub-platform-oidc` as a dependency but
may not have wired the security extension.

**Action:** Verify `@RolesAllowed` annotations are enforced, not inert.

---

## 3. Platform Adoption Opportunities — PR Review Domain

Capabilities from the platform that directly map to devtown's domain.

### 3.1 Tier 1 — Direct fit, high value

#### JudgmentProjection (agency) → PR Approval Gates

`JudgmentProjection` is exactly the PR approval workflow. Reviewers submit DONE
(approve) or DECLINE (reject). Configurable `JudgmentAgreementPolicy` (unanimous,
majority, threshold). ESCALATED outcome for orchestrator override.

**Current devtown approach:** Hand-rolled approval coordination.
**What changes:** Replace with agency's JudgmentProjection composing with qhorus
channels. M-of-N reviewer approval becomes declarative.

#### ConversationProjection (agency) → Multi-Reviewer Coordination

`CommonGroundAnalyser` partitions reviewer discussion into established/pending/disputed.
`ConvergenceAnalyser` detects when reviewers are reaching consensus or deadlocked.
Turn policies control who speaks next.

**Devtown use case:** When multiple reviewers discuss a PR, detect convergence without
requiring explicit acknowledgment. Flag deadlocked reviews for escalation.

#### Decision Narrative Pipeline (agency) → Routing Explanations

Generates human-readable explanations of routing decisions. L1 heuristic accumulation
(no LLM cost), L2 optional LLM synthesis.

**Devtown use case:** "Why was this reviewer selected?" — compliance value, trust
transparency, auditability.

#### Operation Confirmation Gates (platform) → Merge Safety

`@RequiresConfirmation` for human-in-the-loop on sensitive operations.

**Devtown use case:** PR merge, force-push, branch deletion, merge queue batch override.

#### Intent Normaliser + Reflex Actions (platform) → Review Commands

NLP pipeline with learning capabilities. Multi-intent decomposition handles compound
commands ("approve PR 42 and add to merge queue").

**Devtown use case:** Parse reviewer commands from PR comments and chat. Per-reviewer
calibration learns individual phrasing patterns. Governance act detection flags
normative statements in review discussions.

#### CBR Typed Features (neocortex) → Reviewer Matching

`TimeSeries` features for commit frequency over time. `StructVal` for nested reviewer
profiles. `CbrSimilarityScorer` with weighted scoring. Trust-weighted retrieval.

**Devtown use case:** Richer reviewer expertise matching using temporal patterns
(how recently someone worked in an area), hierarchical scoping (team → org → global),
and trust-weighted historical cases.

#### CBR Plan Adaptation (neocortex) → Merge Queue Batching

`CbrPlanAdapter` transforms retrieved plans from past cases for the current situation.
`CbrPlanEnsembleAnalyzer` for cross-plan structural consensus.

**Devtown use case:** Merge queue batch composition — adapt past successful merge
sequences to current queue state. Learn from batch failures.

### 3.2 Tier 2 — Strong fit, moderate effort

#### Canonical PatternModel (agency) → Review Workflow Definition

YAML + annotations + DSL all compile to same `PatternModel`. Validated.

**Devtown use case:** Define PR review orchestration patterns declaratively.
Supervisor pattern for complex PRs, voting for contentious changes, debate for
architectural decisions.

#### Notification Pipeline (platform) → Review Status Notifications

Full stack: subscription engine, delivery tracking, digest batching.

**Devtown use case:** PR review notifications, merge queue status, SLA breach alerts.
Replace ad-hoc notification mechanisms with platform subscription engine.

#### Service Connections (platform) → GitHub API

`ServiceConnectionProvider` reuses OAuth tokens for API calls. Transparent refresh.
Incremental consent.

**Devtown use case:** GitHub API calls for PR data, commit status, file diffs,
write-back. Replaces custom token management.

#### ACL (platform) → Repository Permissions

Resource-level ACL with hierarchy, group-based grants, deny entries.

**Devtown use case:** Repository-scoped review permissions, merge queue access control.
Complements `@RolesAllowed` endpoint access with fine-grained resource grants.

#### Normative Conflict Resolution (agency) → Policy Hierarchy

5 resolution strategies. `NormSpecificity` levels: UNIVERSAL → DOMAIN → TENANT →
CASE_TYPE → INSTANCE.

**Devtown use case:** When org review policy conflicts with team policy conflicts with
repo rules, resolve principally. Priority, specificity, and most-restrictive strategies.

#### RoutingSignalProviders (agency) → Review Routing

5 implementations for structured routing enrichment.

**Devtown use case:** `PredecessorAnalyser` for routing based on who reviewed related PRs.
`CbrRoutingPromptSection` for CBR-informed routing. `CoordinationSignalProvider` for
team composition scoring.

#### RAG Retrieval Tracking + Analytics (neocortex) → Pattern Learning

Track which retrieved code patterns were useful in reviews. Quality signals and
correlation graphs.

**Devtown use case:** Learn which code patterns correlate with review outcomes.
Improve retrieval quality over time.

### 3.3 Tier 3 — Worth evaluating

#### MindMap / Knowledge Graph (neocortex)

`Thing` API with `Reviewable` trait interface. Dynamic type system. Confidence decay.

**Devtown use case:** Model contributor expertise, code area ownership, team
relationships as a knowledge graph. Query "who knows this area?" with confidence.

#### Entity Tokenisation (neocortex)

`{{entity_id:variant:surface_form}}` inline tokens in memory text.

**Devtown use case:** Replace literal developer names in review memory with tokens
for better entity resolution and GDPR compliance.

#### Simulation Framework (platform)

Generated `@Decorator` wrappers for `@SimulationEligible` SPIs. YAML-driven corpus.

**Devtown use case:** Modernise test infrastructure. Replace Mockito mocks for
platform SPIs with simulation decorators.

#### Secrets Management (platform)

Vault KV + caching with audit. Production credential management.

**Devtown use case:** GitHub tokens, LLM API keys in production deployment.

#### Summarisation Framework (agency)

Tiered content summarisation (verbatim → grouped → LLM). Per-key grouping.

**Devtown use case:** Summarise long PR review threads, merge queue batch histories,
and reviewer discussion outcomes.

#### BehavioralSignalStore (eidos)

Adaptive routing based on agent DECLINE/SUCCESS/VIOLATED signals.

**Devtown use case:** Learn which reviewer agents decline certain types of reviews
and route around them. Track compliance violations per dimension.

#### CapabilitySpecializationStore (eidos)

Cross-vocabulary subsumption: "a Java expert can handle a Kotlin review."

**Devtown use case:** Capability matching across programming languages and review
domains.

#### YAML Playbooks + Step Runtime (platform)

Declarative multi-step execution with deadlines, barriers, quorum steps.

**Devtown use case:** Merge queue orchestration, review workflow automation.

### 3.4 Frontend — Pages + Mosaic Components

#### Mosaic Components (21 directly relevant to PR review)

| Component | PR Review Use Case |
|---|---|
| `approval-gate` | Structured PR approval decision point with quorum |
| `routing-rationale` | "Why this reviewer?" — trust-weighted routing explanation |
| `trust-score-panel` | Reviewer trust visualization |
| `trust-feedback-display` | Trust delta after review (before/after) |
| `trust-workbench` | Composite trust visibility dashboard |
| `similarity-panel` | Similar past PRs with outcomes |
| `conversation-viewer` | Multi-reviewer discussion with convergence indicator |
| `commitment-viz` | Review obligation lifecycle visualization |
| `audit-trail-viewer` | Ledger entry viewer for review audit trail |
| `notification-inbox` | PR review notifications with subscription CRUD |
| `sla-indicator` | Review SLA countdown/breach |
| `sla-breach-policy` | Escalation tier visualization |
| `kpi-metric-row` | Review metrics dashboard |
| `evolution-workbench` | Evolution conductor for review policy tuning |
| `contributor-workbench` | Contributor intake and outcome summary |
| `agency-dag-viewer` | Visualize review orchestration DAG |
| `execution-monitor` | Live review execution state |
| `channel-activity` | Review discussion channel feed |
| `action-card-container` | Inline reviewer actions in review discussion |
| `document-workbench` | 9-panel AI-assisted code review (debate feed, diff viewer, review tracker) |
| `case-explorer` | Browse active review cases |
| `narrative-timeline` | Decision narrative visualization |

#### Pages Capabilities

| Capability | PR Review Use Case |
|---|---|
| `pages-auth` | GitHub OAuth integration, credential management UI |
| `graph-core` + `graph-renderer` | PR dependency visualization, merge queue flow diagrams |
| `pages-step-viewer` / `pages-step-wizard` | Review workflow step progression |
| `pages-document-diff` | Code diff visualization with word-level highlights, minimap |
| `pages-markdown-editor` | PR description editing, review comments |
| `pages-code-editor` | Code snippet display in review context |
| Push protocol (JDBC/Redis EventStore) | Real-time review status updates |
| Module Federation (Tier 2) | Pluggable review visualization without build coupling |
| Grid layout system | Coordinate-based dashboard layout replacing rows/columns. Nested grids, cross-grid drag, compaction, fixed-width columns. 384 commits. |
| `pages-schema` | Review configuration forms |
| `pages-table` | PR list, review queue, merge queue batch display |
| `split()` / `dockBar()` / `hostPanel()` | Review Intelligence Workbench layout |
| `pages-ui-tokens` | OKLCH design token system for consistent styling |

---

## 4. Unused Platform Capabilities

Capabilities devtown has access to (via dependencies or available as compile deps)
but does not currently use:

| Capability | Available in | Status in devtown |
|---|---|---|
| CloudEvents | `casehub-platform-api` | Not used — domain events are CDI only |
| AccessControlProvider (ACL) | `casehub-platform` acl modules | Not a dependency |
| ChatPlatform SPI | `casehub-connectors` | Has `connectors-core` but not ChatPlatform |
| DesiredState reconciliation | `casehub-desiredstate` | Not a dependency |
| Corrective RAG (CRAG) | `casehub-neocortex` rag-crag | Not a dependency |
| CapabilitySpecializationStore | `casehub-eidos` | Not used |
| BehavioralSignalStore | `casehub-eidos` | Excluded in test profiles, not used in prod |
| ChannelProjection | `casehub-qhorus` | Not used |
| Notification subscription engine | `casehub-platform` subscriptions | In-mem in test scope only |
| CaseChannelLayout (normative) | `casehub-engine-api` mesh SPIs | Not used |
| MeshParticipationStrategy | `casehub-engine-api` mesh SPIs | Not used |
| AgentProviderChatModel bridge | `casehub-platform-agent-langchain4j` | Not a dependency |
| RoutingSignalProvider | `casehub-engine` | Not used |
| WorkerCredential + rights model | `casehub-engine` | Not used |
| Real worker runtimes (HTTP, MCP, K8s) | `casehub-workers` | Not a dependency — uses NoOp |
| Intent normaliser | `casehub-platform` | Not a dependency |
| Reflex actions | `casehub-platform` | Not a dependency |
| Confirmation gates | `casehub-platform` | Not a dependency |
| Service connections | `casehub-platform` | Not a dependency |
| Simulation framework | `casehub-platform` | Not a dependency |
| Decision narratives | `casehub-agency` | Not used |
| Deliberation protocols | `casehub-agency` | Not used |
| PatternModel | `casehub-agency` | Not used |
| Normative conflict resolution | `casehub-agency` | Not used |
| CBR typed features | `casehub-neocortex` | Partial — uses CBR but not typed FeatureValue |
| CBR plan adaptation | `casehub-neocortex` | Not used |
| MindMap knowledge graph | `casehub-neocortex` | Not a dependency |
| Entity tokenisation | `casehub-neocortex` | Not a dependency |

---

## 5. Recommended Priority

### Immediate (fix broken code)
1. Complete ChatModel migration — fix `DescriptorDrivenCodeAnalysisAgent` and producer
2. Update ARC42STORIES.MD version references
3. Verify `@RolesAllowed` enforcement (devtown#71)

### Next epic
4. Adopt JudgmentProjection for PR approval gates
5. Adopt Decision Narrative Pipeline for routing audit trails
6. Adopt `@ChatTimeout` on all LLM calls
7. Adopt CBR typed features (`FeatureValue` sealed hierarchy)
8. Evaluate Intent Normaliser + Reflex Actions for review command parsing

### Medium-term
9. Adopt ConversationProjection for multi-reviewer coordination
10. Adopt Confirmation Gates for merge safety
11. Adopt Notification Pipeline for review status
12. Adopt Service Connections for GitHub API
13. Evaluate Canonical PatternModel for review workflow definition
14. Evaluate CBR Plan Adaptation for merge queue batching

### When ready
15. Evaluate MindMap for contributor expertise graph
16. Evaluate ACL for repository permissions
17. Evaluate Normative Conflict Resolution for policy hierarchy
18. Modernise tests with Simulation Framework
