---
capability: conversation-protocol
repo: casehub-agency
audience: consumer
status: production
---

# Structured Conversation Protocol

## What It Does

Reusable infrastructure for multi-agent deliberation channels. Provides incremental projection over conversation messages, epistemic common ground analysis (what agents have agreed on vs what's still disputed), convergence detection (when to stop deliberating), and markdown rendering for LLM agent prompts. Extracted from drafthouse and used across multiple application repos.

## Key Types

| Type | Package | Purpose |
|------|---------|---------|
| `ConversationProjection` | `io.casehub.agency.deliberation.conversation` | Base for conversation-style channel projections — folds messages into `ConversationState` |
| `ConversationState` | same | Immutable snapshot: points, human flags, memos, sub-task findings |
| `CommonGroundAnalyser` | same | Derives `CommonGroundState`: established facts, pending claims, disputed points |
| `EpistemicRule` | same | Classification strategy for epistemic status (ESTABLISHED/PENDING/DISPUTED), composable via `and()`/`or()` |
| `ConvergenceAnalyser` | same | Evaluates convergence: PROGRESSING, CONVERGING, CONSENSUS, DEADLOCK, DIMINISHING_RETURNS |
| `ConversationOrchestrator` | `...conversation.orchestration` | Self-driving conversation loop with pluggable TurnPolicy and TerminationCondition |
| `ConversationProtocol` | `...conversation.protocol` | ChannelProtocol enforcement for conversations — turn policy, convergence threshold |

## Related Protocols

| Protocol | Package | Purpose |
|----------|---------|---------|
| **Negotiation** | `...deliberation.negotiation` | Proposal/counter-proposal exchange — bilateral or multilateral with configurable quorum |
| **Judgment** | `...deliberation.judgment` | Decision-with-evidence protocol — multi-reviewer agreement policies |
| **Normative conflict** | `...deliberation.normative` | Priority, specificity, recency, most-restrictive, escalation resolution strategies |

## Quick Start

```java
var orchestrator = new ConversationOrchestrator(
    channelId, participants, projection,
    new RoundRobinTurnPolicy(),
    new AllAgreedTermination(Set.of("resolved", "escalated")),
    promptAssembler, responseBuilder, observationService, dispatcher
);

Uni<ConversationOutcome> outcome = orchestrator.converse(triggerMessage);
```

## How It Fits

- **Qhorus** channels carry the conversation messages with commitment tracking
- **Drafthouse** builds debate protocols on top of `ConversationProjection`
- **Engine** orchestrates conversation-based case steps
- **Agency** `ConversationProtocol` enforces turn-taking and convergence as a qhorus `ChannelProtocol`

*Source: [agency consumer guide](../consumer-guide.md) §Structured Conversation Protocol*
