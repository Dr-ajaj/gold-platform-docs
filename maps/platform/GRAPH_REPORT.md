# Graph Report - gold-hub  (2026-12-25)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2472 nodes · 3274 edges · 141 communities (91 shown, 50 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 18 edges (avg confidence: 0.83)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- shop_screen.dart
- plans.dart
- shop_link.dart
- tool_screens_3.dart
- home_screen.dart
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
- main.dart
- tool_screens_4.dart
- steps
- with
- github_usage.dart
- widgets.dart
- tool_screens_5.dart
- mfa_screens.dart
- handoff.dart
- insights.dart
- theme.dart
- shop_devices_test.dart
- login_screen.dart
- alerts.dart
- shop_devices.dart
- hub_prefs.dart
- auto_lock.dart
- push_setup.dart
- handoff_screen.dart
- mfa_test.dart
- StatelessWidget
- push_screen.dart
- package:material_ui/material_ui.dart
- security.dart
- tools_section.dart
- mfa.dart
- shop_ui.dart
- List
- dependencies
- theme.dart
- plans_test.dart
- widgets.dart
- update_check.dart
- screen_theme_row.dart
- shell_overview_test.dart
- package:flutter_test/flutter_test.dart
- auth.users
- web_token_web.dart
- win32_window.cpp
- utils.cpp
- auth.dart
- public.shops
- Win32Window
- public
- sections.dart
- installer_io.dart
- manifest.json
- FlutterWindow
- push.dart
- web_token_io.dart
- .MessageHandler
- flutter_launcher_icons
- .MessageHandler
- generated_plugin_registrant.cc
- SupabaseClient
- price_lab.shops
- public.report_crashes
- 20261210090000_v004_hub_tools_2.sql
- WindowClassRegistrar
- public.t_ok
- dart:io
- ShopLink
- pubspec.yaml
- flutter
- analysis_options.yaml
- config.dart
- return
- _SheetAction
- 20261210055103_v003_hub_tools.sql
- dart:convert
- screen_theme_row_test.dart
- dev_dependencies
- ext_stub.sql
- installer_web.dart
- web
- steps
- Point
- Size
- MainActivity.kt
- _moreTab
- web_passkey_io.dart
- _LinePainter
- HomeScreen
- PlanEditScreen
- PlansScreen
- RestoreSheet
- ShopBackupsTab
- ShopDevTab
- ShopNotesTab
- _MemberSheet
- ShopMembersTab
- ShopScreen
- screen_themes.dart
- _StaffLimitSheet
- WeeklyReportScreen
- ShopWhatsNewPanel
- WhatsNewScreen
- WnAddSheet

## God Nodes (most connected - your core abstractions)
1. `Win32Window` - 27 edges
2. `dependencies` - 17 edges
3. `public.shops` - 15 edges
4. `with` - 15 edges
5. `FlutterWindow` - 12 edges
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
- `public.contracts` --references--> `public.shops`  [EXTRACTED]
  supabase/migrations/20261210090000_v004_hub_tools_2.sql → supabase/migrations/20261205185947_v001_hub_base.sql
- `public.push_shop_keys` --references--> `public.shops`  [EXTRACTED]
  supabase/migrations/20261211210743_v006_push.sql → supabase/migrations/20261205185947_v001_hub_base.sql
- `FlutterWindow` --inherits--> `Win32Window`  [EXTRACTED]
  windows/runner/flutter_window.h → windows/runner/win32_window.h

## Import Cycles
- None detected.

## Communities (141 total, 50 thin omitted)

### Community 0 - "shop_screen.dart"
Cohesion: 0.02
Nodes (96): _activity, _applyPackage, _back, _bill, _body, bottomPadding, build, _connect (+88 more)

### Community 1 - "plans.dart"
Cohesion: 0.03
Nodes (73): add, _add, addMonth, build, built, _busy, createState, currency (+65 more)

### Community 2 - "shop_link.dart"
Cohesion: 0.03
Nodes (73): activity, adminMinPasswordLength, appConfig, approveUser, authEvents, clearActivity, confirmEmail, connect (+65 more)

### Community 3 - "tool_screens_3.dart"
Cohesion: 0.03
Nodes (67): activity, _add, _app, _audit, autoBackup, _bar, _bars, _bioOk (+59 more)

### Community 4 - "home_screen.dart"
Cohesion: 0.03
Nodes (58): _actionAr, _alertColor, _attention, _audit, build, createState, _devicesAr, _ends (+50 more)

### Community 5 - "restore.dart"
Cohesion: 0.03
Nodes (60): actionLabel, after, _all, applySnapshot, applyUndo, at, _bump, canRedo (+52 more)

### Community 6 - "whats_new.dart"
Cohesion: 0.03
Nodes (61): add, _add, allOn, audience, _badSec, _body, build, _busy (+53 more)

### Community 7 - "members_tab.dart"
Cohesion: 0.04
Nodes (54): active, _add, _addCard, _adding, _addRole, _approve, _ask, _avatar (+46 more)

### Community 8 - "with"
Cohesion: 0.05
Nodes (55): env, if, needs, runs-on, steps, ANDROID_KEY_SEED, BUILD, SITE_TOKEN (+47 more)

### Community 9 - "extra_tabs.dart"
Cohesion: 0.04
Nodes (53): _add, _audit, build, _c, _copy, createState, d, _data (+45 more)

### Community 10 - "fetch-prices/index.ts"
Cohesion: 0.06
Nodes (39): cronSecret(), Kind, sql, CORS, cronSecret(), fetchFx(), get(), jumped() (+31 more)

### Community 11 - "preview_data.dart"
Cohesion: 0.04
Nodes (46): a, ago, _ago, at, dd, demo, ev, members (+38 more)

### Community 12 - "ui.dart"
Cohesion: 0.04
Nodes (44): build, _cell, child, children, color, cols, createState, d (+36 more)

### Community 13 - "tool_screens_2.dart"
Cohesion: 0.05
Nodes (47): action, _add, _addPayment, amount, askForm, auditActionAr, auditCsv, AuditScreen (+39 more)

### Community 14 - "derive_android_key.py"
Cohesion: 0.05
Nodes (24): concurrency, cancel-in-progress, group, env, NAME, SITE_PATH, mac, default (+16 more)

### Community 15 - "overview.dart"
Cohesion: 0.04
Nodes (44): agoAr, alerts, b, bill, billingDue, bills, connected, contracts (+36 more)

### Community 16 - "GeneratedPluginRegistrant.swift"
Cohesion: 0.05
Nodes (20): app_links, Cocoa, firebase_core, firebase_messaging, Flutter, FlutterMacOS, Foundation, AppDelegate (+12 more)

### Community 17 - "tool_screens.dart"
Cohesion: 0.06
Nodes (38): AlertsScreen, _AlertsScreenState, _all, BroadcastScreen, _BroadcastScreenState, build, _busy, children (+30 more)

### Community 18 - "State"
Cohesion: 0.08
Nodes (36): HubApp, _HubAppState, Fold, _FoldState, BackupScreen, _BackupState, ChangelogScreen, _ChangelogState (+28 more)

### Community 19 - "shop_tools_tab.dart"
Cohesion: 0.05
Nodes (35): build, busy, _byPlan, createState, current, _effective, embedded, features (+27 more)

### Community 20 - "main.dart"
Cohesion: 0.06
Nodes (15): _askCode, auth, _authSub, build, createState, dispose, initState, load (+7 more)

### Community 21 - "tool_screens_4.dart"
Cohesion: 0.06
Nodes (32): HubShop, _act, _bubble, build, _busy, createState, _decide, DevicesScreen (+24 more)

### Community 22 - "steps"
Cohesion: 0.09
Nodes (33): job, pool, steps, job, pool, steps, job, pool (+25 more)

### Community 23 - "with"
Cohesion: 0.08
Nodes (32): runs-on, steps, mac, jobs, android, macos, web, windows (+24 more)

### Community 24 - "github_usage.dart"
Cohesion: 0.06
Nodes (29): 1, ActionsUsage, build, _busy, byOs, counted, createState, _err (+21 more)

### Community 25 - "widgets.dart"
Cohesion: 0.07
Nodes (28): blockedByReadOnly, build, child, color, _confirm, confirmDialog, d, danger (+20 more)

### Community 26 - "tool_screens_5.dart"
Cohesion: 0.07
Nodes (28): build, _card, count, crashIsNew, CrashReportsScreen, _CrashReportsState, CrashRow, createState (+20 more)

### Community 27 - "mfa_screens.dart"
Cohesion: 0.07
Nodes (28): _add, build, _busy, button, cancel, children, _code, CodeCard (+20 more)

### Community 28 - "handoff.dart"
Cohesion: 0.07
Nodes (29): arabicDigits, at, complete, copyWith, d, done, doneCount, handoffFromRows (+21 more)

### Community 29 - "insights.dart"
Cohesion: 0.07
Nodes (27): activeUsers, b, clamp, contractAlerts, contractDaysLeft, _d, _day, days (+19 more)

### Community 30 - "theme.dart"
Cohesion: 0.07
Nodes (27): apply, base, bg, border, card, card2, danger, dark (+19 more)

### Community 31 - "shop_devices_test.dart"
Cohesion: 0.10
Nodes (13): files, _fonts, icons, main, app, fonts, main, app (+5 more)

### Community 32 - "login_screen.dart"
Cohesion: 0.07
Nodes (24): auth, autofill, build, _cancelCode, _code, controller, createState, _email (+16 more)

### Community 33 - "alerts.dart"
Cohesion: 0.07
Nodes (26): add, AlertLevel, alertsFor, billingAlerts, connected, _date, detail, HubAlert (+18 more)

### Community 34 - "shop_devices.dart"
Cohesion: 0.08
Nodes (23): build, busy, copyWith, deviceLabel, deviceLimitText, DeviceRules, devices, enabled (+15 more)

### Community 35 - "hub_prefs.dart"
Cohesion: 0.08
Nodes (21): admin, autoLock, c, currency, dark, hubCurrencies, hubCurrencyName, HubPrefs (+13 more)

### Community 36 - "auto_lock.dart"
Cohesion: 0.09
Nodes (17): auth, AutoLock, _AutoLockState, build, child, _code, createState, dispose (+9 more)

### Community 37 - "push_setup.dart"
Cohesion: 0.09
Nodes (20): bytes, connectNewShopPush, connectShopPush, contains, encode, hubPushUrl, isMissingShopFunction, m (+12 more)

### Community 38 - "handoff_screen.dart"
Cohesion: 0.09
Nodes (20): HandoffFile, build, createState, _demo, _err, _f, HandoffScreen, _HandoffScreenState (+12 more)

### Community 39 - "mfa_test.dart"
Cohesion: 0.09
Nodes (15): auth, _b64, call, _exp, _factor, factors, _fonts, load (+7 more)

### Community 40 - "StatelessWidget"
Cohesion: 0.09
Nodes (21): ShopDataCard, ShopPlanCard, ActText, BackCircle, Dot, DRow, EndNote, HubTable (+13 more)

### Community 41 - "push_screen.dart"
Cohesion: 0.10
Nodes (18): build, _busy, _connectShop, createState, _devices, _dir, _enable, hub (+10 more)

### Community 42 - "package:material_ui/material_ui.dart"
Cohesion: 0.12
Nodes (8): main, main, app, main, open, shop, app, main

### Community 43 - "security.dart"
Cohesion: 0.10
Nodes (17): askPin, bio, bioAvailable, c, checkPin, hashPin, hasPin, HubSecurity (+9 more)

### Community 44 - "tools_section.dart"
Cohesion: 0.11
Nodes (17): build, CategoryPill, filled, hubGroupIcons, HubTool, hubToolGroups, icon, IconCapsule (+9 more)

### Community 45 - "mfa.dart"
Cohesion: 0.11
Nodes (14): auth, check, confirm, errorText, Mfa, needsCode, _passed, phones (+6 more)

### Community 46 - "shop_ui.dart"
Cohesion: 0.11
Nodes (16): build, cardTitle, enabled, HubSeg, keyPrefix, mutedText, onPressed, onTap (+8 more)

### Community 47 - "List"
Cohesion: 0.12
Nodes (16): ActivityLogScreen, _ActivityLogState, activityText, build, _busy, createState, _filter, initState (+8 more)

### Community 48 - "dependencies"
Cohesion: 0.11
Nodes (18): dependencies, crypto, cupertino_icons, firebase_core, firebase_messaging, flutter, http, local_auth (+10 more)

### Community 49 - "theme.dart"
Cohesion: 0.12
Nodes (11): _Badge, badges, build, fg, FloatingNav, iconSize, index, _item (+3 more)

### Community 50 - "plans_test.dart"
Cohesion: 0.12
Nodes (10): app, home, main, phone, shop, app, main, phone (+2 more)

### Community 51 - "widgets.dart"
Cohesion: 0.13
Nodes (11): build, _busy, createState, _error, initState, _install, _progress, _update (+3 more)

### Community 52 - "update_check.dart"
Cohesion: 0.12
Nodes (12): build, checkHubUpdate, hubPlatformKey, _int, j, p, parseHubUpdate, platform (+4 more)

### Community 53 - "screen_theme_row.dart"
Cohesion: 0.13
Nodes (12): build, _busy, createState, _err, initState, link, onDone, _pick (+4 more)

### Community 54 - "shell_overview_test.dart"
Cohesion: 0.12
Nodes (8): main, now, titles, main, now, lic, main, now

### Community 55 - "package:flutter_test/flutter_test.dart"
Cohesion: 0.13
Nodes (6): main, main, now, main, _j, main

### Community 56 - "auth.users"
Cohesion: 0.19
Nodes (9): private.is_developer(), public.audit_log, public.developers, private.is_admin(), private.is_admin(), private.is_developer(), private.second_code_ok(), auth.mfa_factors (+1 more)

### Community 57 - "web_token_web.dart"
Cohesion: 0.19
Nodes (10): _permission, _supported, _token, webPushPermission, webPushSupported, webPushToken, _auth, _kind (+2 more)

### Community 58 - "win32_window.cpp"
Cohesion: 0.18
Nodes (5): Win32Window::GetClientArea(), Win32Window::Show(), EnableNonClientDpiScaling, Scale(), Win32Window::Win32Window()

### Community 59 - "utils.cpp"
Cohesion: 0.18
Nodes (4): wWinMain(), CreateAndAttachConsole(), GetCommandLineArguments(), Utf8FromUtf16()

### Community 60 - "auth.dart"
Cohesion: 0.14
Nodes (11): applyRemember, db, enterCode, HubAuth, isDeveloper, mfa, _onlyDeveloper, sendReset (+3 more)

### Community 61 - "public.shops"
Cohesion: 0.21
Nodes (10): public.shops, public.shop_access, public.shop_gate(), public.billing, public.shop_handoff, private.subscription_reminders(), public.plans, public.shop_plans (+2 more)

### Community 62 - "Win32Window"
Cohesion: 0.19
Nodes (7): FlutterWindow::OnCreate(), Win32Window::Destroy(), Win32Window::OnCreate(), Win32Window, child_content_, quit_on_close_, window_handle_

### Community 63 - "public"
Cohesion: 0.23
Nodes (5): private.admin_connect_hub_push(), public.admin_connect_hub_push(), public.hub_prices(), private.send_subscription_reminders(), private.cleanup_old()

### Community 64 - "sections.dart"
Cohesion: 0.15
Nodes (11): advancedTools, HubPage, hubPages, icon, pageHome, pageMessages, pageSettings, pageShops (+3 more)

### Community 65 - "installer_io.dart"
Cohesion: 0.17
Nodes (8): android, client, dir, file, installHubUpdate, path, url, windows

### Community 67 - "manifest.json"
Cohesion: 0.18
Nodes (10): background_color, description, display, icons, name, orientation, prefer_related_applications, short_name (+2 more)

### Community 68 - "FlutterWindow"
Cohesion: 0.20
Nodes (5): FlutterWindow::OnDestroy(), FlutterWindow, flutter_controller_, project_, Win32Window::OnDestroy()

### Community 69 - "push.dart"
Cohesion: 0.20
Nodes (6): enable, granted, HubPush, myDevices, refresh, supported

### Community 70 - "web_token_io.dart"
Cohesion: 0.20
Nodes (7): getToken, m, _options, s, webPushPermission, webPushSupported, webPushToken

### Community 72 - "flutter_launcher_icons"
Cohesion: 0.20
Nodes (10): flutter_launcher_icons, android, image_path, ios, macos, remove_alpha_ios, windows, generate (+2 more)

### Community 75 - "SupabaseClient"
Cohesion: 0.22
Nodes (6): HandoffStore, MemoryHandoffStore, hub, load, save, SupabaseHandoffStore

### Community 76 - "price_lab.shops"
Cohesion: 0.36
Nodes (6): price_lab.members, price_lab.price_fetch_log, price_lab.price_snapshots, price_lab.shop_settings, price_lab.shops, price_lab.price_health()

### Community 77 - "public.report_crashes"
Cohesion: 0.25
Nodes (5): public.push_devices, public.push_log, public.push_shop_keys, public.crash_reports, public.report_crashes()

### Community 78 - "20261210090000_v004_hub_tools_2.sql"
Cohesion: 0.28
Nodes (7): private.can_write(), public.changelog, public.contracts, public.fx_rates, public.hub_settings, public.shop_backups, shop_backups_shop_idx

### Community 79 - "WindowClassRegistrar"
Cohesion: 0.22
Nodes (3): WindowClassRegistrar, class_registered_, instance_

### Community 81 - "dart:io"
Cohesion: 0.25
Nodes (4): dir, f, saveTextFile, writeAsString

### Community 82 - "ShopLink"
Cohesion: 0.29
Nodes (7): ShopLink, ShopLinkFeatures, ShopLinkHubPush, ShopLinkMembers, ShopLinkWhatsNew, ShopProtection, SupportDevices

### Community 83 - "pubspec.yaml"
Cohesion: 0.29
Nodes (6): description, environment, sdk, name, publish_to, version

### Community 84 - "flutter"
Cohesion: 0.29
Nodes (7): flutter, fonts, uses-material-design, asset, family, fonts, weight

### Community 85 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 86 - "config.dart"
Cohesion: 0.33
Nodes (5): hubPublishableKey, hubUrl, previewScreen, siteBase, sitePath

### Community 87 - "return"
Cohesion: 0.33
Nodes (4): blob, name, saveTextFile, url

### Community 88 - "_SheetAction"
Cohesion: 0.33
Nodes (6): _Remove, _SaveRole, _SetActive, _SetBlock, _SetPassword, _SheetAction

### Community 89 - "20261210055103_v003_hub_tools.sql"
Cohesion: 0.47
Nodes (5): payments_shop_idx, public.message_templates, public.payments, public.shop_notes, shop_notes_shop_idx

### Community 92 - "dev_dependencies"
Cohesion: 0.40
Nodes (5): dev_dependencies, flutter_launcher_icons, flutter_lints, flutter_test, sdk

### Community 93 - "ext_stub.sql"
Cohesion: 0.50
Nodes (3): cron.job, cron.schedule(), vault.decrypted_secrets

### Community 95 - "web"
Cohesion: 0.50
Nodes (4): web, background_color, generate, theme_color

### Community 96 - "steps"
Cohesion: 0.50
Nodes (3): steps, displayName, pwsh

### Community 98 - "Point"
Cohesion: 0.50
Nodes (3): Point, x, y

### Community 99 - "Size"
Cohesion: 0.50
Nodes (3): Size, height, width

## Knowledge Gaps
- **1467 isolated node(s):** `_activity`, `_applyPackage`, `_back`, `_bill`, `_body` (+1462 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1841 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **50 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `jobs` connect `with` to `derive_android_key.py`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
- **What connects `_activity`, `_applyPackage`, `_back` to the rest of the system?**
  _1467 weakly-connected nodes found - possible missing edges._
- **Should `shop_screen.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.019801980198019802 - nodes in this community are weakly interconnected._
- **Why does `Win32Window` connect `Win32Window` to `String?`, `Point`, `FlutterWindow`, `Size`, `.MessageHandler`, `win32_window.cpp`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._
- **Should `plans.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.02531645569620253 - nodes in this community are weakly interconnected._
- **Why does `FlutterWindow` connect `FlutterWindow` to `String?`, `Win32Window`, `.MessageHandler`?**
  _High betweenness centrality (0.012) - this node is a cross-community bridge._
- **Should `shop_link.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.02666666666666667 - nodes in this community are weakly interconnected._