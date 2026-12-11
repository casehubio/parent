# io.casehub.eidos.api.DiversityAssessmentSource

**Package:** `io.casehub.eidos.api`

**Kind:** `interface`

## Methods

### `public abstract io.casehub.eidos.api.EvidenceDiversityAssessment latestAssessment(java.lang.String tenancyId, java.lang.String agentId)`

#### Parameters

- `tenancyId` (`java.lang.String`)
- `agentId` (`java.lang.String`)

### `public abstract int maxObservedDistance(java.lang.String tenancyId)`

#### Parameters

- `tenancyId` (`java.lang.String`)

### `public abstract void record(java.lang.String tenancyId, java.lang.String agentId, io.casehub.eidos.api.EvidenceDiversityAssessment assessment)`

#### Parameters

- `tenancyId` (`java.lang.String`)
- `agentId` (`java.lang.String`)
- `assessment` (`io.casehub.eidos.api.EvidenceDiversityAssessment`)
