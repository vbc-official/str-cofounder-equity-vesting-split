#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="383"
SKILL_SLUG="str-cofounder-equity-vesting-split"
REPO_URL="https://github.com/vbc-official/str-cofounder-equity-vesting-split.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Co-Founder Profiles" "Each founder's full-time vs part-time status, role (CEO/CTO/etc.), and start date."
  printf '  - %s: %s\n' "Pre-Incorporation Contributions" "Verified cash invested, working prototypes, patents, or customer contracts brought in."
  printf '  - %s: %s\n' "Compensation & Risk" "Salary foregone, personal guarantees, and full-time transition timeline."
  printf '  - %s: %s\n' "Jurisdiction & Entity Type" "Legal entity structure (e.g., Delaware C-Corp) and local tax election rules."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Co-founder contribution scorecard and agreed equity split summary"
  printf '%s\n' "2. [ ] Vesting schedule, cliff, and double-trigger acceleration term summary"
  printf '%s\n' "3. [ ] IP assignment and founder stock restriction checklist for legal counsel"
  printf '%s\n' "4. [ ] 30-day 83(b) election filing tracker with deadline alerts"
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
