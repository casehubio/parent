---
capability: RAG Retrieval
repo: casehub-neocortex
audience: consumer
status: production
anchors:
  - class: io.casehub.neocortex.rag.api.CaseRetriever
  - class: io.casehub.neocortex.rag.api.EmbeddingIngestor
  - class: io.casehub.neocortex.rag.api.QueryExpander
---

# RAG Retrieval

## What It Does

Three-leg hybrid search combining dense embedding, SPLADE sparse encoding, and cross-encoder reranking into a single retrieval pipeline. Corrective RAG quality-gates results before returning, and query expansion (HyDE, step-back, multi-query) broadens recall. Retrieval tracking with SQLite persistence measures retrieval quality over time.

## Key Types

| Type | Module | Description |
|------|--------|-------------|
| `CaseRetriever` | rag-api | Core SPI — retrieves cases by semantic similarity |
| `EmbeddingIngestor` | rag-api | Ingests documents into the vector store |
| `QueryExpander` | rag-api | Broadens queries for better recall (HyDE, step-back, multi-query) |
| `RelevanceEvaluator` | rag-api | Judges retrieval quality for corrective RAG |
| `RetrievalTracker` | rag-api | Tracks retrieval outcomes for quality measurement |
| `MatryoshkaEmbeddingModel` | rag | Dimension-adaptive embeddings (256/512/1024d) |
| `PayloadBoostCaseRetriever` | rag | Metadata-boosted hybrid retrieval |

## Quick Start

```xml
<dependency>
  <groupId>io.casehub</groupId>
  <artifactId>casehub-neocortex-rag</artifactId>
</dependency>
```

```java
@Inject CaseRetriever retriever;

List<RetrievedCase> results = retriever.retrieve("patient showed adverse reaction", 10);
```

## How It Fits

- **Engine** uses RAG for case-based plan adaptation
- **Agency** uses RAG for trust-weighted agent routing evidence
- **Neocortex CBR** shares the fusion layer (RRF + CC) with RAG
- **LangChain4j** wraps RAG in LangChain4j `ContentRetriever` SPI

## Coming Next

**Gestation pipeline** (neocortex#1349-1353) — multi-phase document ingestion with entity resolution, inline quality gating, and LLM gap-filling. Franklin commissioning brings the conception phase for bootstrapping new knowledge bases.

## Source

*Detail: [neocortex consumer guide](../consumer-guide.md) §RAG*
