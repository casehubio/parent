# casehub-mosaic — Consumer Guide

> Shared, domain-aware UI components for CaseHub applications — compose blocks into domain-specific dashboards without coupling to any single app's model.

**GitHub:** [casehubio/casehub-mosaic](https://github.com/casehubio/casehub-mosaic)
**Tier:** Platform (shared UI layer)

---

## Purpose

casehub-mosaic provides reusable Web Components that multiple CaseHub applications share. Each component consumes `casehub-pages` APIs (`registerPanel`, `pages-event`, dataset contracts) but knows nothing about a specific app's domain model.

Domain-aware but app-agnostic — components know about trust scores, case timelines, channel activity, work items, and audit trails, but not about AML investigations, clinical trials, or governance processes. Applications compose these blocks into domain-specific dashboards.

---

## Module Structure

### Core Packages (`packages/`)

| Package | npm name | Purpose | Maturity |
|---------|----------|---------|----------|
| `packages/mosaic-core` | `@casehubio/casehub-mosaic-core` | Domain types (trust, commitment, orchestration, conversation, work-item, pattern category), event helpers (re-exported from pages-component), CommitmentStatePill, StatusBadge (generic status pills), status registry (`lookupStatus`/`registerStatus` with 14 built-in domains), `stateCategoryStyles`. Generic utilities (DataSourceMixin, TrendSourceMixin, renderSparkline, EventStreamController, SharedTimerController, confirm dialog, renderPropertyTree, pulseAnimation, fetchSource, EMPTY_DATASET) have moved to `@casehubio/pages-*` packages — re-exported here for backward compatibility. | Beta |
| `packages/mosaic-schema` | `@casehubio/casehub-mosaic-schema` | Auto-generated Zod schemas for mosaic component properties. AgencyComponentRegistry maps element tag names to Props interfaces. ts-morph generator reads source, produces per-component schemas + `agencyComponentSchemaMap`. Staleness and registry completeness tests. | Beta |
| `packages/agent-avatar-2d` | `@casehubio/agent-avatar-2d` | 2D avatar rendering — composable SVG parts system with layered builder (body→costume→head→hair→face→props), 48 archetype configs (12 families × 4 sub-archetypes), 4 collections (Mythic parts-based, Chibi/Donut Creek/Neon fixed SVG), collection registry, compact avatar identity codes. | Beta |
| `packages/avatar` | `@casehubio/avatar` | 3D/speech avatar — WebSocket-controlled avatar panel with speech synthesis, transcript display, conversation turns. Components: `casehub-avatar`, `casehub-avatar-panel`, `casehub-speech`, `casehub-transcript`. | Beta |
| `packages/agent-viewer` | `@casehubio/agent-viewer` | Agent visualization — eidos-view (agent descriptor with disposition bars, capabilities, goals), agent-card (compact reference), human-work-item-card, coordination-pipeline-view, agent-viewer (tabbed drill-down with exhaustive PatternCategory dispatch), 15 pattern views by category, PatternViewMixin + patternViewStyles shared infrastructure. | Beta |
| `packages/graph-stencil-case` | `@casehubio/graph-stencil-case` | Case domain adapter, structural stencils (binding, worker with function type badge, milestone, goal, subcase), YAML editor (add/remove/edit/switchTarget/switchFunctionType/switchMcpTransport/switchModelProvider), worker-function module (type detection, config interfaces, form renderers), RuntimeAdapter (`toDecorations`), persistence SPI (`GitHubBackend`). | Beta |
| `packages/graph-stencil-swf` | `@casehubio/graph-stencil-swf` | SWF domain adapter (`toSwfGraph` — dual YAML walk with SDK `buildFlatGraph`, type prefixing, degraded mode), 10 typed stencils + generic fallback, edge types (flow, switch-case), `applySwfPropertyEdit`, `swfTaskSchema`, `createSwfThumbnailRenderer`. Uses `@openworkflowspec/sdk`. | Beta |
| `packages/graph-stencil-htn` | `@casehubio/graph-stencil-htn` | HTN/DAG domain adapter — `dagToGraph` (DagPlanSnapshot→GraphModel), `dagToDecorations` (runtime state→decorations), `nodeStatesToTaskStates`, dag-node stencil with join indicators and executor badges, HTN YAML adapter. | Beta |
| `packages/graph-stencil-org` | `@casehubio/graph-stencil-org` | Eidos org domain adapter — `toOrgGraph` (YAML→GraphModel with compound nodes), `toOrgYaml` (roster+relationships→YAML), 2 stencils (org-unit, org-agent), 6 edge types (per RelationshipKind), CST-preserving YAML editor, edit policy, OrgLayoutEngine with sizing classifier. | Beta |
| `packages/lsp-schemas` | `@casehubio/lsp-schemas` | LSP format registrations for YAML language server — case definition, SWF, HTN, and org formats. Wraps `createSchemaRegistry` from `@casehubio/pages-lsp`. | Beta |

**Note:** `diagram-core` has migrated to `@casehubio/pages-diagram-core` in casehub-pages. DiagramBaseMixin, DiagramToolbar, DiagramProperties, and form utilities are now imported from the pages package directly.

### Components (`components/`)

**Layout & generic:**

| Component | Purpose | Maturity |
|-----------|---------|----------|
| `split-workbench` | Generic split-pane layout shell — draggable divider, localStorage-persisted ratio, CSS container query responsive mode (single-panel below 768px), selection coordination via pages-event topics | Beta |
| `list-pane` | Data list wrapping `<pages-table>` — paginated mode, single selection, client-sort/filter, emits selection events | Beta |
| `detail-pane` | Tabbed detail view — lazy tab panel creation, keyboard tab navigation, receives selected item via topic events | Beta |
| `grouped-data-view` | Grouped data view — items grouped by column key with per-group pages-table rendering | Beta |
| `preferences-editor` | Preferences editor — tree-table UI for scope-aware preference management | Beta |

**Work items:**

| Component | Purpose | Maturity |
|-----------|---------|----------|
| `work-item-inbox` | Work item inbox — queue pill bar, filter bar, SSE lifecycle, three-tab perspective (My Work / Claimable / All) | Beta |
| `work-item-detail` | Work item detail panel — action bar, activity tab, relations tab with semantic type inverses | Beta |
| `work-item-workbench` | Full workbench — split-pane layout with inbox and detail, keyboard shortcuts | Beta |
| `worker-task-pane` | Worker task pane — specialist task queue with context tabs, workspace registry, response/claim/decline form, optional SSE push | Beta |
| `work-item-row` | Single work item row (legacy — inbox now uses pages-table) | Deprecated |

**Agent configuration:**

| Component | Purpose | Maturity |
|-----------|---------|----------|
| `agent-catalog` | Agent template catalog — browsable grid of pre-built agent configs (8 professions, 42 roles, ~120 variants), fuzzy search, featured picks, emits `catalog:template:selected` | Beta |
| `agent-manifest-editor` | Agent manifest editor — LLM provider/model/credential configuration, provider presets (Anthropic/OpenAI/Google/Ollama), model alias configuration, inference sliders, test connection, manifest YAML preview | Beta |
| `agent-personality-workbench` | Agent personality workbench — tabbed composition of agent-catalog (Templates) and avatar-step (Advanced) with shared agent-profile-panel, collection bar, group toggle | Beta |
| `agent-profile` | Agent profile — compact agent identity display | Beta |
| `agent-profile-panel` | Agent profile panel — personality profile display with profession/role/framework pickers (MBTI, Enneagram, DISC, SDI, Belbin, Big Five), lock toggles, disposition axes, behavioral tendencies | Beta |
| `agent-relationship-editor` | Agent relationship editor — three-tab view (Table/Arc/Diagram) for org relationships, grouped-by-kind CRUD, SVG arc diagram, org-diagram composition | Beta |
| `avatar-step` | Avatar personality wizard step — faceted personality selector (6 frameworks), profession presets, 4 avatar collections, archetype grid with filtering, disposition derivation | Beta |

**Notifications & SLA:**

| Component | Purpose | Maturity |
|-----------|---------|----------|
| `notification-inbox` | Notification inbox — bell with unread badge, inbox with tabs/filters/SSE, subscription list CRUD | Beta |
| `sla-indicator` | SLA deadline indicator — countdown, breach state, escalation badge, threshold-based colour transitions | Stable |
| `sla-breach-policy` | SLA breach escalation tiers — active tier highlighting, optional live countdown | Beta |
| `kpi-metric-row` | KPI metric cards — responsive grid with sparklines, trends, status colours, density property | Stable |

**Trust & compliance:**

| Component | Purpose | Maturity |
|-----------|---------|----------|
| `trust-score-panel` | Agent trust score visualisation — SVG gauge, trend lines, per-capability breakdown, compact badge mode | Beta |
| `trust-feedback-display` | Post-gate trust score delta — decision, attestation, trust before/after with compact mode | Beta |
| `trust-workbench` | Composite trust visibility — score panel + list-pane (left), routing rationale + feedback (right) in split-workbench | Beta |
| `routing-rationale` | Trust-weighted routing decision explanation — score vs threshold, alternatives, phases | Beta |
| `similarity-panel` | Similar past cases — similarity scores, outcomes, resolution times via pages-table | Beta |
| `compliance-summary` | Regulation compliance grid — status badges, evidence links via pages-table | Beta |
| `approval-gate` | Approval gate — structured decision point with quorum, evidence slots, SLA integration | Beta |
| `gdpr-erasure-action` | GDPR data erasure form — three-phase (input/confirmation/receipt), customisable subject label and reason options | Beta |

**Case & diagrams:**

| Component | Purpose | Maturity |
|-----------|---------|----------|
| `casehub-diagram` | Visual diagram editor for CaseDefinition YAML — extends DiagramBaseMixin, case-specific palette, property panel, structural editing, runtime overlay with status badges | Beta |
| `case-flow-viewer` | Read-only case flow DAG viewer — extends DiagramBaseMixin in readonly mode, trust score pills, adaptive decision badges, parallel group ELK partitioning | Beta |
| `case-explorer` | Composable case explorer — universal entity browser with registration, state/command SPI, management actions | Beta |
| `case-dependency-graph` | Case relationship graph — force-directed graph of case relationships, relationship type registry, edge type filter toolbar, DOT export | Beta |
| `swf-diagram` | Standalone SWF workflow diagram — extends DiagramBaseMixin, schema-driven property editing, degraded mode banner | Beta |
| `org-diagram` | Eidos org structure diagram — extends DiagramBaseMixin, LayoutEngine-driven layout (10 ELK strategies), stencil palette, property panel, chip bar toggles (ESC/SUP/ATT/LGD) | Beta |
| `htn-diagram` | HTN task diagram — extends DiagramBaseMixin for HTN/DAG task network visualization | Beta |
| `diagram-workbench` | Diagram workbench — split-pane composition of casehub-diagram + swf-diagram with worker drill-down | Beta |
| `desired-state-graph` | Desired state graph — deployment topology with desired-vs-actual state decorations, adapter and toolbar | Beta |

**Agency & orchestration:**

| Component | Purpose | Maturity |
|-----------|---------|----------|
| `agency-dag-viewer` | DAG execution graph viewer — read-only graph with ELK layout, dispatch mode badge, summary stats, staleness timer | Beta |
| `agency-decomposition-tree` | HTN decomposition tree — recursive ARIA tree for CompoundTask/DecompositionMethod/children hierarchy, strategy badges | Beta |
| `agency-plan-item-tree` | PlanItemDefinition tree — recursive ARIA tree for Primitive/Compound hierarchy, CompletionSemantics badges, DispatchMode pills | Beta |
| `agency-plan-model-dashboard` | CasePlanModel dashboard — card-based grid: agenda table, focus area, resource budget, sub-case list, progress bars | Beta |
| `execution-monitor` | Execution monitor — SSE-driven live execution state with agent roster, pattern badge, staleness detection | Beta |
| `orchestration-workbench` | Orchestration workbench — execution monitor + audit timeline in split-workbench | Beta |

**Channel & conversation:**

| Component | Purpose | Maturity |
|-----------|---------|----------|
| `channel-activity` | Qhorus channel activity — message feed with sender grouping and threading, channel nav, member panel, speech-act badges | Beta |
| `commitment-viz` | Commitment lifecycle visualization — state pills, transition badges, range bars (compact/detailed modes) | Beta |
| `conversation-viewer` | Conversation protocol viewer — convergence indicator, common ground panel, point list, point detail, conversation workbench | Beta |
| `action-card-container` | Action card container — wraps domain components inline in conversation transcript, ARIA article role, fallback renderer for unregistered types | Beta |

**Audit & events:**

| Component | Purpose | Maturity |
|-----------|---------|----------|
| `audit-trail-viewer` | Audit trail viewer — ledger entries with pages-table, Merkle verification banner, attestations, GDPR erasure handling | Beta |
| `event-trail` | Event trail — composable event list with pages-filter-bar + pages-table, client-side chip/entity filtering, dual data mode | Beta |
| `agency-timeline` | CaseHub timeline — extends PagesEventTimeline with tenancy header mapping and domain strategies | Beta |
| `summarisation-timeline` | Summarisation pipeline timeline — four-lane viewer (L1 events, L2 episodes, L3 phases, L4 narrative) with density clustering, SVG lineage overlay, brush zoom | Beta |
| `narrative-timeline` | Narrative timeline — narrative-level timeline visualization | Beta |

**Evolution:**

| Component | Purpose | Maturity |
|-----------|---------|----------|
| `evolution-config` | Evolution conductor components — deny-pattern-editor, watch-pattern-editor, gate-policy-editor, EvolutionStreams, EvolutionInbox | Beta |
| `evolution-workbench` | Evolution conductor dashboard — KPI summary bar + tabbed content (Streams, Inbox, Audit, Configuration, Health) | Beta |

**Infrastructure & ops:**

| Component | Purpose | Maturity |
|-----------|---------|----------|
| `service-card` | Per-service health card — status badge, replicas, image, per-cluster deployment status | Beta |
| `cluster-panel` | Cluster management panel — cluster list, registration form, connectivity test, delete | Beta |
| `reconciliation-status` | Desired vs actual reconciliation — per-cluster sections with per-node status grid, SSE push updates | Beta |
| `dimension-dashboard` | Multi-dimension status dashboard — N dimensions with severity badges, active response counts | Beta |
| `topology-viewer` | Service dependency DAG — topology graph with status-coloured nodes, replica badges, edge labels | Beta |

**Sessions:**

| Component | Purpose | Maturity |
|-----------|---------|----------|
| `session-list` | Session list — claudony session table with status badges, inline spawn form, delete/restart actions | Beta |
| `session-detail` | Session detail panel — tabbed view: Terminal, Git, Health, Events tabs | Beta |
| `session-workbench` | Session workbench — split-pane layout with session list and detail panels | Beta |

**Connection & identity:**

Auth UI components (OAuth, passkeys, login, provider registry) have moved to `@casehubio/pages-auth`.
See the [pages-auth package](https://github.com/casehubio/casehub-pages/tree/main/packages/pages-auth).

**Document review:**

| Component | Purpose | Maturity |
|-----------|---------|----------|
| `document-workbench` | Document review workbench — 9 panels for AI-assisted document review: debate feed, document diff, timeline, review tracker, brainstorm options/picker, context gauge, doc picker, workspace status | Beta |

**Project & contributor:**

| Component | Purpose | Maturity |
|-----------|---------|----------|
| `project-dashboard` | Project dashboard — layer summary with health indicators, overall project health computation | Beta |
| `completeness-matrix` | Completeness matrix — coverage grid showing completeness across dimensions | Beta |
| `contributor-workbench` | Contributor workbench — intake classification, contributor detail, outcome summary | Beta |

**Maturity levels:**
- **Stable** — API locked, used in production apps, full test coverage
- **Alpha** — scaffold or stub; adapter methods return empty models, stencils defined but not yet rendered
- **Beta** — API stable, tests exist, used in staging apps or feature-flagged in prod
- **Deprecated** — being replaced, do not use in new code

---

## Key Components for App Builders

### split-workbench + list-pane + detail-pane

Generic split-pane architecture replacing the monolithic work-item-workbench pattern. Three composable components:
- `<split-workbench>` — draggable divider, responsive single-panel mode, selection coordination via topic events. Accepts children via named slots (`list`, `detail`, `header`).
- `<list-pane>` — wraps `<pages-table>` with DataSourceMixin, emits selection events
- `<detail-pane>` — lazy tab panel creation via `TabDefinition[]`, receives items via selection events

New compositions should use split-workbench + list-pane + detail-pane (work-item-workbench still exists but is the older pattern).

### grouped-data-view

Grouped tabular data with configurable visual modes — three presets (sectioned, spreadsheet, list) via `<pages-grouped-view>`. Custom group ordering, styling callbacks, expand/collapse.

### channel-activity

Qhorus channel activity — twelve sub-elements covering the full messaging lifecycle: feed (message grouping, threading, auto-scroll), individual messages, reactions, input with speech-act type selector, emoji picker, threaded replies, channel navigation (sidebar/dropdown modes), member panel with presence, topic bar, task/artifact/correlation panels. DOMPurify + marked for markdown rendering. Convenience wrapper: `<agency-channel-activity>` composes nav + feed + input + topic-bar in split-workbench with a tabbed sidebar (members/tasks/artifacts/correlations). Accepts a `PushController` (transport-agnostic — SSE, WebSocket, or test stubs) and creates domain controllers internally. Three tiers: standalone, panel-hosted via `configure()`, inline data mode. Extension points: `formatSender`, `renderContent`, `renderContextHeader`, `renderError`, `allowedTypes`/`deniedTypes` filtering, `showCreate`/`showDelete` toggles.

### notification-inbox

Notification UI — bell with unread badge, inbox with tabs/filters/SSE, subscription list CRUD, subscription editor (schema-driven form), channel preferences (per-channel delivery mode/digest/groupBy/quiet hours), mute list, snooze control, notification preferences container.

### status-badge

Generic status pill for any domain's state enum. Replaces ad-hoc `_statusColors` records. Uses the status registry (`lookupStatus`) for state-to-category mapping and `stateCategoryStyles()` for colours.

```html
<status-badge domain="case" state="RUNNING" showIcon></status-badge>
<status-badge domain="workitem" state="ASSIGNED" size="md"></status-badge>
<status-badge state="COMPLETED"></status-badge> <!-- cross-domain default -->
```

| Property | Type | Default | Description |
|----------|------|---------|-------------|
| `state` | `string` | — | The state value to display |
| `domain` | `string` | — | Optional domain for domain-specific rendering |
| `size` | `'sm' \| 'md'` | `'sm'` | Pill size |
| `showIcon` | `boolean` | `false` | Show state icon |

Built-in domains (14 in mosaic-core): `case`, `task`, `workitem`, `work`, `milestone`, `outcome`, `group`, `sla`, `node`, `session`, `commitment`, `execution`, `agent`, `pattern`. Additionally, `conversation` and `epistemic` are registered by conversation-viewer.

### audit-trail-viewer

Ledger entry viewer — pages-table rendering, Merkle verification banner, attestations, actor/type/date filters, GDPR erasure handling.

### agency-timeline

CaseHub timeline — extends `PagesEventTimeline` from `@casehubio/pages-viz`. Adds only `configure()` override for WorkIdentity tenancy header mapping. All generic timeline capabilities (self-fetch, pagination, layouts, rendering) are in PagesEventTimeline. Domain strategies: event chronology, state progression, commitment lifecycle, orchestration events.

### trust-score-panel

Trust score visualisation — SVG gauge, per-capability breakdown table, trend sparkline (via TrendSourceMixin), maturity badges, compact badge mode.

### case-explorer

Composable case explorer — universal entity browser with registration-based entity types. Generic sub-components: entity-list, entity-detail (three-tier renderer resolution), entity-tree (collapsible hierarchy, ARIA tree, lazy loading), entity-command-bar (dynamic commands with confirmation). Presets for case instances, workers, case definitions, gates, and channels. Domain customisation via `columnRenderers`, `detailRenderer`, `detailRendererMap`, `nodeRenderer`, `filters`.

### document-workbench

Document review workbench for AI-assisted document review workflows. Nine panels:

| Element | Tag name | Purpose |
|---------|----------|---------|
| DebateFeed | `<debate-feed>` | Streaming debate entries with round dividers, agent labels (REV/IMP/HUMAN/SUPERVISOR/MODERATOR/SELECTOR), entry types (RAISE/AGREE/COUNTER/DISPUTE/QUALIFY/FLAG_HUMAN/DECLINED/MEMO/SUB_TASK_*/RESTART_CONTEXT/COMMENT/HUMAN_OVERRIDE/REPRIORITISE/VERIFIED/DEFERRED), auto-scroll, point selection |
| DocumentDiff | `<document-diff>` | Side-by-side markdown diff viewer with split/unified modes, line-level and word-level diff highlighting, scroll sync via heading anchors, minimap in divider gutter, diff navigation (next/prev), drag-and-drop file loading, section highlight/scroll-to-location API |
| DocumentTimeline | `<document-timeline>` | Horizontal snapshot timeline for debate rounds — click/shift-click to select comparison range, review-tracker trail highlight integration |
| ReviewTracker | `<review-tracker>` | Review point tracker derived from debate entries — progress bar, point status (OPEN/ACTIVE/AGREED/PENDING_HUMAN/DECLINED/DISPUTED/VERIFIED/DEFERRED/HUMAN_OVERRIDE), filter resolved, agent trail, inline comment/override/priority actions, batch accept/defer for low-priority points |
| ContextGauge | `<context-gauge>` | LLM context window usage indicator — percentage bar with threshold warning, tooltip with contribution/window/message stats |
| DocPicker | `<doc-picker>` | Document slot picker dropdown — select documents for A/B comparison, updates via `documents-changed` and `comparison-changed` events |
| BrainstormOptions | `<brainstorm-options>` | Brainstorm option cards — display/recommend/eliminate/select options, converged/ended states, status badges |
| BrainstormPicker | `<brainstorm-picker>` | Brainstorm session switcher dropdown — lists active sessions, emits `brainstorm-session-selected` |
| WorkspaceStatus | `<workspace-status>` | Agent workspace progress indicator — elapsed timer, agent status text, round/cost tracking, terminal state dot |

All document-workbench panels use `configure(props)` for hostPanel integration and listen to pages-event topics for streaming data.

### session-workbench

Session workbench for claudony session management — composes session-list + session-detail in split-workbench. Session-list provides status badges (ACTIVE/WAITING/IDLE), inline spawn form, delete/restart actions. Session-detail provides tabbed view with Terminal (polling), Git (branch/PR/checks), Health (port status), Events (SSE) tabs.

### commitment-viz

Commitment lifecycle visualization — transition badges (`commitment-transition-badge`), range bars (compact/detailed modes), `decorateCommitmentRanges` pure function for feed decoration metadata. Uses the 7-state commitment model (OPEN/ACKNOWLEDGED/FULFILLED/FAILED/DECLINED/DELEGATED/EXPIRED). Props-driven, decoupled from channel-activity.

### conversation-viewer

Conversation protocol viewer — structured deliberation UI rendering convergence state, epistemic common ground, and conversation points. The protocol lens over structured conversations that raw message feeds (channel-activity) and document-specific views (document-workbench) do not provide.

Five components:
- `<agency-convergence-indicator>` — horizontal status bar showing convergence state (colour) and confidence (fill level). Sizes: `sm` (inline) and `md` (full with label).
- `<agency-common-ground-panel>` — three-column layout partitioning facts by epistemic status (Established / Pending / Disputed). Responsive collapse below 500px.
- `<agency-point-list>` — scrollable list of conversation points grouped by round, with single-selection via pages-event topics.
- `<agency-point-detail>` — thread view for a single point showing entry cards, sub-task findings, obligation chains (via commitment-viz), and flags.
- `<agency-conversation-workbench>` — convenience split-workbench wrapper composing all panels. Left: convergence indicator + point list. Right: point detail (when selected) or common ground panel (when not). KeyboardShortcutMixin (Escape deselects), LiveRegionMixin for accessibility, stale selection guard, `configure()` for hostPanel integration.

Data delivery is property-based (`conversationState: ConversationState`) — host app owns fetching. Extension points via render callbacks (`renderPoint`, `renderEntry`, `renderFact`) per PP-20260713-8ea1af.

### Action cards in conversation transcript

Action cards embed existing mosaic domain components inline in the avatar conversation transcript. When an agent creates a task, triggers an approval gate, or performs a domain action, the result renders as a rich interactive card — not raw JSON.

**Usage:** Add `ActionCardTurn` entries to the transcript's `turns` array:

```typescript
import type { ActionCardTurn } from '@casehubio/mosaic-avatar';

const turn: ActionCardTurn = {
  role: 'avatar',
  text: 'Created work item: Review Q4 compliance report',
  status: 'final',
  type: 'action-card',
  cardType: 'work-item',
  cardData: { id: '42', title: 'Review Q4 compliance report', status: 'ASSIGNED' },
  sourceToolCall: { toolName: 'life/tasks/create' },
};
```

**Built-in card types:** `work-item` (`agency-work-item-detail`), `approval-gate` (`agency-approval-gate`), `commitment` (`commitment-range-bar`), `gdpr-erasure` (`agency-gdpr-erasure-action`).

**Custom card types:** Register at app bootstrap:

```typescript
import { registerActionCard } from '@casehubio/mosaic-avatar';
import { html } from 'lit';

registerActionCard('my-custom-card', (ctx) => html`
  <my-custom-component .data=${ctx.cardData}></my-custom-component>
`);
```

**Lifecycle:** An IntersectionObserver tracks card viewport visibility. The `maxActiveCards` property (default 10) is reserved for future suspend/resume behaviour in long conversations:

```html
<casehub-transcript .turns=${turns} .maxActiveCards=${5}></casehub-transcript>
```

### agent-viewer pattern views

15 dedicated pattern views organized by agency category, dispatched by `<agency-agent-viewer>` based on `PatternCategory` discriminated union type. All views extend `PatternViewMixin(LitElement)` with shared `patternViewStyles`, ARIA (`role="region"`, `aria-label`), and empty-state handling.

| Category | Views | Element tags |
|----------|-------|-------------|
| Orchestration | supervisor, choreography, saga, decomposition, routing-strategy | `<agency-orchestration-supervisor-view>`, `-choreography-view`, `-saga-view`, `-decomposition-view`, `<agency-routing-strategy-view>` (composable) |
| Deliberation | voting, debate, negotiation, coalition, normative | `<agency-deliberation-voting-view>`, `-debate-view`, `-negotiation-view`, `-coalition-view`, `-normative-view` |
| Governance | judgment | `<agency-governance-judgment-view>` |
| Perception | summarisation, observation, narrative | `<agency-perception-summarisation-view>`, `-observation-view`, `-narrative-view` |
| Optimisation | prompt-optimisation | `<agency-optimisation-prompt-view>` |
| Social | cognition, memory-hygiene | `<agency-social-cognition-view>`, `-memory-hygiene-view>` |

Each view receives its spec via the `spec` property (typed `PatternCategory`). The `agent-viewer` routes to the correct view based on `spec.category` and `spec.type` with exhaustive `default: never` guards.

Category colour scheme: Orchestration `#fab387` (peach), Deliberation `#cba6f7` (purple), Governance `#f38ba8` (red), Perception `#94e2d5` (teal), Optimisation `#f9e2af` (amber), Social `#f5c2e7` (pink).

#### routing-strategy-view (composable)

Unlike other pattern views, `<agency-routing-strategy-view>` is a composable component that accepts a `RoutingSpec` directly rather than a full `PatternCategory`. It is embedded within orchestration views (supervisor, decomposition, saga, choreography) and can also be used standalone.

**Properties:**

| Property | Type | Required | Description |
|----------|------|----------|-------------|
| `routing` | `RoutingSpec` | Yes | Routing strategy from YAML (7 types: first-match, round-robin, sequential, select-all, llm-selected, cbr-agent, disposition-aware) |
| `agents` | `AgentRefSpec[]` | No | Candidate agent list |
| `governance` | `GovernanceSpec` | No | Trust routing and CBR routing policy display |
| `agentStatuses` | `Record<string, RoutingAgentStatus>` | No | Runtime status overlay (selected/skipped/not-evaluated/excluded) |

**Extensibility:** `registerRoutingRenderer(type, fn)` registers custom render functions for new strategy types. Unknown types fall back to a generic badge + agent grid.

### casehub-diagram

Visual diagram editor for CaseDefinition YAML. Renders case definitions as interactive node graphs with ELK auto-layout.

**Properties:**

| Property | Type | Description |
|----------|------|-------------|
| `yaml` | `string` | Inline YAML source |
| `src` | `string` | URL to fetch YAML from |
| `backend` | `PersistenceBackend \| null` | Persistence SPI for load/save (e.g. `GitHubBackend`) |
| `uri` | `string` | Resource URI for the backend |
| `schema` | `Record<string, unknown>` | CaseDefinition JSON Schema for property panel |
| `runtimeState` | `CaseRuntimeState \| null` | Live execution state — enables runtime overlay |

**Runtime overlay:** Set `runtimeState` to project live execution state onto the graph as visual decorations (status badges, borders, tooltips). The component is transport-agnostic — the host application owns data delivery (REST polling, SSE, WebSocket) and passes the snapshot as a property.

```typescript
interface CaseRuntimeState {
  readonly planItems: readonly PlanItemSnapshot[];
  readonly milestones: readonly MilestoneSnapshot[];
  readonly timestamp: string;  // ISO 8601
}

interface PlanItemSnapshot {
  readonly id: string;
  readonly bindingName: string;
  readonly status: TaskStatus;
  readonly createdAt: string;  // ISO 8601
}

interface MilestoneSnapshot {
  readonly name: string;
  readonly status: MilestoneLifecycleStatus;
}
```

`TaskStatus`: PENDING, RUNNING, DELEGATED, SUSPENDED, COMPLETED, FAULTED, REJECTED, OBSOLETE, CANCELLED (9 states). `MilestoneLifecycleStatus`: PENDING, ACTIVE, COMPLETED (3 states).

When `runtimeState` is set, a design/runtime mode toggle appears in the toolbar. In runtime mode, binding nodes show aggregated PlanItem status badges (active-worst-first priority) and milestone nodes show lifecycle badges. Setting `runtimeState` to `null` reverts to design-only mode.

Staleness: if `timestamp` is older than 30 seconds, a stale indicator appears in the toolbar. The component does not poll — staleness is evaluated on each `runtimeState` update.

**Custom overlay use:** For apps that need decorations outside the component (e.g. a secondary status panel), `toDecorations(state)` is exported from `@casehubio/graph-stencil-case`:

```typescript
import { toDecorations } from '@casehubio/graph-stencil-case';
const decorations = toDecorations(runtimeState);
// Map<string, NodeDecoration> keyed by node ID
```

**Editing:** All editing capabilities (property panel, palette, delete, save, undo/redo) remain active in runtime mode. The overlay is purely visual.

### swf-diagram + graph-stencil-swf

Standalone SWF workflow diagram component. `swf-diagram` extends `DiagramBaseMixin` from `@casehubio/pages-diagram-core` and delegates to `graph-stencil-swf` for adapter, stencils, property editing, and schema.

**Properties:**

| Property | Type | Description |
|----------|------|-------------|
| `yaml` | `string` | SWF YAML string to render |
| `src` | `string` | URL to fetch SWF YAML from |
| `backend` | `PersistenceBackend \| null` | Optional persistence backend |
| `uri` | `string` | Resource URI for persistence |
| `schema` | `Record<string, unknown>` | JSON Schema — defaults to `swfTaskSchema` (self-sufficient) |
| `readonly` | `boolean` | When true, suppresses property panel and save |

**Stencils:** 10 typed stencils (call with sub-type icon switching, set, switch, raise, try, try-catch, start, end, entry, exit) plus a generic fallback for unsupported SWF types. Edge types: `flow` (solid) and `switch-case` (dashed).

**Worker thumbnail integration:** Worker nodes in `casehub-diagram` that have a `do:` block render a miniaturised SWF preview. The application registers the thumbnail renderer at init:

```typescript
import { registerThumbnailRenderer } from '@casehubio/graph-stencil-case';
import { createSwfThumbnailRenderer } from '@casehubio/graph-stencil-swf';
registerThumbnailRenderer('swf', createSwfThumbnailRenderer());
```

**Drill-down:** Worker nodes emit `diagram:worker-drill-down` pages-event with `workerId`, `workerName`, `doYaml`. The hosting app handles navigation to `swf-diagram`.

**Worker function types:** Worker stencils display a coloured badge indicating the function type (agent, flow, a2a, mcp, seq, ext). The property panel shows a function type selector and type-specific configuration forms when a worker node is selected. Supported types: Agent (prompt, model provider config), A2A (endpoint, skill, auth), MCP (stdio/HTTP transport, auth), Sequence (ordered worker list with drag-reorder), Flow (drill-down to SWF diagram). Unknown function keys render as read-only JSON. The `casehub-diagram-properties` component accepts `selectedType` and `workerNames` properties to enable the function section.

### case-flow-viewer

Read-only case flow DAG viewer — the viewer counterpart to `casehub-diagram`. Composes the same rendering pipeline (`toGraph`, `toDecorations`, case stencils, ELK layout, `pages-graph-canvas`) without the editor machinery.

**Properties:**

| Property | Type | Description |
|----------|------|-------------|
| `yaml` | `string` | CaseDefinition YAML string to render |
| `src` | `string` | URL to fetch CaseDefinition YAML from |
| `runtimeState` | `CaseRuntimeState \| null` | Runtime state for decoration overlay (status badges, trust score pills, adaptive decision badges) |
| `selectionTopic` | `string` | Topic name for node click selection events |

**Runtime features:** Trust score pills (green/amber/red by threshold), adaptive decision highlighting (tooltip on fired decisions), parallel group layout (ELK partitioning). All controlled via optional fields on `CaseRuntimeState`.

**Usage:**

```html
<agency-case-flow-viewer
  src="/api/cases/${caseId}/definition"
  .runtimeState=${runtimeState}
  selection-topic="case-flow">
</agency-case-flow-viewer>
```

---

## Data Patterns

### DataSourceMixin (pull-based)

Lit mixin for REST endpoint data loading. Adds `endpoint`, `loading`, `error`, `dataSet` properties. Wraps `DataSourceAdapter` -> `DataSourceController` from pages-component, producing `TypedDataSet` via the extraction pipeline. Used by: similarity-panel, compliance-summary, grouped-data-view, list-pane, routing-rationale.

Additional exports: `fetchSource` (standalone fetch), `createTypedFetchSource` (typed fetch factory), `EMPTY_DATASET` (empty placeholder).

### EventStreamController (push-based)

Lit `ReactiveController` for SSE streams. Wraps `EventStream` from pages-data. Provides `latest`, `all`, and `status` (ConnectionStatus). Batches events by default. Connects/disconnects on host lifecycle.

Components can use both — DataSourceMixin for initial load, EventStreamController for live updates.

### TrendSourceMixin

Lit mixin for time-series trend data. Adds trend endpoint, provides `TrendPoint[]` via `extractTrendPoints`. Used by trust-score-panel for sparkline trends.

---

## Dependencies

- `casehub-pages` — `@casehubio/pages-data`, `@casehubio/pages-component`, `@casehubio/pages-ui-tokens`, `@casehubio/pages-primitives` (a11y mixins, pages-modal, focus trap), `@casehubio/pages-table` (data table component), `@casehubio/pages-ui-components`, `@casehubio/pages-viz`, `@casehubio/pages-diagram-core` (DiagramBaseMixin, toolbar, properties), `@casehubio/pages-lsp` (YAML language server)
- `@casehubio/graph-core` — graph editor core (used by graph-stencil-case, graph-stencil-swf, graph-stencil-htn, graph-stencil-org)
- `@openworkflowspec/sdk` — SWF workflow spec SDK (used by graph-stencil-swf)

All casehub-pages dependencies are resolved via Yarn portal resolutions pointing to `.casehub-packages/`.

---

## Configuration

Components read runtime configuration from dataset endpoints:
- Polling intervals (default 30s, configurable per component)
- SSE reconnection (exponential backoff, max 60s)
- Virtual scroll viewport (default 500px ahead/behind)
- Data table page size (default 25)

No build-time configuration — all Yarn workspace with TypeScript project references.

---

## Showcase / Examples

The `examples/` directory provides a Vite-based showcase application with 38+ demo pages covering every component. Run with:

```bash
yarn examples
```

Each page provides mock data and demonstrates the component's API surface standalone.

---

## What It Does NOT Do

- **No domain-specific logic** — components are domain-aware but app-agnostic. AML investigation rules, clinical trial protocols, and governance workflows belong in application repos.
- **No direct component-to-component coupling** — all inter-component communication flows through `pages-event` CustomEvent.
- **No layout framework** — casehub-mosaic provides composable panels, not full page layouts. Page-level layout is the responsibility of `casehub-pages`.
- **No backend services** — components consume REST endpoints and SSE streams but do not define backend APIs or database schemas.
- **No graph rendering** — the graph stencil packages define domain adapters and stencil descriptors for the graph editor, but the graph editor itself (`@casehubio/graph-core`) lives in casehub-pages.
