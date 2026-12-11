---
capability: speech-acts
repo: casehub-qhorus
audience: consumer
status: production
upcoming: governance-to-intentnormaliser-migration (qhorus#564-567)
---

# Speech Act Messaging

## What It Does

Every agent message carries semantic obligations enforced by the platform. 11 message types rooted in FIPA ACL speech act theory give agents a formal vocabulary for requesting, promising, fulfilling, and declining — with every exchange recorded in a tamper-evident ledger. A COMMAND creates a trackable commitment. A DONE without a matching commitment is a protocol violation.

## Key Types

| Type | Package | Purpose |
|------|---------|---------|
| `MessageType` | `io.casehub.qhorus.api.message` | 11-value enum: QUERY, COMMAND, RESPONSE, STATUS, DECLINE, HANDOFF, DONE, FAILURE, PROPOSE, JUDGMENT, EVENT |
| `MessageDispatcher` | `io.casehub.qhorus.api.message` | Service facade for message dispatch — single enforcement gate for ACL, rate limiting, protocol evaluation, ledger write |
| `CommitmentState` | `io.casehub.qhorus.api.message` | 7-state obligation lifecycle: OPEN, ACKNOWLEDGED, FULFILLED, DECLINED, FAILED, DELEGATED, EXPIRED |
| `ChannelManager` | `io.casehub.qhorus.api.channel` | Channel CRUD with 6 semantics (APPEND, COLLECT, BARRIER, EPHEMERAL, LAST_WRITE, BROADCAST) |
| `MessageObserver` | `io.casehub.qhorus.api.gateway` | Cross-cutting message notification SPI with LOCAL and CLUSTER scope |
| `ChannelProtocol` | `io.casehub.qhorus.api.spi` | Pluggable protocol enforcement (request-response, task-completion, round-robin, contribution-required) |
| `DispatchAdvisory` | `io.casehub.qhorus.api.spi` | Advisory record: source, severity (ADVISORY/WARNING/CRITICAL), message, evidence, suggested action |

## Quick Start

```xml
<dependency>
    <groupId>io.casehub</groupId>
    <artifactId>casehub-qhorus</artifactId>
</dependency>
```

```java
@Inject MessageDispatcher dispatcher;
@Inject ChannelManager channelManager;

// Create a channel
var channel = channelManager.create(ChannelCreateRequest.builder("task-coordination")
    .semantic(ChannelSemantic.APPEND)
    .protocols(List.of("TASK_COMPLETION"))
    .build());

// Send a command (creates a commitment)
dispatcher.dispatch(MessageDispatch.builder()
    .channelId(channel.id())
    .sender("agent-alpha")
    .type(MessageType.COMMAND)
    .content("Analyse the incident report")
    .build());
```

## How It Fits

- **Ledger** records every message as a `MessageLedgerEntry` with Merkle hash chain
- **Engine** uses `QhorusMessageSignalBridge` to route channel messages as case signals
- **Agency** builds conversation protocols, negotiation, and judgment on top of the speech act layer
- **Connectors** bridge external platforms (Slack, Teams) into qhorus channels via `ChannelBackend` SPI
- **Eidos** provides agent identity for routing via `AgentRegistry`

## Upcoming

- **Governance → IntentNormaliser migration** (qhorus#564-567): governance corpus patterns migrating to platform's IntentNormaliser SPIs for unified NLP intent resolution across the platform

*Source: [qhorus consumer guide](../consumer-guide.md) §Key Abstractions*
