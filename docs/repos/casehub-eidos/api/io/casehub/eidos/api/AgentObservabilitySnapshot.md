# io.casehub.eidos.api.AgentObservabilitySnapshot

**Package:** `io.casehub.eidos.api`

**Kind:** `record`

## Fields

### `EMPTY` (`io.casehub.eidos.api.AgentObservabilitySnapshot`)

### `avgSameUnitShare` (`double`)

### `diversityComputationCount` (`long`)

### `diversityDistribution` (`java.util.Map<io.casehub.eidos.api.EvidenceDiversityLevel,java.lang.Long>`)

### `independenceCapActivations` (`long`)

### `independenceComputationCount` (`long`)

## Record Components

### `avgSameUnitShare` (`double`)

### `diversityComputationCount` (`long`)

### `diversityDistribution` (`java.util.Map<io.casehub.eidos.api.EvidenceDiversityLevel,java.lang.Long>`)

### `independenceCapActivations` (`long`)

### `independenceComputationCount` (`long`)

## Constructors

### `public AgentObservabilitySnapshot(long independenceComputationCount, long independenceCapActivations, double avgSameUnitShare, long diversityComputationCount, java.util.Map<io.casehub.eidos.api.EvidenceDiversityLevel,java.lang.Long> diversityDistribution)`

#### Parameters

- `independenceComputationCount` (`long`)
- `independenceCapActivations` (`long`)
- `avgSameUnitShare` (`double`)
- `diversityComputationCount` (`long`)
- `diversityDistribution` (`java.util.Map<io.casehub.eidos.api.EvidenceDiversityLevel,java.lang.Long>`)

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

### `public final java.lang.String toString()`
