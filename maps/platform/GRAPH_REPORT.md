# Graph Report - gold-hub  (2026-12-19)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1928 nodes · 2537 edges · 108 communities (75 shown, 33 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 17 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- shop_screen.dart
- tool_screens_3.dart
- home_screen.dart
- whats_new.dart
- shop_link.dart
- members_tab.dart
- with
- fetch-prices/index.ts
- ui.dart
- tool_screens_2.dart
- theme.dart
- overview.dart
- GeneratedPluginRegistrant.swift
- preview_data.dart
- extra_tabs.dart
- shop_tools_tab.dart
- steps
- State
- with
- github_usage.dart
- tool_screens.dart
- tool_screens_5.dart
- widgets.dart
- main.dart
- handoff.dart
- insights.dart
- tool_screens_4.dart
- alerts.dart
- login_screen.dart
- handoff_screen.dart
- push_setup.dart
- push_screen.dart
- derive_android_key.py
- win32_window.cpp
- security.dart
- Win32Window
- auto_lock.dart
- StatelessWidget
- installer_io.dart
- shop_ui.dart
- tools_section.dart
- FlutterWindow
- release.yml
- update_check.dart
- dependencies
- theme.dart
- update_banner.dart
- utils.cpp
- sections.dart
- shop_tools_tab_test.dart
- package:flutter_test/flutter_test.dart
- package:material_ui/material_ui.dart
- manifest.json
- auth.dart
- push.dart
- web_token_io.dart
- flutter_launcher_icons
- web_token_web.dart
- generated_plugin_registrant.cc
- SupabaseClient
- alerts_test.dart
- hub_plans_a_test.dart
- shop_members_tab_test.dart
- Point
- dart:convert
- shell_overview_test.dart
- pubspec.yaml
- flutter
- analysis_options.yaml
- config.dart
- ShopLink
- _SheetAction
- ServerHealthScreen
- package:supabase_flutter/supabase_flutter.dart
- dev_dependencies
- installer_web.dart
- handoff_test.dart
- web
- steps
- publish_site.sh
- MainActivity.kt
- _LinePainter
- HomeScreen
- ShopBackupsTab
- ShopDevTab
- ShopNotesTab
- _MemberSheet
- ShopMembersTab
- ShopScreen
- HubSettingsScreen
- AlertsScreen
- BroadcastScreen
- SearchScreen
- VersionsScreen
- ShopWhatsNewPanel
- WhatsNewScreen
- WnAddSheet

## God Nodes (most connected - your core abstractions)
1. `Win32Window` - 21 edges
2. `dependencies` - 16 edges
3. `with` - 15 edges
4. `with` - 11 edges
5. `FlutterWindow` - 10 edges
6. `ShopLink` - 10 edges
7. `WindowClassRegistrar` - 9 edges
8. `steps` - 9 edges
9. `Drbg` - 8 edges
10. `runShop()` - 8 edges

## Surprising Connections (you probably didn't know these)
- `wWinMain()` --calls--> `CreateAndAttachConsole()`  [INFERRED]
  windows/runner/main.cpp → windows/runner/utils.cpp
- `FlutterWindow` --inherits--> `Win32Window`  [EXTRACTED]
  windows/runner/flutter_window.h → windows/runner/win32_window.h
- `wWinMain()` --calls--> `GetCommandLineArguments()`  [INFERRED]
  windows/runner/main.cpp → windows/runner/utils.cpp
- `fetchFx()` --calls--> `parseSpFx()`  [EXTRACTED]
  supabase/functions/fetch-prices/index.ts → supabase/functions/fetch-prices/parsers.ts
- `fetchFx()` --calls--> `pickFx()`  [EXTRACTED]
  supabase/functions/fetch-prices/index.ts → supabase/functions/fetch-prices/parsers.ts

## Import Cycles
- None detected.

## Communities (108 total, 33 thin omitted)

### Community 0 - "shop_screen.dart"
Cohesion: 0.03
Nodes (75): _activity, _back, _bill, _body, bottomPadding, build, _connect, _connectPanel (+67 more)

### Community 1 - "tool_screens_3.dart"
Cohesion: 0.03
Nodes (68): activity, _add, _app, _audit, autoBackup, _bar, _bars, _bioOk (+60 more)

### Community 2 - "home_screen.dart"
Cohesion: 0.03
Nodes (57): _actionAr, _alertColor, _attention, _audit, build, createState, _devicesAr, _ends (+49 more)

### Community 3 - "whats_new.dart"
Cohesion: 0.03
Nodes (60): add, allOn, audience, _badSec, _body, build, _busy, byUrl (+52 more)

### Community 4 - "shop_link.dart"
Cohesion: 0.03
Nodes (57): activity, adminMinPasswordLength, appConfig, approveUser, authEvents, confirmEmail, connect, connected (+49 more)

### Community 5 - "members_tab.dart"
Cohesion: 0.04
Nodes (54): active, _add, _addCard, _adding, _addRole, _approve, _ask, _avatar (+46 more)

### Community 6 - "with"
Cohesion: 0.05
Nodes (55): env, if, needs, runs-on, steps, ANDROID_KEY_SEED, BUILD, SITE_TOKEN (+47 more)

### Community 7 - "fetch-prices/index.ts"
Cohesion: 0.07
Nodes (39): cronSecret(), Kind, sql, CORS, cronSecret(), fetchFx(), get(), jumped() (+31 more)

### Community 8 - "ui.dart"
Cohesion: 0.04
Nodes (44): build, _cell, child, children, color, cols, createState, d (+36 more)

### Community 9 - "tool_screens_2.dart"
Cohesion: 0.05
Nodes (47): action, _add, _addPayment, amount, askForm, auditActionAr, auditCsv, AuditScreen (+39 more)

### Community 10 - "theme.dart"
Cohesion: 0.04
Nodes (40): admin, autoLock, dark, HubPrefs, load, lockMinutes, readOnly, ReadOnlyError (+32 more)

### Community 11 - "overview.dart"
Cohesion: 0.04
Nodes (44): agoAr, alerts, b, bill, billingDue, bills, connected, contracts (+36 more)

### Community 12 - "GeneratedPluginRegistrant.swift"
Cohesion: 0.05
Nodes (20): app_links, Cocoa, firebase_core, firebase_messaging, Flutter, FlutterMacOS, Foundation, AppDelegate (+12 more)

### Community 13 - "preview_data.dart"
Cohesion: 0.05
Nodes (38): a, _ago, at, dd, demo, ev, now, previewAudit (+30 more)

### Community 14 - "extra_tabs.dart"
Cohesion: 0.05
Nodes (37): _add, _audit, build, _c, _copy, createState, detail, _devices (+29 more)

### Community 15 - "shop_tools_tab.dart"
Cohesion: 0.05
Nodes (36): build, busy, _byPlan, createState, current, _effective, embedded, features (+28 more)

### Community 16 - "steps"
Cohesion: 0.09
Nodes (33): job, pool, steps, job, pool, steps, job, pool (+25 more)

### Community 17 - "State"
Cohesion: 0.09
Nodes (32): HubApp, _HubAppState, AutoLock, _AutoLockState, Fold, _FoldState, BackupScreen, _BackupState (+24 more)

### Community 18 - "with"
Cohesion: 0.08
Nodes (32): runs-on, steps, mac, jobs, android, macos, web, windows (+24 more)

### Community 19 - "github_usage.dart"
Cohesion: 0.06
Nodes (29): 1, ActionsUsage, build, _busy, byOs, counted, createState, _err (+21 more)

### Community 20 - "tool_screens.dart"
Cohesion: 0.06
Nodes (30): _all, build, _busy, children, _color, createState, dispose, _empty (+22 more)

### Community 21 - "tool_screens_5.dart"
Cohesion: 0.07
Nodes (28): build, _card, count, crashIsNew, CrashReportsScreen, _CrashReportsState, CrashRow, createState (+20 more)

### Community 22 - "widgets.dart"
Cohesion: 0.07
Nodes (27): blockedByReadOnly, build, child, color, _confirm, confirmDialog, d, danger (+19 more)

### Community 23 - "main.dart"
Cohesion: 0.07
Nodes (11): auth, build, createState, load, main, _previewShop, _previewShop2, _pv (+3 more)

### Community 24 - "handoff.dart"
Cohesion: 0.07
Nodes (29): arabicDigits, at, complete, copyWith, d, done, doneCount, handoffFromRows (+21 more)

### Community 25 - "insights.dart"
Cohesion: 0.07
Nodes (27): activeUsers, b, clamp, contractAlerts, contractDaysLeft, _d, _day, days (+19 more)

### Community 26 - "tool_screens_4.dart"
Cohesion: 0.08
Nodes (26): HubShop, _bubble, build, createState, _device, DevicesScreen, _DevicesState, _f (+18 more)

### Community 27 - "alerts.dart"
Cohesion: 0.07
Nodes (25): add, AlertLevel, alertsFor, billingAlerts, connected, _date, detail, HubAlert (+17 more)

### Community 28 - "login_screen.dart"
Cohesion: 0.08
Nodes (21): auth, autofill, build, controller, createState, _email, _forgot, _go (+13 more)

### Community 29 - "handoff_screen.dart"
Cohesion: 0.09
Nodes (20): HandoffFile, build, createState, _demo, _err, _f, HandoffScreen, _HandoffScreenState (+12 more)

### Community 30 - "push_setup.dart"
Cohesion: 0.09
Nodes (20): bytes, connectNewShopPush, connectShopPush, contains, encode, hubPushUrl, isMissingShopFunction, m (+12 more)

### Community 31 - "push_screen.dart"
Cohesion: 0.10
Nodes (18): build, _busy, _connectShop, createState, _devices, _dir, _enable, hub (+10 more)

### Community 32 - "derive_android_key.py"
Cohesion: 0.15
Nodes (5): derive(), Drbg, is_probable_prime(), main(), prime()

### Community 33 - "win32_window.cpp"
Cohesion: 0.14
Nodes (8): EnableNonClientDpiScaling, Scale(), Win32Window::Win32Window(), WindowClassRegistrar, class_registered_, WindowClassRegistrar::GetWindowClass(), instance_, WindowClassRegistrar::UnregisterWindowClass()

### Community 34 - "security.dart"
Cohesion: 0.10
Nodes (17): askPin, bio, bioAvailable, c, checkPin, hashPin, hasPin, HubSecurity (+9 more)

### Community 35 - "Win32Window"
Cohesion: 0.18
Nodes (5): EnableFullDpiSupportIfAvailable(), Win32Window, child_content_, quit_on_close_, window_handle_

### Community 36 - "auto_lock.dart"
Cohesion: 0.10
Nodes (13): auth, build, child, createState, dispose, _err, initState, _locked (+5 more)

### Community 37 - "StatelessWidget"
Cohesion: 0.10
Nodes (19): ActText, BackCircle, Dot, DRow, EndNote, HubTable, KpiGrid, LineTabs (+11 more)

### Community 38 - "installer_io.dart"
Cohesion: 0.12
Nodes (12): dir, f, saveTextFile, writeAsString, android, client, dir, file (+4 more)

### Community 39 - "shop_ui.dart"
Cohesion: 0.11
Nodes (16): build, cardTitle, enabled, HubSeg, keyPrefix, mutedText, onPressed, onTap (+8 more)

### Community 40 - "tools_section.dart"
Cohesion: 0.11
Nodes (17): build, CategoryPill, filled, hubGroupIcons, HubTool, hubToolGroups, icon, IconCapsule (+9 more)

### Community 41 - "FlutterWindow"
Cohesion: 0.12
Nodes (4): FlutterWindow, flutter_controller_, FlutterWindow::FlutterWindow(), project_

### Community 42 - "release.yml"
Cohesion: 0.11
Nodes (17): concurrency, cancel-in-progress, group, env, NAME, SITE_PATH, mac, default (+9 more)

### Community 43 - "update_check.dart"
Cohesion: 0.12
Nodes (12): build, checkHubUpdate, hubPlatformKey, HubUpdate, _int, j, p, parseHubUpdate (+4 more)

### Community 44 - "dependencies"
Cohesion: 0.12
Nodes (17): dependencies, crypto, cupertino_icons, firebase_core, firebase_messaging, flutter, http, local_auth (+9 more)

### Community 45 - "theme.dart"
Cohesion: 0.12
Nodes (11): _Badge, badges, build, fg, FloatingNav, iconSize, index, _item (+3 more)

### Community 46 - "update_banner.dart"
Cohesion: 0.15
Nodes (10): build, _busy, createState, _error, initState, _install, _progress, _update (+2 more)

### Community 47 - "utils.cpp"
Cohesion: 0.19
Nodes (4): wWinMain(), CreateAndAttachConsole(), GetCommandLineArguments(), Utf8FromUtf16()

### Community 48 - "sections.dart"
Cohesion: 0.15
Nodes (11): advancedTools, HubPage, hubPages, icon, pageHome, pageMessages, pageSettings, pageShops (+3 more)

### Community 50 - "shop_tools_tab_test.dart"
Cohesion: 0.18
Nodes (4): app, fonts, main, tab

### Community 51 - "package:flutter_test/flutter_test.dart"
Cohesion: 0.18
Nodes (4): main, main, _j, main

### Community 52 - "package:material_ui/material_ui.dart"
Cohesion: 0.20
Nodes (3): main, app, main

### Community 53 - "manifest.json"
Cohesion: 0.18
Nodes (10): background_color, description, display, icons, name, orientation, prefer_related_applications, short_name (+2 more)

### Community 54 - "auth.dart"
Cohesion: 0.20
Nodes (8): applyRemember, db, HubAuth, isDeveloper, sendReset, session, signIn, signOut

### Community 55 - "push.dart"
Cohesion: 0.20
Nodes (6): enable, granted, HubPush, myDevices, refresh, supported

### Community 56 - "web_token_io.dart"
Cohesion: 0.20
Nodes (7): getToken, m, _options, s, webPushPermission, webPushSupported, webPushToken

### Community 57 - "flutter_launcher_icons"
Cohesion: 0.20
Nodes (10): flutter_launcher_icons, android, image_path, ios, macos, remove_alpha_ios, windows, generate (+2 more)

### Community 58 - "web_token_web.dart"
Cohesion: 0.28
Nodes (6): _permission, _supported, _token, webPushPermission, webPushSupported, webPushToken

### Community 60 - "SupabaseClient"
Cohesion: 0.22
Nodes (6): HandoffStore, MemoryHandoffStore, hub, load, save, SupabaseHandoffStore

### Community 61 - "alerts_test.dart"
Cohesion: 0.22
Nodes (5): main, now, titles, main, now

### Community 62 - "hub_plans_a_test.dart"
Cohesion: 0.22
Nodes (5): app, home, main, phone, shop

### Community 63 - "shop_members_tab_test.dart"
Cohesion: 0.25
Nodes (4): app, main, open, shop

### Community 64 - "Point"
Cohesion: 0.21
Nodes (6): Point, x, y, Size, height, width

### Community 65 - "dart:convert"
Cohesion: 0.29
Nodes (4): blob, name, saveTextFile, url

### Community 66 - "shell_overview_test.dart"
Cohesion: 0.29
Nodes (3): lic, main, now

### Community 67 - "pubspec.yaml"
Cohesion: 0.29
Nodes (6): description, environment, sdk, name, publish_to, version

### Community 68 - "flutter"
Cohesion: 0.29
Nodes (7): flutter, fonts, uses-material-design, asset, family, fonts, weight

### Community 69 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 70 - "config.dart"
Cohesion: 0.33
Nodes (5): hubPublishableKey, hubUrl, previewScreen, siteBase, sitePath

### Community 71 - "ShopLink"
Cohesion: 0.33
Nodes (6): ShopLink, ShopLinkFeatures, ShopLinkHubPush, ShopLinkMembers, ShopLinkWhatsNew, SupportDevices

### Community 72 - "_SheetAction"
Cohesion: 0.33
Nodes (6): _Remove, _SaveRole, _SetActive, _SetBlock, _SetPassword, _SheetAction

### Community 73 - "ServerHealthScreen"
Cohesion: 0.20
Nodes (6): ServerHealthScreen, _ServerHealthState, TeamScreen, _TeamState, UsageScreen, _UsageState

### Community 75 - "dev_dependencies"
Cohesion: 0.40
Nodes (5): dev_dependencies, flutter_launcher_icons, flutter_lints, flutter_test, sdk

### Community 78 - "web"
Cohesion: 0.50
Nodes (4): web, background_color, generate, theme_color

### Community 79 - "steps"
Cohesion: 0.50
Nodes (3): steps, displayName, pwsh

## Knowledge Gaps
- **1128 isolated node(s):** `_activity`, `_back`, `_bill`, `_body`, `bottomPadding` (+1123 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1421 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **33 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `HubShop` connect `tool_screens_4.dart` to `shop_screen.dart`, `tool_screens_3.dart`, `home_screen.dart`, `shop_link.dart`, `extra_tabs.dart`?**
  _High betweenness centrality (0.006) - this node is a cross-community bridge._
- **What connects `_activity`, `_back`, `_bill` to the rest of the system?**
  _1128 weakly-connected nodes found - possible missing edges._
- **Should `shop_screen.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.02564102564102564 - nodes in this community are weakly interconnected._
- **Why does `ShopLink` connect `ShopLink` to `shop_screen.dart`, `whats_new.dart`, `shop_link.dart`, `members_tab.dart`, `extra_tabs.dart`?**
  _High betweenness centrality (0.005) - this node is a cross-community bridge._
- **Should `tool_screens_3.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.02702702702702703 - nodes in this community are weakly interconnected._
- **Why does `HubAuth` connect `auth.dart` to `auto_lock.dart`, `login_screen.dart`, `main.dart`?**
  _High betweenness centrality (0.001) - this node is a cross-community bridge._
- **Should `home_screen.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.028985507246376812 - nodes in this community are weakly interconnected._