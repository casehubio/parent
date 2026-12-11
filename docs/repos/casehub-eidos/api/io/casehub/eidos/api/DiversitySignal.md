# io.casehub.eidos.api.TrustObservabilitySignal.DiversitySignal

**Package:** `io.casehub.eidos.api`

**Kind:** `record`

## Fields

### `assessment` (`io.casehub.eidos.api.EvidenceDiversityAssessment`)

### `occurredAt` (`java.time.Instant`)

### `scoredAgentId` (`java.lang.String`)

### `tenancyId` (`java.lang.String`)

## Record Components

### `assessment` (`io.casehub.eidos.api.EvidenceDiversityAssessment`)

### `occurredAt` (`java.time.Instant`)

### `scoredAgentId` (`java.lang.String`)

### `tenancyId` (`java.lang.String`)

## Constructors

### `public DiversitySignal(java.lang.String tenancyId, java.lang.String scoredAgentId, java.time.Instant occurredAt, io.casehub.eidos.api.EvidenceDiversityAssessment assessment)`

#### Parameters

- `tenancyId` (`java.lang.String`)
- `scoredAgentId` (`java.lang.String`)
- `occurredAt` (`java.time.Instant`)
- `assessment` (`io.casehub.eidos.api.EvidenceDiversityAssessment`)

## Methods

### `public io.casehub.eidos.api.EvidenceDiversityAssessment assessment()`

### `public final boolean equals(java.lang.Object o)`

#### Parameters

- `o` (`java.lang.Object`)

### `public final int hashCode()`

### `public java.time.Instant occurredAt()`

### `public java.lang.String scoredAgentId()`

### `public java.lang.String tenancyId()`

### `public final java.lang.String toString()`
