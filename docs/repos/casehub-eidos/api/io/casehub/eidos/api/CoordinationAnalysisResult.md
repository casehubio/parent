# io.casehub.eidos.api.CoordinationAnalysisResult

**Package:** `io.casehub.eidos.api`

**Kind:** `record`

## Fields

### `analysedAt` (`java.time.Instant`)

### `findings` (`java.util.List<io.casehub.eidos.api.CoordinationFinding>`)

### `flaggedAttestorIds` (`java.util.Set<java.lang.String>`)

### `tenancyId` (`java.lang.String`)

## Record Components

### `analysedAt` (`java.time.Instant`)

### `findings` (`java.util.List<io.casehub.eidos.api.CoordinationFinding>`)

### `flaggedAttestorIds` (`java.util.Set<java.lang.String>`)

### `tenancyId` (`java.lang.String`)

## Constructors

### `public CoordinationAnalysisResult(java.time.Instant analysedAt, java.lang.String tenancyId, java.util.Set<java.lang.String> flaggedAttestorIds, java.util.List<io.casehub.eidos.api.CoordinationFinding> findings)`

#### Parameters

- `analysedAt` (`java.time.Instant`)
- `tenancyId` (`java.lang.String`)
- `flaggedAttestorIds` (`java.util.Set<java.lang.String>`)
- `findings` (`java.util.List<io.casehub.eidos.api.CoordinationFinding>`)

## Methods

### `public java.time.Instant analysedAt()`

### `public final boolean equals(java.lang.Object o)`

#### Parameters

- `o` (`java.lang.Object`)

### `public java.util.List<io.casehub.eidos.api.CoordinationFinding> findings()`

### `public java.util.Set<java.lang.String> flaggedAttestorIds()`

### `public final int hashCode()`

### `public java.lang.String tenancyId()`

### `public final java.lang.String toString()`
