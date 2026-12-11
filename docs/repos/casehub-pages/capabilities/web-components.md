---
capability: Web Component Framework
repo: casehub-pages
audience: consumer
status: production
anchors:
  - module: casehub-pages
---

# Web Component Framework

## What It Does

TypeScript/Lit web component framework with reactive data pipelines, a push protocol SDK (JDBC + Redis EventStore), and OKLCH 12-step design tokens. Applications compose UIs from recursive component trees — layouts, data pipelines, visualisation, forms, and hosted Web Components with inter-panel communication. The push protocol provides real-time server-to-client data streaming with event replay and correlation.

## Key Types

| Type | Package | Description |
|------|---------|-------------|
| `ConfigurablePanel` | pages-core | Base class for all panel components |
| `DataReceiver` | pages-data | Reactive data pipeline consumer |
| `DataSourceMixin` | pages-data | Mixin for components that consume data streams |
| `PagesTable` | pages-table | Auto/paginated/virtual-scroll data table with ARIA grid |
| `FilterModel` | pages-filter | Filter chip bar with compound predicates |
| `PushMessage` | pages-push (Java) | Typed wire protocol SDK for server push |
| `TopicRegistry` | pages-push (Java) | Wildcard-aware topic routing for push subscriptions |
| `EventStore` | pages-push (Java) | SPI for event persistence and replay |
| `SchemaForm` | pages-ui | JSON Schema-driven form rendering with field registry |

## Key Packages

| Package | What it provides |
|---------|-----------------|
| `pages-core` | Layout primitives (split, dock, host), panel registry |
| `pages-data` | Reactive data pipeline (snapshot/append/replace/remove) |
| `pages-table` | Data table with virtual scroll, 2D keyboard nav |
| `pages-viz` | 15 chart types (heatmap, density, treemap, timeline, etc.) |
| `pages-form` | Form components, validation, field registry |
| `pages-graph` | Graph rendering (ELK/stack-column/radial layout) |
| `pages-auth` | Authentication components and session management |
| `pages-ui-tokens` | OKLCH design tokens (72 colours, spacing, typography) |
| `pages-push` (Java) | Push protocol SDK, EventStore SPI, topic routing |

## Quick Start

```typescript
import { ConfigurablePanel } from '@casehubio/pages-core';

class MyDashboard extends ConfigurablePanel {
  render() {
    return html`<pages-split direction="horizontal">
      <pages-table .data=${this.data}></pages-table>
      <pages-chart type="timeline" .data=${this.data}></pages-chart>
    </pages-split>`;
  }
}
```

## How It Fits

- **Mosaic** builds domain components on top of pages primitives
- **All app UIs** embed pages via Quinoa (Quarkus frontend integration)
- **Scenario automation** uses pages for ARIA-based UI + domain automation
- **Push protocol** connects to any Quarkus backend via WebSocket

## Source

*Detail: [pages consumer guide](../consumer-guide.md)*
