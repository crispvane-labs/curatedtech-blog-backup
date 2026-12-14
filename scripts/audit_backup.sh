#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

WARN_BYTES=$((50 * 1024 * 1024))
MAX_BYTES=$((100 * 1024 * 1024))
ERRORS=0

echo "Running zero-PII, secret, and GitHub file-size audit..."

# 1. File size checks (excluding .git)
while IFS= read -r -d '' file; do
  size=$(wc -c < "$file")
  if (( size >= MAX_BYTES )); then
    echo "FAIL: $file is $((size / 1024 / 1024)) MiB (>= 100 MiB GitHub limit)"
    ERRORS=$((ERRORS + 1))
  elif (( size >= WARN_BYTES )); then
    echo "WARN: $file is $((size / 1024 / 1024)) MiB (>= 50 MiB GitHub warning threshold)"
  fi
done < <(find . -path './.git' -prune -o -type f -print0)

# 2. Local path, secret, and enterprise admin URL checks (excluding this script's own regexes)
PATTERN='(/Users/[A-Za-z0-9._-]+|github\.com/enterprises/|BEGIN [A-Z ]*PRIVATE KEY|AIza[0-9A-Za-z_-]{35}|ghp_[0-9A-Za-z]{36}|gho_[0-9A-Za-z]{36})'

if grep -rnE --exclude-dir=.git --exclude='audit_backup.sh' "$PATTERN" . ; then
  echo "FAIL: Detected local path, secret, or restricted URL in repository files above."
  ERRORS=$((ERRORS + 1))
fi

if (( ERRORS > 0 )); then
  echo "Audit FAILED with $ERRORS error(s)."
  exit 1
fi

echo "Audit PASSED: Zero PII/secrets detected and all files within GitHub size limits."
