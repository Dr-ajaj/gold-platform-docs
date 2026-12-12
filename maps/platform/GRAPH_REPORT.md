# Graph Report - gold-hub  (2026-12-11)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1106 nodes · 1440 edges · 66 communities (44 shown, 22 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 17 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- tool_screens_3.dart
- with
- dependencies
- GeneratedPluginRegistrant.swift
- tool_screens_2.dart
- main.dart
- shop_screen.dart
- tool_screens.dart
- shop_link.dart
- github_usage.dart
- with
- State
- insights.dart
- preview_data.dart
- alerts.dart
- 20261210090000_v004_hub_tools_2.sql
- tool_screens_4.dart
- widgets.dart
- home_screen.dart
- utils.cpp
- login_screen.dart
- auto_lock.dart
- security.dart
- derive_android_key.py
- win32_window.cpp
- package:flutter_test/flutter_test.dart
- hub_prefs.dart
- FlutterWindow
- theme.dart
- release.yml
- update_banner.dart
- update_check.dart
- tools_section.dart
- installer_io.dart
- Win32Window
- manifest.json
- StatelessWidget
- .MessageHandler
- index.ts
- generated_plugin_registrant.cc
- save_file_web.dart
- save_file_io.dart
- analysis_options.yaml
- config.dart
- installer_web.dart
- public.hub_prices
- publish_site.sh
- Point
- Size
- MainActivity.kt
- HubUpdate
- _LinePainter
- build
- ShopLink
- ChangelogScreen
- MaintenanceScreen
- NewShopScreen
- UsageScreen

## God Nodes (most connected - your core abstractions)
1. `Win32Window` - 21 edges
2. `dependencies` - 14 edges
3. `with` - 12 edges
4. `FlutterWindow` - 10 edges
5. `with` - 10 edges
6. `WindowClassRegistrar` - 9 edges
7. `Drbg` - 8 edges
8. `public.shops` - 8 edges
9. `flutter_launcher_icons` - 8 edges
10. `jobs` - 7 edges

## Surprising Connections (you probably didn't know these)
- `wWinMain()` --calls--> `CreateAndAttachConsole()`  [INFERRED]
  windows/runner/main.cpp → windows/runner/utils.cpp
- `FlutterWindow` --inherits--> `Win32Window`  [EXTRACTED]
  windows/runner/flutter_window.h → windows/runner/win32_window.h
- `wWinMain()` --calls--> `GetCommandLineArguments()`  [INFERRED]
  windows/runner/main.cpp → windows/runner/utils.cpp
- `public.billing` --references--> `public.shops`  [EXTRACTED]
  supabase/migrations/20261210060000_v003_hub_tools.sql → supabase/migrations/20261205200000_v001_hub_base.sql
- `public.contracts` --references--> `public.shops`  [EXTRACTED]
  supabase/migrations/20261210090000_v004_hub_tools_2.sql → supabase/migrations/20261205200000_v001_hub_base.sql

## Import Cycles
- None detected.

## Communities (66 total, 22 thin omitted)

### Community 0 - "tool_screens_3.dart"
Cohesion: 0.03
Nodes (66): activity, _add, _app, _audit, autoBackup, _bar, _bars, _bioOk (+58 more)

### Community 1 - "with"
Cohesion: 0.06
Nodes (49): env, needs, runs-on, steps, ANDROID_KEY_SEED, BUILD, SITE_TOKEN, VERSION (+41 more)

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
Nodes (19): auth, build, createState, load, main, _previewShop, _previewShop2, _pv (+11 more)

### Community 6 - "shop_screen.dart"
Cohesion: 0.06
Nodes (33): _body, build, _connect, _connectPanel, createState, _editText, _error, _eventsTab (+25 more)

### Community 7 - "tool_screens.dart"
Cohesion: 0.06
Nodes (35): AlertsScreen, _AlertsScreenState, _all, BroadcastScreen, _BroadcastScreenState, build, _busy, children (+27 more)

### Community 8 - "shop_link.dart"
Cohesion: 0.06
Nodes (34): activity, authEvents, connect, connected, db, devices, disconnect, fromRow (+26 more)

### Community 9 - "github_usage.dart"
Cohesion: 0.06
Nodes (29): 1, ActionsUsage, build, _busy, byOs, counted, createState, _err (+21 more)

### Community 10 - "with"
Cohesion: 0.08
Nodes (31): runs-on, steps, mac, jobs, android, macos, web, windows (+23 more)

### Community 11 - "State"
Cohesion: 0.10
Nodes (28): HubApp, _HubAppState, BackupScreen, _BackupState, CompareScreen, _CompareState, ContractsScreen, _ContractsState (+20 more)

### Community 12 - "insights.dart"
Cohesion: 0.07
Nodes (27): activeUsers, b, clamp, contractAlerts, contractDaysLeft, _d, _day, days (+19 more)

### Community 13 - "preview_data.dart"
Cohesion: 0.07
Nodes (26): a, _ago, ev, now, previewAudit, previewBackups, previewBilling, previewChangelog (+18 more)

### Community 14 - "alerts.dart"
Cohesion: 0.07
Nodes (25): add, AlertLevel, alertsFor, billingAlerts, connected, _date, detail, HubAlert (+17 more)

### Community 15 - "20261210090000_v004_hub_tools_2.sql"
Cohesion: 0.10
Nodes (20): private.is_developer(), public.audit_log, public.developers, public.shops, public.shop_access, public.shop_gate(), payments_shop_idx, public.billing (+12 more)

### Community 16 - "tool_screens_4.dart"
Cohesion: 0.08
Nodes (26): HubShop, _bubble, build, createState, _device, DevicesScreen, _DevicesState, _f (+18 more)

### Community 17 - "widgets.dart"
Cohesion: 0.08
Nodes (20): blockedByReadOnly, build, child, color, _confirm, confirmDialog, d, danger (+12 more)

### Community 18 - "home_screen.dart"
Cohesion: 0.08
Nodes (15): _actionAr, _addTile, _audit, createState, HomeScreen, _HomeScreenState, hub, _load (+7 more)

### Community 19 - "utils.cpp"
Cohesion: 0.12
Nodes (4): wWinMain(), CreateAndAttachConsole(), GetCommandLineArguments(), Utf8FromUtf16()

### Community 20 - "login_screen.dart"
Cohesion: 0.09
Nodes (20): auth, autofill, build, controller, createState, _email, _forgot, _go (+12 more)

### Community 21 - "auto_lock.dart"
Cohesion: 0.09
Nodes (15): auth, AutoLock, _AutoLockState, build, child, createState, dispose, _err (+7 more)

### Community 22 - "security.dart"
Cohesion: 0.09
Nodes (17): askPin, bio, bioAvailable, c, checkPin, hashPin, hasPin, HubSecurity (+9 more)

### Community 23 - "derive_android_key.py"
Cohesion: 0.16
Nodes (5): derive(), Drbg, is_probable_prime(), main(), prime()

### Community 24 - "win32_window.cpp"
Cohesion: 0.14
Nodes (8): EnableNonClientDpiScaling, Scale(), Win32Window::Win32Window(), WindowClassRegistrar, class_registered_, WindowClassRegistrar::GetWindowClass(), instance_, WindowClassRegistrar::UnregisterWindowClass()

### Community 25 - "package:flutter_test/flutter_test.dart"
Cohesion: 0.11
Nodes (9): main, now, titles, main, main, now, main, _j (+1 more)

### Community 26 - "hub_prefs.dart"
Cohesion: 0.11
Nodes (13): admin, autoLock, dark, HubPrefs, load, lockMinutes, readOnly, ReadOnlyError (+5 more)

### Community 27 - "FlutterWindow"
Cohesion: 0.12
Nodes (4): FlutterWindow, flutter_controller_, FlutterWindow::FlutterWindow(), project_

### Community 28 - "theme.dart"
Cohesion: 0.11
Nodes (16): apply, bg, card, danger, dark, font, HubColors, hubTheme (+8 more)

### Community 29 - "release.yml"
Cohesion: 0.12
Nodes (16): concurrency, cancel-in-progress, group, env, NAME, SITE_PATH, mac, default (+8 more)

### Community 30 - "update_banner.dart"
Cohesion: 0.14
Nodes (10): build, _busy, createState, _error, initState, _install, _progress, _update (+2 more)

### Community 31 - "update_check.dart"
Cohesion: 0.13
Nodes (11): build, checkHubUpdate, hubPlatformKey, _int, j, p, parseHubUpdate, platform (+3 more)

### Community 32 - "tools_section.dart"
Cohesion: 0.15
Nodes (9): build, HubTool, hubToolGroups, icon, label, onTap, ready, t (+1 more)

### Community 33 - "installer_io.dart"
Cohesion: 0.17
Nodes (8): android, client, dir, file, installHubUpdate, path, url, windows

### Community 34 - "Win32Window"
Cohesion: 0.24
Nodes (4): Win32Window, child_content_, quit_on_close_, window_handle_

### Community 35 - "manifest.json"
Cohesion: 0.18
Nodes (10): background_color, description, display, icons, name, orientation, prefer_related_applications, short_name (+2 more)

### Community 36 - "StatelessWidget"
Cohesion: 0.20
Nodes (9): _PillField, ToolFrame2, _ToolFrame, ToolsSection, _ToolTile, OutlinePill, Panel, PillTabs (+1 more)

### Community 38 - "index.ts"
Cohesion: 0.25
Nodes (3): cronSecret(), Kind, sql

### Community 40 - "save_file_web.dart"
Cohesion: 0.25
Nodes (4): blob, name, saveTextFile, url

### Community 41 - "save_file_io.dart"
Cohesion: 0.25
Nodes (4): dir, f, saveTextFile, writeAsString

### Community 42 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 43 - "config.dart"
Cohesion: 0.33
Nodes (5): hubPublishableKey, hubUrl, previewScreen, siteBase, sitePath

### Community 47 - "Point"
Cohesion: 0.50
Nodes (3): Point, x, y

### Community 48 - "Size"
Cohesion: 0.50
Nodes (3): Size, height, width

## Knowledge Gaps
- **517 isolated node(s):** `activity`, `_add`, `_app`, `_audit`, `autoBackup` (+512 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 746 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Win32Window` connect `Win32Window` to `.MessageHandler`, `Point`, `Size`, `utils.cpp`, `win32_window.cpp`, `FlutterWindow`?**
  _High betweenness centrality (0.004) - this node is a cross-community bridge._
- **What connects `activity`, `_add`, `_app` to the rest of the system?**
  _517 weakly-connected nodes found - possible missing edges._
- **Should `tool_screens_3.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.028169014084507043 - nodes in this community are weakly interconnected._
- **Why does `HubShop` connect `tool_screens_4.dart` to `shop_link.dart`, `tool_screens_3.dart`, `shop_screen.dart`?**
  _High betweenness centrality (0.004) - this node is a cross-community bridge._
- **Should `with` be split into smaller, more focused modules?**
  _Cohesion score 0.058673469387755105 - nodes in this community are weakly interconnected._
- **Why does `Size` connect `Size` to `win32_window.cpp`, `Win32Window`?**
  _High betweenness centrality (0.003) - this node is a cross-community bridge._
- **Should `dependencies` be split into smaller, more focused modules?**
  _Cohesion score 0.041666666666666664 - nodes in this community are weakly interconnected._