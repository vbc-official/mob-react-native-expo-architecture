#!/usr/bin/env python3
"""Python runner and input validator for mob-react-native-expo-architecture."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "076",
  "slug": "mob-react-native-expo-architecture",
  "title": "React Native and Expo Router Modular App Architecture",
  "description": "Designs modular React Native and Expo Router applications with typed navigation, New Architecture readiness, feature boundaries, and clean native module integration.",
  "category": "Mobile, Desktop & Extensions",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Expo SDK & RN Version",
      "detail": "Target Expo SDK version, React Native release, and New Architecture status."
    },
    {
      "field": "Navigation Topology",
      "detail": "Auth gates, tab bars, nested stacks, modals, and deep-link route map."
    },
    {
      "field": "Native Capabilities",
      "detail": "Required hardware or OS APIs such as camera, biometrics, or background tasks."
    },
    {
      "field": "Target Platforms",
      "detail": "iOS, Android, and optional web parity requirements with minimum OS versions."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Define Feature Module Boundaries",
      "actions": [
        "Separate src/features/<domain> modules from thin Expo Router files in app/.",
        "Restrict cross-feature imports to public index.ts barrels and shared core packages."
      ]
    },
    {
      "stepTitle": "Configure Typed Expo Router Navigation",
      "actions": [
        "Enable typedRoutes in app.json and define layout groups for auth and main tabs.",
        "Implement declarative redirect guards in root _layout.tsx based on hydrated session state."
      ]
    },
    {
      "stepTitle": "Configure Prebuild and Native Plugins",
      "actions": [
        "Declare all iOS Info.plist and AndroidManifest permissions via Expo Config Plugins.",
        "Verify Hermes bytecode compilation and New Architecture flags in app.config.ts."
      ]
    },
    {
      "stepTitle": "Separate Server State and Client State",
      "actions": [
        "Use TanStack Query or RTK Query for remote caching, pagination, and optimistic updates.",
        "Keep ephemeral UI state in local hooks or minimal Zustand stores with MMKV persistence."
      ]
    },
    {
      "stepTitle": "Validate Development Builds and Type Safety",
      "actions": [
        "Run npx expo-doctor and TypeScript strict checks before native prebuild.",
        "Verify dev client builds on physical iOS and Android devices via EAS Build."
      ]
    }
  ],
  "rules": [
    "Route files in app/ must not contain business logic or direct fetch calls; delegate to feature hooks.",
    "Every Expo Config Plugin change requires a clean npx expo prebuild --clean verification.",
    "Enable TypeScript strict mode and ban default exports inside feature internals for predictable refactoring."
  ],
  "pitfalls": [
    "Testing native modules only in Expo Go and discovering missing config plugins in release builds.",
    "Creating circular dependencies between shared UI components and feature-level auth stores.",
    "Storing large JSON blobs in AsyncStorage instead of synchronous MMKV or SQLite."
  ],
  "checklist": [
    "Modular src/features/* and app/* directory layout with typed routes enabled.",
    "Validated app.config.ts with explicit permissions, bundle IDs, and Hermes settings.",
    "Passing TypeScript strict check and npx expo-doctor report.",
    "Verified EAS development build running on both iOS and Android targets."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
