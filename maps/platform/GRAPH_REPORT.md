# Graph Report - gold-hub  (2026-12-25)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2452 nodes · 3243 edges · 137 communities (88 shown, 49 thin omitted)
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
- alerts.dart
- tool_screens.dart
- shop_tools_tab.dart
- main.dart
- State
- tool_screens_4.dart
- steps
- with
- github_usage.dart
- widgets.dart
- tool_screens_5.dart
- mfa_screens.dart
- handoff.dart
- insights.dart
- login_screen.dart
- theme.dart
- shop_devices.dart
- hub_prefs.dart
- package:material_ui/material_ui.dart
- shop_devices_test.dart
- push_setup.dart
- handoff_screen.dart
- package:flutter_test/flutter_test.dart
- mfa_test.dart
- auto_lock.dart
- StatelessWidget
- push_screen.dart
- security.dart
- tools_section.dart
- mfa.dart
- web_token_io.dart
- shop_ui.dart
- activity_log_screen.dart
- dependencies
- theme.dart
- widgets.dart
- update_check.dart
- auth.users
- web_token_web.dart
- win32_window.cpp
- utils.cpp
- auth.dart
- public.shops
- Win32Window
- sections.dart
- public
- installer_io.dart
- manifest.json
- FlutterWindow
- push.dart
- .MessageHandler
- flutter_launcher_icons
- .MessageHandler
- generated_plugin_registrant.cc
- SupabaseClient
- price_lab.shops
- 20261210090000_v004_hub_tools_2.sql
- WindowClassRegistrar
- hub_plans_a_test.dart
- shop_members_tab_test.dart
- ShopLink
- pubspec.yaml
- flutter
- analysis_options.yaml
- config.dart
- return
- _SheetAction
- 20261210055103_v003_hub_tools.sql
- 20261231000000_v012_plans_and_reminders.sql
- dart:convert
- screen_theme_row_test.dart
- dev_dependencies
- installer_web.dart
- handoff_test.dart
- update_check_test.dart
- web
- ext_stub.sql
- steps
- Point
- Size
- MainActivity.kt
- _moreTab
- web_passkey_io.dart
- public.shop_access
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
- `public.shop_profiles` --references--> `public.shops`  [EXTRACTED]
  supabase/migrations/20261231000000_v012_plans_and_reminders.sql → supabase/migrations/20261205185947_v001_hub_base.sql
- `FlutterWindow` --inherits--> `Win32Window`  [EXTRACTED]
  windows/runner/flutter_window.h → windows/runner/win32_window.h

## Import Cycles
- None detected.

## Communities (137 total, 49 thin omitted)

### Community 0 - "shop_screen.dart"
Cohesion: 0.02
Nodes (96): _activity, _applyPackage, _back, _bill, _body, bottomPadding, build, _connect (+88 more)

### Community 1 - "plans.dart"
Cohesion: 0.03
Nodes (73): add, _add, addMonth, build, built, _busy, createState, currency (+65 more)

### Community 2 - "shop_link.dart"
Cohesion: 0.03
Nodes (72): activity, adminMinPasswordLength, appConfig, approveUser, authEvents, clearActivity, confirmEmail, connect (+64 more)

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

### Community 17 - "alerts.dart"
Cohesion: 0.05
Nodes (37): add, AlertLevel, alertsFor, billingAlerts, connected, _date, detail, HubAlert (+29 more)

### Community 18 - "tool_screens.dart"
Cohesion: 0.06
Nodes (38): AlertsScreen, _AlertsScreenState, _all, BroadcastScreen, _BroadcastScreenState, build, _busy, children (+30 more)

### Community 19 - "shop_tools_tab.dart"
Cohesion: 0.05
Nodes (37): build, busy, _byPlan, createState, current, _effective, embedded, features (+29 more)

### Community 20 - "main.dart"
Cohesion: 0.05
Nodes (17): _askCode, auth, _authSub, build, createState, dispose, HubApp, _HubAppState (+9 more)

### Community 21 - "State"
Cohesion: 0.08
Nodes (36): AutoLock, _AutoLockState, Fold, _FoldState, BackupScreen, _BackupState, ChangelogScreen, _ChangelogState (+28 more)

### Community 22 - "tool_screens_4.dart"
Cohesion: 0.06
Nodes (32): HubShop, _act, _bubble, build, _busy, createState, _decide, DevicesScreen (+24 more)

### Community 23 - "steps"
Cohesion: 0.09
Nodes (33): job, pool, steps, job, pool, steps, job, pool (+25 more)

### Community 24 - "with"
Cohesion: 0.08
Nodes (32): runs-on, steps, mac, jobs, android, macos, web, windows (+24 more)

### Community 25 - "github_usage.dart"
Cohesion: 0.06
Nodes (29): 1, ActionsUsage, build, _busy, byOs, counted, createState, _err (+21 more)

### Community 26 - "widgets.dart"
Cohesion: 0.07
Nodes (28): blockedByReadOnly, build, child, color, _confirm, confirmDialog, d, danger (+20 more)

### Community 27 - "tool_screens_5.dart"
Cohesion: 0.07
Nodes (28): build, _card, count, crashIsNew, CrashReportsScreen, _CrashReportsState, CrashRow, createState (+20 more)

### Community 28 - "mfa_screens.dart"
Cohesion: 0.07
Nodes (28): _add, build, _busy, button, cancel, children, _code, CodeCard (+20 more)

### Community 29 - "handoff.dart"
Cohesion: 0.07
Nodes (29): arabicDigits, at, complete, copyWith, d, done, doneCount, handoffFromRows (+21 more)

### Community 30 - "insights.dart"
Cohesion: 0.07
Nodes (27): activeUsers, b, clamp, contractAlerts, contractDaysLeft, _d, _day, days (+19 more)

### Community 31 - "login_screen.dart"
Cohesion: 0.07
Nodes (24): auth, autofill, build, _cancelCode, _code, controller, createState, _email (+16 more)

### Community 32 - "theme.dart"
Cohesion: 0.07
Nodes (27): apply, base, bg, border, card, card2, danger, dark (+19 more)

### Community 33 - "shop_devices.dart"
Cohesion: 0.08
Nodes (23): build, busy, copyWith, deviceLabel, deviceLimitText, DeviceRules, devices, enabled (+15 more)

### Community 34 - "hub_prefs.dart"
Cohesion: 0.08
Nodes (21): admin, autoLock, c, currency, dark, hubCurrencies, hubCurrencyName, HubPrefs (+13 more)

### Community 35 - "package:material_ui/material_ui.dart"
Cohesion: 0.11
Nodes (9): main, app, main, phone, plan, shop, main, app (+1 more)

### Community 36 - "shop_devices_test.dart"
Cohesion: 0.11
Nodes (11): files, _fonts, icons, main, app, fonts, main, app (+3 more)

### Community 37 - "push_setup.dart"
Cohesion: 0.09
Nodes (20): bytes, connectNewShopPush, connectShopPush, contains, encode, hubPushUrl, isMissingShopFunction, m (+12 more)

### Community 38 - "handoff_screen.dart"
Cohesion: 0.09
Nodes (20): HandoffFile, build, createState, _demo, _err, _f, HandoffScreen, _HandoffScreenState (+12 more)

### Community 39 - "package:flutter_test/flutter_test.dart"
Cohesion: 0.09
Nodes (10): main, now, titles, main, main, now, main, lic (+2 more)

### Community 40 - "mfa_test.dart"
Cohesion: 0.09
Nodes (15): auth, _b64, call, _exp, _factor, factors, _fonts, load (+7 more)

### Community 41 - "auto_lock.dart"
Cohesion: 0.09
Nodes (15): auth, build, child, _code, createState, dispose, _err, initState (+7 more)

### Community 42 - "StatelessWidget"
Cohesion: 0.09
Nodes (21): ShopDataCard, ShopPlanCard, ActText, BackCircle, Dot, DRow, EndNote, HubTable (+13 more)

### Community 43 - "push_screen.dart"
Cohesion: 0.10
Nodes (18): build, _busy, _connectShop, createState, _devices, _dir, _enable, hub (+10 more)

### Community 44 - "security.dart"
Cohesion: 0.09
Nodes (17): askPin, bio, bioAvailable, c, checkPin, hashPin, hasPin, HubSecurity (+9 more)

### Community 45 - "tools_section.dart"
Cohesion: 0.11
Nodes (17): build, CategoryPill, filled, hubGroupIcons, HubTool, hubToolGroups, icon, IconCapsule (+9 more)

### Community 46 - "mfa.dart"
Cohesion: 0.11
Nodes (14): auth, check, confirm, errorText, Mfa, needsCode, _passed, phones (+6 more)

### Community 47 - "web_token_io.dart"
Cohesion: 0.11
Nodes (11): dir, f, saveTextFile, writeAsString, getToken, m, _options, s (+3 more)

### Community 48 - "shop_ui.dart"
Cohesion: 0.11
Nodes (16): build, cardTitle, enabled, HubSeg, keyPrefix, mutedText, onPressed, onTap (+8 more)

### Community 49 - "activity_log_screen.dart"
Cohesion: 0.12
Nodes (16): ActivityLogScreen, _ActivityLogState, activityText, build, _busy, createState, _filter, initState (+8 more)

### Community 50 - "dependencies"
Cohesion: 0.11
Nodes (18): dependencies, crypto, cupertino_icons, firebase_core, firebase_messaging, flutter, http, local_auth (+10 more)

### Community 51 - "theme.dart"
Cohesion: 0.12
Nodes (11): _Badge, badges, build, fg, FloatingNav, iconSize, index, _item (+3 more)

### Community 52 - "widgets.dart"
Cohesion: 0.13
Nodes (11): build, _busy, createState, _error, initState, _install, _progress, _update (+3 more)

### Community 53 - "update_check.dart"
Cohesion: 0.13
Nodes (11): build, checkHubUpdate, hubPlatformKey, _int, j, p, parseHubUpdate, platform (+3 more)

### Community 54 - "auth.users"
Cohesion: 0.19
Nodes (9): private.is_developer(), public.audit_log, public.developers, private.is_admin(), private.is_admin(), private.is_developer(), private.second_code_ok(), auth.mfa_factors (+1 more)

### Community 55 - "web_token_web.dart"
Cohesion: 0.19
Nodes (10): _permission, _supported, _token, webPushPermission, webPushSupported, webPushToken, _auth, _kind (+2 more)

### Community 56 - "win32_window.cpp"
Cohesion: 0.18
Nodes (5): Win32Window::GetClientArea(), Win32Window::Show(), EnableNonClientDpiScaling, Scale(), Win32Window::Win32Window()

### Community 57 - "utils.cpp"
Cohesion: 0.18
Nodes (4): wWinMain(), CreateAndAttachConsole(), GetCommandLineArguments(), Utf8FromUtf16()

### Community 58 - "auth.dart"
Cohesion: 0.14
Nodes (11): applyRemember, db, enterCode, HubAuth, isDeveloper, mfa, _onlyDeveloper, sendReset (+3 more)

### Community 59 - "public.shops"
Cohesion: 0.19
Nodes (9): public.shops, public.billing, public.push_devices, public.push_log, public.push_shop_keys, public.crash_reports, public.report_crashes(), public.shop_handoff (+1 more)

### Community 60 - "Win32Window"
Cohesion: 0.19
Nodes (7): FlutterWindow::OnCreate(), Win32Window::Destroy(), Win32Window::OnCreate(), Win32Window, child_content_, quit_on_close_, window_handle_

### Community 61 - "sections.dart"
Cohesion: 0.15
Nodes (11): advancedTools, HubPage, hubPages, icon, pageHome, pageMessages, pageSettings, pageShops (+3 more)

### Community 62 - "public"
Cohesion: 0.23
Nodes (5): private.admin_connect_hub_push(), public.admin_connect_hub_push(), public.hub_prices(), private.send_subscription_reminders(), vault.decrypted_secrets

### Community 63 - "installer_io.dart"
Cohesion: 0.18
Nodes (8): android, client, dir, file, installHubUpdate, path, url, windows

### Community 65 - "manifest.json"
Cohesion: 0.18
Nodes (10): background_color, description, display, icons, name, orientation, prefer_related_applications, short_name (+2 more)

### Community 66 - "FlutterWindow"
Cohesion: 0.20
Nodes (5): FlutterWindow::OnDestroy(), FlutterWindow, flutter_controller_, project_, Win32Window::OnDestroy()

### Community 67 - "push.dart"
Cohesion: 0.20
Nodes (6): enable, granted, HubPush, myDevices, refresh, supported

### Community 69 - "flutter_launcher_icons"
Cohesion: 0.20
Nodes (10): flutter_launcher_icons, android, image_path, ios, macos, remove_alpha_ios, windows, generate (+2 more)

### Community 72 - "SupabaseClient"
Cohesion: 0.22
Nodes (6): HandoffStore, MemoryHandoffStore, hub, load, save, SupabaseHandoffStore

### Community 73 - "price_lab.shops"
Cohesion: 0.36
Nodes (6): price_lab.members, price_lab.price_fetch_log, price_lab.price_snapshots, price_lab.shop_settings, price_lab.shops, price_lab.price_health()

### Community 74 - "20261210090000_v004_hub_tools_2.sql"
Cohesion: 0.28
Nodes (7): private.can_write(), public.changelog, public.contracts, public.fx_rates, public.hub_settings, public.shop_backups, shop_backups_shop_idx

### Community 75 - "WindowClassRegistrar"
Cohesion: 0.22
Nodes (3): WindowClassRegistrar, class_registered_, instance_

### Community 76 - "hub_plans_a_test.dart"
Cohesion: 0.25
Nodes (5): app, home, main, phone, shop

### Community 77 - "shop_members_tab_test.dart"
Cohesion: 0.25
Nodes (4): app, main, open, shop

### Community 78 - "ShopLink"
Cohesion: 0.29
Nodes (7): ShopLink, ShopLinkFeatures, ShopLinkHubPush, ShopLinkMembers, ShopLinkWhatsNew, ShopProtection, SupportDevices

### Community 79 - "pubspec.yaml"
Cohesion: 0.29
Nodes (6): description, environment, sdk, name, publish_to, version

### Community 80 - "flutter"
Cohesion: 0.29
Nodes (7): flutter, fonts, uses-material-design, asset, family, fonts, weight

### Community 81 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 82 - "config.dart"
Cohesion: 0.33
Nodes (5): hubPublishableKey, hubUrl, previewScreen, siteBase, sitePath

### Community 83 - "return"
Cohesion: 0.33
Nodes (4): blob, name, saveTextFile, url

### Community 84 - "_SheetAction"
Cohesion: 0.33
Nodes (6): _Remove, _SaveRole, _SetActive, _SetBlock, _SetPassword, _SheetAction

### Community 85 - "20261210055103_v003_hub_tools.sql"
Cohesion: 0.47
Nodes (5): payments_shop_idx, public.message_templates, public.payments, public.shop_notes, shop_notes_shop_idx

### Community 86 - "20261231000000_v012_plans_and_reminders.sql"
Cohesion: 0.47
Nodes (4): public.plans, public.shop_plans, public.shop_profiles, shop_plans_plan_idx

### Community 89 - "dev_dependencies"
Cohesion: 0.40
Nodes (5): dev_dependencies, flutter_launcher_icons, flutter_lints, flutter_test, sdk

### Community 93 - "web"
Cohesion: 0.50
Nodes (4): web, background_color, generate, theme_color

### Community 95 - "steps"
Cohesion: 0.50
Nodes (3): steps, displayName, pwsh

### Community 97 - "Point"
Cohesion: 0.50
Nodes (3): Point, x, y

### Community 98 - "Size"
Cohesion: 0.50
Nodes (3): Size, height, width

## Knowledge Gaps
- **1462 isolated node(s):** `_activity`, `_applyPackage`, `_back`, `_bill`, `_body` (+1457 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1826 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **49 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `jobs` connect `with` to `derive_android_key.py`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **What connects `_activity`, `_applyPackage`, `_back` to the rest of the system?**
  _1462 weakly-connected nodes found - possible missing edges._
- **Should `shop_screen.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.019801980198019802 - nodes in this community are weakly interconnected._
- **Why does `Win32Window` connect `Win32Window` to `String?`, `Point`, `FlutterWindow`, `Size`, `.MessageHandler`, `win32_window.cpp`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._
- **Should `plans.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.02531645569620253 - nodes in this community are weakly interconnected._
- **Why does `FlutterWindow` connect `FlutterWindow` to `String?`, `Win32Window`, `.MessageHandler`?**
  _High betweenness centrality (0.012) - this node is a cross-community bridge._
- **Should `shop_link.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.02702702702702703 - nodes in this community are weakly interconnected._