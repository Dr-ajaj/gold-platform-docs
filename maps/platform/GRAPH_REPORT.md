# Graph Report - gold-hub  (2026-12-17)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1913 nodes · 2535 edges · 106 communities (73 shown, 33 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 18 edges (avg confidence: 0.83)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- tool_screens_3.dart
- home_screen.dart
- shop_screen.dart
- whats_new.dart
- shop_link.dart
- with
- members_tab.dart
- fetch-prices/index.ts
- update_banner.dart
- theme.dart
- overview.dart
- tool_screens_2.dart
- GeneratedPluginRegistrant.swift
- ui.dart
- main.dart
- preview_data.dart
- login_screen.dart
- extra_tabs.dart
- shop_tools_tab.dart
- steps
- with
- github_usage.dart
- tool_screens.dart
- State
- tool_screens_5.dart
- handoff.dart
- insights.dart
- widgets.dart
- tool_screens_4.dart
- alerts.dart
- handoff_screen.dart
- release.yml
- push_screen.dart
- push_setup.dart
- security.dart
- StatelessWidget
- FlutterWindow
- auto_lock.dart
- shop_ui.dart
- tools_section.dart
- dependencies
- theme.dart
- update_check.dart
- Win32Window
- derive_android_key.py
- win32_window.cpp
- utils.cpp
- shop_tools_tab_test.dart
- package:flutter_test/flutter_test.dart
- package:material_ui/material_ui.dart
- manifest.json
- push.dart
- flutter_launcher_icons
- .MessageHandler
- web_token_web.dart
- generated_plugin_registrant.cc
- SupabaseClient
- alerts_test.dart
- hub_plans_a_test.dart
- shop_members_tab_test.dart
- WindowClassRegistrar
- dart:convert
- shell_overview_test.dart
- pubspec.yaml
- flutter
- Drbg
- analysis_options.yaml
- config.dart
- ShopLink
- _SheetAction
- package:supabase_flutter/supabase_flutter.dart
- dev_dependencies
- HubSettingsScreen
- handoff_test.dart
- web
- steps
- Point
- Size
- MainActivity.kt
- _LinePainter
- HomeScreen
- ShopBackupsTab
- ShopDevTab
- ShopNotesTab
- _MemberSheet
- ShopMembersTab
- ShopScreen
- _MapState
- WeeklyReportScreen
- AlertsScreen
- BroadcastScreen
- SearchScreen
- VersionsScreen
- ShopWhatsNewPanel
- WhatsNewScreen
- WnAddSheet

## God Nodes (most connected - your core abstractions)
1. `Win32Window` - 27 edges
2. `dependencies` - 16 edges
3. `with` - 15 edges
4. `FlutterWindow` - 12 edges
5. `with` - 11 edges
6. `ShopLink` - 10 edges
7. `steps` - 9 edges
8. `WindowClassRegistrar` - 8 edges
9. `Drbg` - 8 edges
10. `runShop()` - 8 edges

## Surprising Connections (you probably didn't know these)
- `FlutterWindow::OnCreate()` --calls--> `RegisterPlugins()`  [INFERRED]
  windows/runner/flutter_window.cpp → windows/flutter/generated_plugin_registrant.cc
- `wWinMain()` --calls--> `CreateAndAttachConsole()`  [INFERRED]
  windows/runner/main.cpp → windows/runner/utils.cpp
- `FlutterWindow` --inherits--> `Win32Window`  [EXTRACTED]
  windows/runner/flutter_window.h → windows/runner/win32_window.h
- `wWinMain()` --calls--> `GetCommandLineArguments()`  [INFERRED]
  windows/runner/main.cpp → windows/runner/utils.cpp
- `FlutterWindow::OnCreate()` --calls--> `Win32Window::OnCreate()`  [EXTRACTED]
  windows/runner/flutter_window.cpp → windows/runner/win32_window.cpp

## Import Cycles
- None detected.

## Communities (106 total, 33 thin omitted)

### Community 0 - "tool_screens_3.dart"
Cohesion: 0.03
Nodes (68): activity, _add, _app, _audit, autoBackup, _bar, _bars, _bioOk (+60 more)

### Community 1 - "home_screen.dart"
Cohesion: 0.03
Nodes (56): _actionAr, _alertColor, _attention, _audit, build, createState, _devicesAr, _ends (+48 more)

### Community 2 - "shop_screen.dart"
Cohesion: 0.03
Nodes (64): _activity, _back, _bill, _body, bottomPadding, build, _connect, _connectPanel (+56 more)

### Community 3 - "whats_new.dart"
Cohesion: 0.03
Nodes (61): add, _add, allOn, audience, _badSec, _body, build, _busy (+53 more)

### Community 4 - "shop_link.dart"
Cohesion: 0.03
Nodes (57): activity, adminMinPasswordLength, appConfig, approveUser, authEvents, confirmEmail, connect, connected (+49 more)

### Community 5 - "with"
Cohesion: 0.05
Nodes (55): env, if, needs, runs-on, steps, ANDROID_KEY_SEED, BUILD, SITE_TOKEN (+47 more)

### Community 6 - "members_tab.dart"
Cohesion: 0.04
Nodes (51): active, _add, _addCard, _adding, _addRole, _approve, _ask, _avatar (+43 more)

### Community 7 - "fetch-prices/index.ts"
Cohesion: 0.06
Nodes (39): cronSecret(), Kind, sql, CORS, cronSecret(), fetchFx(), get(), jumped() (+31 more)

### Community 8 - "update_banner.dart"
Cohesion: 0.04
Nodes (31): dir, f, saveTextFile, writeAsString, getToken, m, _options, s (+23 more)

### Community 9 - "theme.dart"
Cohesion: 0.04
Nodes (40): admin, autoLock, dark, HubPrefs, load, lockMinutes, readOnly, ReadOnlyError (+32 more)

### Community 10 - "overview.dart"
Cohesion: 0.04
Nodes (44): agoAr, alerts, b, bill, billingDue, bills, connected, contracts (+36 more)

### Community 11 - "tool_screens_2.dart"
Cohesion: 0.05
Nodes (45): action, _add, _addPayment, amount, askForm, auditActionAr, auditCsv, AuditScreen (+37 more)

### Community 12 - "GeneratedPluginRegistrant.swift"
Cohesion: 0.05
Nodes (20): app_links, Cocoa, firebase_core, firebase_messaging, Flutter, FlutterMacOS, Foundation, AppDelegate (+12 more)

### Community 13 - "ui.dart"
Cohesion: 0.05
Nodes (40): build, _cell, child, children, color, cols, createState, d (+32 more)

### Community 14 - "main.dart"
Cohesion: 0.05
Nodes (21): auth, build, createState, HubApp, _HubAppState, load, main, _previewShop (+13 more)

### Community 15 - "preview_data.dart"
Cohesion: 0.05
Nodes (38): a, _ago, at, dd, demo, ev, now, previewAudit (+30 more)

### Community 16 - "login_screen.dart"
Cohesion: 0.05
Nodes (32): auth, autofill, build, controller, createState, _email, _forgot, _go (+24 more)

### Community 17 - "extra_tabs.dart"
Cohesion: 0.05
Nodes (37): _add, _audit, build, _c, _copy, createState, detail, _devices (+29 more)

### Community 18 - "shop_tools_tab.dart"
Cohesion: 0.05
Nodes (35): build, busy, _byPlan, createState, current, _effective, embedded, features (+27 more)

### Community 19 - "steps"
Cohesion: 0.09
Nodes (33): job, pool, steps, job, pool, steps, job, pool (+25 more)

### Community 20 - "with"
Cohesion: 0.08
Nodes (32): runs-on, steps, mac, jobs, android, macos, web, windows (+24 more)

### Community 21 - "github_usage.dart"
Cohesion: 0.06
Nodes (29): 1, ActionsUsage, build, _busy, byOs, counted, createState, _err (+21 more)

### Community 22 - "tool_screens.dart"
Cohesion: 0.06
Nodes (30): _all, build, _busy, children, _color, createState, dispose, _empty (+22 more)

### Community 23 - "State"
Cohesion: 0.09
Nodes (30): AutoLock, _AutoLockState, Fold, _FoldState, BackupScreen, _BackupState, ChangelogScreen, _ChangelogState (+22 more)

### Community 24 - "tool_screens_5.dart"
Cohesion: 0.07
Nodes (28): build, _card, count, crashIsNew, CrashReportsScreen, _CrashReportsState, CrashRow, createState (+20 more)

### Community 25 - "handoff.dart"
Cohesion: 0.07
Nodes (29): arabicDigits, at, complete, copyWith, d, done, doneCount, handoffFromRows (+21 more)

### Community 26 - "insights.dart"
Cohesion: 0.07
Nodes (27): activeUsers, b, clamp, contractAlerts, contractDaysLeft, _d, _day, days (+19 more)

### Community 27 - "widgets.dart"
Cohesion: 0.07
Nodes (26): blockedByReadOnly, build, child, color, _confirm, confirmDialog, d, danger (+18 more)

### Community 28 - "tool_screens_4.dart"
Cohesion: 0.08
Nodes (26): HubShop, _bubble, build, createState, _device, DevicesScreen, _DevicesState, _f (+18 more)

### Community 29 - "alerts.dart"
Cohesion: 0.07
Nodes (25): add, AlertLevel, alertsFor, billingAlerts, connected, _date, detail, HubAlert (+17 more)

### Community 30 - "handoff_screen.dart"
Cohesion: 0.09
Nodes (20): HandoffFile, build, createState, _demo, _err, _f, HandoffScreen, _HandoffScreenState (+12 more)

### Community 31 - "release.yml"
Cohesion: 0.10
Nodes (19): concurrency, cancel-in-progress, group, env, NAME, SITE_PATH, mac, default (+11 more)

### Community 32 - "push_screen.dart"
Cohesion: 0.10
Nodes (18): build, _busy, _connectShop, createState, _devices, _dir, _enable, hub (+10 more)

### Community 33 - "push_setup.dart"
Cohesion: 0.09
Nodes (20): bytes, connectNewShopPush, connectShopPush, contains, encode, hubPushUrl, isMissingShopFunction, m (+12 more)

### Community 34 - "security.dart"
Cohesion: 0.10
Nodes (17): askPin, bio, bioAvailable, c, checkPin, hashPin, hasPin, HubSecurity (+9 more)

### Community 35 - "StatelessWidget"
Cohesion: 0.10
Nodes (20): ActText, BackCircle, Dot, DRow, EndNote, HubTable, KpiGrid, LineTabs (+12 more)

### Community 36 - "FlutterWindow"
Cohesion: 0.11
Nodes (6): FlutterWindow::OnDestroy(), FlutterWindow, flutter_controller_, FlutterWindow::FlutterWindow(), project_, Win32Window::OnDestroy()

### Community 37 - "auto_lock.dart"
Cohesion: 0.11
Nodes (13): auth, build, child, createState, dispose, _err, initState, _locked (+5 more)

### Community 38 - "shop_ui.dart"
Cohesion: 0.11
Nodes (16): build, cardTitle, enabled, HubSeg, keyPrefix, mutedText, onPressed, onTap (+8 more)

### Community 39 - "tools_section.dart"
Cohesion: 0.11
Nodes (17): build, CategoryPill, filled, hubGroupIcons, HubTool, hubToolGroups, icon, IconCapsule (+9 more)

### Community 40 - "dependencies"
Cohesion: 0.12
Nodes (17): dependencies, crypto, cupertino_icons, firebase_core, firebase_messaging, flutter, http, local_auth (+9 more)

### Community 41 - "theme.dart"
Cohesion: 0.12
Nodes (11): _Badge, badges, build, fg, FloatingNav, iconSize, index, _item (+3 more)

### Community 42 - "update_check.dart"
Cohesion: 0.13
Nodes (11): build, checkHubUpdate, hubPlatformKey, _int, j, p, parseHubUpdate, platform (+3 more)

### Community 43 - "Win32Window"
Cohesion: 0.17
Nodes (7): FlutterWindow::OnCreate(), Win32Window::Destroy(), Win32Window::OnCreate(), Win32Window, child_content_, quit_on_close_, window_handle_

### Community 45 - "win32_window.cpp"
Cohesion: 0.18
Nodes (5): Win32Window::GetClientArea(), Win32Window::Show(), EnableNonClientDpiScaling, Scale(), Win32Window::Win32Window()

### Community 46 - "utils.cpp"
Cohesion: 0.18
Nodes (4): wWinMain(), CreateAndAttachConsole(), GetCommandLineArguments(), Utf8FromUtf16()

### Community 48 - "shop_tools_tab_test.dart"
Cohesion: 0.18
Nodes (4): app, fonts, main, tab

### Community 49 - "package:flutter_test/flutter_test.dart"
Cohesion: 0.18
Nodes (4): main, main, _j, main

### Community 50 - "package:material_ui/material_ui.dart"
Cohesion: 0.20
Nodes (3): main, app, main

### Community 51 - "manifest.json"
Cohesion: 0.18
Nodes (10): background_color, description, display, icons, name, orientation, prefer_related_applications, short_name (+2 more)

### Community 52 - "push.dart"
Cohesion: 0.20
Nodes (6): enable, granted, HubPush, myDevices, refresh, supported

### Community 53 - "flutter_launcher_icons"
Cohesion: 0.20
Nodes (10): flutter_launcher_icons, android, image_path, ios, macos, remove_alpha_ios, windows, generate (+2 more)

### Community 55 - "web_token_web.dart"
Cohesion: 0.28
Nodes (6): _permission, _supported, _token, webPushPermission, webPushSupported, webPushToken

### Community 57 - "SupabaseClient"
Cohesion: 0.22
Nodes (6): HandoffStore, MemoryHandoffStore, hub, load, save, SupabaseHandoffStore

### Community 58 - "alerts_test.dart"
Cohesion: 0.22
Nodes (5): main, now, titles, main, now

### Community 59 - "hub_plans_a_test.dart"
Cohesion: 0.22
Nodes (5): app, home, main, phone, shop

### Community 60 - "shop_members_tab_test.dart"
Cohesion: 0.25
Nodes (4): app, main, open, shop

### Community 61 - "WindowClassRegistrar"
Cohesion: 0.25
Nodes (3): WindowClassRegistrar, class_registered_, instance_

### Community 62 - "dart:convert"
Cohesion: 0.29
Nodes (4): blob, name, saveTextFile, url

### Community 63 - "shell_overview_test.dart"
Cohesion: 0.29
Nodes (3): lic, main, now

### Community 64 - "pubspec.yaml"
Cohesion: 0.29
Nodes (6): description, environment, sdk, name, publish_to, version

### Community 65 - "flutter"
Cohesion: 0.29
Nodes (7): flutter, fonts, uses-material-design, asset, family, fonts, weight

### Community 66 - "Drbg"
Cohesion: 0.48
Nodes (3): Drbg, is_probable_prime(), prime()

### Community 67 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 68 - "config.dart"
Cohesion: 0.33
Nodes (5): hubPublishableKey, hubUrl, previewScreen, siteBase, sitePath

### Community 69 - "ShopLink"
Cohesion: 0.33
Nodes (6): ShopLink, ShopLinkFeatures, ShopLinkHubPush, ShopLinkMembers, ShopLinkWhatsNew, SupportDevices

### Community 70 - "_SheetAction"
Cohesion: 0.33
Nodes (6): _Remove, _SaveRole, _SetActive, _SetBlock, _SetPassword, _SheetAction

### Community 72 - "dev_dependencies"
Cohesion: 0.40
Nodes (5): dev_dependencies, flutter_launcher_icons, flutter_lints, flutter_test, sdk

### Community 73 - "HubSettingsScreen"
Cohesion: 0.33
Nodes (4): HubSettingsScreen, _SettingsState, UsageScreen, _UsageState

### Community 75 - "web"
Cohesion: 0.50
Nodes (4): web, background_color, generate, theme_color

### Community 76 - "steps"
Cohesion: 0.50
Nodes (3): steps, displayName, pwsh

### Community 77 - "Point"
Cohesion: 0.50
Nodes (3): Point, x, y

### Community 78 - "Size"
Cohesion: 0.50
Nodes (3): Size, height, width

## Knowledge Gaps
- **1107 isolated node(s):** `activity`, `_add`, `_app`, `_audit`, `autoBackup` (+1102 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1408 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **33 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `jobs` connect `with` to `release.yml`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **What connects `activity`, `_add`, `_app` to the rest of the system?**
  _1107 weakly-connected nodes found - possible missing edges._
- **Should `tool_screens_3.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.0273972602739726 - nodes in this community are weakly interconnected._
- **Why does `Win32Window` connect `Win32Window` to `FlutterWindow`, `Point`, `win32_window.cpp`, `String?`, `Size`, `.MessageHandler`?**
  _High betweenness centrality (0.017) - this node is a cross-community bridge._
- **Should `home_screen.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.029411764705882353 - nodes in this community are weakly interconnected._
- **Should `shop_screen.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.029411764705882353 - nodes in this community are weakly interconnected._
- **Should `whats_new.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.03125 - nodes in this community are weakly interconnected._