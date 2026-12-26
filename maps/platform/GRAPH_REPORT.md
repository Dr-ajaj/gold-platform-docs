# Graph Report - gold-hub  (2026-12-26)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2750 nodes · 3663 edges · 155 communities (96 shown, 59 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 18 edges (avg confidence: 0.83)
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
- ui.dart
- tool_screens_4.dart
- preview_data.dart
- GeneratedPluginRegistrant.swift
- tool_screens_2.dart
- derive_android_key.py
- server_care.dart
- overview.dart
- alerts.dart
- shop_tools_tab.dart
- tool_screens.dart
- shop_devices_test.dart
- State
- main.dart
- steps
- with
- github_usage.dart
- handoff.dart
- tool_screens_5.dart
- handoff_screen.dart
- widgets.dart
- mfa_screens.dart
- insights.dart
- voice.dart
- theme.dart
- handoff_checks.dart
- login_screen.dart
- package:gold_hub/src/theme.dart
- shop_devices.dart
- hub_prefs.dart
- tool_limits.dart
- push_setup.dart
- mfa_test.dart
- auto_lock.dart
- package:material_ui/material_ui.dart
- push_screen.dart
- public.shops
- StatelessWidget
- security.dart
- FlutterWindow
- dependencies
- installer_io.dart
- tools_section.dart
- mfa.dart
- shop_ui.dart
- List
- win32_window.cpp
- theme.dart
- shop_link.dart
- package:flutter_test/flutter_test.dart
- Win32Window
- auth.users
- web_token_web.dart
- widgets.dart
- utils.cpp
- auth.dart
- flutter_launcher_icons
- public.report_crashes
- sections.dart
- generated_plugin_registrant.cc
- public
- shell_overview_test.dart
- handoff_screen_test.dart
- saudi_section_test.dart
- price_lab.shops
- .Create
- manifest.json
- WindowClassRegistrar
- push.dart
- web_token_io.dart
- public.t_ok
- 20261210090000_v004_hub_tools_2.sql
- ShopLink
- saudi_section_preview_test.dart
- pubspec.yaml
- flutter
- analysis_options.yaml
- SupabaseClient
- config.dart
- return
- _SheetAction
- 20261210055103_v003_hub_tools.sql
- dart:convert
- dev_dependencies
- ext_stub.sql
- tags
- installer_web.dart
- steps
- MainActivity.kt
- HandoffStore
- _moreTab
- web_passkey_io.dart
- v017_contracts_test.sql
- _LinePainter
- HomeScreen
- PlanEditScreen
- PlansScreen
- HubServerScreen
- ServerHealthScreen
- ShopServerScreen
- RestoreSheet
- ShopBackupsTab
- ShopDevTab
- ShopNotesTab
- _MemberSheet
- ShopMembersTab
- ShopScreen
- screen_themes.dart
- _StaffLimitSheet
- DevicesScreen
- SupportInboxScreen
- Mic
- voice_temp_web.dart
- ShopWhatsNewPanel
- WhatsNewScreen
- WnAddSheet
- flutter
- 20270114000000_v019_support_closed.sql

## God Nodes (most connected - your core abstractions)
1. `Win32Window` - 27 edges
2. `dependencies` - 21 edges
3. `public.shops` - 15 edges
4. `with` - 15 edges
5. `ShopLink` - 13 edges
6. `FlutterWindow` - 12 edges
7. `with` - 11 edges
8. `steps` - 9 edges
9. `WindowClassRegistrar` - 8 edges
10. `Drbg` - 8 edges

## Surprising Connections (you probably didn't know these)
- `FlutterWindow::OnCreate()` --calls--> `RegisterPlugins()`  [INFERRED]
  windows/runner/flutter_window.cpp → windows/flutter/generated_plugin_registrant.cc
- `wWinMain()` --calls--> `CreateAndAttachConsole()`  [INFERRED]
  windows/runner/main.cpp → windows/runner/utils.cpp
- `_FakeMic` --inherits--> `Mic`  [EXTRACTED]
  test/support_close_test.dart → lib/src/voice.dart
- `_Fake` --implements--> `HandoffChecker`  [EXTRACTED]
  test/handoff_screen_test.dart → lib/src/handoff_checks.dart
- `public.push_shop_keys` --references--> `public.shops`  [EXTRACTED]
  supabase/migrations/20261211210743_v006_push.sql → supabase/migrations/20261205185947_v001_hub_base.sql

## Import Cycles
- None detected.

## Communities (155 total, 59 thin omitted)

### Community 0 - "shop_screen.dart"
Cohesion: 0.02
Nodes (99): _activity, _applyPackage, _back, _bill, _body, bottomPadding, build, _connect (+91 more)

### Community 1 - "plans.dart"
Cohesion: 0.02
Nodes (82): add, _add, addMonth, always, build, built, _busy, createState (+74 more)

### Community 2 - "shop_link.dart"
Cohesion: 0.02
Nodes (79): activity, adminMinPasswordLength, appConfig, approveUser, authEvents, cleanRecords, clearActivity, confirmEmail (+71 more)

### Community 3 - "tool_screens_3.dart"
Cohesion: 0.03
Nodes (76): a, activity, _add, _app, _attach, _audit, autoBackup, _bars (+68 more)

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

### Community 12 - "tool_screens_4.dart"
Cohesion: 0.04
Nodes (49): HubShop, _act, _add, _bubble, build, _busy, _close, _closed (+41 more)

### Community 13 - "preview_data.dart"
Cohesion: 0.04
Nodes (46): a, ago, _ago, at, dd, demo, ev, members (+38 more)

### Community 14 - "GeneratedPluginRegistrant.swift"
Cohesion: 0.05
Nodes (23): app_links, audioplayers_darwin, Cocoa, file_selector_macos, firebase_core, firebase_messaging, Flutter, FlutterMacOS (+15 more)

### Community 15 - "tool_screens_2.dart"
Cohesion: 0.05
Nodes (47): action, _add, _addPayment, amount, askForm, auditActionAr, auditCsv, AuditScreen (+39 more)

### Community 16 - "derive_android_key.py"
Cohesion: 0.05
Nodes (24): concurrency, cancel-in-progress, group, env, NAME, SITE_PATH, mac, default (+16 more)

### Community 17 - "server_care.dart"
Cohesion: 0.04
Nodes (44): build, _busy, careVersion, _clean, _confirm, _copy, _country, createState (+36 more)

### Community 18 - "overview.dart"
Cohesion: 0.04
Nodes (44): agoAr, alerts, b, bill, billingDue, bills, connected, contracts (+36 more)

### Community 19 - "alerts.dart"
Cohesion: 0.05
Nodes (39): add, AlertLevel, alertsFor, billingAlerts, connected, _date, detail, HubAlert (+31 more)

### Community 20 - "shop_tools_tab.dart"
Cohesion: 0.05
Nodes (41): build, busy, _byPlan, country, createState, current, _effective, embedded (+33 more)

### Community 21 - "tool_screens.dart"
Cohesion: 0.05
Nodes (38): AlertsScreen, _AlertsScreenState, _all, BroadcastScreen, _BroadcastScreenState, build, _busy, children (+30 more)

### Community 22 - "shop_devices_test.dart"
Cohesion: 0.08
Nodes (21): deleteTemp, files, _fonts, icons, main, main, out, root (+13 more)

### Community 23 - "State"
Cohesion: 0.08
Nodes (36): HubApp, _HubAppState, AutoLock, _AutoLockState, BackupScreen, _BackupState, ChangelogScreen, _ChangelogState (+28 more)

### Community 24 - "main.dart"
Cohesion: 0.05
Nodes (15): _askCode, auth, _authSub, build, createState, dispose, initState, load (+7 more)

### Community 25 - "steps"
Cohesion: 0.09
Nodes (33): job, pool, steps, job, pool, steps, job, pool (+25 more)

### Community 26 - "with"
Cohesion: 0.08
Nodes (32): runs-on, steps, mac, jobs, android, macos, web, windows (+24 more)

### Community 27 - "github_usage.dart"
Cohesion: 0.06
Nodes (29): 1, ActionsUsage, build, _busy, byOs, counted, createState, _err (+21 more)

### Community 28 - "handoff.dart"
Cohesion: 0.06
Nodes (31): arabicDigits, at, auto, complete, copyWith, d, done, doneCount (+23 more)

### Community 29 - "tool_screens_5.dart"
Cohesion: 0.07
Nodes (28): build, _card, count, crashIsNew, CrashReportsScreen, _CrashReportsState, CrashRow, createState (+20 more)

### Community 30 - "handoff_screen.dart"
Cohesion: 0.07
Nodes (27): HandoffFile, build, _check, checker, _checking, _checks, createState, _demo (+19 more)

### Community 31 - "widgets.dart"
Cohesion: 0.07
Nodes (29): blockedByReadOnly, build, child, color, _confirm, confirmDialog, d, danger (+21 more)

### Community 32 - "mfa_screens.dart"
Cohesion: 0.07
Nodes (28): _add, build, _busy, button, cancel, children, _code, CodeCard (+20 more)

### Community 33 - "insights.dart"
Cohesion: 0.07
Nodes (27): activeUsers, b, clamp, contractAlerts, contractDaysLeft, _d, _day, days (+19 more)

### Community 34 - "voice.dart"
Cohesion: 0.07
Nodes (19): build, bytes, cancel, clockOf, color, createState, dispose, ink (+11 more)

### Community 35 - "theme.dart"
Cohesion: 0.07
Nodes (27): apply, base, bg, border, card, card2, danger, dark (+19 more)

### Community 36 - "handoff_checks.dart"
Cohesion: 0.07
Nodes (24): _any, check, CheckResult, codes, detail, done, evaluateHandoff, handoffActions (+16 more)

### Community 37 - "login_screen.dart"
Cohesion: 0.07
Nodes (24): auth, autofill, build, _cancelCode, _code, controller, createState, _email (+16 more)

### Community 38 - "package:gold_hub/src/theme.dart"
Cohesion: 0.09
Nodes (16): app, home, main, phone, shop, main, open, app (+8 more)

### Community 39 - "shop_devices.dart"
Cohesion: 0.08
Nodes (23): build, busy, copyWith, deviceLabel, deviceLimitText, DeviceRules, devices, enabled (+15 more)

### Community 40 - "hub_prefs.dart"
Cohesion: 0.08
Nodes (21): admin, autoLock, c, currency, dark, hubCurrencies, hubCurrencyName, HubPrefs (+13 more)

### Community 41 - "tool_limits.dart"
Cohesion: 0.09
Nodes (21): build, _c, createState, current, _custom, dispose, _edge, _fields (+13 more)

### Community 42 - "push_setup.dart"
Cohesion: 0.09
Nodes (20): bytes, connectNewShopPush, connectShopPush, contains, encode, hubPushUrl, isMissingShopFunction, m (+12 more)

### Community 43 - "mfa_test.dart"
Cohesion: 0.09
Nodes (15): auth, _b64, call, _exp, _factor, factors, _fonts, load (+7 more)

### Community 44 - "auto_lock.dart"
Cohesion: 0.09
Nodes (15): auth, build, child, _code, createState, dispose, _err, initState (+7 more)

### Community 45 - "package:material_ui/material_ui.dart"
Cohesion: 0.10
Nodes (8): main, main, cancel, main, start, stop, app, main

### Community 46 - "push_screen.dart"
Cohesion: 0.10
Nodes (18): build, _busy, _connectShop, createState, _devices, _dir, _enable, hub (+10 more)

### Community 47 - "public.shops"
Cohesion: 0.14
Nodes (14): public.shops, public.shop_access, public.shop_gate(), public.billing, public.contracts, public.shop_handoff, private.subscription_reminders(), public.plans (+6 more)

### Community 48 - "StatelessWidget"
Cohesion: 0.10
Nodes (20): ShopDataCard, ShopPlanCard, ActText, BackCircle, Dot, DRow, EndNote, HubTable (+12 more)

### Community 49 - "security.dart"
Cohesion: 0.10
Nodes (17): askPin, bio, bioAvailable, c, checkPin, hashPin, hasPin, HubSecurity (+9 more)

### Community 50 - "FlutterWindow"
Cohesion: 0.11
Nodes (6): FlutterWindow::OnDestroy(), FlutterWindow, flutter_controller_, FlutterWindow::FlutterWindow(), project_, Win32Window::OnDestroy()

### Community 51 - "dependencies"
Cohesion: 0.10
Nodes (20): dependencies, audioplayers, crypto, cryptography, cupertino_icons, file_selector, firebase_core, firebase_messaging (+12 more)

### Community 52 - "installer_io.dart"
Cohesion: 0.11
Nodes (12): dir, f, saveTextFile, writeAsString, android, client, dir, file (+4 more)

### Community 53 - "tools_section.dart"
Cohesion: 0.11
Nodes (17): build, CategoryPill, filled, hubGroupIcons, HubTool, hubToolGroups, icon, IconCapsule (+9 more)

### Community 54 - "mfa.dart"
Cohesion: 0.11
Nodes (14): auth, check, confirm, errorText, Mfa, needsCode, _passed, phones (+6 more)

### Community 55 - "shop_ui.dart"
Cohesion: 0.11
Nodes (16): build, cardTitle, enabled, HubSeg, keyPrefix, mutedText, onPressed, onTap (+8 more)

### Community 56 - "List"
Cohesion: 0.12
Nodes (16): ActivityLogScreen, _ActivityLogState, activityText, build, _busy, createState, _filter, initState (+8 more)

### Community 57 - "win32_window.cpp"
Cohesion: 0.22
Nodes (4): Win32Window::GetHandle(), EnableFullDpiSupportIfAvailable(), EnableNonClientDpiScaling, Win32Window::Win32Window()

### Community 58 - "theme.dart"
Cohesion: 0.12
Nodes (11): _Badge, badges, build, fg, FloatingNav, iconSize, index, _item (+3 more)

### Community 59 - "shop_link.dart"
Cohesion: 0.13
Nodes (12): build, _busy, createState, _err, initState, link, onDone, _pick (+4 more)

### Community 60 - "package:flutter_test/flutter_test.dart"
Cohesion: 0.12
Nodes (6): main, main, _app, main, _j, main

### Community 61 - "Win32Window"
Cohesion: 0.15
Nodes (8): FlutterWindow::OnCreate(), Win32Window::GetClientArea(), Win32Window::OnCreate(), Win32Window::Show(), Win32Window, child_content_, quit_on_close_, window_handle_

### Community 62 - "auth.users"
Cohesion: 0.19
Nodes (9): private.is_developer(), public.audit_log, public.developers, private.is_admin(), private.is_admin(), private.is_developer(), private.second_code_ok(), auth.mfa_factors (+1 more)

### Community 63 - "web_token_web.dart"
Cohesion: 0.19
Nodes (10): _permission, _supported, _token, webPushPermission, webPushSupported, webPushToken, _auth, _kind (+2 more)

### Community 64 - "widgets.dart"
Cohesion: 0.15
Nodes (10): build, _busy, createState, _error, initState, _install, _progress, _update (+2 more)

### Community 65 - "utils.cpp"
Cohesion: 0.18
Nodes (4): wWinMain(), CreateAndAttachConsole(), GetCommandLineArguments(), Utf8FromUtf16()

### Community 66 - "auth.dart"
Cohesion: 0.14
Nodes (11): applyRemember, db, enterCode, HubAuth, isDeveloper, mfa, _onlyDeveloper, sendReset (+3 more)

### Community 67 - "flutter_launcher_icons"
Cohesion: 0.14
Nodes (14): flutter_launcher_icons, android, image_path, ios, macos, remove_alpha_ios, web, windows (+6 more)

### Community 68 - "public.report_crashes"
Cohesion: 0.16
Nodes (6): public.push_devices, public.push_log, public.push_shop_keys, public.crash_reports, public.report_crashes(), private.hub_server_clean()

### Community 69 - "sections.dart"
Cohesion: 0.15
Nodes (11): advancedTools, HubPage, hubPages, icon, pageHome, pageMessages, pageSettings, pageShops (+3 more)

### Community 71 - "public"
Cohesion: 0.24
Nodes (5): private.admin_connect_hub_push(), public.admin_connect_hub_push(), private.send_subscription_reminders(), private.cleanup_old(), private.sync_contract_row()

### Community 72 - "shell_overview_test.dart"
Cohesion: 0.17
Nodes (6): main, now, titles, lic, main, now

### Community 73 - "handoff_screen_test.dart"
Cohesion: 0.17
Nodes (6): check, main, ran, run, main, now

### Community 74 - "saudi_section_test.dart"
Cohesion: 0.17
Nodes (4): main, main, now, main

### Community 76 - "price_lab.shops"
Cohesion: 0.29
Nodes (7): price_lab.members, price_lab.price_fetch_log, price_lab.price_snapshots, price_lab.shop_settings, price_lab.shops, price_lab.price_health(), public.hub_prices()

### Community 77 - ".Create"
Cohesion: 0.18
Nodes (7): Scale(), Point, x, y, Size, height, width

### Community 78 - "manifest.json"
Cohesion: 0.18
Nodes (10): background_color, description, display, icons, name, orientation, prefer_related_applications, short_name (+2 more)

### Community 79 - "WindowClassRegistrar"
Cohesion: 0.18
Nodes (4): Win32Window::Destroy(), WindowClassRegistrar, class_registered_, instance_

### Community 80 - "push.dart"
Cohesion: 0.20
Nodes (6): enable, granted, HubPush, myDevices, refresh, supported

### Community 81 - "web_token_io.dart"
Cohesion: 0.20
Nodes (7): getToken, m, _options, s, webPushPermission, webPushSupported, webPushToken

### Community 83 - "20261210090000_v004_hub_tools_2.sql"
Cohesion: 0.32
Nodes (6): private.can_write(), public.changelog, public.fx_rates, public.hub_settings, public.shop_backups, shop_backups_shop_idx

### Community 84 - "ShopLink"
Cohesion: 0.29
Nodes (7): ShopLink, ShopLinkFeatures, ShopLinkHubPush, ShopLinkMembers, ShopLinkWhatsNew, ShopProtection, SupportDevices

### Community 85 - "saudi_section_preview_test.dart"
Cohesion: 0.29
Nodes (5): main, out, root, save, _shops

### Community 86 - "pubspec.yaml"
Cohesion: 0.29
Nodes (6): description, environment, sdk, name, publish_to, version

### Community 87 - "flutter"
Cohesion: 0.29
Nodes (7): flutter, fonts, uses-material-design, asset, family, fonts, weight

### Community 88 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 89 - "SupabaseClient"
Cohesion: 0.33
Nodes (3): hub, load, save

### Community 90 - "config.dart"
Cohesion: 0.33
Nodes (5): hubPublishableKey, hubUrl, previewScreen, siteBase, sitePath

### Community 91 - "return"
Cohesion: 0.33
Nodes (4): blob, name, saveTextFile, url

### Community 92 - "_SheetAction"
Cohesion: 0.33
Nodes (6): _Remove, _SaveRole, _SetActive, _SetBlock, _SetPassword, _SheetAction

### Community 93 - "20261210055103_v003_hub_tools.sql"
Cohesion: 0.47
Nodes (5): payments_shop_idx, public.message_templates, public.payments, public.shop_notes, shop_notes_shop_idx

### Community 95 - "dev_dependencies"
Cohesion: 0.40
Nodes (5): dev_dependencies, flutter_launcher_icons, flutter_lints, flutter_test, sdk

### Community 96 - "ext_stub.sql"
Cohesion: 0.50
Nodes (3): cron.job, cron.schedule(), vault.decrypted_secrets

### Community 97 - "tags"
Cohesion: 0.50
Nodes (3): skip, tags, screenshots

### Community 99 - "steps"
Cohesion: 0.50
Nodes (3): steps, displayName, pwsh

### Community 105 - "HandoffStore"
Cohesion: 0.67
Nodes (3): HandoffStore, MemoryHandoffStore, SupabaseHandoffStore

## Knowledge Gaps
- **1662 isolated node(s):** `_activity`, `_applyPackage`, `_back`, `_bill`, `_body` (+1657 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 2070 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **59 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `jobs` connect `with` to `derive_android_key.py`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._
- **What connects `_activity`, `_applyPackage`, `_back` to the rest of the system?**
  _1662 weakly-connected nodes found - possible missing edges._
- **Should `shop_screen.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.019230769230769232 - nodes in this community are weakly interconnected._
- **Why does `Win32Window` connect `Win32Window` to `String?`, `.Create`, `WindowClassRegistrar`, `FlutterWindow`, `win32_window.cpp`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._
- **Should `plans.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.022727272727272728 - nodes in this community are weakly interconnected._
- **Should `shop_link.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.024691358024691357 - nodes in this community are weakly interconnected._
- **Should `tool_screens_3.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.025 - nodes in this community are weakly interconnected._