# io.casehub.eidos.api.CoordinationResultStore

**Package:** `io.casehub.eidos.api`

**Kind:** `interface`

## Methods

### `public abstract boolean isFlaggedAsCoordinated(java.lang.String attestorId, java.lang.String tenancyId)`

#### Parameters

- `attestorId` (`java.lang.String`)
- `tenancyId` (`java.lang.String`)

### `public abstract io.casehub.eidos.api.CoordinationAnalysisResult latest(java.lang.String tenancyId)`

#### Parameters

- `tenancyId` (`java.lang.String`)

### `public abstract void store(java.lang.String tenancyId, io.casehub.eidos.api.CoordinationAnalysisResult result)`

#### Parameters

- `tenancyId` (`java.lang.String`)
- `result` (`io.casehub.eidos.api.CoordinationAnalysisResult`)
