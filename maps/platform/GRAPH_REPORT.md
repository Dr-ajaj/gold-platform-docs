# Graph Report - gold-hub  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2229 nodes · 2937 edges · 126 communities (84 shown, 42 thin omitted)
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
- preview_data.dart
- ui.dart
- tool_screens_2.dart
- derive_android_key.py
- overview.dart
- GeneratedPluginRegistrant.swift
- tool_screens.dart
- State
- shop_tools_tab.dart
- tool_screens_4.dart
- steps
- with
- github_usage.dart
- tool_screens_5.dart
- widgets.dart
- main.dart
- handoff.dart
- insights.dart
- theme.dart
- alerts.dart
- shop_devices.dart
- login_screen.dart
- return
- handoff_screen.dart
- hub_prefs.dart
- shop_devices_test.dart
- auto_lock.dart
- push_screen.dart
- push_setup.dart
- security.dart
- StatelessWidget
- FlutterWindow
- installer_io.dart
- tools_section.dart
- shop_ui.dart
- update_check.dart
- dependencies
- activity_log_screen.dart
- theme.dart
- screen_theme_row.dart
- package:flutter_test/flutter_test.dart
- shell_overview_test.dart
- package:material_ui/material_ui.dart
- Win32Window
- update_banner.dart
- win32_window.cpp
- utils.cpp
- sections.dart
- auth.dart
- price_lab.shops
- manifest.json
- push.dart
- web_token_io.dart
- flutter_launcher_icons
- public.report_crashes
- .MessageHandler
- generated_plugin_registrant.cc
- SupabaseClient
- public.shops
- 20261210090000_v004_hub_tools_2.sql
- 20261210055103_v003_hub_tools.sql
- hub_plans_a_test.dart
- shop_members_tab_test.dart
- WindowClassRegistrar
- ShopLink
- pubspec.yaml
- flutter
- auth.users
- analysis_options.yaml
- private.admin_connect_hub_push
- config.dart
- _SheetAction
- dart:convert
- dev_dependencies
- handoff_test.dart
- web
- steps
- Point
- Size
- MainActivity.kt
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
- ShopScreen
- screen_themes.dart
- _MapState
- ShopWhatsNewPanel
- WhatsNewScreen
- WnAddSheet

## God Nodes (most connected - your core abstractions)
1. `Win32Window` - 27 edges
2. `dependencies` - 16 edges
3. `with` - 15 edges
4. `FlutterWindow` - 12 edges
5. `public.shops` - 12 edges
6. `ShopLink` - 12 edges
7. `with` - 11 edges
8. `steps` - 9 edges
9. `WindowClassRegistrar` - 8 edges
10. `Drbg` - 8 edges

## Surprising Connections (you probably didn't know these)
- `FlutterWindow::OnCreate()` --calls--> `RegisterPlugins()`  [INFERRED]
  windows/runner/flutter_window.cpp → windows/flutter/generated_plugin_registrant.cc
- `wWinMain()` --calls--> `CreateAndAttachConsole()`  [INFERRED]
  windows/runner/main.cpp → windows/runner/utils.cpp
- `public.push_shop_keys` --references--> `public.shops`  [EXTRACTED]
  supabase/migrations/20261211210743_v006_push.sql → supabase/migrations/20261205185947_v001_hub_base.sql
- `public.billing` --references--> `public.shops`  [EXTRACTED]
  supabase/migrations/20261210055103_v003_hub_tools.sql → supabase/migrations/20261205185947_v001_hub_base.sql
- `public.contracts` --references--> `public.shops`  [EXTRACTED]
  supabase/migrations/20261210090000_v004_hub_tools_2.sql → supabase/migrations/20261205185947_v001_hub_base.sql

## Import Cycles
- None detected.

## Communities (126 total, 42 thin omitted)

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

### Community 10 - "preview_data.dart"
Cohesion: 0.04
Nodes (45): a, ago, _ago, at, dd, demo, ev, members (+37 more)

### Community 11 - "ui.dart"
Cohesion: 0.04
Nodes (44): build, _cell, child, children, color, cols, createState, d (+36 more)

### Community 12 - "tool_screens_2.dart"
Cohesion: 0.05
Nodes (47): action, _add, _addPayment, amount, askForm, auditActionAr, auditCsv, AuditScreen (+39 more)

### Community 13 - "derive_android_key.py"
Cohesion: 0.05
Nodes (24): concurrency, cancel-in-progress, group, env, NAME, SITE_PATH, mac, default (+16 more)

### Community 14 - "overview.dart"
Cohesion: 0.04
Nodes (44): agoAr, alerts, b, bill, billingDue, bills, connected, contracts (+36 more)

### Community 15 - "GeneratedPluginRegistrant.swift"
Cohesion: 0.05
Nodes (20): app_links, Cocoa, firebase_core, firebase_messaging, Flutter, FlutterMacOS, Foundation, AppDelegate (+12 more)

### Community 16 - "tool_screens.dart"
Cohesion: 0.06
Nodes (38): AlertsScreen, _AlertsScreenState, _all, BroadcastScreen, _BroadcastScreenState, build, _busy, children (+30 more)

### Community 17 - "State"
Cohesion: 0.07
Nodes (38): HubApp, _HubAppState, ActivityLogScreen, _ActivityLogState, Fold, _FoldState, BackupScreen, _BackupState (+30 more)

### Community 18 - "shop_tools_tab.dart"
Cohesion: 0.05
Nodes (37): build, busy, _byPlan, createState, current, _effective, embedded, features (+29 more)

### Community 19 - "tool_screens_4.dart"
Cohesion: 0.06
Nodes (32): HubShop, _act, _bubble, build, _busy, createState, _decide, DevicesScreen (+24 more)

### Community 20 - "steps"
Cohesion: 0.09
Nodes (33): job, pool, steps, job, pool, steps, job, pool (+25 more)

### Community 21 - "with"
Cohesion: 0.08
Nodes (32): runs-on, steps, mac, jobs, android, macos, web, windows (+24 more)

### Community 22 - "github_usage.dart"
Cohesion: 0.06
Nodes (29): 1, ActionsUsage, build, _busy, byOs, counted, createState, _err (+21 more)

### Community 23 - "tool_screens_5.dart"
Cohesion: 0.07
Nodes (28): build, _card, count, crashIsNew, CrashReportsScreen, _CrashReportsState, CrashRow, createState (+20 more)

### Community 24 - "widgets.dart"
Cohesion: 0.07
Nodes (27): blockedByReadOnly, build, child, color, _confirm, confirmDialog, d, danger (+19 more)

### Community 25 - "main.dart"
Cohesion: 0.07
Nodes (11): auth, build, createState, load, main, _previewShop, _previewShop2, _pv (+3 more)

### Community 26 - "handoff.dart"
Cohesion: 0.07
Nodes (29): arabicDigits, at, complete, copyWith, d, done, doneCount, handoffFromRows (+21 more)

### Community 27 - "insights.dart"
Cohesion: 0.07
Nodes (27): activeUsers, b, clamp, contractAlerts, contractDaysLeft, _d, _day, days (+19 more)

### Community 28 - "theme.dart"
Cohesion: 0.07
Nodes (27): apply, base, bg, border, card, card2, danger, dark (+19 more)

### Community 29 - "alerts.dart"
Cohesion: 0.07
Nodes (25): add, AlertLevel, alertsFor, billingAlerts, connected, _date, detail, HubAlert (+17 more)

### Community 30 - "shop_devices.dart"
Cohesion: 0.08
Nodes (23): build, busy, copyWith, deviceLabel, deviceLimitText, DeviceRules, devices, enabled (+15 more)

### Community 31 - "login_screen.dart"
Cohesion: 0.08
Nodes (21): auth, autofill, build, controller, createState, _email, _forgot, _go (+13 more)

### Community 32 - "return"
Cohesion: 0.10
Nodes (15): blob, name, saveTextFile, url, _permission, _supported, _token, webPushPermission (+7 more)

### Community 33 - "handoff_screen.dart"
Cohesion: 0.09
Nodes (20): HandoffFile, build, createState, _demo, _err, _f, HandoffScreen, _HandoffScreenState (+12 more)

### Community 34 - "hub_prefs.dart"
Cohesion: 0.08
Nodes (20): admin, autoLock, c, currency, dark, hubCurrencies, hubCurrencyName, HubPrefs (+12 more)

### Community 35 - "shop_devices_test.dart"
Cohesion: 0.11
Nodes (11): files, _fonts, icons, main, app, fonts, main, app (+3 more)

### Community 36 - "auto_lock.dart"
Cohesion: 0.10
Nodes (15): auth, AutoLock, _AutoLockState, build, child, createState, dispose, _err (+7 more)

### Community 37 - "push_screen.dart"
Cohesion: 0.10
Nodes (18): build, _busy, _connectShop, createState, _devices, _dir, _enable, hub (+10 more)

### Community 38 - "push_setup.dart"
Cohesion: 0.09
Nodes (20): bytes, connectNewShopPush, connectShopPush, contains, encode, hubPushUrl, isMissingShopFunction, m (+12 more)

### Community 39 - "security.dart"
Cohesion: 0.09
Nodes (17): askPin, bio, bioAvailable, c, checkPin, hashPin, hasPin, HubSecurity (+9 more)

### Community 40 - "StatelessWidget"
Cohesion: 0.10
Nodes (20): ActText, BackCircle, Dot, DRow, EndNote, HubTable, KpiGrid, LineTabs (+12 more)

### Community 41 - "FlutterWindow"
Cohesion: 0.11
Nodes (6): FlutterWindow::OnDestroy(), FlutterWindow, flutter_controller_, FlutterWindow::FlutterWindow(), project_, Win32Window::OnDestroy()

### Community 42 - "installer_io.dart"
Cohesion: 0.12
Nodes (12): dir, f, saveTextFile, writeAsString, android, client, dir, file (+4 more)

### Community 43 - "tools_section.dart"
Cohesion: 0.11
Nodes (17): build, CategoryPill, filled, hubGroupIcons, HubTool, hubToolGroups, icon, IconCapsule (+9 more)

### Community 44 - "shop_ui.dart"
Cohesion: 0.11
Nodes (16): build, cardTitle, enabled, HubSeg, keyPrefix, mutedText, onPressed, onTap (+8 more)

### Community 45 - "update_check.dart"
Cohesion: 0.12
Nodes (12): build, checkHubUpdate, hubPlatformKey, HubUpdate, _int, j, p, parseHubUpdate (+4 more)

### Community 46 - "dependencies"
Cohesion: 0.12
Nodes (17): dependencies, crypto, cupertino_icons, firebase_core, firebase_messaging, flutter, http, local_auth (+9 more)

### Community 47 - "activity_log_screen.dart"
Cohesion: 0.12
Nodes (14): activityText, build, _busy, createState, _filter, initState, _load, n (+6 more)

### Community 48 - "theme.dart"
Cohesion: 0.12
Nodes (11): _Badge, badges, build, fg, FloatingNav, iconSize, index, _item (+3 more)

### Community 49 - "screen_theme_row.dart"
Cohesion: 0.13
Nodes (12): build, _busy, createState, _err, initState, link, onDone, _pick (+4 more)

### Community 50 - "package:flutter_test/flutter_test.dart"
Cohesion: 0.12
Nodes (6): main, main, _app, main, _j, main

### Community 51 - "shell_overview_test.dart"
Cohesion: 0.12
Nodes (8): main, now, titles, main, now, lic, main, now

### Community 52 - "package:material_ui/material_ui.dart"
Cohesion: 0.16
Nodes (4): main, main, app, main

### Community 53 - "Win32Window"
Cohesion: 0.17
Nodes (7): FlutterWindow::OnCreate(), Win32Window::Destroy(), Win32Window::OnCreate(), Win32Window, child_content_, quit_on_close_, window_handle_

### Community 54 - "update_banner.dart"
Cohesion: 0.15
Nodes (10): build, _busy, createState, _error, initState, _install, _progress, _update (+2 more)

### Community 55 - "win32_window.cpp"
Cohesion: 0.18
Nodes (5): Win32Window::GetClientArea(), Win32Window::Show(), EnableNonClientDpiScaling, Scale(), Win32Window::Win32Window()

### Community 56 - "utils.cpp"
Cohesion: 0.18
Nodes (4): wWinMain(), CreateAndAttachConsole(), GetCommandLineArguments(), Utf8FromUtf16()

### Community 57 - "sections.dart"
Cohesion: 0.15
Nodes (11): advancedTools, HubPage, hubPages, icon, pageHome, pageMessages, pageSettings, pageShops (+3 more)

### Community 59 - "auth.dart"
Cohesion: 0.18
Nodes (8): applyRemember, db, HubAuth, isDeveloper, sendReset, session, signIn, signOut

### Community 60 - "price_lab.shops"
Cohesion: 0.29
Nodes (7): price_lab.members, price_lab.price_fetch_log, price_lab.price_snapshots, price_lab.shop_settings, price_lab.shops, price_lab.price_health(), public.hub_prices()

### Community 61 - "manifest.json"
Cohesion: 0.18
Nodes (10): background_color, description, display, icons, name, orientation, prefer_related_applications, short_name (+2 more)

### Community 62 - "push.dart"
Cohesion: 0.20
Nodes (6): enable, granted, HubPush, myDevices, refresh, supported

### Community 63 - "web_token_io.dart"
Cohesion: 0.20
Nodes (7): getToken, m, _options, s, webPushPermission, webPushSupported, webPushToken

### Community 64 - "flutter_launcher_icons"
Cohesion: 0.20
Nodes (10): flutter_launcher_icons, android, image_path, ios, macos, remove_alpha_ios, windows, generate (+2 more)

### Community 65 - "public.report_crashes"
Cohesion: 0.22
Nodes (5): public.push_devices, public.push_log, public.push_shop_keys, public.crash_reports, public.report_crashes()

### Community 68 - "SupabaseClient"
Cohesion: 0.22
Nodes (6): HandoffStore, MemoryHandoffStore, hub, load, save, SupabaseHandoffStore

### Community 69 - "public.shops"
Cohesion: 0.28
Nodes (5): public.audit_log, public.shops, public.shop_access, public.shop_gate(), public.shop_handoff

### Community 70 - "20261210090000_v004_hub_tools_2.sql"
Cohesion: 0.28
Nodes (7): private.can_write(), public.changelog, public.contracts, public.fx_rates, public.hub_settings, public.shop_backups, shop_backups_shop_idx

### Community 71 - "20261210055103_v003_hub_tools.sql"
Cohesion: 0.32
Nodes (6): payments_shop_idx, public.billing, public.message_templates, public.payments, public.shop_notes, shop_notes_shop_idx

### Community 72 - "hub_plans_a_test.dart"
Cohesion: 0.25
Nodes (5): app, home, main, phone, shop

### Community 73 - "shop_members_tab_test.dart"
Cohesion: 0.25
Nodes (4): app, main, open, shop

### Community 74 - "WindowClassRegistrar"
Cohesion: 0.25
Nodes (3): WindowClassRegistrar, class_registered_, instance_

### Community 75 - "ShopLink"
Cohesion: 0.29
Nodes (7): ShopLink, ShopLinkFeatures, ShopLinkHubPush, ShopLinkMembers, ShopLinkWhatsNew, ShopProtection, SupportDevices

### Community 76 - "pubspec.yaml"
Cohesion: 0.29
Nodes (6): description, environment, sdk, name, publish_to, version

### Community 77 - "flutter"
Cohesion: 0.29
Nodes (7): flutter, fonts, uses-material-design, asset, family, fonts, weight

### Community 78 - "auth.users"
Cohesion: 0.33
Nodes (4): private.is_developer(), public.developers, private.is_admin(), auth.users

### Community 79 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 81 - "config.dart"
Cohesion: 0.33
Nodes (5): hubPublishableKey, hubUrl, previewScreen, siteBase, sitePath

### Community 82 - "_SheetAction"
Cohesion: 0.33
Nodes (6): _Remove, _SaveRole, _SetActive, _SetBlock, _SetPassword, _SheetAction

### Community 84 - "dev_dependencies"
Cohesion: 0.40
Nodes (5): dev_dependencies, flutter_launcher_icons, flutter_lints, flutter_test, sdk

### Community 86 - "web"
Cohesion: 0.50
Nodes (4): web, background_color, generate, theme_color

### Community 87 - "steps"
Cohesion: 0.50
Nodes (3): steps, displayName, pwsh

### Community 89 - "Point"
Cohesion: 0.50
Nodes (3): Point, x, y

### Community 90 - "Size"
Cohesion: 0.50
Nodes (3): Size, height, width

## Knowledge Gaps
- **1299 isolated node(s):** `_activity`, `_back`, `_bill`, `_body`, `bottomPadding` (+1294 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1646 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **42 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `jobs` connect `with` to `derive_android_key.py`?**
  _High betweenness centrality (0.022) - this node is a cross-community bridge._
- **What connects `_activity`, `_back`, `_bill` to the rest of the system?**
  _1299 weakly-connected nodes found - possible missing edges._
- **Should `shop_screen.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.024096385542168676 - nodes in this community are weakly interconnected._
- **Why does `Win32Window` connect `Win32Window` to `.MessageHandler`, `Size`, `FlutterWindow`, `win32_window.cpp`, `Point`, `String?`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._
- **Should `tool_screens_3.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.027777777777777776 - nodes in this community are weakly interconnected._
- **Why does `WindowClassRegistrar` connect `WindowClassRegistrar` to `Win32Window`, `win32_window.cpp`?**
  _High betweenness centrality (0.010) - this node is a cross-community bridge._
- **Should `home_screen.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.028985507246376812 - nodes in this community are weakly interconnected._