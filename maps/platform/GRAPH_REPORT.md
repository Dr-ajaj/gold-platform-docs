# Graph Report - gold-hub  (2026-12-19)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2010 nodes · 2636 edges · 122 communities (79 shown, 43 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 17 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- shop_screen.dart
- tool_screens_3.dart
- home_screen.dart
- whats_new.dart
- shop_link.dart
- members_tab.dart
- public.shops
- with
- fetch-prices/index.ts
- ui.dart
- tool_screens_2.dart
- overview.dart
- GeneratedPluginRegistrant.swift
- preview_data.dart
- extra_tabs.dart
- shop_tools_tab.dart
- steps
- with
- main.dart
- github_usage.dart
- tool_screens.dart
- handoff.dart
- widgets.dart
- tool_screens_5.dart
- State
- theme.dart
- insights.dart
- tool_screens_4.dart
- alerts.dart
- derive_android_key.py
- login_screen.dart
- handoff_screen.dart
- auto_lock.dart
- push_screen.dart
- push_setup.dart
- win32_window.cpp
- security.dart
- Win32Window
- StatelessWidget
- shop_ui.dart
- hub_prefs.dart
- tools_section.dart
- FlutterWindow
- release.yml
- update_check.dart
- dependencies
- theme.dart
- update_banner.dart
- utils.cpp
- sections.dart
- installer_io.dart
- shop_tools_tab_test.dart
- package:flutter_test/flutter_test.dart
- manifest.json
- auth.dart
- push.dart
- web_token_io.dart
- package:material_ui/material_ui.dart
- flutter_launcher_icons
- web_token_web.dart
- generated_plugin_registrant.cc
- SupabaseClient
- alerts_test.dart
- hub_plans_a_test.dart
- save_file_io.dart
- shop_members_tab_test.dart
- Point
- Map
- shell_overview_test.dart
- pubspec.yaml
- flutter
- analysis_options.yaml
- package:supabase_flutter/supabase_flutter.dart
- config.dart
- save_file_web.dart
- ShopLink
- _SheetAction
- dev_dependencies
- BackupScreen
- installer_web.dart
- handoff_test.dart
- package:gold_hub/src/theme.dart
- web
- steps
- publish_site.sh
- MainActivity.kt
- _LinePainter
- ReadOnlyError
- HomeScreen
- ShopDevTab
- ShopNotesTab
- _MemberSheet
- ShopMembersTab
- ShopScreen
- ExportScreen
- MaintenanceScreen
- TeamScreen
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

## Communities (122 total, 43 thin omitted)

### Community 0 - "shop_screen.dart"
Cohesion: 0.03
Nodes (75): _activity, _back, _bill, _body, bottomPadding, build, _connect, _connectPanel (+67 more)

### Community 1 - "tool_screens_3.dart"
Cohesion: 0.03
Nodes (68): activity, _add, _app, _audit, autoBackup, _bar, _bars, _bioOk (+60 more)

### Community 2 - "home_screen.dart"
Cohesion: 0.03
Nodes (58): _actionAr, _alertColor, _attention, _audit, build, createState, _devicesAr, _ends (+50 more)

### Community 3 - "whats_new.dart"
Cohesion: 0.03
Nodes (60): add, allOn, audience, _badSec, _body, build, _busy, byUrl (+52 more)

### Community 4 - "shop_link.dart"
Cohesion: 0.03
Nodes (57): activity, adminMinPasswordLength, appConfig, approveUser, authEvents, confirmEmail, connect, connected (+49 more)

### Community 5 - "members_tab.dart"
Cohesion: 0.04
Nodes (54): active, _add, _addCard, _adding, _addRole, _approve, _ask, _avatar (+46 more)

### Community 6 - "public.shops"
Cohesion: 0.05
Nodes (35): public.admin_connect_hub_push(), private.is_developer(), public.audit_log, public.developers, public.shops, price_lab.members, price_lab.price_fetch_log, price_lab.price_snapshots (+27 more)

### Community 7 - "with"
Cohesion: 0.05
Nodes (55): env, if, needs, runs-on, steps, ANDROID_KEY_SEED, BUILD, SITE_TOKEN (+47 more)

### Community 8 - "fetch-prices/index.ts"
Cohesion: 0.07
Nodes (39): cronSecret(), Kind, sql, CORS, cronSecret(), fetchFx(), get(), jumped() (+31 more)

### Community 9 - "ui.dart"
Cohesion: 0.04
Nodes (44): build, _cell, child, children, color, cols, createState, d (+36 more)

### Community 10 - "tool_screens_2.dart"
Cohesion: 0.05
Nodes (47): action, _add, _addPayment, amount, askForm, auditActionAr, auditCsv, AuditScreen (+39 more)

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

### Community 17 - "with"
Cohesion: 0.08
Nodes (32): runs-on, steps, mac, jobs, android, macos, web, windows (+24 more)

### Community 18 - "main.dart"
Cohesion: 0.06
Nodes (14): auth, build, createState, HubApp, _HubAppState, load, main, _previewShop (+6 more)

### Community 19 - "github_usage.dart"
Cohesion: 0.06
Nodes (29): 1, ActionsUsage, build, _busy, byOs, counted, createState, _err (+21 more)

### Community 20 - "tool_screens.dart"
Cohesion: 0.06
Nodes (30): _all, build, _busy, children, _color, createState, dispose, _empty (+22 more)

### Community 21 - "handoff.dart"
Cohesion: 0.06
Nodes (29): arabicDigits, at, complete, copyWith, d, done, doneCount, handoffFromRows (+21 more)

### Community 22 - "widgets.dart"
Cohesion: 0.07
Nodes (27): blockedByReadOnly, build, child, color, _confirm, confirmDialog, d, danger (+19 more)

### Community 23 - "tool_screens_5.dart"
Cohesion: 0.07
Nodes (28): build, _card, count, crashIsNew, CrashReportsScreen, _CrashReportsState, CrashRow, createState (+20 more)

### Community 24 - "State"
Cohesion: 0.10
Nodes (28): Fold, _FoldState, ShopBackupsTab, _ShopBackupsTabState, ChangelogScreen, _ChangelogState, CompareScreen, _CompareState (+20 more)

### Community 25 - "theme.dart"
Cohesion: 0.07
Nodes (28): apply, base, bg, border, card, card2, danger, dark (+20 more)

### Community 26 - "insights.dart"
Cohesion: 0.07
Nodes (27): activeUsers, b, clamp, contractAlerts, contractDaysLeft, _d, _day, days (+19 more)

### Community 27 - "tool_screens_4.dart"
Cohesion: 0.08
Nodes (26): HubShop, _bubble, build, createState, _device, DevicesScreen, _DevicesState, _f (+18 more)

### Community 28 - "alerts.dart"
Cohesion: 0.07
Nodes (25): add, AlertLevel, alertsFor, billingAlerts, connected, _date, detail, HubAlert (+17 more)

### Community 29 - "derive_android_key.py"
Cohesion: 0.12
Nodes (5): derive(), Drbg, is_probable_prime(), main(), prime()

### Community 30 - "login_screen.dart"
Cohesion: 0.08
Nodes (21): auth, autofill, build, controller, createState, _email, _forgot, _go (+13 more)

### Community 31 - "handoff_screen.dart"
Cohesion: 0.09
Nodes (20): HandoffFile, build, createState, _demo, _err, _f, HandoffScreen, _HandoffScreenState (+12 more)

### Community 32 - "auto_lock.dart"
Cohesion: 0.10
Nodes (15): auth, AutoLock, _AutoLockState, build, child, createState, dispose, _err (+7 more)

### Community 33 - "push_screen.dart"
Cohesion: 0.10
Nodes (18): build, _busy, _connectShop, createState, _devices, _dir, _enable, hub (+10 more)

### Community 34 - "push_setup.dart"
Cohesion: 0.09
Nodes (20): bytes, connectNewShopPush, connectShopPush, contains, encode, hubPushUrl, isMissingShopFunction, m (+12 more)

### Community 35 - "win32_window.cpp"
Cohesion: 0.14
Nodes (8): EnableNonClientDpiScaling, Scale(), Win32Window::Win32Window(), WindowClassRegistrar, class_registered_, WindowClassRegistrar::GetWindowClass(), instance_, WindowClassRegistrar::UnregisterWindowClass()

### Community 36 - "security.dart"
Cohesion: 0.10
Nodes (17): askPin, bio, bioAvailable, c, checkPin, hashPin, hasPin, HubSecurity (+9 more)

### Community 37 - "Win32Window"
Cohesion: 0.18
Nodes (5): EnableFullDpiSupportIfAvailable(), Win32Window, child_content_, quit_on_close_, window_handle_

### Community 38 - "StatelessWidget"
Cohesion: 0.10
Nodes (19): ActText, BackCircle, Dot, DRow, EndNote, HubTable, KpiGrid, LineTabs (+11 more)

### Community 39 - "shop_ui.dart"
Cohesion: 0.11
Nodes (16): build, cardTitle, enabled, HubSeg, keyPrefix, mutedText, onPressed, onTap (+8 more)

### Community 40 - "hub_prefs.dart"
Cohesion: 0.11
Nodes (14): admin, autoLock, dark, HubPrefs, load, lockMinutes, readOnly, refresh (+6 more)

### Community 41 - "tools_section.dart"
Cohesion: 0.11
Nodes (17): build, CategoryPill, filled, hubGroupIcons, HubTool, hubToolGroups, icon, IconCapsule (+9 more)

### Community 42 - "FlutterWindow"
Cohesion: 0.12
Nodes (4): FlutterWindow, flutter_controller_, FlutterWindow::FlutterWindow(), project_

### Community 43 - "release.yml"
Cohesion: 0.11
Nodes (17): concurrency, cancel-in-progress, group, env, NAME, SITE_PATH, mac, default (+9 more)

### Community 44 - "update_check.dart"
Cohesion: 0.12
Nodes (12): build, checkHubUpdate, hubPlatformKey, HubUpdate, _int, j, p, parseHubUpdate (+4 more)

### Community 45 - "dependencies"
Cohesion: 0.12
Nodes (17): dependencies, crypto, cupertino_icons, firebase_core, firebase_messaging, flutter, http, local_auth (+9 more)

### Community 46 - "theme.dart"
Cohesion: 0.12
Nodes (11): _Badge, badges, build, fg, FloatingNav, iconSize, index, _item (+3 more)

### Community 47 - "update_banner.dart"
Cohesion: 0.15
Nodes (10): build, _busy, createState, _error, initState, _install, _progress, _update (+2 more)

### Community 48 - "utils.cpp"
Cohesion: 0.19
Nodes (4): wWinMain(), CreateAndAttachConsole(), GetCommandLineArguments(), Utf8FromUtf16()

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
Nodes (4): main, main, _j, main

### Community 54 - "manifest.json"
Cohesion: 0.18
Nodes (10): background_color, description, display, icons, name, orientation, prefer_related_applications, short_name (+2 more)

### Community 55 - "auth.dart"
Cohesion: 0.20
Nodes (8): applyRemember, db, HubAuth, isDeveloper, sendReset, session, signIn, signOut

### Community 56 - "push.dart"
Cohesion: 0.20
Nodes (6): enable, granted, HubPush, myDevices, refresh, supported

### Community 57 - "web_token_io.dart"
Cohesion: 0.20
Nodes (7): getToken, m, _options, s, webPushPermission, webPushSupported, webPushToken

### Community 58 - "package:material_ui/material_ui.dart"
Cohesion: 0.22
Nodes (3): main, app, main

### Community 59 - "flutter_launcher_icons"
Cohesion: 0.20
Nodes (10): flutter_launcher_icons, android, image_path, ios, macos, remove_alpha_ios, windows, generate (+2 more)

### Community 60 - "web_token_web.dart"
Cohesion: 0.28
Nodes (6): _permission, _supported, _token, webPushPermission, webPushSupported, webPushToken

### Community 62 - "SupabaseClient"
Cohesion: 0.22
Nodes (6): HandoffStore, MemoryHandoffStore, hub, load, save, SupabaseHandoffStore

### Community 63 - "alerts_test.dart"
Cohesion: 0.22
Nodes (5): main, now, titles, main, now

### Community 64 - "hub_plans_a_test.dart"
Cohesion: 0.22
Nodes (5): app, home, main, phone, shop

### Community 65 - "save_file_io.dart"
Cohesion: 0.25
Nodes (4): dir, f, saveTextFile, writeAsString

### Community 66 - "shop_members_tab_test.dart"
Cohesion: 0.25
Nodes (4): app, main, open, shop

### Community 67 - "Point"
Cohesion: 0.21
Nodes (6): Point, x, y, Size, height, width

### Community 68 - "Map"
Cohesion: 0.29
Nodes (5): colors, id, nameAr, ShopTheme, shopThemes

### Community 69 - "shell_overview_test.dart"
Cohesion: 0.29
Nodes (3): lic, main, now

### Community 70 - "pubspec.yaml"
Cohesion: 0.29
Nodes (6): description, environment, sdk, name, publish_to, version

### Community 71 - "flutter"
Cohesion: 0.29
Nodes (7): flutter, fonts, uses-material-design, asset, family, fonts, weight

### Community 72 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 74 - "config.dart"
Cohesion: 0.33
Nodes (5): hubPublishableKey, hubUrl, previewScreen, siteBase, sitePath

### Community 75 - "save_file_web.dart"
Cohesion: 0.33
Nodes (4): blob, name, saveTextFile, url

### Community 76 - "ShopLink"
Cohesion: 0.33
Nodes (6): ShopLink, ShopLinkFeatures, ShopLinkHubPush, ShopLinkMembers, ShopLinkWhatsNew, SupportDevices

### Community 77 - "_SheetAction"
Cohesion: 0.33
Nodes (6): _Remove, _SaveRole, _SetActive, _SetBlock, _SetPassword, _SheetAction

### Community 78 - "dev_dependencies"
Cohesion: 0.40
Nodes (5): dev_dependencies, flutter_launcher_icons, flutter_lints, flutter_test, sdk

### Community 79 - "BackupScreen"
Cohesion: 0.33
Nodes (4): BackupScreen, _BackupState, CurrenciesScreen, _CurrenciesState

### Community 83 - "web"
Cohesion: 0.50
Nodes (4): web, background_color, generate, theme_color

### Community 84 - "steps"
Cohesion: 0.50
Nodes (3): steps, displayName, pwsh

## Knowledge Gaps
- **1139 isolated node(s):** `_activity`, `_back`, `_bill`, `_body`, `bottomPadding` (+1134 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1458 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **43 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_LinePainter` connect `_LinePainter` to `tool_screens_3.dart`?**
  _High betweenness centrality (0.008) - this node is a cross-community bridge._
- **What connects `_activity`, `_back`, `_bill` to the rest of the system?**
  _1139 weakly-connected nodes found - possible missing edges._
- **Should `shop_screen.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.02564102564102564 - nodes in this community are weakly interconnected._
- **Why does `HubShop` connect `tool_screens_4.dart` to `shop_screen.dart`, `tool_screens_3.dart`, `home_screen.dart`, `shop_link.dart`, `extra_tabs.dart`?**
  _High betweenness centrality (0.006) - this node is a cross-community bridge._
- **Should `tool_screens_3.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.02702702702702703 - nodes in this community are weakly interconnected._
- **Why does `ShopLink` connect `ShopLink` to `shop_screen.dart`, `whats_new.dart`, `shop_link.dart`, `members_tab.dart`, `extra_tabs.dart`?**
  _High betweenness centrality (0.005) - this node is a cross-community bridge._
- **Should `home_screen.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.02857142857142857 - nodes in this community are weakly interconnected._