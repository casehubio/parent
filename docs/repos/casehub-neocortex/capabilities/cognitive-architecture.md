---
capability: Cognitive Architecture
repo: casehub-neocortex
audience: consumer
status: in-progress
tracking: neocortex#1347
anchors:
  - module: casehub-neocortex-cognitive-api
---

# Cognitive Architecture (In Progress)

## What It Does

CARMA (Cognitive Architecture for Reasoning and Memory in Agents) provides the internal cognitive machinery for agents: goal cognition with 5 lifecycle phases (formation → commitment → pursuit → monitoring → completion), OCC emotion modelling (22 emotion types with appraisal rules), progressive attention with fatigue modelling, and personality calibration that shapes how an agent processes information and makes decisions. All cognitive state renders as `PromptSection` objects that can be injected into agent system prompts.

## Key Types

| Type | Module | Description |
|------|--------|-------------|
| `Confidence` | cognitive-api | Calibrated confidence with origin tracking |
| `ConfidenceOrigin` | cognitive-api | Where the confidence came from (OBSERVED, INFERRED, DECLARED) |
| `TemporalMark` | cognitive-api | Sealed hierarchy for temporal anchoring |
| `GoalCognition` | cognitive (planned) | 5-phase goal lifecycle management |
| `OccEmotion` | cognitive (planned) | 22 OCC emotion types with appraisal rules |
| `AttentionManager` | cognitive (planned) | Progressive attention with fatigue modelling |
| `PersonalityCalibrator` | cognitive (planned) | Shapes cognitive processing based on personality profile |

## Architecture

The cognitive architecture layers on top of eidos agent identity:

```
Eidos (AgentDescriptor — who the agent IS)
  ↓ feeds into
CARMA (cognitive processing — how the agent THINKS)
  ↓ renders as
PromptSections (injected into system prompts)
```

Eidos provides the static identity (capabilities, disposition, goals). CARMA provides the dynamic cognitive state (current emotions, attention focus, goal progress, fatigue level).

## Current Status

Being extracted to its own standalone repo (neocortex#1347). Currently lives within neocortex as the `cognitive-*` module family. The extraction will make it independently consumable without pulling in neocortex's inference or RAG machinery.

Related active work:
- **CARMA Codex** (neocortex#1346) — summary tables and SVG diagrams documenting the architecture
- **Animus split** (neocortex#1347) — extracting CARMA into standalone repo
- **Session-as-consolidation** (neocortex#1349) — sleep debriefs processing past sessions
- **Prior session retrieval** (neocortex#1348) — conversational coherence across sessions

## How It Fits

- **Eidos** provides the agent identity that CARMA processes (disposition → personality calibration)
- **Agency social cognition** (90+ types) builds on CARMA's emotional and goal models
- **Neocortex memory** stores cognitive state across sessions
- **Qhorus** message dispatch triggers emotional appraisal (message types → OCC emotion rules)

## Source

*Detail: [neocortex consumer guide](../consumer-guide.md) §Cognitive Architecture (partial — capability is evolving)*
