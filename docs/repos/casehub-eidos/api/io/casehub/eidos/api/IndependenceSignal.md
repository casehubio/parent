# io.casehub.eidos.api.TrustObservabilitySignal.IndependenceSignal

**Package:** `io.casehub.eidos.api`

**Kind:** `record`

## Fields

### `appliedWeight` (`double`)

### `capActivated` (`boolean`)

### `capabilityTag` (`java.lang.String`)

### `crossUnitCount` (`int`)

### `occurredAt` (`java.time.Instant`)

### `sameUnitCount` (`int`)

### `sameUnitShare` (`double`)

### `scoredAgentId` (`java.lang.String`)

### `tenancyId` (`java.lang.String`)

### `trustDimension` (`java.lang.String`)

## Record Components

### `appliedWeight` (`double`)

### `capActivated` (`boolean`)

### `capabilityTag` (`java.lang.String`)

### `crossUnitCount` (`int`)

### `occurredAt` (`java.time.Instant`)

### `sameUnitCount` (`int`)

### `sameUnitShare` (`double`)

### `scoredAgentId` (`java.lang.String`)

### `tenancyId` (`java.lang.String`)

### `trustDimension` (`java.lang.String`)

## Constructors

### `public IndependenceSignal(java.lang.String tenancyId, java.lang.String scoredAgentId, java.lang.String capabilityTag, java.lang.String trustDimension, java.time.Instant occurredAt, int sameUnitCount, int crossUnitCount, double sameUnitShare, boolean capActivated, double appliedWeight)`

#### Parameters

- `tenancyId` (`java.lang.String`)
- `scoredAgentId` (`java.lang.String`)
- `capabilityTag` (`java.lang.String`)
- `trustDimension` (`java.lang.String`)
- `occurredAt` (`java.time.Instant`)
- `sameUnitCount` (`int`)
- `crossUnitCount` (`int`)
- `sameUnitShare` (`double`)
- `capActivated` (`boolean`)
- `appliedWeight` (`double`)

## Methods

### `public double appliedWeight()`

### `public boolean capActivated()`

### `public java.lang.String capabilityTag()`

### `public int crossUnitCount()`

### `public final boolean equals(java.lang.Object o)`

#### Parameters

- `o` (`java.lang.Object`)

### `public final int hashCode()`

### `public java.time.Instant occurredAt()`

### `public int sameUnitCount()`

### `public double sameUnitShare()`

### `public java.lang.String scoredAgentId()`

### `public java.lang.String tenancyId()`

### `public final java.lang.String toString()`

### `public java.lang.String trustDimension()`
