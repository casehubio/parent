#!/bin/bash
set -euo pipefail

# Generate LLM API documentation for a TypeScript repo's packages using TypeDoc.
#
# Usage:
#   scripts/generate-ts-api-docs.sh <repo-root> [<packages-dir>]
#
# Defaults:
#   packages-dir: packages (Yarn workspace layout)
#
# Requires: Node.js 22+ on PATH. TypeDoc + typedoc-plugin-markdown installed via npx.
#
# Output: docs/guides/api/ in the repo root (clean-slate regeneration).
#         One subdirectory per package, one markdown file per exported type.
# Exit code: 0 if docs changed, 1 if no change (for CI diff-gating).

REPO_ROOT="${1:?Usage: generate-ts-api-docs.sh <repo-root> [<packages-dir>]}"
PACKAGES_DIR="${2:-packages}"

OUTPUT_DIR="$REPO_ROOT/docs/guides/api"
PKG_PATH="$REPO_ROOT/$PACKAGES_DIR"

if [ ! -d "$PKG_PATH" ]; then
  echo "Error: packages directory not found: $PKG_PATH"
  exit 2
fi

# Clean slate
rm -rf "$OUTPUT_DIR"
mkdir -p "$OUTPUT_DIR"

TOTAL=0
PROCESSED=0

for pkg in "$PKG_PATH"/*/; do
  name=$(basename "$pkg")
  entry="$pkg/src/index.ts"
  tsconfig="$pkg/tsconfig.json"

  if [ ! -f "$entry" ]; then
    continue
  fi
  if [ ! -f "$tsconfig" ]; then
    continue
  fi

  echo "Generating: $name"
  npx --package typedoc --package typedoc-plugin-markdown -- typedoc \
    --plugin typedoc-plugin-markdown \
    --out "$OUTPUT_DIR/$name" \
    --entryPoints "$entry" \
    --tsconfig "$tsconfig" \
    --exclude "**/*.test.ts" \
    --exclude "**/*.spec.ts" \
    --skipErrorChecking \
    --logLevel Warn \
    2>&1 | grep -v "^\[warning\]" || true

  count=$(find "$OUTPUT_DIR/$name" -name "*.md" 2>/dev/null | wc -l | tr -d ' ')
  TOTAL=$((TOTAL + count))
  PROCESSED=$((PROCESSED + 1))
done

echo "Generated $TOTAL types across $PROCESSED packages in $OUTPUT_DIR"

# Exit code for CI: 0 = changed (needs commit), 1 = no change
if git -C "$REPO_ROOT" diff --quiet -- docs/guides/api/ 2>/dev/null; then
  if git -C "$REPO_ROOT" ls-files --others -- docs/guides/api/ | grep -q .; then
    exit 0
  fi
  echo "No changes detected."
  exit 1
fi
exit 0
