---
capability: datasource-alpha-network
repo: casehub-platform
audience: consumer
status: production
---

# DataSource Alpha Network

## What It Does

Rete-style alpha network for event routing. DataSources register with type discriminators and filter expressions; incoming events are routed through the network to matching subscriptions. Tenant-scoped registries with startup reconciliation. The alpha network is the event routing backbone for the notification/subscription pipeline.

## Key Types

| Type | Description |
|------|-------------|
| `DataSourceRegistry` | SPI: register/resolve/discover/deregister data sources |
| `DataSource` | SPI: event boundary + subscribe |
| `ObjectType` | Pluggable type discriminator for event matching |
| `FilterExpression` | Shareable predicate for subscription filtering |
| `DataSourceDescriptor` | Registry entry with marshallerKeys for event type mapping |

## Quick Start

```xml
<!-- In-memory (test/ephemeral) -->
<dependency>
  <groupId>io.casehub</groupId>
  <artifactId>casehub-platform-datasource-inmem</artifactId>
</dependency>

<!-- JPA (production) -->
<dependency>
  <groupId>io.casehub</groupId>
  <artifactId>casehub-platform-datasource-jpa</artifactId>
</dependency>
```

## How It Fits

- **Subscription engine** wires subscriptions into the alpha network via EventTypeObjectType
- **Notification pipeline** flows through DataSource matching to trigger deliveries
- **Qhorus notification bridge** registers its data source for obligation lifecycle events
- **CloudEventTypeDispatcher** routes CloudEvents with `@CloudEventType` qualifier

*Source: [consumer-guide.md](../consumer-guide.md) §Data Source and Event Streams*
