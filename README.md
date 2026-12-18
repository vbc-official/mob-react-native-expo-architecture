# React Native and Expo Router Modular App Architecture (Kiến trúc Ứng dụng Modular với React Native và Expo Router)

> **Category / Danh mục:** Mobile, Desktop & Extensions | **Repository:** `vbc-official/mob-react-native-expo-architecture` | **License:** MIT

- **EN:** Designs modular React Native and Expo Router applications with typed navigation, New Architecture readiness, feature boundaries, and clean native module integration.
- **VI:** **Kiến trúc Ứng dụng Modular với React Native và Expo Router** - Thiết kế ứng dụng React Native và Expo Router theo mô hình module với điều hướng an toàn kiểu, sẵn sàng cho New Architecture, phân tách tính năng và tích hợp native sạch sẽ.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **React Native and Expo Router Modular App Architecture** (**Kiến trúc Ứng dụng Modular với React Native và Expo Router**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Bootstrapping a new React Native app with Expo SDK and file-based Expo Router.
- Refactoring a monolithic screens folder into domain-driven feature modules.
- Migrating legacy React Native codebases to Fabric, TurboModules, and Hermes.

**Sample Prompts (EN / VI):**
- *"Use `mob-react-native-expo-architecture` to execute React Native and Expo Router Modular App Architecture for my current project."*
- *"Áp dụng skill `mob-react-native-expo-architecture` (Kiến trúc Ứng dụng Modular với React Native và Expo Router) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for React Native and Expo Router Modular App Architecture."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Keep route files in app/ thin so they only compose feature screens and typed params.
- Isolate platform-specific native bridges behind typed adapter interfaces.
- Enforce unidirectional data flow with server-state caching separate from local UI state.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Expo SDK & RN Version** | Target Expo SDK version, React Native release, and New Architecture status. |
| **Navigation Topology** | Auth gates, tab bars, nested stacks, modals, and deep-link route map. |
| **Native Capabilities** | Required hardware or OS APIs such as camera, biometrics, or background tasks. |
| **Target Platforms** | iOS, Android, and optional web parity requirements with minimum OS versions. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Expo SDK & RN Version": "<Target Expo SDK version, React Native release, a>",
  "Navigation Topology": "<Auth gates, tab bars, nested stacks, modals, and>",
  "Native Capabilities": "<Required hardware or OS APIs such as camera, bio>",
  "Target Platforms": "<iOS, Android, and optional web parity requiremen>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Define Feature Module Boundaries
  - Separate src/features/<domain> modules from thin Expo Router files in app/.
  - Restrict cross-feature imports to public index.ts barrels and shared core packages.

### Step 2: Configure Typed Expo Router Navigation
  - Enable typedRoutes in app.json and define layout groups for auth and main tabs.
  - Implement declarative redirect guards in root _layout.tsx based on hydrated session state.

### Step 3: Configure Prebuild and Native Plugins
  - Declare all iOS Info.plist and AndroidManifest permissions via Expo Config Plugins.
  - Verify Hermes bytecode compilation and New Architecture flags in app.config.ts.

### Step 4: Separate Server State and Client State
  - Use TanStack Query or RTK Query for remote caching, pagination, and optimistic updates.
  - Keep ephemeral UI state in local hooks or minimal Zustand stores with MMKV persistence.

### Step 5: Validate Development Builds and Type Safety
  - Run npx expo-doctor and TypeScript strict checks before native prebuild.
  - Verify dev client builds on physical iOS and Android devices via EAS Build.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Route files in app/ must not contain business logic or direct fetch calls; delegate to feature hooks.
- Every Expo Config Plugin change requires a clean npx expo prebuild --clean verification.
- Enable TypeScript strict mode and ban default exports inside feature internals for predictable refactoring.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Testing native modules only in Expo Go and discovering missing config plugins in release builds.
- [!] Creating circular dependencies between shared UI components and feature-level auth stores.
- [!] Storing large JSON blobs in AsyncStorage instead of synchronous MMKV or SQLite.

### Verification Checklist
- [ ] Modular src/features/* and app/* directory layout with typed routes enabled.
- [ ] Validated app.config.ts with explicit permissions, bundle IDs, and Hermes settings.
- [ ] Passing TypeScript strict check and npx expo-doctor report.
- [ ] Verified EAS development build running on both iOS and Android targets.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/mob-react-native-expo-architecture.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\mob-react-native-expo-architecture` (Windows) or `~/.gemini/config/plugins/mob-react-native-expo-architecture` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/mob-react-native-expo-architecture/` into `.agents/skills/mob-react-native-expo-architecture` or `.claude/skills/mob-react-native-expo-architecture`.

### Repository Layout / Cấu trúc tệp
```text
mob-react-native-expo-architecture/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/mob-react-native-expo-architecture/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
