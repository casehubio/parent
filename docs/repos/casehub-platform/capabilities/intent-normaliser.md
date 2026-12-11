---
capability: Intent Normaliser
repo: casehub-platform
audience: consumer
status: in-progress
tracking: platform#1052, slot 236
anchors:
  - class: io.casehub.platform.intent.IntentNormaliser
  - class: io.casehub.platform.intent.ReflexDispatcher
---

# Intent Normaliser (In Progress)

## What It Does

Natural language intent resolution that maps free-text input to structured intents using a layered pipeline: mechanical pattern matching first (fast, deterministic), NLI entailment scoring second (accurate, local ONNX), LLM classification third (flexible, expensive). Confirmed intents feed back as new mechanical patterns, so the system gets faster as it learns. Cross-intent collision detection prevents ambiguous registrations. Confidence calibration adjusts thresholds dynamically from precision tracking.

The ReflexDispatcher extends this into real-time action — when an intent is resolved with sufficient confidence, it triggers a registered reflex handler immediately without waiting for orchestration.

## Architecture

```
Input text
  → MechanicalResolver (regex/template patterns, ~0ms)
  → NliClassifier (ONNX entailment, ~5ms)
  → LlmClassifier (ChatModel, ~500ms)
  → ConfidenceCalibrator (dynamic threshold)
  → ReflexDispatcher (immediate action if confident)
```

## Key Types

| Type | Module | Description |
|------|--------|-------------|
| `IntentNormaliser` | template-registry-api | Core SPI — resolves text to structured intents |
| `TemplateBackedIntentNormaliser` | template-registry | Multi-backend pipeline implementation |
| `ReflexDispatcher` | intent-normaliser | Maps resolved intents to immediate actions |
| `ReflexResult` | intent-normaliser | Outcome of reflex dispatch (action taken, confidence) |
| `VariationCorpus` | template-registry-api | SPI for storing learned intent patterns |
| `ConfidenceScore` | template-registry-api | Calibrated confidence with precision tracking |
| `NliClassifier` | template-registry | ONNX NLI-based entailment scoring |

## Current Progress (Slot 236)

| Feature | Status |
|---------|--------|
| Confirmation feedback loop (register confirmed intents as variations) | Done |
| LLM-to-mechanical promotion (auto-confirm high-confidence resolutions) | Done |
| Cross-intent collision detection | Done |
| Confidence calibration (dynamic thresholds from precision tracking) | Done |
| NLI entailment scoring (replace keyword matching) | Done |
| Composition detection + promotion pipeline | Done |
| Co-occurrence detection | Done |
| Agency integration (namespace bindings, TurnExecutor hook) | Active (platform#1089) |
| Governance integration (governance acts as intents) | Planned (platform#1090) |
| Life integration (household intent patterns) | Planned (life#160) |

## Integration Points

- **Agency** (agency#610) — IntentNormaliser capability with namespace bindings and TurnExecutor hook for agentic intent resolution
- **Qhorus governance** (qhorus#564-567) — migrate governance corpus patterns to intents; governance feedback loop feeds confirmed acts into IntentFeedback
- **Life** (life#160) — register household intent template patterns for home automation reflexes
- **Platform trace injection** (platform#1109) — reflex context awareness via trace injection

## How It Fits

- **Platform template-registry** provides the base template matching infrastructure
- **Neocortex ONNX** provides the NLI inference model for entailment scoring
- **AgentProvider** provides the LLM backend for the LLM classification fallback
- **Qhorus governance** will consume intents for governance act detection

## Source

*Detail: not yet in consumer guide (in-progress capability — see platform#1052 epic and slot 236)*
