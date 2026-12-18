---
name: mob-react-native-expo-architecture
description: >-
  Use when: Bootstrapping a new React Native app with Expo SDK and file-based Expo Router. Designs modular React Native and Expo Router applications with typed navigation, New Architecture readiness, feature boundaries, and clean native module integration. Produces: Modular src/features/* and app/* directory layout with typed routes enabled. | Kích hoạt khi cần: Kiến trúc Ứng dụng Modular với React Native và Expo Router - Thiết kế ứng dụng React Native và Expo Router theo mô hình module với điều hướng an toàn kiểu, sẵn sàng cho New Architecture, phân tách tính năng và tích hợp native sạch sẽ..
---

# React Native and Expo Router Modular App Architecture (Kiến trúc Ứng dụng Modular với React Native và Expo Router)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Mobile, Desktop & Extensions | **Repository:** `vbc-official/mob-react-native-expo-architecture`
> **VI Summary:** Thiết kế ứng dụng React Native và Expo Router theo mô hình module với điều hướng an toàn kiểu, sẵn sàng cho New Architecture, phân tách tính năng và tích hợp native sạch sẽ.

## 1. When to Use / Khi nào kích hoạt
- Bootstrapping a new React Native app with Expo SDK and file-based Expo Router.
- Refactoring a monolithic screens folder into domain-driven feature modules.
- Migrating legacy React Native codebases to Fabric, TurboModules, and Hermes.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Keep route files in app/ thin so they only compose feature screens and typed params.
- Isolate platform-specific native bridges behind typed adapter interfaces.
- Enforce unidirectional data flow with server-state caching separate from local UI state.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Expo SDK & RN Version** | Target Expo SDK version, React Native release, and New Architecture status. |
| **Navigation Topology** | Auth gates, tab bars, nested stacks, modals, and deep-link route map. |
| **Native Capabilities** | Required hardware or OS APIs such as camera, biometrics, or background tasks. |
| **Target Platforms** | iOS, Android, and optional web parity requirements with minimum OS versions. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Route files in app/ must not contain business logic or direct fetch calls; delegate to feature hooks.
- Every Expo Config Plugin change requires a clean npx expo prebuild --clean verification.
- Enable TypeScript strict mode and ban default exports inside feature internals for predictable refactoring.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Testing native modules only in Expo Go and discovering missing config plugins in release builds.
- [!] Creating circular dependencies between shared UI components and feature-level auth stores.
- [!] Storing large JSON blobs in AsyncStorage instead of synchronous MMKV or SQLite.

### Verification Checklist
- [ ] Modular src/features/* and app/* directory layout with typed routes enabled.
- [ ] Validated app.config.ts with explicit permissions, bundle IDs, and Hermes settings.
- [ ] Passing TypeScript strict check and npx expo-doctor report.
- [ ] Verified EAS development build running on both iOS and Android targets.
