# Graph Report - gold-hub  (2026-12-26)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2613 nodes · 3473 edges · 146 communities (93 shown, 53 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 18 edges (avg confidence: 0.83)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- shop_screen.dart
- plans.dart
- tool_screens_3.dart
- shop_link.dart
- home_screen.dart
- restore.dart
- whats_new.dart
- members_tab.dart
- with
- extra_tabs.dart
- fetch-prices/index.ts
- ui.dart
- preview_data.dart
- tool_screens_2.dart
- derive_android_key.py
- GeneratedPluginRegistrant.swift
- overview.dart
- shop_tools_tab.dart
- tool_screens.dart
- State
- shop_devices_test.dart
- main.dart
- tool_screens_4.dart
- steps
- with
- github_usage.dart
- handoff.dart
- plans_test.dart
- widgets.dart
- tool_screens_5.dart
- handoff_screen.dart
- mfa_screens.dart
- package:flutter_test/flutter_test.dart
- insights.dart
- theme.dart
- handoff_checks.dart
- login_screen.dart
- alerts.dart
- shop_devices.dart
- hub_prefs.dart
- auto_lock.dart
- tool_limits.dart
- win32_window.cpp
- push_setup.dart
- mfa_test.dart
- StatelessWidget
- push_screen.dart
- security.dart
- FlutterWindow
- public.shops
- installer_io.dart
- tools_section.dart
- mfa.dart
- shop_ui.dart
- List
- dependencies
- widgets.dart
- update_check.dart
- theme.dart
- shop_link.dart
- saudi_section_preview_test.dart
- auth.users
- web_token_web.dart
- utils.cpp
- auth.dart
- Win32Window
- public
- sections.dart
- package:material_ui/material_ui.dart
- price_lab.shops
- public.report_crashes
- manifest.json
- generated_plugin_registrant.cc
- push.dart
- web_token_io.dart
- flutter_launcher_icons
- .MessageHandler
- public.t_ok
- 20261210090000_v004_hub_tools_2.sql
- ShopLink
- handoff_screen_test.dart
- pubspec.yaml
- flutter
- private.send_subscription_reminders
- analysis_options.yaml
- SupabaseClient
- config.dart
- return
- _SheetAction
- dart:convert
- dev_dependencies
- tags
- installer_web.dart
- web
- steps
- Point
- Size
- MainActivity.kt
- HandoffStore
- _moreTab
- web_passkey_io.dart
- public.shop_access
- v017_contracts_test.sql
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
- ShopWhatsNewPanel
- WhatsNewScreen
- WnAddSheet
- flutter

## God Nodes (most connected - your core abstractions)
1. `Win32Window` - 27 edges
2. `dependencies` - 18 edges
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
- `_Fake` --implements--> `HandoffChecker`  [EXTRACTED]
  test/handoff_screen_test.dart → lib/src/handoff_checks.dart
- `public.push_shop_keys` --references--> `public.shops`  [EXTRACTED]
  supabase/migrations/20261211210743_v006_push.sql → supabase/migrations/20261205185947_v001_hub_base.sql
- `FlutterWindow` --inherits--> `Win32Window`  [EXTRACTED]
  windows/runner/flutter_window.h → windows/runner/win32_window.h

## Import Cycles
- None detected.

## Communities (146 total, 53 thin omitted)

### Community 0 - "shop_screen.dart"
Cohesion: 0.02
Nodes (99): _activity, _applyPackage, _back, _bill, _body, bottomPadding, build, _connect (+91 more)

### Community 1 - "plans.dart"
Cohesion: 0.02
Nodes (82): add, _add, addMonth, always, build, built, _busy, createState (+74 more)

### Community 2 - "tool_screens_3.dart"
Cohesion: 0.02
Nodes (78): a, activity, _add, _app, _attach, _audit, autoBackup, _bar (+70 more)

### Community 3 - "shop_link.dart"
Cohesion: 0.03
Nodes (74): activity, adminMinPasswordLength, appConfig, approveUser, authEvents, clearActivity, confirmEmail, connect (+66 more)

### Community 4 - "home_screen.dart"
Cohesion: 0.03
Nodes (61): _actionAr, _alertColor, _attention, _audit, build, _country, _countryBar, createState (+53 more)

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

### Community 11 - "ui.dart"
Cohesion: 0.04
Nodes (47): build, _cell, child, children, color, cols, createState, d (+39 more)

### Community 12 - "preview_data.dart"
Cohesion: 0.04
Nodes (46): a, ago, _ago, at, dd, demo, ev, members (+38 more)

### Community 13 - "tool_screens_2.dart"
Cohesion: 0.05
Nodes (47): action, _add, _addPayment, amount, askForm, auditActionAr, auditCsv, AuditScreen (+39 more)

### Community 14 - "derive_android_key.py"
Cohesion: 0.05
Nodes (24): concurrency, cancel-in-progress, group, env, NAME, SITE_PATH, mac, default (+16 more)

### Community 15 - "GeneratedPluginRegistrant.swift"
Cohesion: 0.05
Nodes (21): app_links, Cocoa, file_selector_macos, firebase_core, firebase_messaging, Flutter, FlutterMacOS, Foundation (+13 more)

### Community 16 - "overview.dart"
Cohesion: 0.04
Nodes (44): agoAr, alerts, b, bill, billingDue, bills, connected, contracts (+36 more)

### Community 17 - "shop_tools_tab.dart"
Cohesion: 0.05
Nodes (41): build, busy, _byPlan, country, createState, current, _effective, embedded (+33 more)

### Community 18 - "tool_screens.dart"
Cohesion: 0.06
Nodes (38): AlertsScreen, _AlertsScreenState, _all, BroadcastScreen, _BroadcastScreenState, build, _busy, children (+30 more)

### Community 19 - "State"
Cohesion: 0.08
Nodes (36): HubApp, _HubAppState, BackupScreen, _BackupState, ChangelogScreen, _ChangelogState, CompareScreen, _CompareState (+28 more)

### Community 20 - "shop_devices_test.dart"
Cohesion: 0.08
Nodes (19): files, _fonts, icons, main, main, now, main, out (+11 more)

### Community 21 - "main.dart"
Cohesion: 0.06
Nodes (15): _askCode, auth, _authSub, build, createState, dispose, initState, load (+7 more)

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

### Community 26 - "handoff.dart"
Cohesion: 0.06
Nodes (31): arabicDigits, at, auto, complete, copyWith, d, done, doneCount (+23 more)

### Community 27 - "plans_test.dart"
Cohesion: 0.08
Nodes (17): app, home, main, phone, shop, main, open, app (+9 more)

### Community 28 - "widgets.dart"
Cohesion: 0.07
Nodes (28): blockedByReadOnly, build, child, color, _confirm, confirmDialog, d, danger (+20 more)

### Community 29 - "tool_screens_5.dart"
Cohesion: 0.07
Nodes (28): build, _card, count, crashIsNew, CrashReportsScreen, _CrashReportsState, CrashRow, createState (+20 more)

### Community 30 - "handoff_screen.dart"
Cohesion: 0.07
Nodes (27): HandoffFile, build, _check, checker, _checking, _checks, createState, _demo (+19 more)

### Community 31 - "mfa_screens.dart"
Cohesion: 0.07
Nodes (28): _add, build, _busy, button, cancel, children, _code, CodeCard (+20 more)

### Community 32 - "package:flutter_test/flutter_test.dart"
Cohesion: 0.07
Nodes (13): main, now, titles, main, main, main, now, main (+5 more)

### Community 33 - "insights.dart"
Cohesion: 0.07
Nodes (27): activeUsers, b, clamp, contractAlerts, contractDaysLeft, _d, _day, days (+19 more)

### Community 34 - "theme.dart"
Cohesion: 0.07
Nodes (27): apply, base, bg, border, card, card2, danger, dark (+19 more)

### Community 35 - "handoff_checks.dart"
Cohesion: 0.07
Nodes (24): _any, check, CheckResult, codes, detail, done, evaluateHandoff, handoffActions (+16 more)

### Community 36 - "login_screen.dart"
Cohesion: 0.07
Nodes (24): auth, autofill, build, _cancelCode, _code, controller, createState, _email (+16 more)

### Community 37 - "alerts.dart"
Cohesion: 0.07
Nodes (26): add, AlertLevel, alertsFor, billingAlerts, connected, _date, detail, HubAlert (+18 more)

### Community 38 - "shop_devices.dart"
Cohesion: 0.08
Nodes (23): build, busy, copyWith, deviceLabel, deviceLimitText, DeviceRules, devices, enabled (+15 more)

### Community 39 - "hub_prefs.dart"
Cohesion: 0.08
Nodes (21): admin, autoLock, c, currency, dark, hubCurrencies, hubCurrencyName, HubPrefs (+13 more)

### Community 40 - "auto_lock.dart"
Cohesion: 0.09
Nodes (17): auth, AutoLock, _AutoLockState, build, child, _code, createState, dispose (+9 more)

### Community 41 - "tool_limits.dart"
Cohesion: 0.09
Nodes (21): build, _c, createState, current, _custom, dispose, _edge, _fields (+13 more)

### Community 42 - "win32_window.cpp"
Cohesion: 0.11
Nodes (8): Win32Window::Destroy(), Win32Window::Show(), EnableNonClientDpiScaling, Scale(), Win32Window::Win32Window(), WindowClassRegistrar, class_registered_, instance_

### Community 43 - "push_setup.dart"
Cohesion: 0.09
Nodes (20): bytes, connectNewShopPush, connectShopPush, contains, encode, hubPushUrl, isMissingShopFunction, m (+12 more)

### Community 44 - "mfa_test.dart"
Cohesion: 0.09
Nodes (15): auth, _b64, call, _exp, _factor, factors, _fonts, load (+7 more)

### Community 45 - "StatelessWidget"
Cohesion: 0.09
Nodes (21): ShopDataCard, ShopPlanCard, ActText, BackCircle, Dot, DRow, EndNote, HubTable (+13 more)

### Community 46 - "push_screen.dart"
Cohesion: 0.10
Nodes (18): build, _busy, _connectShop, createState, _devices, _dir, _enable, hub (+10 more)

### Community 47 - "security.dart"
Cohesion: 0.10
Nodes (17): askPin, bio, bioAvailable, c, checkPin, hashPin, hasPin, HubSecurity (+9 more)

### Community 48 - "FlutterWindow"
Cohesion: 0.11
Nodes (6): FlutterWindow::OnDestroy(), FlutterWindow, flutter_controller_, FlutterWindow::FlutterWindow(), project_, Win32Window::OnDestroy()

### Community 49 - "public.shops"
Cohesion: 0.16
Nodes (13): public.shops, public.billing, public.contracts, public.shop_handoff, private.subscription_reminders(), public.plans, public.shop_plans, public.shop_profiles (+5 more)

### Community 50 - "installer_io.dart"
Cohesion: 0.11
Nodes (12): dir, f, saveTextFile, writeAsString, android, client, dir, file (+4 more)

### Community 51 - "tools_section.dart"
Cohesion: 0.11
Nodes (17): build, CategoryPill, filled, hubGroupIcons, HubTool, hubToolGroups, icon, IconCapsule (+9 more)

### Community 52 - "mfa.dart"
Cohesion: 0.11
Nodes (14): auth, check, confirm, errorText, Mfa, needsCode, _passed, phones (+6 more)

### Community 53 - "shop_ui.dart"
Cohesion: 0.11
Nodes (16): build, cardTitle, enabled, HubSeg, keyPrefix, mutedText, onPressed, onTap (+8 more)

### Community 54 - "List"
Cohesion: 0.12
Nodes (16): ActivityLogScreen, _ActivityLogState, activityText, build, _busy, createState, _filter, initState (+8 more)

### Community 55 - "dependencies"
Cohesion: 0.12
Nodes (17): dependencies, crypto, cupertino_icons, file_selector, firebase_core, firebase_messaging, http, local_auth (+9 more)

### Community 56 - "widgets.dart"
Cohesion: 0.13
Nodes (11): build, _busy, createState, _error, initState, _install, _progress, _update (+3 more)

### Community 57 - "update_check.dart"
Cohesion: 0.12
Nodes (12): build, checkHubUpdate, hubPlatformKey, _int, j, p, parseHubUpdate, platform (+4 more)

### Community 58 - "theme.dart"
Cohesion: 0.12
Nodes (11): _Badge, badges, build, fg, FloatingNav, iconSize, index, _item (+3 more)

### Community 59 - "shop_link.dart"
Cohesion: 0.13
Nodes (12): build, _busy, createState, _err, initState, link, onDone, _pick (+4 more)

### Community 60 - "saudi_section_preview_test.dart"
Cohesion: 0.13
Nodes (7): main, main, main, out, root, save, _shops

### Community 61 - "auth.users"
Cohesion: 0.19
Nodes (9): private.is_developer(), public.audit_log, public.developers, private.is_admin(), private.is_admin(), private.is_developer(), private.second_code_ok(), auth.mfa_factors (+1 more)

### Community 62 - "web_token_web.dart"
Cohesion: 0.19
Nodes (10): _permission, _supported, _token, webPushPermission, webPushSupported, webPushToken, _auth, _kind (+2 more)

### Community 63 - "utils.cpp"
Cohesion: 0.18
Nodes (4): wWinMain(), CreateAndAttachConsole(), GetCommandLineArguments(), Utf8FromUtf16()

### Community 64 - "auth.dart"
Cohesion: 0.14
Nodes (11): applyRemember, db, enterCode, HubAuth, isDeveloper, mfa, _onlyDeveloper, sendReset (+3 more)

### Community 65 - "Win32Window"
Cohesion: 0.18
Nodes (7): FlutterWindow::OnCreate(), Win32Window::GetClientArea(), Win32Window::OnCreate(), Win32Window, child_content_, quit_on_close_, window_handle_

### Community 66 - "public"
Cohesion: 0.21
Nodes (7): private.admin_connect_hub_push(), public.admin_connect_hub_push(), payments_shop_idx, public.message_templates, public.payments, public.shop_notes, shop_notes_shop_idx

### Community 67 - "sections.dart"
Cohesion: 0.15
Nodes (11): advancedTools, HubPage, hubPages, icon, pageHome, pageMessages, pageSettings, pageShops (+3 more)

### Community 68 - "package:material_ui/material_ui.dart"
Cohesion: 0.18
Nodes (4): _app, main, app, main

### Community 69 - "price_lab.shops"
Cohesion: 0.29
Nodes (7): price_lab.members, price_lab.price_fetch_log, price_lab.price_snapshots, price_lab.shop_settings, price_lab.shops, price_lab.price_health(), public.hub_prices()

### Community 70 - "public.report_crashes"
Cohesion: 0.22
Nodes (6): public.push_devices, public.push_log, public.push_shop_keys, public.crash_reports, public.report_crashes(), private.cleanup_old()

### Community 71 - "manifest.json"
Cohesion: 0.18
Nodes (10): background_color, description, display, icons, name, orientation, prefer_related_applications, short_name (+2 more)

### Community 73 - "push.dart"
Cohesion: 0.20
Nodes (6): enable, granted, HubPush, myDevices, refresh, supported

### Community 74 - "web_token_io.dart"
Cohesion: 0.20
Nodes (7): getToken, m, _options, s, webPushPermission, webPushSupported, webPushToken

### Community 75 - "flutter_launcher_icons"
Cohesion: 0.20
Nodes (10): flutter_launcher_icons, android, image_path, ios, macos, remove_alpha_ios, windows, generate (+2 more)

### Community 79 - "20261210090000_v004_hub_tools_2.sql"
Cohesion: 0.32
Nodes (6): private.can_write(), public.changelog, public.fx_rates, public.hub_settings, public.shop_backups, shop_backups_shop_idx

### Community 80 - "ShopLink"
Cohesion: 0.29
Nodes (7): ShopLink, ShopLinkFeatures, ShopLinkHubPush, ShopLinkMembers, ShopLinkWhatsNew, ShopProtection, SupportDevices

### Community 81 - "handoff_screen_test.dart"
Cohesion: 0.29
Nodes (4): check, main, ran, run

### Community 82 - "pubspec.yaml"
Cohesion: 0.29
Nodes (6): description, environment, sdk, name, publish_to, version

### Community 83 - "flutter"
Cohesion: 0.29
Nodes (7): flutter, fonts, uses-material-design, asset, family, fonts, weight

### Community 84 - "private.send_subscription_reminders"
Cohesion: 0.33
Nodes (4): private.send_subscription_reminders(), cron.job, cron.schedule(), vault.decrypted_secrets

### Community 85 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 86 - "SupabaseClient"
Cohesion: 0.33
Nodes (3): hub, load, save

### Community 87 - "config.dart"
Cohesion: 0.33
Nodes (5): hubPublishableKey, hubUrl, previewScreen, siteBase, sitePath

### Community 88 - "return"
Cohesion: 0.33
Nodes (4): blob, name, saveTextFile, url

### Community 89 - "_SheetAction"
Cohesion: 0.33
Nodes (6): _Remove, _SaveRole, _SetActive, _SetBlock, _SetPassword, _SheetAction

### Community 91 - "dev_dependencies"
Cohesion: 0.40
Nodes (5): dev_dependencies, flutter_launcher_icons, flutter_lints, flutter_test, sdk

### Community 92 - "tags"
Cohesion: 0.50
Nodes (3): skip, tags, screenshots

### Community 94 - "web"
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

### Community 103 - "HandoffStore"
Cohesion: 0.67
Nodes (3): HandoffStore, MemoryHandoffStore, SupabaseHandoffStore

## Knowledge Gaps
- **1568 isolated node(s):** `_activity`, `_applyPackage`, `_back`, `_bill`, `_body` (+1563 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1955 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **53 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `jobs` connect `with` to `derive_android_key.py`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **What connects `_activity`, `_applyPackage`, `_back` to the rest of the system?**
  _1568 weakly-connected nodes found - possible missing edges._
- **Should `shop_screen.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.019230769230769232 - nodes in this community are weakly interconnected._
- **Why does `Win32Window` connect `Win32Window` to `Point`, `Size`, `win32_window.cpp`, `.MessageHandler`, `flutter_window.h`, `FlutterWindow`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Should `plans.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.022727272727272728 - nodes in this community are weakly interconnected._
- **Should `tool_screens_3.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.023809523809523808 - nodes in this community are weakly interconnected._
- **Should `shop_link.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.02631578947368421 - nodes in this community are weakly interconnected._