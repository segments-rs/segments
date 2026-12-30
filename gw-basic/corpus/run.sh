#!/bin/sh
# Runs every A6 corpus case: each `.bas` (or bare REPL for stdin-only cases) in a fresh
# directory, diffing full stdout against its `.expected`. Usage: run.sh <gwbasic-binary>.
set -u
BIN=${1:?usage: run.sh <gwbasic-binary>}
HERE=$(cd "$(dirname "$0")" && pwd)
fail=0
for exp in "$HERE"/*.expected; do
  name=$(basename "$exp" .expected)
  work=$(mktemp -d)
  cp "$HERE/pc_foreign.b" "$HERE/pc_prot.p" "$work/" 2>/dev/null
  if [ -f "$HERE/$name.bas" ]; then cp "$HERE/$name.bas" "$work/"; fi
  stdin=/dev/null
  if [ -f "$HERE/$name.stdin" ]; then stdin="$HERE/$name.stdin"; fi
  if [ -f "$HERE/$name.bas" ]; then
    (cd "$work" && timeout 30 "$BIN" "$name.bas" <"$stdin" >out.txt 2>&1)
  else
    (cd "$work" && timeout 30 "$BIN" <"$stdin" >out.txt 2>&1)
  fi
  if cmp -s "$work/out.txt" "$exp"; then
    echo "ok $name"
  else
    echo "FAIL $name (kept in $work)"
    fail=1
  fi
done
exit $fail
