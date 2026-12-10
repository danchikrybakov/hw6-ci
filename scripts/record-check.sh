#!/usr/bin/env bash
set -euo pipefail

report=$1
title=$2
shift 2

{
    printf '\n## %s\n\n' "$title"
    printf 'Команда `%s`\n\n````text\n' "$*"
} >> "$report"

if "$@" 2>&1 | tee -a "$report"; then
    status=0
else
    status=$?
fi

printf '\n````\n\nКод возврата `%s`.\n' "$status" >> "$report"
exit "$status"
