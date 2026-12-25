# CaseHub FSI Trading — Platform Adoption Audit

> **Date:** 2026-12-25
> **Scope:** fsitrading platform adoption audit through the trading/regulatory domain lens.
> **Companion:** [platform-audit.md](2026-12-25-platform-audit.md) (orientation),
> [app-repo-audit-instructions.md](app-repo-audit-instructions.md) (methodology).

---

## 1. Current State

### Codebase Summary

| Metric | Value |
|--------|-------|
| Modules | 2 (api + app) |
| Java source files | 366 |
| Main classes | ~160 |
| Test classes | ~100 |
| YAML playbooks | 5 |
| Simulation corpus files | 5 |
| Simulation profiles | 4 |
| Resolution documents | 5 |
| Blog entries | 16 |
| ADRs | 6 |
| Design specs | 12 |

### Dependencies (casehub modules consumed)

**api module:** `casehub-platform-api`, `casehub-platform-simulation-api`

**app module:**
- **Platform:** `casehub-platform` (runtime), `casehub-platform-api`, `casehub-platform-config`, `casehub-platform-expression`, `casehub-platform-simulation-generator` (APT), `casehub-platform-yaml-jackson`
- **Engine:** `casehub-engine`, `casehub-engine-scheduler-quartz`, `casehub-engine-work-adapter`, `casehub-engine-planning`, `casehub-engine-ledger`, `casehub-engine-persistence-memory`
- **Neocortex:** `casehub-neocortex-memory-api`, `casehub-neocortex-memory` (runtime), `casehub-neocortex-memory-jpa`, `casehub-neocortex-cognition` (runtime)
- **Agency:** `casehub-agency-core`
- **Eidos:** `casehub-eidos-org-api`, `casehub-eidos-org-memory` (runtime)
- **Ledger:** `casehub-ledger`, `casehub-ledger-jpa-common`
- **Other:** `casehub-ras-api`, `casehub-ops-api`, `casehub-ops-deployment`, `casehub-desiredstate`, `casehub-work`, `casehub-work-progress-api`, `casehub-qhorus`, `casehub-worker`, `casehub-pages-push`, `casehub-pages-push-runtime`, `casehub-pages-layout-sqlite`, `casehub-pages-npm`, `casehub-mosaic-npm`

### Platform Packages Imported

`agency` (communication, core, deliberation, governance, orchestration, perception, summarisation), `api` (context, engine, model, spi, routing), `desiredstate`, `eidos` (api, org), `fsitrading` (all), `ledger` (api, jpa, runtime), `neocortex` (memory, cbr), `ops`, `pages` (layout, push), `platform` (api, model, simulation), `qhorus`, `ras`, `work`, `worker`, `yaml` (core, jackson)

### SPI Implementations

| SPI | Implementation | Module |
|-----|----------------|--------|
| `SituationDefinitionProvider` | `FsiTradingSituationDefinitionProvider` | ras |
| `ActionRiskClassifier` | `FsiActionRiskClassifier` | platform |
| `CbrPlanAdapter` | `FsiPlanAdapter` | neocortex |
| `FsiCbrFeatureExtractor` | 5 implementations (flash crash, regime shift, risk escalation, strategy evaluation, overnight incident) | domain SPI |
| `RoutingSignalProvider` | via `FsiArenaRouting`, `FsiRiskGateRouting`, `FsiTrustRoutingPolicyProvider` | agency |
| `CorpusSourceAdapter` | `FsiResolutionGuideAdapter` | domain |
| `AffordanceProvider` | `FsiAffordanceProvider` | agency |
| `QualityDimensionScorer` | `FsiQualityDimensionScorer` | ledger |

### Open Issues (14)

| # | Title | Status |
|---|-------|--------|
| 76 | ArenaEndToEndTest fails: ledger_subject_sequence missing | Active blocker |
| 73 | TrustScoreResourceTest + MarketDataResourceTest: same issue | Active blocker |
| 64 | Epic: end-to-end adaptive playbook demonstration | Parent epic (L/Med) |
| 61 | Goal-modulated playbook selection | Open |
| 60 | CBR plan → playbook mapping | Open |
| 59 | CBR execution outcome recording | Open |
| 58 | Market regime shift playbook | Open |
| 57 | Risk escalation playbook | Open |
| 56 | Overnight incident response playbook | Open |
| 55 | Strategy evaluation cycle playbook | Open |
| 54 | Flash crash response playbook | Open |
| 53 | Simulation corpus files | Open |
| 52 | Trading step definitions YAML | Open |
| 51 | Extract trading SPI interfaces + @SimulationEligible | Open |

Issues 51-61 are children of epic #64 (C13 YAML playbooks). Issues 51-53 are structurally complete (YAML authored, tests pass) but issues remain open — the runtime engine work (StepFileCallableDispatcher) is cross-repo.

---

## 2. Broken / Stale Code

### Build Failure (Critical)

**`FsiTradingBeans.java:44` — ChatModel migration incomplete**

```
incompatible types: dev.langchain4j.model.chat.ChatModel cannot be converted to
io.casehub.platform.agent.AgentProvider
```

The `FsiTradingBeans` class was migrated to inject `ChatModel` (commit 911b12e), but `DecisionNarrativePipeline` in agency still expects `AgentProvider` in its constructor. This is a dependency version alignment issue — the agency jar on the classpath has the old constructor signature. Fix: refresh the SNAPSHOT dependency or verify the agency jar contains the ChatModel-accepting constructor.

### DefaultLlmProviderProducer — Pre-ChatModel Pattern

`DefaultLlmProviderProducer` produces `Function<String, CompletionStage<String>>` — a pre-ChatModel LLM provider pattern that returns no-op responses. This should be replaced with direct `ChatModel` injection throughout the pipeline classes that need LLM capabilities (`FsiRegimeSummariser`, `FsiNarrativeSummariser`, etc.).

### Test Failures (Known)

Issues #76 and #73: `ArenaEndToEndTest`, `TrustScoreResourceTest`, `MarketDataResourceTest` fail due to missing `ledger_subject_sequence` in the reactor build. These are integration test failures caused by Flyway migration ordering when fsitrading runs inside the casehub-all reactor.

---

## 3. Platform Adoption Opportunities

### Tier 1: Direct Fit, High Trading-Domain Value

#### T1-1. `@RequiresConfirmation` for Trade Execution (MiFID II)

**Platform audit characterization:** "Payment approvals, destructive operations" — Tier 2 generically.
**Trading reframing: Tier 1.**

MiFID II Article 17 requires human oversight for certain trade sizes and instrument classes. `@RequiresConfirmation` on `OrderExecutionService.execute()` and position change operations provides fail-closed confirmation at the SPI boundary — defense in depth alongside the existing case-based `ActionRiskClassifier`.

The existing `ActionRiskClassifier` gates at the case/worker level (high-risk actions trigger a `WorkItem`). `@RequiresConfirmation` gates at the SPI method level — if no confirmation provider is available, the operation fails closed. These are complementary, not redundant:

| Gate | Level | Failure mode | Regulatory coverage |
|------|-------|--------------|---------------------|
| `ActionRiskClassifier` | Case lifecycle | Falls through to autonomous if classifier doesn't match | Best-execution obligations |
| `@RequiresConfirmation` | SPI method | Throws `ConfirmationRequiredException` — fail-closed | "No trade without explicit authorization" |

**Practical.** Module exists and is documented. Annotate SPIs, provide a `ConfirmationProvider` that routes to the on-call trader. Effort: S/Low.

#### T1-2. `@ChatTimeout` / `TimeoutChatModel` Wrapping

A hanging LLM call during a flash crash response is catastrophic. The `DecisionNarrativePipeline` and any future LLM-powered risk assessment must have bounded execution time.

fsitrading has zero timeout wrapping on LLM calls. The platform provides `@ChatTimeout` (annotation) and `TimeoutChatModel` (decorator) with configurable `casehub.platform.agent.chat-timeout` (default PT2M).

**Practical.** Already in the platform. Apply to all ChatModel usage. Effort: XS/Low.

#### T1-3. Notification Pipeline (Replace Hand-Rolled `FsiIncidentNotifier`)

`FsiIncidentNotifier` observes CDI events and pushes via `EventBroadcaster`. This provides real-time push but lacks:
- **Guaranteed delivery** — if the WebSocket is disconnected during an overnight incident, the on-call trader never sees the alert
- **Subscription engine** — no per-user notification preferences
- **Digest batching** — no aggregation of rapid-fire events during market stress
- **Delivery tracking** — no audit trail of which alerts were delivered

The platform notification pipeline (15+ modules) provides all of these. For trading, guaranteed delivery of SLA breach alerts is a regulatory requirement — MiFID II RTS 6 requires real-time monitoring with alerting capabilities.

**Practical.** Well-documented pipeline with JPA production backend. Requires SPI implementation for trading-specific notification targets. Effort: M/Med.

#### T1-4. RAS Situation Detection Maturity

fsitrading has 3 situation definitions with simple count-based ganglion descriptors. The gap is significant:

**A. DroolsGanglion for CEP market pattern detection** — the `ras-drools` module provides stream-mode Drools with temporal windows and hot rule reload. Market patterns that need temporal reasoning:
- 3 consecutive gap-downs within 2 hours
- Sustained selling pressure (volume > 2× average for 10 minutes)
- Correlated cross-instrument moves (sector-wide selloff)
- Spread blowout (bid-ask widening past threshold for sustained period)

This was explicitly called out in CLAUDE.md's design philosophy ("Drools CEP for market patterns").

**B. RAS feedback loop** — `FeedbackConfig`, `OutcomeLedger`, `MissedDetectionRecord`, `GanglionOutcomeStatistics.recall()`. Case outcomes tune detection thresholds. For trading: a flash crash that the system missed is a `MissedDetectionRecord` — regulatory evidence that the detection system is being improved.

**C. Missed detection tracking** — REST endpoint + JPA persistence. MiFID II requires firms to demonstrate detection accuracy. This is compliance evidence.

**D. Meta-situations** — `SituationWatcherGanglion` watches other situations' changes. "Flash crash detected AND risk limit near breach" as a compound meta-situation drives escalation priority.

**Practical for A and D.** B and C are practical but require more integration work. Effort: L/Med for the full RAS maturity package.

#### T1-5. Playbook Viewer in UI

`pages-step-viewer` and `pages-step-wizard` packages are available in `.casehub-packages` but not wired into either the Trading Desk or Ops Centre pages. Five trading playbooks exist as YAML with no visual progression UI.

For overnight incident response, the on-call trader needs to see: which step the playbook is currently executing, what's completed, what's pending, and the deadline countdown.

**Practical.** Components exist. Wire `step-viewer` into the Ops Centre incident detail view. Effort: S/Low.

### Tier 2: Strong Fit, Moderate Effort

#### T2-1. JudgmentProjection for Multi-Reviewer Trade Approval

Quorum-based approval with configurable policies (unanimous, majority, threshold). Direct fit for:
- Overnight position changes requiring dual approval (risk officer + portfolio manager)
- Large trade authorization requiring N-of-M quorum
- Strategy deployment requiring risk committee sign-off

Currently, the oversight gate is single-approver via WorkItem. JudgmentProjection adds multi-reviewer semantics.

**Practical.** Agency module documented. Effort: M/Med.

#### T2-2. CBR Enhancements (TimeSeries, DiscreteSequence, Trust-Weighted Retrieval)

`FsiPlanAdapter` already uses the `FeatureValue` sealed hierarchy (NumberVal, StringVal). The gap is using the richer types:
- **TimeSeries** for OHLCV price data comparison with DTW temporal similarity
- **DiscreteSequence** for market event sequences (VOLATILE → LIQUIDITY_DROP → RECOVERY) with edit distance
- **Trust-weighted retrieval** — decorator modulating CBR scores by agent trust

The CBR feature extractors likely use Categorical/Numeric types. Upgrading to TimeSeries/DiscreteSequence would dramatically improve incident similarity matching — a flash crash with the same price pattern but different absolute levels would match correctly via DTW.

**Practical for trust-weighted retrieval.** TimeSeries/DiscreteSequence adoption requires research on feature schema design. Effort: M/Med overall.

#### T2-3. Normative Conflict Resolution for Risk Policies

5 resolution strategies: Priority, Specificity, Recency, MostRestrictive, Escalation. `NormSpecificity` levels: UNIVERSAL → DOMAIN → TENANT → CASE_TYPE → INSTANCE.

Trading has layered risk policies: global firm limits, desk-level limits, strategy-specific limits, instrument-specific limits. When a momentum strategy wants to increase exposure in a volatile instrument, the desk limit says yes, the global limit says no, and the instrument limit says reduce. `MostRestrictive` is the natural default.

**Practical.** Agency module exists. Requires modeling the risk policy hierarchy as norms. Effort: M/Med.

#### T2-4. PatternModel for Declarative Orchestration

`FsiDeliberationOrchestrator` and incident response coordination are custom Java. PatternModel provides YAML/annotation/DSL compilation to `ExecutionModel` with validation. The debate pattern for multi-agent trade consensus:

```java
PatternModel model = PatternModels.debate()
    .agents(AgentModel.worker("momentum"), AgentModel.worker("mean-reversion"), AgentModel.worker("risk"))
    .judge(AgentModel.worker("portfolio-manager"))
    .maxRounds(3)
    .build();
```

**Hand-wavy for the existing orchestration** (working code shouldn't be rewritten for no functional gain). **Practical for new orchestration patterns** that haven't been built yet.

**Unpark criteria:** when a new multi-agent coordination pattern is needed that isn't covered by the existing deliberation infrastructure.

#### T2-5. LLM Guardrails for Trading

`InputGuardrailChatModel` / `OutputGuardrailChatModel` wrap the ChatModel decorator chain with pre/post validation. Trading-specific guardrails:
- **Input:** reject prompts requesting unauthorized instruments, validate instrument identifiers
- **Output:** validate LLM-generated trade parameters are within risk limits before execution

**Practical once the ChatModel migration build is fixed.** Effort: S/Med.

#### T2-6. SituationYamlRegistrar (YAML Situation Definitions)

Since Nov 2026, RAS supports classpath YAML bootstrap for situation definitions, replacing programmatic registration. `FsiTradingSituationDefinitionProvider` could migrate to YAML:

```yaml
situations:
  fsitrading.volatility-spike:
    events: [fsitrading.condition]
    window: PT30M
    chain: count(volatile-detected, 1)
    action: notify-only
    trigger: repeating(PT5M)
```

**Practical.** Available since Nov 2026. Effort: S/Low.

### Tier 3: Worth Evaluating

#### T3-1. MindMap / Knowledge Graph for Market Domain Modeling

`Thing` API with typed traits (`Eventlike`, `Temporal`, `Reviewable`) could model instruments, strategies, market sectors, and their relationships as a durable knowledge graph. Instrument → sector edges, strategy → instrument scope edges, trader → strategy trust edges.

**Hand-wavy.** The domain model already has explicit entities. A knowledge graph adds value only when the relationships are dynamic and queried by LLM agents for context enrichment.

**Unpark criteria:** when LLM agents need to reason about instrument relationships, sector correlations, or trader-strategy affinities beyond what the explicit domain model provides.

#### T2-7. Voice-Activated Playbook Dispatch (STT/TTS + Reflex + IntentNormaliser)

The overnight scenario — the origin story of this application — has a natural voice interface. A trader working from home, woken at 3 AM by an SLA breach alert, doesn't want to open a laptop and navigate a UI. The platform provides a complete voice-to-orchestration chain:

```
Trader voice → STT → IntentNormaliser → ReflexEvaluator → playbook dispatch
```

Reflex actions can kick off playbooks. This connects three platform capabilities:

1. **Avatar speech pipeline** (agency) — STT/TTS, WebSocket, endpoint detection
2. **IntentNormaliser + ReflexEvaluator** (platform) — resolve trader phrasing to structured intents, fast-path for recognised commands. Per-principal calibration learns each trader's patterns.
3. **YAML playbooks** (already authored) — 5 trading response playbooks with concurrency, risk gates, CBR learning

"Handle the flash crash" → IntentNormaliser resolves the phrasing → reflex evaluator recognises it as a playbook trigger → `flash-crash-response.yaml` fires with its full step sequence. For routine operations ("approve the pending order"), reflex executes directly. For high-risk operations, reflex routes through the confirmation gate first.

The conversational infrastructure already exists across connectors (chat platform SPIs), neocortex (conversation memory), and mosaic (conversation-viewer, channel-activity components). The reflex system and intent normaliser are production-ready. The home-trading trend post-pandemic makes voice the natural overnight interface — no ambient noise, trader can speak freely.

**Practical.** All capabilities exist. The integration is: register trading intents with IntentNormaliser, implement `ReflexEvaluator` for trading command dispatch (including playbook triggers), wire avatar speech pipeline for voice I/O. Effort: L/Med.

#### T3-3. Simulation Framework Modernization

fsitrading has `@SimulationEligible` annotations and simulation corpus YAML, but test code still uses Mockito for SPI mocks. `SimulationVerifier` replaces `Mockito.verify()` with interaction verification against the simulation corpus.

**Practical but low priority.** Tests work. Migration is mechanical but provides marginal value until the simulation runtime is used for end-to-end scenario testing. Effort: M/Low.

#### T3-4. MemoryEmitter Adoption

Fire-and-forget memory wrapper adopted by 5+ repos. fsitrading uses lower-level `CaseMemoryStore` API directly. `MemoryEmitter` would simplify memory writing in CBR observers and outcome recorders.

**Practical.** Effort: XS/Low. Pure cleanup.

#### T3-5. Service Connections for Broker API Integration

`ServiceConnectionProvider` reuses OAuth tokens for external API calls. Would apply when fsitrading integrates with real broker APIs (Interactive Brokers, FIX protocol, market data vendors).

**Hand-wavy.** No broker integration exists yet — all market data is synthetic via `SyntheticMarketDataProvider`.

**Unpark criteria:** when real broker API integration begins.

#### T3-6. ACL for Position/Strategy Permissions

Resource-level ACL with hierarchy could gate access to positions and strategies. A junior trader sees their strategy performance; a desk head sees all strategies; risk management sees everything.

**Hand-wavy.** No multi-tenancy or user-scoped access exists yet.

**Unpark criteria:** when multi-user trading access is built.

---

## 4. Frontend Adoption

### Already Using (Substantial)

| Component/Feature | Status |
|-------------------|--------|
| `dockWorkbench` layout | Trading Desk + Ops Centre |
| `topicSource` / `composite` DataSources | Real-time push everywhere |
| `hostPanel()` for custom panels | 20+ panels registered |
| `split()` workbench | Ops Centre |
| Status bar | Both pages |
| 20+ mosaic components | Wired across both pages |
| `EventBroadcaster` push protocol | Full push stack |
| `casehub-pages-layout-sqlite` | Layout persistence |

### Missing

| Gap | Priority | Component Available? |
|-----|----------|---------------------|
| Grid layout for content pane | Tier 1 | Grid system available — compose with existing `dockWorkbench` |
| Playbook step progression viewer | Tier 1 | `pages-step-viewer`, `pages-step-wizard` — available, not wired |
| Graph editor for case flow visualization | Tier 2 | `graph-core`, `graph-renderer` — available |
| SSE DataSource for streaming market data charts | Tier 2 | SSE DataSource type exists |

#### Grid Layout + dockWorkbench Composition (Tier 1)

The Trading Desk and Ops Centre already use `dockWorkbench` for the outer shell — tool windows docked on left/right/bottom (positions, strategies, trust scores, audit trail, etc.). The content pane within the dock is where traders monitor live market data, P&L, and incident state.

The new coordinate-based grid layout system is the right model for that content pane. Traders need to rearrange their monitoring setup — P&L heatmap next to market pulse chart, position risk table above the strategy performance grid — without code changes. Grid items placed by `(x, y, w, h)` with compaction, resize handles, and cross-grid drag-and-drop deliver this.

The two compose naturally: `dockWorkbench` owns the window management (collapse, pin, resize dock panels), grid owns the content arrangement within each workspace. `fixedWidth` support in `GridPlacement` handles the common trading case where a KPI ticker strip or status bar needs exact pixel width regardless of grid column count.

#### YAML Playbook Concurrency Patterns (Tier 1 — already partially adopted)

The yaml-core step catalog's concurrency and control patterns are a natural fit for trading bot orchestration. The fsitrading flash-crash playbook already uses:
- `parallel:` — concurrent risk assessment + FIX session health check
- `forEach:` — iterate instruments with sequential risk-gated position closes
- `loop: until:` — monitoring loop with delay and max iterations
- `import:` — shared `risk-gate` and `parallel-assessment` modules
- `deadline:` with `deadline-fallback: ESCALATED` — 120-second response SLA
- `wait-state:` — human approval gate with timeout

The step catalog provides 172 production classes, 6 invoke types, a 12-position decorator chain, barrier/quorum steps, and CSP channel selection. The quorum step is particularly relevant for multi-agent strategy consensus — "wait until 3 of 5 strategy agents agree before executing." CSP channel selection maps to market event multiplexing — "respond to whichever signal arrives first: price recovery, further drop, or timeout."

What's new and not yet adopted: the `StepFileCallableDispatcher` for case→playbook runtime dispatch and `PlaybookStateMachineExecutor` for state machine execution are cross-repo engine work that gates live playbook execution. The YAML is authored and validates; the runtime is pending.

---

## 5. Unused Capabilities (Available but Not Consumed)

| Capability | Module | Why Not Used | Should Be? |
|------------|--------|-------------|------------|
| `@RequiresConfirmation` | platform confirmation/ | Unknown — existing ActionRiskClassifier may have been considered sufficient | Yes — Tier 1 |
| `@ChatTimeout` | platform | ChatModel migration incomplete | Yes — Tier 1 |
| Notification pipeline | platform notifications-* | Hand-rolled FsiIncidentNotifier exists | Yes — Tier 1 |
| DroolsGanglion CEP | ras-drools | No temporal pattern detection implemented | Yes — Tier 1 |
| RAS feedback loop | ras | No detection quality tracking | Yes — Tier 1 |
| JudgmentProjection | agency | Single-approver oversight gate | Yes — Tier 2 |
| PatternModel | agency | Custom Java orchestration works | Maybe — for new patterns |
| MemoryEmitter | neocortex | Lower-level API used directly | Yes — cleanup |
| Normative conflict resolution | agency | No layered policy model | Yes — Tier 2 |
| MindMap | neocortex | Explicit domain entities | No — not yet needed |
| IntentNormaliser + Reflex | platform | Not wired for trading intents | Yes — Tier 2 (voice-activated playbook dispatch) |
| Avatar speech pipeline | agency | Not adopted | Yes — Tier 2 (overnight voice interface for home traders) |
| SimulationVerifier | platform | Mockito used | Low priority |
| coordination-api | engine | Full engine-api needed | No — full runtime required |

---

## 6. Practical vs Hand-Wavy

### Practical (clear use case, module exists, effort estimable)

| Item | Effort | Trading Value |
|------|--------|---------------|
| Fix build (ChatModel alignment) | XS/Low | Prerequisite |
| `@ChatTimeout` wrapping | XS/Low | Critical — trading latency sensitivity |
| `@RequiresConfirmation` on SPIs | S/Low | MiFID II compliance |
| Playbook step viewer in UI | S/Low | Operational visibility |
| MemoryEmitter adoption | XS/Low | Code cleanup |
| SituationYamlRegistrar migration | S/Low | Config management |
| Notification pipeline adoption | M/Med | SLA alert reliability |
| DroolsGanglion for market CEP | M/Med | Detection sophistication |
| JudgmentProjection for multi-reviewer | M/Med | Multi-party authorization |
| Trust-weighted CBR retrieval | S/Med | Retrieval quality |
| LLM guardrails for trading | S/Med | LLM safety |
| Voice-activated playbook dispatch (STT/TTS + reflex + IntentNormaliser) | L/Med | Overnight voice interface for home traders |

### Hand-Wavy (needs research before implementation)

| Item | Unpark Criteria |
|------|-----------------|
| PatternModel for existing orchestration | New multi-agent coordination pattern needed |
| CBR TimeSeries/DiscreteSequence | Feature schema design research complete |
| MindMap for domain modeling | LLM agents need relationship reasoning |
| ACL for position permissions | Multi-user trading access built |
| Service Connections for brokers | Real broker API integration begins |

---

## 7. Recommended Priority — Sequenced Epics

### Epic 1: Build Health + ChatModel Completion (Prerequisite)
- Fix `DecisionNarrativePipeline` constructor mismatch
- Replace `DefaultLlmProviderProducer` with ChatModel injection
- Apply `@ChatTimeout` to all LLM calls
- Verify no dead `AgentProvider` references
- Fix #76 / #73 test failures

**Gate:** Build passes, all unit tests green.

### Epic 2: Regulatory Compliance Gates (MiFID II)
- `@RequiresConfirmation` on `OrderExecutionService.execute()`, position change operations
- `ConfirmationProvider` routing to on-call trader
- RAS missed detection tracking (REST endpoint + JPA)
- RAS feedback loop (outcome → ganglion quality metrics)

**Gate:** Every trade execution path has a confirmation gate. Detection quality is tracked and reportable.

### Epic 3: Situation Detection Maturity (RAS CEP)
- DroolsGanglion implementations for temporal market patterns
- Meta-situations for compound condition detection
- SituationYamlRegistrar migration
- RAS per-ganglion quality metrics

**Gate:** At least 3 DroolsGanglion rules detecting temporal patterns. YAML situation definitions.

### Epic 4: Operational Excellence (Notifications + Playbook Viewer)
- Notification pipeline adoption (replace `FsiIncidentNotifier`)
- Playbook step viewer wired into Ops Centre
- LLM guardrails for trading (InputGuardrailChatModel)
- MemoryEmitter adoption

**Gate:** SLA breach alerts have guaranteed delivery. Playbook progression visible in UI.

### Epic 5: Multi-Party Authorization + Risk Policy (Tier 2)
- JudgmentProjection for multi-reviewer approval
- Normative conflict resolution for layered risk policies
- Trust-weighted CBR retrieval
- CbrPlanEnsembleAnalyzer for cross-incident consensus

**Gate:** Large trades require quorum approval. Risk policies resolve correctly at all scopes.

### Epic 6: Voice-Activated Trading (STT/TTS + Reflex + IntentNormaliser)
- Avatar speech pipeline for voice I/O (overnight home-trader scenario)
- IntentNormaliser with trading intent registration and per-trader calibration
- ReflexEvaluator for fast-path command dispatch, including playbook triggers
- Reflex → playbook chain: voice command fires YAML playbook with full orchestration
- Routine operations (approve, query) execute directly via reflex; high-risk route through confirmation gate

**Gate:** Trader can trigger flash-crash-response playbook by voice. Routine approvals work via reflex without UI.

---

## Differences from Platform Audit Characterization

| Platform audit says | fsitrading assessment | Why |
|--------------------|-----------------------|-----|
| `@RequiresConfirmation` is Tier 2 (generic) | **Tier 1** — MiFID II Article 17 requires human oversight for trade execution | Regulatory mandate, not a nice-to-have |
| CBR typed features are "ready to adopt" | **Partially adopted** — FeatureValue used but TimeSeries/DiscreteSequence not yet | FsiPlanAdapter already on new API, but extractors need TimeSeries for OHLCV |
| Notification pipeline is "medium-term" | **Tier 1** — SLA breach alerts need guaranteed delivery | Overnight incident response has regulatory SLA requirements |
| Simulation framework is "ready to adopt" | **Tier 3** — tests work with Mockito, low migration urgency | The simulation YAML corpus is well-built; SimulationVerifier adds marginal value |
| RAS is not highlighted | **Tier 1** — market event detection is core to the trading domain | fsitrading's situation detection is primitive relative to what RAS now provides |
| PatternModel is "ready to adopt" | **Mixed** — practical for new orchestration, hand-wavy for rewriting working code | Existing deliberation orchestration works; don't rewrite for style points |
| coordination-api slimming is suggested | **Not applicable** — fsitrading needs full engine runtime | Full application, not a library consumer |
| Avatar speech pipeline is "worth evaluating" | **Tier 2** — natural overnight voice interface for home traders | Reflex → playbook chain makes voice an orchestration trigger, not just a convenience |
| IntentNormaliser listed for "NLP command parsing" | **Tier 2** — reflex-to-playbook dispatch, not just parsing | The chain from intent → reflex → playbook is the key insight; parsing alone is table stakes |
