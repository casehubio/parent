# io.casehub.eidos.api.CoordinationAnalysisCompleted

**Package:** `io.casehub.eidos.api`

**Kind:** `record`

## Fields

### `completedAt` (`java.time.Instant`)

### `dataPointsAnalysed` (`int`)

### `insularGroupsFound` (`int`)

### `ringsFound` (`int`)

### `temporalClustersFound` (`int`)

### `tenancyId` (`java.lang.String`)

### `totalFlaggedAttestors` (`int`)

## Record Components

### `completedAt` (`java.time.Instant`)

### `dataPointsAnalysed` (`int`)

### `insularGroupsFound` (`int`)

### `ringsFound` (`int`)

### `temporalClustersFound` (`int`)

### `tenancyId` (`java.lang.String`)

### `totalFlaggedAttestors` (`int`)

## Constructors

### `public CoordinationAnalysisCompleted(java.lang.String tenancyId, java.time.Instant completedAt, int dataPointsAnalysed, int ringsFound, int temporalClustersFound, int insularGroupsFound, int totalFlaggedAttestors)`

#### Parameters

- `tenancyId` (`java.lang.String`)
- `completedAt` (`java.time.Instant`)
- `dataPointsAnalysed` (`int`)
- `ringsFound` (`int`)
- `temporalClustersFound` (`int`)
- `insularGroupsFound` (`int`)
- `totalFlaggedAttestors` (`int`)

## Methods

### `public java.time.Instant completedAt()`

### `public int dataPointsAnalysed()`

### `public final boolean equals(java.lang.Object o)`

#### Parameters

- `o` (`java.lang.Object`)

### `public final int hashCode()`

### `public int insularGroupsFound()`

### `public int ringsFound()`

### `public int temporalClustersFound()`

### `public java.lang.String tenancyId()`

### `public final java.lang.String toString()`

### `public int totalFlaggedAttestors()`
