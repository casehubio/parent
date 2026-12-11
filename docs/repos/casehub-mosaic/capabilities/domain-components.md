---
capability: Domain UI Components
repo: casehub-mosaic
audience: consumer
status: production
anchors:
  - module: casehub-mosaic
---

# Domain UI Components

## What It Does

60 shared Lit web components across 10 packages that implement CaseHub domain patterns: work item management, trust visualisation, SLA tracking, channel activity feeds, agent personality configuration, evolution conductor dashboards, and structured deliberation UI. Built on casehub-pages primitives with Shadow DOM encapsulation and portal-based package resolution.

## Key Components

| Component | Package | Description |
|-----------|---------|-------------|
| `work-item-inbox` | mosaic-work | Queue pill bar with scope context, SSE lifecycle |
| `work-item-detail` | mosaic-work | Full work item view with delegation, escalation |
| `trust-score-panel` | mosaic-trust | Bayesian Beta score visualisation with trend lines |
| `channel-activity` | mosaic-channel | Qhorus message stream with commitment status |
| `approval-gate` | mosaic-oversight | Oversight gate lifecycle with risk classification |
| `sla-indicator` | mosaic-sla | Countdown timer with breach state and escalation |
| `kpi-metric-row` | mosaic-metrics | Responsive grid with sparklines and trend colours |
| `agent-personality-editor` | mosaic-agent | Catalog → avatar → manifest → profile workflow |
| `evolution-conductor` | mosaic-evolution | Gated improvement stream dashboard |
| `case-timeline` | mosaic-case | Status progression with milestones and agent activity |

## Key Packages

| Package | Components | Focus |
|---------|-----------|-------|
| mosaic-work | work-item-inbox, work-item-detail, work-item-workbench | Human task management |
| mosaic-trust | trust-score-panel, trust-routing-view | Trust visualisation |
| mosaic-channel | channel-activity, channel-feed | Agent communication |
| mosaic-oversight | approval-gate, oversight-dashboard | Human-in-the-loop |
| mosaic-agent | agent-personality-editor, agent-catalog | Agent identity UI |
| mosaic-deliberation | convergence-view, epistemic-common-ground | Structured deliberation |

## Quick Start

```json
{
  "dependencies": {
    "@casehubio/mosaic-work": "file:.casehub-packages/packages/mosaic-work"
  }
}
```

```html
<work-item-inbox .items=${workItems} @claim=${this.onClaim}></work-item-inbox>
<trust-score-panel actor-id="agent-1"></trust-score-panel>
```

## How It Fits

- **Pages** provides the foundation primitives that mosaic builds on
- **All app UIs** (AML, Clinical, DevTown, Life, etc.) compose from mosaic components
- **Qhorus** provides the data that channel-activity and trust components display
- **Eidos** provides the agent descriptors that the personality editor configures

## Source

*Detail: [mosaic consumer guide](../consumer-guide.md)*
