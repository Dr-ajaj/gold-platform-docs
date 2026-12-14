# Graph Report - gold-hub  (2026-12-14)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1130 nodes · 1500 edges · 61 communities (44 shown, 17 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 18 edges (avg confidence: 0.83)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- tool_screens_3.dart
- with
- dependencies
- GeneratedPluginRegistrant.swift
- tool_screens_2.dart
- main.dart
- security.dart
- shop_screen.dart
- tool_screens.dart
- shop_link.dart
- with
- fetch-prices/index.ts
- github_usage.dart
- insights.dart
- preview_data.dart
- alerts.dart
- State
- tool_screens_4.dart
- widgets.dart
- String?
- login_screen.dart
- auto_lock.dart
- home_screen.dart
- release.yml
- derive_android_key.py
- package:flutter_test/flutter_test.dart
- push/index.ts
- theme.dart
- update_banner.dart
- update_check.dart
- win32_window.cpp
- .Create
- tools_section.dart
- Win32Window
- installer_io.dart
- .MessageHandler
- manifest.json
- FlutterWindow::OnCreate
- FlutterWindow
- StatelessWidget
- .MessageHandler
- save_file_web.dart
- save_file_io.dart
- analysis_options.yaml
- config.dart
- MaintenanceScreen
- installer_web.dart
- MainActivity.kt
- HubUpdate
- _LinePainter
- build
- ShopLink
- ContractsScreen
- HealthScoreScreen
- UsageScreen

## God Nodes (most connected - your core abstractions)
1. `Win32Window` - 27 edges
2. `with` - 15 edges
3. `dependencies` - 14 edges
4. `FlutterWindow` - 12 edges
5. `with` - 11 edges
6. `WindowClassRegistrar` - 8 edges
7. `Drbg` - 8 edges
8. `runShop()` - 8 edges
9. `flutter_launcher_icons` - 8 edges
10. `jobs` - 7 edges

## Surprising Connections (you probably didn't know these)
- `wWinMain()` --calls--> `CreateAndAttachConsole()`  [INFERRED]
  windows/runner/main.cpp → windows/runner/utils.cpp
- `FlutterWindow` --inherits--> `Win32Window`  [EXTRACTED]
  windows/runner/flutter_window.h → windows/runner/win32_window.h
- `FlutterWindow::OnCreate()` --calls--> `RegisterPlugins()`  [INFERRED]
  windows/runner/flutter_window.cpp → windows/flutter/generated_plugin_registrant.cc
- `wWinMain()` --calls--> `GetCommandLineArguments()`  [INFERRED]
  windows/runner/main.cpp → windows/runner/utils.cpp
- `FlutterWindow::OnCreate()` --calls--> `Win32Window::OnCreate()`  [EXTRACTED]
  windows/runner/flutter_window.cpp → windows/runner/win32_window.cpp

## Import Cycles
- None detected.

## Communities (61 total, 17 thin omitted)

### Community 0 - "tool_screens_3.dart"
Cohesion: 0.03
Nodes (66): activity, _add, _app, _audit, autoBackup, _bar, _bars, _bioOk (+58 more)

### Community 1 - "with"
Cohesion: 0.05
Nodes (55): env, if, needs, runs-on, steps, ANDROID_KEY_SEED, BUILD, SITE_TOKEN (+47 more)

### Community 2 - "dependencies"
Cohesion: 0.04
Nodes (47): dependencies, crypto, cupertino_icons, flutter, http, local_auth, material_ui, open_filex (+39 more)

### Community 3 - "GeneratedPluginRegistrant.swift"
Cohesion: 0.06
Nodes (18): app_links, Cocoa, Flutter, FlutterMacOS, Foundation, AppDelegate, SceneDelegate, RunnerTests (+10 more)

### Community 4 - "tool_screens_2.dart"
Cohesion: 0.05
Nodes (39): action, _add, _addPayment, askForm, auditActionAr, auditCsv, AuditScreen, _AuditScreenState (+31 more)

### Community 5 - "main.dart"
Cohesion: 0.05
Nodes (21): auth, build, createState, HubApp, _HubAppState, load, main, _previewShop (+13 more)

### Community 6 - "security.dart"
Cohesion: 0.05
Nodes (30): admin, autoLock, dark, HubPrefs, load, lockMinutes, readOnly, ReadOnlyError (+22 more)

### Community 7 - "shop_screen.dart"
Cohesion: 0.06
Nodes (33): _body, build, _connect, _connectPanel, createState, _editText, _error, _eventsTab (+25 more)

### Community 8 - "tool_screens.dart"
Cohesion: 0.06
Nodes (35): AlertsScreen, _AlertsScreenState, _all, BroadcastScreen, _BroadcastScreenState, build, _busy, children (+27 more)

### Community 9 - "shop_link.dart"
Cohesion: 0.06
Nodes (34): activity, authEvents, connect, connected, db, devices, disconnect, fromRow (+26 more)

### Community 10 - "with"
Cohesion: 0.08
Nodes (32): runs-on, steps, mac, jobs, android, macos, web, windows (+24 more)

### Community 11 - "fetch-prices/index.ts"
Cohesion: 0.11
Nodes (30): CORS, cronSecret(), fetchFx(), get(), jumped(), memo, near(), page() (+22 more)

### Community 12 - "github_usage.dart"
Cohesion: 0.06
Nodes (29): 1, ActionsUsage, build, _busy, byOs, counted, createState, _err (+21 more)

### Community 13 - "insights.dart"
Cohesion: 0.07
Nodes (27): activeUsers, b, clamp, contractAlerts, contractDaysLeft, _d, _day, days (+19 more)

### Community 14 - "preview_data.dart"
Cohesion: 0.07
Nodes (26): a, _ago, ev, now, previewAudit, previewBackups, previewBilling, previewChangelog (+18 more)

### Community 15 - "alerts.dart"
Cohesion: 0.07
Nodes (25): add, AlertLevel, alertsFor, billingAlerts, connected, _date, detail, HubAlert (+17 more)

### Community 16 - "State"
Cohesion: 0.10
Nodes (26): HomeScreen, _HomeScreenState, BackupScreen, _BackupState, ChangelogScreen, _ChangelogState, CompareScreen, _CompareState (+18 more)

### Community 17 - "tool_screens_4.dart"
Cohesion: 0.08
Nodes (26): HubShop, _bubble, build, createState, _device, DevicesScreen, _DevicesState, _f (+18 more)

### Community 18 - "widgets.dart"
Cohesion: 0.08
Nodes (20): blockedByReadOnly, build, child, color, _confirm, confirmDialog, d, danger (+12 more)

### Community 19 - "String?"
Cohesion: 0.11
Nodes (4): wWinMain(), CreateAndAttachConsole(), GetCommandLineArguments(), Utf8FromUtf16()

### Community 20 - "login_screen.dart"
Cohesion: 0.09
Nodes (20): auth, autofill, build, controller, createState, _email, _forgot, _go (+12 more)

### Community 21 - "auto_lock.dart"
Cohesion: 0.09
Nodes (15): auth, AutoLock, _AutoLockState, build, child, createState, dispose, _err (+7 more)

### Community 22 - "home_screen.dart"
Cohesion: 0.09
Nodes (13): _actionAr, _addTile, _audit, createState, hub, _load, onSignOut, onTheme (+5 more)

### Community 23 - "release.yml"
Cohesion: 0.10
Nodes (19): concurrency, cancel-in-progress, group, env, NAME, SITE_PATH, mac, default (+11 more)

### Community 24 - "derive_android_key.py"
Cohesion: 0.16
Nodes (5): derive(), Drbg, is_probable_prime(), main(), prime()

### Community 25 - "package:flutter_test/flutter_test.dart"
Cohesion: 0.11
Nodes (9): main, now, titles, main, main, now, main, _j (+1 more)

### Community 26 - "push/index.ts"
Cohesion: 0.14
Nodes (9): cronSecret(), Kind, sql, accessToken(), b64u(), CORS, sa(), send() (+1 more)

### Community 27 - "theme.dart"
Cohesion: 0.11
Nodes (16): apply, bg, card, danger, dark, font, HubColors, hubTheme (+8 more)

### Community 28 - "update_banner.dart"
Cohesion: 0.14
Nodes (10): build, _busy, createState, _error, initState, _install, _progress, _update (+2 more)

### Community 29 - "update_check.dart"
Cohesion: 0.13
Nodes (11): build, checkHubUpdate, hubPlatformKey, _int, j, p, parseHubUpdate, platform (+3 more)

### Community 30 - "win32_window.cpp"
Cohesion: 0.16
Nodes (5): Win32Window::Show(), EnableNonClientDpiScaling, WindowClassRegistrar, class_registered_, instance_

### Community 31 - ".Create"
Cohesion: 0.14
Nodes (8): Scale(), Point, x, y, Size, height, width, Win32Window::Win32Window()

### Community 32 - "tools_section.dart"
Cohesion: 0.15
Nodes (9): build, HubTool, hubToolGroups, icon, label, onTap, ready, t (+1 more)

### Community 33 - "Win32Window"
Cohesion: 0.17
Nodes (6): Win32Window::Destroy(), Win32Window::GetClientArea(), Win32Window, child_content_, quit_on_close_, window_handle_

### Community 34 - "installer_io.dart"
Cohesion: 0.17
Nodes (8): android, client, dir, file, installHubUpdate, path, url, windows

### Community 36 - "manifest.json"
Cohesion: 0.18
Nodes (10): background_color, description, display, icons, name, orientation, prefer_related_applications, short_name (+2 more)

### Community 37 - "FlutterWindow::OnCreate"
Cohesion: 0.22
Nodes (3): RegisterPlugins(), FlutterWindow::OnCreate(), Win32Window::OnCreate()

### Community 38 - "FlutterWindow"
Cohesion: 0.20
Nodes (5): FlutterWindow::OnDestroy(), FlutterWindow, flutter_controller_, project_, Win32Window::OnDestroy()

### Community 39 - "StatelessWidget"
Cohesion: 0.20
Nodes (9): _PillField, ToolFrame2, _ToolFrame, ToolsSection, _ToolTile, OutlinePill, Panel, PillTabs (+1 more)

### Community 41 - "save_file_web.dart"
Cohesion: 0.25
Nodes (4): blob, name, saveTextFile, url

### Community 42 - "save_file_io.dart"
Cohesion: 0.25
Nodes (4): dir, f, saveTextFile, writeAsString

### Community 43 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 44 - "config.dart"
Cohesion: 0.33
Nodes (5): hubPublishableKey, hubUrl, previewScreen, siteBase, sitePath

### Community 45 - "MaintenanceScreen"
Cohesion: 0.33
Nodes (4): MaintenanceScreen, _MaintenanceState, _MapState, ShopsMapScreen

## Knowledge Gaps
- **517 isolated node(s):** `activity`, `_add`, `_app`, `_audit`, `autoBackup` (+512 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 762 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Win32Window` connect `Win32Window` to `FlutterWindow::OnCreate`, `FlutterWindow`, `.MessageHandler`, `String?`, `win32_window.cpp`, `.Create`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **What connects `activity`, `_add`, `_app` to the rest of the system?**
  _517 weakly-connected nodes found - possible missing edges._
- **Should `tool_screens_3.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.02857142857142857 - nodes in this community are weakly interconnected._
- **Why does `FlutterWindow` connect `FlutterWindow` to `String?`, `Win32Window`, `.MessageHandler`, `FlutterWindow::OnCreate`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._
- **Should `with` be split into smaller, more focused modules?**
  _Cohesion score 0.05117845117845118 - nodes in this community are weakly interconnected._
- **Why does `WindowClassRegistrar` connect `win32_window.cpp` to `Win32Window`?**
  _High betweenness centrality (0.010) - this node is a cross-community bridge._
- **Should `dependencies` be split into smaller, more focused modules?**
  _Cohesion score 0.041666666666666664 - nodes in this community are weakly interconnected._