# io.casehub.eidos.api.DiversityBonusAppliedEvent

**Package:** `io.casehub.eidos.api`

**Kind:** `record`

## Fields

### `agentId` (`java.lang.String`)

### `assessment` (`io.casehub.eidos.api.EvidenceDiversityAssessment`)

### `diversityBonus` (`double`)

### `tenancyId` (`java.lang.String`)

### `trustScore` (`double`)

## Record Components

### `agentId` (`java.lang.String`)

### `assessment` (`io.casehub.eidos.api.EvidenceDiversityAssessment`)

### `diversityBonus` (`double`)

### `tenancyId` (`java.lang.String`)

### `trustScore` (`double`)

## Constructors

### `public DiversityBonusAppliedEvent(java.lang.String tenancyId, java.lang.String agentId, double trustScore, double diversityBonus, io.casehub.eidos.api.EvidenceDiversityAssessment assessment)`

#### Parameters

- `tenancyId` (`java.lang.String`)
- `agentId` (`java.lang.String`)
- `trustScore` (`double`)
- `diversityBonus` (`double`)
- `assessment` (`io.casehub.eidos.api.EvidenceDiversityAssessment`)

## Methods

### `public java.lang.String agentId()`

### `public io.casehub.eidos.api.EvidenceDiversityAssessment assessment()`

### `public double diversityBonus()`

### `public final boolean equals(java.lang.Object o)`

#### Parameters

- `o` (`java.lang.Object`)

### `public final int hashCode()`

### `public java.lang.String tenancyId()`

### `public final java.lang.String toString()`

### `public double trustScore()`
