---
capability: Case-Based Reasoning
repo: casehub-neocortex
audience: consumer
status: production
anchors:
  - class: io.casehub.neocortex.memory.api.CbrRecordStore
  - class: io.casehub.neocortex.memory.api.CbrFeatureExtractor
---

# Case-Based Reasoning (CBR)

## What It Does

Typed case-based reasoning with the full retrieve-reuse-revise-retain cycle. Cases have typed feature vectors (numeric, categorical, temporal, text, set, boolean) with per-field similarity specifications. Trend detection identifies emerging patterns across case histories. Plan adaptation adjusts retrieved solutions based on the current case's differences. Trust-weighted retrieval factors in agent reputation when selecting precedent cases.

## Key Types

| Type | Module | Description |
|------|--------|-------------|
| `CbrRecordStore` | memory-api | Core SPI — stores and retrieves CBR cases |
| `CbrFeatureExtractor` | memory-api | Extracts typed feature vectors from domain objects |
| `CbrPlanAdapter` | memory-api | Adapts retrieved plans to the current case |
| `CbrEnsembleAnalyzer` | memory-api | Multi-strategy ensemble analysis across CBR results |
| `AgentTrustProvider` | memory-api | Trust scores for trust-weighted retrieval |
| `CbrRetrievalTracker` | memory-api | Tracks retrieval outcomes for learning |

## Quick Start

```xml
<dependency>
  <groupId>io.casehub</groupId>
  <artifactId>casehub-neocortex-memory-cbr-jpa</artifactId>
</dependency>
```

```java
@Inject CbrRecordStore store;

var features = Map.of(
    "severity", FeatureValue.numeric(8.5),
    "eventType", FeatureValue.categorical("adverse-reaction")
);
List<CbrMatch> matches = store.retrieve(features, SimilaritySpec.defaults(), 5);
```

## How It Fits

- **Engine** uses CBR for plan adaptation (adjust case plans based on similar past cases)
- **Agency** uses CBR as a signal provider for trust-weighted agent routing
- **RAG** shares the fusion layer with CBR (RRF + CC score combination)
- **LangChain4j** bridges CBR into LangChain4j memory via `casehub-langchain4j`

## Source

*Detail: [neocortex consumer guide](../consumer-guide.md) §CBR Memory*
