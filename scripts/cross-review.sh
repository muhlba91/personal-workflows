#!/usr/bin/env bash
# Send one message file to the reviewer and print its reply.
# usage: REVIEWER=agy|claude REVIEWER_MODEL=<model> cross-review.sh <message.md> <exchange-dir>
set -euo pipefail
umask 077

fail() {
  echo "$1" >&2
  exit "${2:-1}"
}

(($# == 2)) || fail "usage: cross-review.sh <message.md> <exchange-dir>" 2
: "${REVIEWER:?set REVIEWER to agy or claude}"
# without it the reviewer runs its own default, which may be top tier
: "${REVIEWER_MODEL:?set REVIEWER_MODEL to the approved model}"

case ${REVIEWER} in
agy)
  # agy reads a piped prompt only without -p
  args=(--output-format json --print-timeout 60m)
  resume=--conversation
  id='.conversation_id // empty'
  reply='.response // ""'
  ok='.status == "SUCCESS"'
  ;;
claude)
  # manual mode denies what no allow rule grants, as nobody can answer a prompt
  args=(-p --output-format json --permission-mode manual)
  resume=--resume
  id='.session_id // empty'
  reply='[.earlier_results[]?, .result // empty] | join("\n\n")'
  ok='.is_error == false'
  # milliseconds, as long as the print timeout of agy
  export CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS="${CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS:-3600000}"
  ;;
*)
  fail "unknown reviewer: ${REVIEWER}" 2
  ;;
esac

command -v jq >/dev/null || fail "jq is not installed" 2
[[ -s $1 ]] || fail "no message: $1" 2
msg=$(realpath "$1")
# a leading slash would run a command of the reviewer's harness
first=$(grep -m1 -o '[^[:space:]]' "${msg}" | head -n 1 || true)
[[ ${first} != / ]] || fail "message must not start with /" 2

mkdir -p "$2"
dir=$(realpath "$2")
mkdir "${dir}/lock" 2>/dev/null ||
  fail "another call is running; remove ${dir}/lock only when no reviewer process is left"
trap 'rmdir "${dir}/lock"' EXIT
child=
# stop the reviewer before the lock goes, so a retry cannot run next to it
trap '[[ -z ${child} ]] || { kill "${child}" 2>/dev/null; wait "${child}" || true; }; exit 143' INT TERM

if [[ -s "${dir}/reviewer" && $(<"${dir}/reviewer") != "${REVIEWER}" ]]; then
  fail "this exchange belongs to $(<"${dir}/reviewer"), use a new directory" 2
fi
echo "${REVIEWER}" >"${dir}/reviewer"

n=$(($(find "${dir}" -maxdepth 1 -name 'reply-*.json' | wc -l) + 1))
if [[ -s "${dir}/conversation" ]]; then
  args+=("${resume}" "$(<"${dir}/conversation")")
fi
args+=(--model "${REVIEWER_MODEL}")

[[ ${msg} -ef "${dir}/message-${n}.md" ]] || cp "${msg}" "${dir}/message-${n}.md"
out="${dir}/reply-${n}.json"
log="${dir}/reply-${n}.log"
status=0
"${REVIEWER}" "${args[@]}" <"${msg}" >"${out}" 2>"${log}" &
child=$!
wait "${child}" || status=$?

# saved even for a failed call, so that a retry resumes the same conversation
conversation=$(jq -r "${id}" "${out}" 2>/dev/null || true)
if [[ -n ${conversation} ]]; then
  echo "${conversation}" >"${dir}/conversation.tmp"
  mv "${dir}/conversation.tmp" "${dir}/conversation"
fi

# agy notes denied tools on stderr, claude lists them in the reply
cat "${log}" >&2
jq -r '.permission_denials[]? | "denied: \(.tool_name) \(.tool_input | tojson | .[:200])"' "${out}" >&2 || true
if ((status != 0)) || ! jq -e "(${ok}) and ((${reply}) | length > 0)" "${out}" >/dev/null; then
  fail "no usable reply (exit ${status}), see ${out}"
fi
if grep -q '^Background tasks still running' "${log}"; then
  fail "reviewer stopped before its subagents finished, see ${out}"
fi

[[ -n ${conversation} ]] || fail "reply has no conversation id, see ${out}"
jq -r "${reply}" "${out}"
