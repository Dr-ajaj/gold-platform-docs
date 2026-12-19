# Graph Report - gold-hub  (2026-12-19)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2066 nodes · 2710 edges · 118 communities (82 shown, 36 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 17 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- tool_screens_3.dart
- shop_screen.dart
- home_screen.dart
- restore.dart
- whats_new.dart
- shop_link.dart
- extra_tabs.dart
- public.shops
- members_tab.dart
- fetch-prices/index.ts
- theme.dart
- preview_data.dart
- overview.dart
- tool_screens_2.dart
- GeneratedPluginRegistrant.swift
- ui.dart
- tool_screens.dart
- shop_tools_tab.dart
- State
- steps
- with
- github_usage.dart
- main.dart
- tool_screens_5.dart
- widgets.dart
- handoff.dart
- insights.dart
- tool_screens_4.dart
- alerts.dart
- login_screen.dart
- push_setup.dart
- handoff_screen.dart
- push_screen.dart
- auto_lock.dart
- derive_android_key.py
- win32_window.cpp
- security.dart
- StatelessWidget
- Win32Window
- with
- installer_io.dart
- tools_section.dart
- shop_ui.dart
- FlutterWindow
- theme.dart
- dependencies
- update_banner.dart
- update_check.dart
- package:material_ui/material_ui.dart
- utils.cpp
- sections.dart
- shop_tools_tab_test.dart
- macos
- jobs
- package:flutter_test/flutter_test.dart
- manifest.json
- mac
- auth.dart
- push.dart
- web_token_io.dart
- flutter_launcher_icons
- web_token_web.dart
- generated_plugin_registrant.cc
- SupabaseClient
- alerts_test.dart
- hub_plans_a_test.dart
- release.yml
- shop_members_tab_test.dart
- Point
- dart:convert
- shell_overview_test.dart
- pubspec.yaml
- flutter
- analysis_options.yaml
- android
- config.dart
- ShopLink
- _SheetAction
- package:supabase_flutter/supabase_flutter.dart
- dev_dependencies
- web
- installer_web.dart
- handoff_test.dart
- web
- steps
- publish_site.sh
- MainActivity.kt
- publish
- _LinePainter
- HomeScreen
- RestoreSheet
- ShopBackupsTab
- ShopDevTab
- ShopNotesTab
- _MemberSheet
- ShopMembersTab
- ShopScreen
- NewShopScreen
- ShopWhatsNewPanel
- WhatsNewScreen
- WnAddSheet

## God Nodes (most connected - your core abstractions)
1. `Win32Window` - 21 edges
2. `dependencies` - 16 edges
3. `with` - 15 edges
4. `public.shops` - 12 edges
5. `with` - 11 edges
6. `FlutterWindow` - 10 edges
7. `ShopLink` - 10 edges
8. `WindowClassRegistrar` - 9 edges
9. `steps` - 9 edges
10. `Drbg` - 8 edges

## Surprising Connections (you probably didn't know these)
- `wWinMain()` --calls--> `CreateAndAttachConsole()`  [INFERRED]
  windows/runner/main.cpp → windows/runner/utils.cpp
- `FlutterWindow` --inherits--> `Win32Window`  [EXTRACTED]
  windows/runner/flutter_window.h → windows/runner/win32_window.h
- `wWinMain()` --calls--> `GetCommandLineArguments()`  [INFERRED]
  windows/runner/main.cpp → windows/runner/utils.cpp
- `public.billing` --references--> `public.shops`  [EXTRACTED]
  supabase/migrations/20261210055103_v003_hub_tools.sql → supabase/migrations/20261205185947_v001_hub_base.sql
- `public.contracts` --references--> `public.shops`  [EXTRACTED]
  supabase/migrations/20261210090000_v004_hub_tools_2.sql → supabase/migrations/20261205185947_v001_hub_base.sql

## Import Cycles
- None detected.

## Communities (118 total, 36 thin omitted)

### Community 0 - "tool_screens_3.dart"
Cohesion: 0.03
Nodes (67): activity, _add, _app, _audit, autoBackup, _bar, _bars, _bioOk (+59 more)

### Community 1 - "shop_screen.dart"
Cohesion: 0.03
Nodes (67): _activity, _back, _bill, _body, bottomPadding, build, _connect, _connectPanel (+59 more)

### Community 2 - "home_screen.dart"
Cohesion: 0.03
Nodes (56): _actionAr, _alertColor, _attention, _audit, build, createState, _devicesAr, _ends (+48 more)

### Community 3 - "restore.dart"
Cohesion: 0.03
Nodes (59): actionLabel, after, _all, applySnapshot, applyUndo, at, _bump, canRedo (+51 more)

### Community 4 - "whats_new.dart"
Cohesion: 0.03
Nodes (60): add, allOn, audience, _badSec, _body, build, _busy, byUrl (+52 more)

### Community 5 - "shop_link.dart"
Cohesion: 0.03
Nodes (60): activity, adminMinPasswordLength, appConfig, approveUser, authEvents, confirmEmail, connect, connected (+52 more)

### Community 6 - "extra_tabs.dart"
Cohesion: 0.04
Nodes (54): _add, _audit, build, _c, _copy, createState, d, _data (+46 more)

### Community 7 - "public.shops"
Cohesion: 0.05
Nodes (35): public.admin_connect_hub_push(), private.is_developer(), public.audit_log, public.developers, public.shops, price_lab.members, price_lab.price_fetch_log, price_lab.price_snapshots (+27 more)

### Community 8 - "members_tab.dart"
Cohesion: 0.04
Nodes (51): active, _add, _addCard, _adding, _addRole, _approve, _ask, _avatar (+43 more)

### Community 9 - "fetch-prices/index.ts"
Cohesion: 0.07
Nodes (39): cronSecret(), Kind, sql, CORS, cronSecret(), fetchFx(), get(), jumped() (+31 more)

### Community 10 - "theme.dart"
Cohesion: 0.04
Nodes (40): admin, autoLock, dark, HubPrefs, load, lockMinutes, readOnly, ReadOnlyError (+32 more)

### Community 11 - "preview_data.dart"
Cohesion: 0.04
Nodes (42): a, ago, at, dd, demo, ev, members, now (+34 more)

### Community 12 - "overview.dart"
Cohesion: 0.04
Nodes (44): agoAr, alerts, b, bill, billingDue, bills, connected, contracts (+36 more)

### Community 13 - "tool_screens_2.dart"
Cohesion: 0.05
Nodes (45): action, _add, _addPayment, amount, askForm, auditActionAr, auditCsv, AuditScreen (+37 more)

### Community 14 - "GeneratedPluginRegistrant.swift"
Cohesion: 0.05
Nodes (20): app_links, Cocoa, firebase_core, firebase_messaging, Flutter, FlutterMacOS, Foundation, AppDelegate (+12 more)

### Community 15 - "ui.dart"
Cohesion: 0.05
Nodes (40): build, _cell, child, children, color, cols, createState, d (+32 more)

### Community 16 - "tool_screens.dart"
Cohesion: 0.06
Nodes (38): AlertsScreen, _AlertsScreenState, _all, BroadcastScreen, _BroadcastScreenState, build, _busy, children (+30 more)

### Community 17 - "shop_tools_tab.dart"
Cohesion: 0.05
Nodes (35): build, busy, _byPlan, createState, current, _effective, embedded, features (+27 more)

### Community 18 - "State"
Cohesion: 0.08
Nodes (34): Fold, _FoldState, BackupScreen, _BackupState, ChangelogScreen, _ChangelogState, CompareScreen, _CompareState (+26 more)

### Community 19 - "steps"
Cohesion: 0.09
Nodes (33): job, pool, steps, job, pool, steps, job, pool (+25 more)

### Community 20 - "with"
Cohesion: 0.08
Nodes (32): runs-on, steps, mac, jobs, android, macos, web, windows (+24 more)

### Community 21 - "github_usage.dart"
Cohesion: 0.06
Nodes (29): 1, ActionsUsage, build, _busy, byOs, counted, createState, _err (+21 more)

### Community 22 - "main.dart"
Cohesion: 0.06
Nodes (13): auth, build, createState, HubApp, _HubAppState, load, main, _previewShop (+5 more)

### Community 23 - "tool_screens_5.dart"
Cohesion: 0.07
Nodes (28): build, _card, count, crashIsNew, CrashReportsScreen, _CrashReportsState, CrashRow, createState (+20 more)

### Community 24 - "widgets.dart"
Cohesion: 0.07
Nodes (27): blockedByReadOnly, build, child, color, _confirm, confirmDialog, d, danger (+19 more)

### Community 25 - "handoff.dart"
Cohesion: 0.07
Nodes (29): arabicDigits, at, complete, copyWith, d, done, doneCount, handoffFromRows (+21 more)

### Community 26 - "insights.dart"
Cohesion: 0.07
Nodes (27): activeUsers, b, clamp, contractAlerts, contractDaysLeft, _d, _day, days (+19 more)

### Community 27 - "tool_screens_4.dart"
Cohesion: 0.08
Nodes (26): HubShop, _bubble, build, createState, _device, DevicesScreen, _DevicesState, _f (+18 more)

### Community 28 - "alerts.dart"
Cohesion: 0.08
Nodes (25): add, AlertLevel, alertsFor, billingAlerts, connected, _date, detail, HubAlert (+17 more)

### Community 29 - "login_screen.dart"
Cohesion: 0.08
Nodes (21): auth, autofill, build, controller, createState, _email, _forgot, _go (+13 more)

### Community 30 - "push_setup.dart"
Cohesion: 0.08
Nodes (20): bytes, connectNewShopPush, connectShopPush, contains, encode, hubPushUrl, isMissingShopFunction, m (+12 more)

### Community 31 - "handoff_screen.dart"
Cohesion: 0.09
Nodes (20): HandoffFile, build, createState, _demo, _err, _f, HandoffScreen, _HandoffScreenState (+12 more)

### Community 32 - "push_screen.dart"
Cohesion: 0.09
Nodes (18): build, _busy, _connectShop, createState, _devices, _dir, _enable, hub (+10 more)

### Community 33 - "auto_lock.dart"
Cohesion: 0.10
Nodes (15): auth, AutoLock, _AutoLockState, build, child, createState, dispose, _err (+7 more)

### Community 34 - "derive_android_key.py"
Cohesion: 0.15
Nodes (5): derive(), Drbg, is_probable_prime(), main(), prime()

### Community 35 - "win32_window.cpp"
Cohesion: 0.14
Nodes (8): EnableNonClientDpiScaling, Scale(), Win32Window::Win32Window(), WindowClassRegistrar, class_registered_, WindowClassRegistrar::GetWindowClass(), instance_, WindowClassRegistrar::UnregisterWindowClass()

### Community 36 - "security.dart"
Cohesion: 0.10
Nodes (17): askPin, bio, bioAvailable, c, checkPin, hashPin, hasPin, HubSecurity (+9 more)

### Community 37 - "StatelessWidget"
Cohesion: 0.10
Nodes (20): ActText, BackCircle, Dot, DRow, EndNote, HubTable, KpiGrid, LineTabs (+12 more)

### Community 38 - "Win32Window"
Cohesion: 0.18
Nodes (5): EnableFullDpiSupportIfAvailable(), Win32Window, child_content_, quit_on_close_, window_handle_

### Community 39 - "with"
Cohesion: 0.16
Nodes (20): steps, steps, steps, steps, id, name, run, uses (+12 more)

### Community 40 - "installer_io.dart"
Cohesion: 0.12
Nodes (12): dir, f, saveTextFile, writeAsString, android, client, dir, file (+4 more)

### Community 41 - "tools_section.dart"
Cohesion: 0.11
Nodes (17): build, CategoryPill, filled, hubGroupIcons, HubTool, hubToolGroups, icon, IconCapsule (+9 more)

### Community 42 - "shop_ui.dart"
Cohesion: 0.11
Nodes (16): build, cardTitle, enabled, HubSeg, keyPrefix, mutedText, onPressed, onTap (+8 more)

### Community 43 - "FlutterWindow"
Cohesion: 0.12
Nodes (4): FlutterWindow, flutter_controller_, FlutterWindow::FlutterWindow(), project_

### Community 44 - "theme.dart"
Cohesion: 0.12
Nodes (11): _Badge, badges, build, fg, FloatingNav, iconSize, index, _item (+3 more)

### Community 45 - "dependencies"
Cohesion: 0.12
Nodes (17): dependencies, crypto, cupertino_icons, firebase_core, firebase_messaging, flutter, http, local_auth (+9 more)

### Community 46 - "update_banner.dart"
Cohesion: 0.13
Nodes (11): build, _busy, createState, _error, initState, _install, _progress, _update (+3 more)

### Community 47 - "update_check.dart"
Cohesion: 0.13
Nodes (11): build, checkHubUpdate, hubPlatformKey, _int, j, p, parseHubUpdate, platform (+3 more)

### Community 48 - "package:material_ui/material_ui.dart"
Cohesion: 0.17
Nodes (4): main, main, app, main

### Community 49 - "utils.cpp"
Cohesion: 0.19
Nodes (4): wWinMain(), CreateAndAttachConsole(), GetCommandLineArguments(), Utf8FromUtf16()

### Community 50 - "sections.dart"
Cohesion: 0.15
Nodes (11): advancedTools, HubPage, hubPages, icon, pageHome, pageMessages, pageSettings, pageShops (+3 more)

### Community 52 - "shop_tools_tab_test.dart"
Cohesion: 0.18
Nodes (4): app, fonts, main, tab

### Community 53 - "macos"
Cohesion: 0.22
Nodes (11): BUILD, SITE_TOKEN, VERSION, macos, env, if, needs, runs-on (+3 more)

### Community 54 - "jobs"
Cohesion: 0.18
Nodes (11): jobs, prepare, windows, build, go, version, outputs, runs-on (+3 more)

### Community 55 - "package:flutter_test/flutter_test.dart"
Cohesion: 0.18
Nodes (4): main, main, _j, main

### Community 56 - "manifest.json"
Cohesion: 0.18
Nodes (10): background_color, description, display, icons, name, orientation, prefer_related_applications, short_name (+2 more)

### Community 57 - "mac"
Cohesion: 0.20
Nodes (10): mac, default, description, type, on, push, workflow_dispatch, branches (+2 more)

### Community 58 - "auth.dart"
Cohesion: 0.20
Nodes (8): applyRemember, db, HubAuth, isDeveloper, sendReset, session, signIn, signOut

### Community 59 - "push.dart"
Cohesion: 0.20
Nodes (6): enable, granted, HubPush, myDevices, refresh, supported

### Community 60 - "web_token_io.dart"
Cohesion: 0.20
Nodes (7): getToken, m, _options, s, webPushPermission, webPushSupported, webPushToken

### Community 61 - "flutter_launcher_icons"
Cohesion: 0.20
Nodes (10): flutter_launcher_icons, android, image_path, ios, macos, remove_alpha_ios, windows, generate (+2 more)

### Community 62 - "web_token_web.dart"
Cohesion: 0.28
Nodes (6): _permission, _supported, _token, webPushPermission, webPushSupported, webPushToken

### Community 64 - "SupabaseClient"
Cohesion: 0.22
Nodes (6): HandoffStore, MemoryHandoffStore, hub, load, save, SupabaseHandoffStore

### Community 65 - "alerts_test.dart"
Cohesion: 0.22
Nodes (5): main, now, titles, main, now

### Community 66 - "hub_plans_a_test.dart"
Cohesion: 0.22
Nodes (5): app, home, main, phone, shop

### Community 67 - "release.yml"
Cohesion: 0.25
Nodes (7): concurrency, cancel-in-progress, group, env, NAME, SITE_PATH, name

### Community 68 - "shop_members_tab_test.dart"
Cohesion: 0.25
Nodes (4): app, main, open, shop

### Community 69 - "Point"
Cohesion: 0.21
Nodes (6): Point, x, y, Size, height, width

### Community 70 - "dart:convert"
Cohesion: 0.29
Nodes (4): blob, name, saveTextFile, url

### Community 71 - "shell_overview_test.dart"
Cohesion: 0.29
Nodes (3): lic, main, now

### Community 72 - "pubspec.yaml"
Cohesion: 0.29
Nodes (6): description, environment, sdk, name, publish_to, version

### Community 73 - "flutter"
Cohesion: 0.29
Nodes (7): flutter, fonts, uses-material-design, asset, family, fonts, weight

### Community 74 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 75 - "android"
Cohesion: 0.33
Nodes (6): env, if, needs, runs-on, ANDROID_KEY_SEED, android

### Community 76 - "config.dart"
Cohesion: 0.33
Nodes (5): hubPublishableKey, hubUrl, previewScreen, siteBase, sitePath

### Community 77 - "ShopLink"
Cohesion: 0.33
Nodes (6): ShopLink, ShopLinkFeatures, ShopLinkHubPush, ShopLinkMembers, ShopLinkWhatsNew, SupportDevices

### Community 78 - "_SheetAction"
Cohesion: 0.33
Nodes (6): _Remove, _SaveRole, _SetActive, _SetBlock, _SetPassword, _SheetAction

### Community 80 - "dev_dependencies"
Cohesion: 0.40
Nodes (5): dev_dependencies, flutter_launcher_icons, flutter_lints, flutter_test, sdk

### Community 81 - "web"
Cohesion: 0.50
Nodes (4): web, if, needs, runs-on

### Community 84 - "web"
Cohesion: 0.50
Nodes (4): web, background_color, generate, theme_color

### Community 85 - "steps"
Cohesion: 0.50
Nodes (3): steps, displayName, pwsh

### Community 89 - "publish"
Cohesion: 0.67
Nodes (3): publish, needs, runs-on

## Knowledge Gaps
- **1191 isolated node(s):** `activity`, `_add`, `_app`, `_audit`, `autoBackup` (+1186 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1511 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **36 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ShopLink` connect `ShopLink` to `shop_screen.dart`, `whats_new.dart`, `shop_link.dart`, `extra_tabs.dart`, `members_tab.dart`?**
  _High betweenness centrality (0.007) - this node is a cross-community bridge._
- **What connects `activity`, `_add`, `_app` to the rest of the system?**
  _1191 weakly-connected nodes found - possible missing edges._
- **Should `tool_screens_3.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.0273972602739726 - nodes in this community are weakly interconnected._
- **Why does `HubShop` connect `tool_screens_4.dart` to `tool_screens_3.dart`, `shop_screen.dart`, `home_screen.dart`, `shop_link.dart`, `extra_tabs.dart`?**
  _High betweenness centrality (0.004) - this node is a cross-community bridge._
- **Should `shop_screen.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.02857142857142857 - nodes in this community are weakly interconnected._
- **Why does `HubAuth` connect `auth.dart` to `auto_lock.dart`, `login_screen.dart`, `main.dart`?**
  _High betweenness centrality (0.002) - this node is a cross-community bridge._
- **Should `home_screen.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.029411764705882353 - nodes in this community are weakly interconnected._