# Graph Report - gold-hub  (2026-12-20)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2073 nodes · 2729 edges · 107 communities (75 shown, 32 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 18 edges (avg confidence: 0.83)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- shop_screen.dart
- tool_screens_3.dart
- home_screen.dart
- restore.dart
- shop_link.dart
- whats_new.dart
- members_tab.dart
- extra_tabs.dart
- with
- fetch-prices/index.ts
- ui.dart
- push_setup.dart
- insights.dart
- tool_screens_2.dart
- derive_android_key.py
- preview_data.dart
- overview.dart
- GeneratedPluginRegistrant.swift
- tool_screens.dart
- State
- shop_tools_tab.dart
- steps
- with
- handoff.dart
- github_usage.dart
- main.dart
- tool_screens_5.dart
- widgets.dart
- theme.dart
- tool_screens_4.dart
- alerts.dart
- login_screen.dart
- hub_prefs.dart
- handoff_screen.dart
- push_screen.dart
- auto_lock.dart
- StatelessWidget
- shop_ui.dart
- tools_section.dart
- theme.dart
- package:supabase_flutter/supabase_flutter.dart
- dependencies
- nav.dart
- update_check.dart
- win32_window.cpp
- utils.cpp
- screen_theme_row.dart
- whats_new_test.dart
- Win32Window
- sections.dart
- installer_io.dart
- shop_tools_tab_test.dart
- package:flutter_test/flutter_test.dart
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
- save_file_io.dart
- shop_members_tab_test.dart
- shell_overview_test.dart
- pubspec.yaml
- flutter
- analysis_options.yaml
- config.dart
- ShopLink
- _SheetAction
- package:material_ui/material_ui.dart
- dev_dependencies
- update_check_test.dart
- web
- steps
- Point
- Size
- MainActivity.kt
- _LinePainter
- ReadOnlyError
- HomeScreen
- RestoreSheet
- ShopBackupsTab
- ShopDevTab
- ShopNotesTab
- _MemberSheet
- ShopMembersTab
- ShopScreen
- screen_themes.dart
- _StaffLimitSheet
- CurrenciesScreen
- ShopWhatsNewPanel
- WhatsNewScreen
- WnAddSheet

## God Nodes (most connected - your core abstractions)
1. `Win32Window` - 27 edges
2. `dependencies` - 16 edges
3. `with` - 15 edges
4. `FlutterWindow` - 12 edges
5. `with` - 11 edges
6. `ShopLink` - 11 edges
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

## Communities (107 total, 32 thin omitted)

### Community 0 - "shop_screen.dart"
Cohesion: 0.02
Nodes (78): _activity, _back, _bill, _body, bottomPadding, build, _connect, _connectPanel (+70 more)

### Community 1 - "tool_screens_3.dart"
Cohesion: 0.03
Nodes (67): activity, _add, _app, _audit, autoBackup, _bar, _bars, _bioOk (+59 more)

### Community 2 - "home_screen.dart"
Cohesion: 0.03
Nodes (58): _actionAr, _alertColor, _attention, _audit, build, createState, _devicesAr, _ends (+50 more)

### Community 3 - "restore.dart"
Cohesion: 0.03
Nodes (59): actionLabel, after, _all, applySnapshot, applyUndo, at, _bump, canRedo (+51 more)

### Community 4 - "shop_link.dart"
Cohesion: 0.03
Nodes (62): activity, adminMinPasswordLength, appConfig, approveUser, authEvents, confirmEmail, connect, connected (+54 more)

### Community 5 - "whats_new.dart"
Cohesion: 0.03
Nodes (61): add, _add, allOn, audience, _badSec, _body, build, _busy (+53 more)

### Community 6 - "members_tab.dart"
Cohesion: 0.04
Nodes (54): active, _add, _addCard, _adding, _addRole, _approve, _ask, _avatar (+46 more)

### Community 7 - "extra_tabs.dart"
Cohesion: 0.04
Nodes (54): _add, _audit, build, _c, _copy, createState, d, _data (+46 more)

### Community 8 - "with"
Cohesion: 0.05
Nodes (55): env, if, needs, runs-on, steps, ANDROID_KEY_SEED, BUILD, SITE_TOKEN (+47 more)

### Community 9 - "fetch-prices/index.ts"
Cohesion: 0.06
Nodes (39): cronSecret(), Kind, sql, CORS, cronSecret(), fetchFx(), get(), jumped() (+31 more)

### Community 10 - "ui.dart"
Cohesion: 0.04
Nodes (46): build, _cell, child, children, color, cols, createState, d (+38 more)

### Community 11 - "push_setup.dart"
Cohesion: 0.04
Nodes (38): bytes, connectNewShopPush, connectShopPush, contains, encode, hubPushUrl, isMissingShopFunction, m (+30 more)

### Community 12 - "insights.dart"
Cohesion: 0.04
Nodes (38): blob, name, saveTextFile, url, activeUsers, b, clamp, contractAlerts (+30 more)

### Community 13 - "tool_screens_2.dart"
Cohesion: 0.05
Nodes (47): action, _add, _addPayment, amount, askForm, auditActionAr, auditCsv, AuditScreen (+39 more)

### Community 14 - "derive_android_key.py"
Cohesion: 0.05
Nodes (24): concurrency, cancel-in-progress, group, env, NAME, SITE_PATH, mac, default (+16 more)

### Community 15 - "preview_data.dart"
Cohesion: 0.04
Nodes (43): a, ago, _ago, at, dd, demo, ev, members (+35 more)

### Community 16 - "overview.dart"
Cohesion: 0.04
Nodes (44): agoAr, alerts, b, bill, billingDue, bills, connected, contracts (+36 more)

### Community 17 - "GeneratedPluginRegistrant.swift"
Cohesion: 0.05
Nodes (20): app_links, Cocoa, firebase_core, firebase_messaging, Flutter, FlutterMacOS, Foundation, AppDelegate (+12 more)

### Community 18 - "tool_screens.dart"
Cohesion: 0.06
Nodes (38): AlertsScreen, _AlertsScreenState, _all, BroadcastScreen, _BroadcastScreenState, build, _busy, children (+30 more)

### Community 19 - "State"
Cohesion: 0.08
Nodes (34): ScreenThemeRow, _ScreenThemeRowState, BackupScreen, _BackupState, ChangelogScreen, _ChangelogState, CompareScreen, _CompareState (+26 more)

### Community 20 - "shop_tools_tab.dart"
Cohesion: 0.06
Nodes (34): build, busy, _byPlan, createState, current, _effective, embedded, features (+26 more)

### Community 21 - "steps"
Cohesion: 0.09
Nodes (33): job, pool, steps, job, pool, steps, job, pool (+25 more)

### Community 22 - "with"
Cohesion: 0.08
Nodes (32): runs-on, steps, mac, jobs, android, macos, web, windows (+24 more)

### Community 23 - "handoff.dart"
Cohesion: 0.06
Nodes (32): arabicDigits, at, complete, copyWith, d, done, doneCount, handoffFromRows (+24 more)

### Community 24 - "github_usage.dart"
Cohesion: 0.06
Nodes (29): 1, ActionsUsage, build, _busy, byOs, counted, createState, _err (+21 more)

### Community 25 - "main.dart"
Cohesion: 0.06
Nodes (13): auth, build, createState, HubApp, _HubAppState, load, main, _previewShop (+5 more)

### Community 26 - "tool_screens_5.dart"
Cohesion: 0.07
Nodes (28): build, _card, count, crashIsNew, CrashReportsScreen, _CrashReportsState, CrashRow, createState (+20 more)

### Community 27 - "widgets.dart"
Cohesion: 0.07
Nodes (27): blockedByReadOnly, build, child, color, _confirm, confirmDialog, d, danger (+19 more)

### Community 28 - "theme.dart"
Cohesion: 0.07
Nodes (27): apply, base, bg, border, card, card2, danger, dark (+19 more)

### Community 29 - "tool_screens_4.dart"
Cohesion: 0.08
Nodes (26): HubShop, _bubble, build, createState, _device, DevicesScreen, _DevicesState, _f (+18 more)

### Community 30 - "alerts.dart"
Cohesion: 0.08
Nodes (25): add, AlertLevel, alertsFor, billingAlerts, connected, _date, detail, HubAlert (+17 more)

### Community 31 - "login_screen.dart"
Cohesion: 0.08
Nodes (21): auth, autofill, build, controller, createState, _email, _forgot, _go (+13 more)

### Community 32 - "hub_prefs.dart"
Cohesion: 0.08
Nodes (20): admin, autoLock, c, currency, dark, hubCurrencies, hubCurrencyName, HubPrefs (+12 more)

### Community 33 - "handoff_screen.dart"
Cohesion: 0.09
Nodes (20): HandoffFile, build, createState, _demo, _err, _f, HandoffScreen, _HandoffScreenState (+12 more)

### Community 34 - "push_screen.dart"
Cohesion: 0.09
Nodes (18): build, _busy, _connectShop, createState, _devices, _dir, _enable, hub (+10 more)

### Community 35 - "auto_lock.dart"
Cohesion: 0.10
Nodes (15): auth, AutoLock, _AutoLockState, build, child, createState, dispose, _err (+7 more)

### Community 36 - "StatelessWidget"
Cohesion: 0.10
Nodes (20): ActText, BackCircle, Dot, DRow, EndNote, HubTable, KpiGrid, LineTabs (+12 more)

### Community 37 - "shop_ui.dart"
Cohesion: 0.11
Nodes (16): build, cardTitle, enabled, HubSeg, keyPrefix, mutedText, onPressed, onTap (+8 more)

### Community 38 - "tools_section.dart"
Cohesion: 0.11
Nodes (17): build, CategoryPill, filled, hubGroupIcons, HubTool, hubToolGroups, icon, IconCapsule (+9 more)

### Community 39 - "theme.dart"
Cohesion: 0.12
Nodes (11): build, _busy, createState, _error, initState, _install, _progress, _update (+3 more)

### Community 40 - "package:supabase_flutter/supabase_flutter.dart"
Cohesion: 0.12
Nodes (11): applyRemember, db, HubAuth, isDeveloper, sendReset, session, signIn, signOut (+3 more)

### Community 41 - "dependencies"
Cohesion: 0.12
Nodes (17): dependencies, crypto, cupertino_icons, firebase_core, firebase_messaging, flutter, http, local_auth (+9 more)

### Community 42 - "nav.dart"
Cohesion: 0.12
Nodes (11): _Badge, badges, build, fg, FloatingNav, iconSize, index, _item (+3 more)

### Community 43 - "update_check.dart"
Cohesion: 0.13
Nodes (11): build, checkHubUpdate, hubPlatformKey, _int, j, p, parseHubUpdate, platform (+3 more)

### Community 44 - "win32_window.cpp"
Cohesion: 0.18
Nodes (5): Win32Window::GetClientArea(), Win32Window::Show(), EnableNonClientDpiScaling, Scale(), Win32Window::Win32Window()

### Community 45 - "utils.cpp"
Cohesion: 0.18
Nodes (4): wWinMain(), CreateAndAttachConsole(), GetCommandLineArguments(), Utf8FromUtf16()

### Community 46 - "screen_theme_row.dart"
Cohesion: 0.14
Nodes (10): build, _busy, createState, _err, initState, link, onDone, _pick (+2 more)

### Community 47 - "whats_new_test.dart"
Cohesion: 0.16
Nodes (4): main, main, app, main

### Community 48 - "Win32Window"
Cohesion: 0.19
Nodes (7): FlutterWindow::OnCreate(), Win32Window::Destroy(), Win32Window::OnCreate(), Win32Window, child_content_, quit_on_close_, window_handle_

### Community 49 - "sections.dart"
Cohesion: 0.15
Nodes (11): advancedTools, HubPage, hubPages, icon, pageHome, pageMessages, pageSettings, pageShops (+3 more)

### Community 50 - "installer_io.dart"
Cohesion: 0.18
Nodes (8): android, client, dir, file, installHubUpdate, path, url, windows

### Community 52 - "shop_tools_tab_test.dart"
Cohesion: 0.18
Nodes (4): app, fonts, main, tab

### Community 53 - "package:flutter_test/flutter_test.dart"
Cohesion: 0.18
Nodes (4): main, main, now, main

### Community 54 - "manifest.json"
Cohesion: 0.18
Nodes (10): background_color, description, display, icons, name, orientation, prefer_related_applications, short_name (+2 more)

### Community 55 - "FlutterWindow"
Cohesion: 0.20
Nodes (5): FlutterWindow::OnDestroy(), FlutterWindow, flutter_controller_, project_, Win32Window::OnDestroy()

### Community 56 - "push.dart"
Cohesion: 0.20
Nodes (6): enable, granted, HubPush, myDevices, refresh, supported

### Community 57 - "web_token_io.dart"
Cohesion: 0.20
Nodes (7): getToken, m, _options, s, webPushPermission, webPushSupported, webPushToken

### Community 59 - "flutter_launcher_icons"
Cohesion: 0.20
Nodes (10): flutter_launcher_icons, android, image_path, ios, macos, remove_alpha_ios, windows, generate (+2 more)

### Community 62 - "alerts_test.dart"
Cohesion: 0.22
Nodes (5): main, now, titles, main, now

### Community 63 - "hub_plans_a_test.dart"
Cohesion: 0.22
Nodes (5): app, home, main, phone, shop

### Community 64 - "WindowClassRegistrar"
Cohesion: 0.22
Nodes (3): WindowClassRegistrar, class_registered_, instance_

### Community 65 - "save_file_io.dart"
Cohesion: 0.25
Nodes (4): dir, f, saveTextFile, writeAsString

### Community 66 - "shop_members_tab_test.dart"
Cohesion: 0.25
Nodes (4): app, main, open, shop

### Community 67 - "shell_overview_test.dart"
Cohesion: 0.29
Nodes (3): lic, main, now

### Community 68 - "pubspec.yaml"
Cohesion: 0.29
Nodes (6): description, environment, sdk, name, publish_to, version

### Community 69 - "flutter"
Cohesion: 0.29
Nodes (7): flutter, fonts, uses-material-design, asset, family, fonts, weight

### Community 70 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 71 - "config.dart"
Cohesion: 0.33
Nodes (5): hubPublishableKey, hubUrl, previewScreen, siteBase, sitePath

### Community 72 - "ShopLink"
Cohesion: 0.33
Nodes (6): ShopLink, ShopLinkFeatures, ShopLinkHubPush, ShopLinkMembers, ShopLinkWhatsNew, SupportDevices

### Community 73 - "_SheetAction"
Cohesion: 0.33
Nodes (6): _Remove, _SaveRole, _SetActive, _SetBlock, _SetPassword, _SheetAction

### Community 75 - "dev_dependencies"
Cohesion: 0.40
Nodes (5): dev_dependencies, flutter_launcher_icons, flutter_lints, flutter_test, sdk

### Community 77 - "web"
Cohesion: 0.50
Nodes (4): web, background_color, generate, theme_color

### Community 78 - "steps"
Cohesion: 0.50
Nodes (3): steps, displayName, pwsh

### Community 79 - "Point"
Cohesion: 0.50
Nodes (3): Point, x, y

### Community 80 - "Size"
Cohesion: 0.50
Nodes (3): Size, height, width

## Knowledge Gaps
- **1239 isolated node(s):** `_activity`, `_back`, `_bill`, `_body`, `bottomPadding` (+1234 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1554 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **32 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `jobs` connect `with` to `derive_android_key.py`?**
  _High betweenness centrality (0.023) - this node is a cross-community bridge._
- **What connects `_activity`, `_back`, `_bill` to the rest of the system?**
  _1239 weakly-connected nodes found - possible missing edges._
- **Should `shop_screen.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.024390243902439025 - nodes in this community are weakly interconnected._
- **Why does `Win32Window` connect `Win32Window` to `win32_window.cpp`, `Point`, `Size`, `String?`, `FlutterWindow`, `.MessageHandler`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._
- **Should `tool_screens_3.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.027777777777777776 - nodes in this community are weakly interconnected._
- **Why does `ShopLink` connect `ShopLink` to `shop_screen.dart`, `shop_link.dart`, `whats_new.dart`, `members_tab.dart`, `extra_tabs.dart`, `screen_theme_row.dart`?**
  _High betweenness centrality (0.012) - this node is a cross-community bridge._
- **Should `home_screen.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.028985507246376812 - nodes in this community are weakly interconnected._