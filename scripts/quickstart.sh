#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="076"
SKILL_SLUG="mob-react-native-expo-architecture"
REPO_URL="https://github.com/vbc-official/mob-react-native-expo-architecture.git"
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
  printf '  - %s: %s\n' "Expo SDK & RN Version" "Target Expo SDK version, React Native release, and New Architecture status."
  printf '  - %s: %s\n' "Navigation Topology" "Auth gates, tab bars, nested stacks, modals, and deep-link route map."
  printf '  - %s: %s\n' "Native Capabilities" "Required hardware or OS APIs such as camera, biometrics, or background tasks."
  printf '  - %s: %s\n' "Target Platforms" "iOS, Android, and optional web parity requirements with minimum OS versions."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Modular src/features/* and app/* directory layout with typed routes enabled."
  printf '%s\n' "2. [ ] Validated app.config.ts with explicit permissions, bundle IDs, and Hermes settings."
  printf '%s\n' "3. [ ] Passing TypeScript strict check and npx expo-doctor report."
  printf '%s\n' "4. [ ] Verified EAS development build running on both iOS and Android targets."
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
