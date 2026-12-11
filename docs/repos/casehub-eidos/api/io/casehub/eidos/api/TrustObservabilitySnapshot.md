# io.casehub.eidos.api.TrustObservabilitySnapshot

**Package:** `io.casehub.eidos.api`

**Kind:** `record`

## Fields

### `EMPTY` (`io.casehub.eidos.api.TrustObservabilitySnapshot`)

### `avgSameUnitShare` (`double`)

### `diversityComputationCount` (`long`)

### `diversityDistribution` (`java.util.Map<io.casehub.eidos.api.EvidenceDiversityLevel,java.lang.Long>`)

### `independenceCapActivations` (`long`)

### `independenceComputationCount` (`long`)

### `perAgent` (`java.util.Map<java.lang.String,io.casehub.eidos.api.AgentObservabilitySnapshot>`)

## Record Components

### `avgSameUnitShare` (`double`)

### `diversityComputationCount` (`long`)

### `diversityDistribution` (`java.util.Map<io.casehub.eidos.api.EvidenceDiversityLevel,java.lang.Long>`)

### `independenceCapActivations` (`long`)

### `independenceComputationCount` (`long`)

### `perAgent` (`java.util.Map<java.lang.String,io.casehub.eidos.api.AgentObservabilitySnapshot>`)

## Constructors

### `public TrustObservabilitySnapshot(long independenceComputationCount, long independenceCapActivations, double avgSameUnitShare, long diversityComputationCount, java.util.Map<io.casehub.eidos.api.EvidenceDiversityLevel,java.lang.Long> diversityDistribution, java.util.Map<java.lang.String,io.casehub.eidos.api.AgentObservabilitySnapshot> perAgent)`

#### Parameters

- `independenceComputationCount` (`long`)
- `independenceCapActivations` (`long`)
- `avgSameUnitShare` (`double`)
- `diversityComputationCount` (`long`)
- `diversityDistribution` (`java.util.Map<io.casehub.eidos.api.EvidenceDiversityLevel,java.lang.Long>`)
- `perAgent` (`java.util.Map<java.lang.String,io.casehub.eidos.api.AgentObservabilitySnapshot>`)

## Methods

### `public double avgSameUnitShare()`

### `public long diversityComputationCount()`

### `public java.util.Map<io.casehub.eidos.api.EvidenceDiversityLevel,java.lang.Long> diversityDistribution()`

### `public final boolean equals(java.lang.Object o)`

#### Parameters

- `o` (`java.lang.Object`)

### `public final int hashCode()`

### `public long independenceCapActivations()`

### `public long independenceComputationCount()`

### `public java.util.Map<java.lang.String,io.casehub.eidos.api.AgentObservabilitySnapshot> perAgent()`

### `public final java.lang.String toString()`
