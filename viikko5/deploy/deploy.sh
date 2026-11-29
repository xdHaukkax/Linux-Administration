#!/bin/bash
set -euo pipefail

COMMIT="${1:?Commit SHA is required}"

if [[ ! "$COMMIT" =~ ^[0-9a-f]{40}$ ]]; then
    echo "Invalid commit SHA"
    exit 1
fi

sudo /usr/local/sbin/viikko5-deploy "$COMMIT"
