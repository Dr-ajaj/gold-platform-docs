# Graph Report - gold-hub  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2162 nodes · 2852 edges · 113 communities (78 shown, 35 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 18 edges (avg confidence: 0.83)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- shop_screen.dart
- tool_screens_3.dart
- home_screen.dart
- shop_link.dart
- restore.dart
- whats_new.dart
- members_tab.dart
- with
- extra_tabs.dart
- fetch-prices/index.ts
- insights.dart
- push_setup.dart
- preview_data.dart
- ui.dart
- tool_screens_2.dart
- overview.dart
- GeneratedPluginRegistrant.swift
- tool_screens.dart
- shop_tools_tab.dart
- State
- tool_screens_4.dart
- steps
- with
- github_usage.dart
- main.dart
- handoff.dart
- widgets.dart
- tool_screens_5.dart
- theme.dart
- shop_devices.dart
- alerts.dart
- login_screen.dart
- handoff_screen.dart
- hub_prefs.dart
- shop_devices_test.dart
- auto_lock.dart
- release.yml
- push_screen.dart
- StatelessWidget
- installer_io.dart
- tools_section.dart
- derive_android_key.py
- shop_ui.dart
- activity_log_screen.dart
- update_check.dart
- package:supabase_flutter/supabase_flutter.dart
- theme.dart
- dependencies
- screen_theme_row.dart
- package:flutter_test/flutter_test.dart
- update_banner.dart
- win32_window.cpp
- utils.cpp
- whats_new_test.dart
- Win32Window
- sections.dart
- manifest.json
- FlutterWindow
- push.dart
- web_token_io.dart
- .MessageHandler
- flutter_launcher_icons
- .MessageHandler
- generated_plugin_registrant.cc
- alerts_test.dart
- hub_plans_a_test.dart
- WindowClassRegistrar
- shop_members_tab_test.dart
- ShopLink
- shell_overview_test.dart
- pubspec.yaml
- flutter
- Drbg
- analysis_options.yaml
- config.dart
- _SheetAction
- package:material_ui/material_ui.dart
- dev_dependencies
- installer_web.dart
- web
- steps
- Point
- Size
- MainActivity.kt
- HandoffStore
- web_passkey_io.dart
- _LinePainter
- ReadOnlyError
- HomeScreen
- RestoreSheet
- ShopBackupsTab
- ShopDevTab
- ShopNotesTab
- _MemberSheet
- ShopMembersTab
- _openLog
- screen_themes.dart
- WeeklyReportScreen
- ShopWhatsNewPanel
- WhatsNewScreen
- WnAddSheet

## God Nodes (most connected - your core abstractions)
1. `Win32Window` - 27 edges
2. `dependencies` - 16 edges
3. `with` - 15 edges
4. `FlutterWindow` - 12 edges
5. `ShopLink` - 12 edges
6. `with` - 11 edges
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

## Communities (113 total, 35 thin omitted)

### Community 0 - "shop_screen.dart"
Cohesion: 0.02
Nodes (78): _activity, _back, _bill, _body, bottomPadding, build, _connect, _connectPanel (+70 more)

### Community 1 - "tool_screens_3.dart"
Cohesion: 0.03
Nodes (67): activity, _add, _app, _audit, autoBackup, _bar, _bars, _bioOk (+59 more)

### Community 2 - "home_screen.dart"
Cohesion: 0.03
Nodes (58): _actionAr, _alertColor, _attention, _audit, build, createState, _devicesAr, _ends (+50 more)

### Community 3 - "shop_link.dart"
Cohesion: 0.03
Nodes (67): activity, adminMinPasswordLength, appConfig, approveUser, authEvents, clearActivity, confirmEmail, connect (+59 more)

### Community 4 - "restore.dart"
Cohesion: 0.03
Nodes (60): actionLabel, after, _all, applySnapshot, applyUndo, at, _bump, canRedo (+52 more)

### Community 5 - "whats_new.dart"
Cohesion: 0.03
Nodes (61): add, _add, allOn, audience, _badSec, _body, build, _busy (+53 more)

### Community 6 - "members_tab.dart"
Cohesion: 0.04
Nodes (54): active, _add, _addCard, _adding, _addRole, _approve, _ask, _avatar (+46 more)

### Community 7 - "with"
Cohesion: 0.05
Nodes (55): env, if, needs, runs-on, steps, ANDROID_KEY_SEED, BUILD, SITE_TOKEN (+47 more)

### Community 8 - "extra_tabs.dart"
Cohesion: 0.04
Nodes (53): _add, _audit, build, _c, _copy, createState, d, _data (+45 more)

### Community 9 - "fetch-prices/index.ts"
Cohesion: 0.06
Nodes (39): cronSecret(), Kind, sql, CORS, cronSecret(), fetchFx(), get(), jumped() (+31 more)

### Community 10 - "insights.dart"
Cohesion: 0.04
Nodes (41): blob, name, saveTextFile, url, activeUsers, b, clamp, contractAlerts (+33 more)

### Community 11 - "push_setup.dart"
Cohesion: 0.04
Nodes (38): bytes, connectNewShopPush, connectShopPush, contains, encode, hubPushUrl, isMissingShopFunction, m (+30 more)

### Community 12 - "preview_data.dart"
Cohesion: 0.04
Nodes (45): a, ago, _ago, at, dd, demo, ev, members (+37 more)

### Community 13 - "ui.dart"
Cohesion: 0.04
Nodes (44): build, _cell, child, children, color, cols, createState, d (+36 more)

### Community 14 - "tool_screens_2.dart"
Cohesion: 0.05
Nodes (47): action, _add, _addPayment, amount, askForm, auditActionAr, auditCsv, AuditScreen (+39 more)

### Community 15 - "overview.dart"
Cohesion: 0.04
Nodes (44): agoAr, alerts, b, bill, billingDue, bills, connected, contracts (+36 more)

### Community 16 - "GeneratedPluginRegistrant.swift"
Cohesion: 0.05
Nodes (20): app_links, Cocoa, firebase_core, firebase_messaging, Flutter, FlutterMacOS, Foundation, AppDelegate (+12 more)

### Community 17 - "tool_screens.dart"
Cohesion: 0.06
Nodes (38): AlertsScreen, _AlertsScreenState, _all, BroadcastScreen, _BroadcastScreenState, build, _busy, children (+30 more)

### Community 18 - "shop_tools_tab.dart"
Cohesion: 0.05
Nodes (37): build, busy, _byPlan, createState, current, _effective, embedded, features (+29 more)

### Community 19 - "State"
Cohesion: 0.08
Nodes (36): Fold, _FoldState, ShopScreen, _ShopScreenState, BackupScreen, _BackupState, ChangelogScreen, _ChangelogState (+28 more)

### Community 20 - "tool_screens_4.dart"
Cohesion: 0.06
Nodes (32): HubShop, _act, _bubble, build, _busy, createState, _decide, DevicesScreen (+24 more)

### Community 21 - "steps"
Cohesion: 0.09
Nodes (33): job, pool, steps, job, pool, steps, job, pool (+25 more)

### Community 22 - "with"
Cohesion: 0.08
Nodes (32): runs-on, steps, mac, jobs, android, macos, web, windows (+24 more)

### Community 23 - "github_usage.dart"
Cohesion: 0.06
Nodes (29): 1, ActionsUsage, build, _busy, byOs, counted, createState, _err (+21 more)

### Community 24 - "main.dart"
Cohesion: 0.06
Nodes (13): auth, build, createState, HubApp, _HubAppState, load, main, _previewShop (+5 more)

### Community 25 - "handoff.dart"
Cohesion: 0.06
Nodes (29): arabicDigits, at, complete, copyWith, d, done, doneCount, handoffFromRows (+21 more)

### Community 26 - "widgets.dart"
Cohesion: 0.07
Nodes (27): blockedByReadOnly, build, child, color, _confirm, confirmDialog, d, danger (+19 more)

### Community 27 - "tool_screens_5.dart"
Cohesion: 0.07
Nodes (28): build, _card, count, crashIsNew, CrashReportsScreen, _CrashReportsState, CrashRow, createState (+20 more)

### Community 28 - "theme.dart"
Cohesion: 0.07
Nodes (27): apply, base, bg, border, card, card2, danger, dark (+19 more)

### Community 29 - "shop_devices.dart"
Cohesion: 0.08
Nodes (23): build, busy, copyWith, deviceLabel, deviceLimitText, DeviceRules, devices, enabled (+15 more)

### Community 30 - "alerts.dart"
Cohesion: 0.08
Nodes (25): add, AlertLevel, alertsFor, billingAlerts, connected, _date, detail, HubAlert (+17 more)

### Community 31 - "login_screen.dart"
Cohesion: 0.08
Nodes (21): auth, autofill, build, controller, createState, _email, _forgot, _go (+13 more)

### Community 32 - "handoff_screen.dart"
Cohesion: 0.09
Nodes (20): HandoffFile, build, createState, _demo, _err, _f, HandoffScreen, _HandoffScreenState (+12 more)

### Community 33 - "hub_prefs.dart"
Cohesion: 0.08
Nodes (20): admin, autoLock, c, currency, dark, hubCurrencies, hubCurrencyName, HubPrefs (+12 more)

### Community 34 - "shop_devices_test.dart"
Cohesion: 0.11
Nodes (11): files, _fonts, icons, main, app, fonts, main, app (+3 more)

### Community 35 - "auto_lock.dart"
Cohesion: 0.10
Nodes (15): auth, AutoLock, _AutoLockState, build, child, createState, dispose, _err (+7 more)

### Community 36 - "release.yml"
Cohesion: 0.10
Nodes (19): concurrency, cancel-in-progress, group, env, NAME, SITE_PATH, mac, default (+11 more)

### Community 37 - "push_screen.dart"
Cohesion: 0.10
Nodes (18): build, _busy, _connectShop, createState, _devices, _dir, _enable, hub (+10 more)

### Community 38 - "StatelessWidget"
Cohesion: 0.10
Nodes (20): ActText, BackCircle, Dot, DRow, EndNote, HubTable, KpiGrid, LineTabs (+12 more)

### Community 39 - "installer_io.dart"
Cohesion: 0.12
Nodes (12): dir, f, saveTextFile, writeAsString, android, client, dir, file (+4 more)

### Community 40 - "tools_section.dart"
Cohesion: 0.11
Nodes (17): build, CategoryPill, filled, hubGroupIcons, HubTool, hubToolGroups, icon, IconCapsule (+9 more)

### Community 42 - "shop_ui.dart"
Cohesion: 0.11
Nodes (16): build, cardTitle, enabled, HubSeg, keyPrefix, mutedText, onPressed, onTap (+8 more)

### Community 43 - "activity_log_screen.dart"
Cohesion: 0.12
Nodes (16): ActivityLogScreen, _ActivityLogState, activityText, build, _busy, createState, _filter, initState (+8 more)

### Community 44 - "update_check.dart"
Cohesion: 0.12
Nodes (12): build, checkHubUpdate, hubPlatformKey, HubUpdate, _int, j, p, parseHubUpdate (+4 more)

### Community 45 - "package:supabase_flutter/supabase_flutter.dart"
Cohesion: 0.12
Nodes (11): applyRemember, db, HubAuth, isDeveloper, sendReset, session, signIn, signOut (+3 more)

### Community 46 - "theme.dart"
Cohesion: 0.12
Nodes (11): _Badge, badges, build, fg, FloatingNav, iconSize, index, _item (+3 more)

### Community 47 - "dependencies"
Cohesion: 0.12
Nodes (17): dependencies, crypto, cupertino_icons, firebase_core, firebase_messaging, flutter, http, local_auth (+9 more)

### Community 48 - "screen_theme_row.dart"
Cohesion: 0.13
Nodes (12): build, _busy, createState, _err, initState, link, onDone, _pick (+4 more)

### Community 49 - "package:flutter_test/flutter_test.dart"
Cohesion: 0.13
Nodes (6): main, main, now, main, _j, main

### Community 50 - "update_banner.dart"
Cohesion: 0.15
Nodes (10): build, _busy, createState, _error, initState, _install, _progress, _update (+2 more)

### Community 51 - "win32_window.cpp"
Cohesion: 0.18
Nodes (5): Win32Window::GetClientArea(), Win32Window::Show(), EnableNonClientDpiScaling, Scale(), Win32Window::Win32Window()

### Community 52 - "utils.cpp"
Cohesion: 0.18
Nodes (4): wWinMain(), CreateAndAttachConsole(), GetCommandLineArguments(), Utf8FromUtf16()

### Community 53 - "whats_new_test.dart"
Cohesion: 0.16
Nodes (4): main, main, app, main

### Community 54 - "Win32Window"
Cohesion: 0.19
Nodes (7): FlutterWindow::OnCreate(), Win32Window::Destroy(), Win32Window::OnCreate(), Win32Window, child_content_, quit_on_close_, window_handle_

### Community 55 - "sections.dart"
Cohesion: 0.15
Nodes (11): advancedTools, HubPage, hubPages, icon, pageHome, pageMessages, pageSettings, pageShops (+3 more)

### Community 57 - "manifest.json"
Cohesion: 0.18
Nodes (10): background_color, description, display, icons, name, orientation, prefer_related_applications, short_name (+2 more)

### Community 58 - "FlutterWindow"
Cohesion: 0.20
Nodes (5): FlutterWindow::OnDestroy(), FlutterWindow, flutter_controller_, project_, Win32Window::OnDestroy()

### Community 59 - "push.dart"
Cohesion: 0.20
Nodes (6): enable, granted, HubPush, myDevices, refresh, supported

### Community 60 - "web_token_io.dart"
Cohesion: 0.20
Nodes (7): getToken, m, _options, s, webPushPermission, webPushSupported, webPushToken

### Community 62 - "flutter_launcher_icons"
Cohesion: 0.20
Nodes (10): flutter_launcher_icons, android, image_path, ios, macos, remove_alpha_ios, windows, generate (+2 more)

### Community 65 - "alerts_test.dart"
Cohesion: 0.22
Nodes (5): main, now, titles, main, now

### Community 66 - "hub_plans_a_test.dart"
Cohesion: 0.22
Nodes (5): app, home, main, phone, shop

### Community 67 - "WindowClassRegistrar"
Cohesion: 0.22
Nodes (3): WindowClassRegistrar, class_registered_, instance_

### Community 68 - "shop_members_tab_test.dart"
Cohesion: 0.25
Nodes (4): app, main, open, shop

### Community 69 - "ShopLink"
Cohesion: 0.29
Nodes (7): ShopLink, ShopLinkFeatures, ShopLinkHubPush, ShopLinkMembers, ShopLinkWhatsNew, ShopProtection, SupportDevices

### Community 70 - "shell_overview_test.dart"
Cohesion: 0.29
Nodes (3): lic, main, now

### Community 71 - "pubspec.yaml"
Cohesion: 0.29
Nodes (6): description, environment, sdk, name, publish_to, version

### Community 72 - "flutter"
Cohesion: 0.29
Nodes (7): flutter, fonts, uses-material-design, asset, family, fonts, weight

### Community 73 - "Drbg"
Cohesion: 0.48
Nodes (3): Drbg, is_probable_prime(), prime()

### Community 74 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 75 - "config.dart"
Cohesion: 0.33
Nodes (5): hubPublishableKey, hubUrl, previewScreen, siteBase, sitePath

### Community 76 - "_SheetAction"
Cohesion: 0.33
Nodes (6): _Remove, _SaveRole, _SetActive, _SetBlock, _SetPassword, _SheetAction

### Community 78 - "dev_dependencies"
Cohesion: 0.40
Nodes (5): dev_dependencies, flutter_launcher_icons, flutter_lints, flutter_test, sdk

### Community 80 - "web"
Cohesion: 0.50
Nodes (4): web, background_color, generate, theme_color

### Community 81 - "steps"
Cohesion: 0.50
Nodes (3): steps, displayName, pwsh

### Community 83 - "Point"
Cohesion: 0.50
Nodes (3): Point, x, y

### Community 84 - "Size"
Cohesion: 0.50
Nodes (3): Size, height, width

### Community 89 - "HandoffStore"
Cohesion: 0.67
Nodes (3): HandoffStore, MemoryHandoffStore, SupabaseHandoffStore

## Knowledge Gaps
- **1299 isolated node(s):** `_activity`, `_back`, `_bill`, `_body`, `bottomPadding` (+1294 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1622 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **35 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Win32Window` connect `Win32Window` to `Point`, `win32_window.cpp`, `Size`, `String?`, `FlutterWindow`, `.MessageHandler`?**
  _High betweenness centrality (0.023) - this node is a cross-community bridge._
- **What connects `_activity`, `_back`, `_bill` to the rest of the system?**
  _1299 weakly-connected nodes found - possible missing edges._
- **Should `shop_screen.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.024096385542168676 - nodes in this community are weakly interconnected._
- **Why does `jobs` connect `with` to `release.yml`?**
  _High betweenness centrality (0.022) - this node is a cross-community bridge._
- **Should `tool_screens_3.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.027777777777777776 - nodes in this community are weakly interconnected._
- **Why does `FlutterWindow` connect `FlutterWindow` to `String?`, `.MessageHandler`, `Win32Window`?**
  _High betweenness centrality (0.013) - this node is a cross-community bridge._
- **Should `home_screen.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.028985507246376812 - nodes in this community are weakly interconnected._