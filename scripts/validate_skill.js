#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
