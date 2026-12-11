---
capability: situational-awareness
repo: casehub-ras
audience: consumer
status: production
---

# Situational Awareness (RAS)

## What It Does

Reticular Activating System — observes CloudEvent streams, routes them to pluggable detection strategies (ganglia), correlates composite events across time windows, and triggers case creation when situation thresholds are crossed. The biological metaphor is deliberate: a ganglion is a neural cluster that detects a specific signal pattern. Multiple ganglia compose via ChainMode to detect complex situations from simple parts.

## Key Types

| Type | Package | Purpose |
|------|---------|---------|
| `Ganglion` | `io.casehub.ras.api` | Detection strategy SPI: ganglionId, handledEventTypes, detect(CloudEvent, SituationContext) |
| `SituationDefinition` | `io.casehub.ras.api` | Declared situation: eventTypes, correlationWindow, ChainMode, TriggerAction, feedbackConfig |
| `ChainMode` | `io.casehub.ras.api` | Sealed: And, Or, Threshold, Sequence, Count, Streak, Rate — composable signal routing |
| `DetectionResult` | `io.casehub.ras.api` | Ganglion output: ganglionId, confidence (0.0-1.0), signal (NOISE/ANTI/WEAK/DETECTED), evidence |
| `SituationDefinitionProvider` | `io.casehub.ras.api` | Registration SPI with optional `ganglionDescriptors()` for declarative configuration |
| `SituationQueryService` | `io.casehub.ras.api` | Query SPI: history, triggerCount, trend, health |
| `MissedDetectionRecorder` | `io.casehub.ras.api` | Per-ganglion recall measurement with drift classification |

## Ganglion Types

| Type | Module | Purpose |
|------|--------|---------|
| `JavaSwitchGanglion` | api | Abstract base — pure-Java stateless detection. Subclass and override `evaluate()` |
| `NaiveBayesGanglion` | runtime | Incremental Naive Bayes classifier with log-posterior persistence |
| `ExpressionRulesGanglion` | runtime | Ordered boolean condition-to-signal rules using JQ or MVEL expressions |
| `EvidenceExtractingGanglion` | runtime | Wrapper adding expression-based evidence extraction to any ganglion |
| `DroolsGanglion` | ras-drools | Drools CEP stream-mode engine with sliding windows and temporal correlation |

## Chain Modes

| Mode | Behaviour |
|------|-----------|
| **And** | All named ganglia must fire |
| **Or** | Any single firing triggers |
| **Threshold** | Minimum confidence sum (ANTI detections subtract) |
| **Sequence** | Ordered arrival of signals |
| **Count** | Same ganglion fires N times |
| **Streak** | Same ganglion fires N consecutive times (ANTI resets) |
| **Rate** | Ratio of qualifying signals in a sliding window |

## Quick Start

Situations can be declared in YAML (placed at `META-INF/ras-situations.yaml`):

```yaml
situations:
  - situationId: temperature-spike
    eventTypes: [io.casehub.iot.state-change]
    chainMode:
      type: streak
      ganglionId: temp-threshold
      count: 3
    triggerAction:
      type: create-case
      caseNamespace: iot
      caseName: hvac-anomaly
```

## How It Fits

- **Platform** stream modules (Kafka, AMQP, webhook, Camel) produce the CloudEvents that RAS observes
- **Engine** receives case creation triggers from RAS via `CaseTrigger` SPI
- **IoT** provides typed state change events that IoT-specific ganglia (in `webapp-api`) detect
- **DesiredState** uses RAS for drift detection in reconciliation loops
- **Ops** uses RAS for infrastructure situation awareness

*Source: [ras consumer guide](../consumer-guide.md) §Key Consumer APIs and SPIs*
