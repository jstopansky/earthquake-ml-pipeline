#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BUILD_DIR="$REPO_ROOT/build/api_worker"

rm -rf "$BUILD_DIR"
mkdir -p "$BUILD_DIR"

cp "$REPO_ROOT"/functions/api_worker/*.py "$BUILD_DIR/"
cp -r "$REPO_ROOT/gcp_helpers/src/gcp_helpers" "$BUILD_DIR/"
rm -rf "$BUILD_DIR/gcp_helpers/__pycache__"

uv --directory "$REPO_ROOT" export \
  --package api-worker \
  --no-dev \
  --no-emit-workspace \
  --no-hashes \
  -o "$BUILD_DIR/requirements.txt"

echo "Built api_worker bundle at $BUILD_DIR"

