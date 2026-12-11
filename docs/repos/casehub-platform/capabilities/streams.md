---
capability: event-streams
repo: casehub-platform
audience: consumer
status: production
---

# Event Streams

## What It Does

Five transport-specific stream connectors that ingest external events as CloudEvents into the platform's DataSource alpha network. Each connector transforms raw transport messages into structured CloudEvents with tenant enrichment. Connectors activate by classpath presence.

## Connectors

| Module | Transport | Pattern |
|--------|-----------|---------|
| `streams-kafka` | Apache Kafka | Static @Incoming, raw byte[], CloudEvent builder |
| `streams-amqp` | AMQP (RabbitMQ) | Single address per channel |
| `streams-webhook` | HTTP POST | Structured CloudEvents HTTP binding, bearer token auth |
| `streams-poll` | HTTP GET | @Scheduled polling with per-endpoint failure isolation |
| `streams-camel` | Apache Camel | Dynamic route builder, runtime endpoint registration |

## Quick Start

```xml
<dependency>
  <groupId>io.casehub</groupId>
  <artifactId>casehub-platform-streams-kafka</artifactId>
</dependency>
```

Register endpoints via `EndpointRegistry` with `EndpointProtocol.KAFKA`. Stream connectors discover registered endpoints and start ingesting.

## How It Fits

- **RAS** observes CloudEvents from streams via `@ObservesAsync CloudEvent`
- **DataSource alpha network** routes ingested events to matching subscriptions
- **Notification pipeline** receives matched events for delivery
- Kafka and Camel are mutually exclusive for the same topic

*Source: [consumer-guide.md](../consumer-guide.md) §Data Source and Event Streams*
