# io.casehub.eidos.api.AgentIdentityOverlay

**Package:** `io.casehub.eidos.api`

**Kind:** `interface`

Composes an overlay on top of an authored agent descriptor.

<p>Pipeline semantics: when multiple overlays are registered, each
receives the output of the previous overlay. Lower `.priority()`
values run first.

<p>Contract: return the input descriptor unchanged (same object
reference) if no modification is needed.

## Methods

### `public abstract io.casehub.eidos.api.AgentDescriptor apply(io.casehub.eidos.api.AgentDescriptor authored)`

#### Parameters

- `authored` (`io.casehub.eidos.api.AgentDescriptor`)

### `public default int priority()`
