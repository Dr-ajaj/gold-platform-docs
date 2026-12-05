# Graph Report - gold-shop-app  (2026-12-05)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 4916 nodes · 7351 edges · 236 communities (205 shown, 31 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 17 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- fake_backend.dart
- admin.dart
- contracts.dart
- ui.dart
- supabase_backend.dart
- records.dart
- session.dart
- kit.dart
- fake_admin.dart
- sale_form_logic.dart
- header_chips.dart
- pdf_report.dart
- data/providers.dart
- day_picker_dialog.dart
- shopConfigProvider
- GeneratedPluginRegistrant.swift
- exchange_view.dart
- dart:io
- sale_form.dart
- package:gold_shop_app/data/data.dart
- free_explainer.dart
- ConsumerState
- StatelessWidget
- ConsumerWidget
- export_rows.dart
- package:flutter_riverpod/flutter_riverpod.dart
- write_lock.dart
- doc_image.dart
- sales_providers.dart
- update_service.dart
- sale.dart
- seasonal_theme_test.dart
- format.dart
- prices_card.dart
- admin_backend.dart
- preview_test.dart
- invoice_image.dart
- app.dart
- debt_forms.dart
- app_updater.dart
- 20261130000001_schema.sql
- models/prices.dart
- common.dart
- admin_screen.dart
- numbers.dart
- package:material_ui/material_ui.dart
- app_lock.dart
- updater_providers.dart
- employees_page.dart
- updater_test.dart
- live_prices_service.dart
- admin_members.dart
- sync_queue.dart
- access_flow_test.dart
- login_screen.dart
- settings_screen.dart
- 20261130200000_admin_license.sql
- xlsx_report.dart
- 20261202000000_v100_invites_min_build.sql
- snow_overlay.dart
- exchange_logic.dart
- public.shops
- lock_gate.dart
- settings.dart
- steps
- pill_button.dart
- account_sheets.dart
- public.members
- gold_logo.dart
- expenses_page.dart
- calc.dart
- free_version_page.dart
- words.dart
- router.dart
- State
- report_stats.dart
- telegram_fx.dart
- 20261130000002_functions_triggers.sql
- public.join_requests
- privacy_mode_test.dart
- password_field.dart
- payments.dart
- license_gate.dart
- admin_password.dart
- customer_records.dart
- purchases_view.dart
- sales_screen.dart
- cash_logic.dart
- purchases.dart
- admin_presence.dart
- bool get
- export_service.dart
- settings_providers.dart
- win32_window.cpp
- number_mask.dart
- pages.yml
- Win32Window
- auth.users
- lock_store.dart
- privacy_lists_test.dart
- src/prices.dart
- dependencies
- main.dart
- seasonal_theme.dart
- core/config/shop_config.dart
- derive_android_key.py
- prices_page.dart
- seasonal_theme_store.dart
- admin_events.dart
- file_delivery.dart
- stock_page.dart
- free_logic.dart
- FlutterWindow
- snow_cap.dart
- customer_form.dart
- month_chart.dart
- customer_detail_screen.dart
- export_card.dart
- env
- List
- export_models.dart
- write_lock_ui_test.dart
- cash_close_page.dart
- static const
- core/theme/app_theme.dart
- shell.dart
- invoice_image_test.dart
- reports_screen.dart
- day_picker_test.dart
- activity_page.dart
- android_preview
- tab_transitions.dart
- sp_today.dart
- VoidCallback
- DateTime
- ConsumerStatefulWidget
- sales_view.dart
- adaptive.dart
- admin_providers.dart
- return
- sale_card.dart
- public
- release_policy.py
- utils.cpp
- package:gold_core/gold_core.dart
- Widget
- export_assets.dart
- sha256.dart
- double get
- publish
- release-ios.yml
- settings_logic_test.dart
- security_page.dart
- parse_num.dart
- sp_today_fx.dart
- flutter_launcher_icons
- check_live_auth.dart
- about_page.dart
- slide_transitions.dart
- build
- generated_plugin_registrant.cc
- customers_screen.dart
- release_required
- steps
- env
- steps
- with
- purchases_providers.dart
- pricesServiceProvider
- support_access_store.dart
- dates.dart
- gold_core/pubspec.yaml
- @immutable
- home_export_slot.dart
- UpdateManifests
- core/config/env.dart
- make_app_icon.py
- seed.dart
- test_release_policy.py
- android
- windows
- ios
- UpdateFlow
- dev_dependencies
- flutter
- Point
- publish_ios
- outputs
- with
- outputs
- pubspec.yaml
- analysis_options.yaml
- public.customer_debts
- required
- required
- js_num.dart
- tags
- android_preview
- shop
- AuthService
- UpdateDownloader
- UpdatePlatformOps
- publish_site.sh
- ActivityRepository
- AdminRepository
- FreeVersionService
- InvitesRepository
- LicenseService
- SupportAccessService
- SyncService
- Role
- flutter
- flutter_localizations
- gold_core
- run.sh

## God Nodes (most connected - your core abstractions)
1. `public.members` - 42 edges
2. `public.shops` - 37 edges
3. `todayProvider` - 35 edges
4. `shopConfigProvider` - 28 edges
5. `clockProvider` - 26 edges
6. `dependencies` - 23 edges
7. `pricesStateProvider` - 23 edges
8. `numbersMaskedProvider` - 22 edges
9. `auth.users` - 22 edges
10. `Win32Window` - 21 edges

## Surprising Connections (you probably didn't know these)
- `_MovableClock` --implements--> `AppClock`  [EXTRACTED]
  test/data/today_rollover_test.dart → lib/data/models/common.dart
- `_Recorder` --implements--> `FileDelivery`  [EXTRACTED]
  test/features/export/invoice_image_test.dart → lib/features/export/file_delivery.dart
- `_FakeDownloader` --implements--> `UpdateDownloader`  [EXTRACTED]
  test/features/settings/updater_test.dart → lib/features/settings/data/app_updater.dart
- `_HeldDownloader` --implements--> `UpdateDownloader`  [EXTRACTED]
  test/screenshots/preview_test.dart → lib/features/settings/data/app_updater.dart
- `_FakeOps` --implements--> `UpdatePlatformOps`  [EXTRACTED]
  test/features/settings/updater_test.dart → lib/features/settings/data/app_updater.dart

## Import Cycles
- None detected.

## Communities (236 total, 31 thin omitted)

### Community 0 - "fake_backend.dart"
Cohesion: 0.02
Nodes (132): CashClosesRepository, CustomersRepository, ExpensesRepository, MembersRepository, PurchasesRepository, SalesRepository, StockRepository, accounts (+124 more)

### Community 1 - "admin.dart"
Cohesion: 0.02
Nodes (93): AccessStatus, active, activeTheme, addedByEmail, appVersion, at, AuthEventFilter, AuthOutcome (+85 more)

### Community 2 - "contracts.dart"
Cohesion: 0.02
Nodes (83): add, addDebt, addDebtPayment, adminMinPasswordLength, approve, approveUser, authEvents, canAddSales (+75 more)

### Community 3 - "ui.dart"
Cohesion: 0.02
Nodes (75): align, amount, askConfirm, b, below, bold, BtnKind, build (+67 more)

### Community 4 - "supabase_backend.dart"
Cohesion: 0.02
Nodes (68): appBuild, approve, appVersion, auth, b, changeEmail, changePassword, client (+60 more)

### Community 5 - "records.dart"
Cohesion: 0.03
Nodes (69): accessUntil, action, active, ActivityAction, activitySummary, addedBy, amount, amountUsd (+61 more)

### Community 6 - "session.dart"
Cohesion: 0.03
Nodes (66): accessExpiredAr, allSynced, AppUser, AuthErrorKind, AuthStatus, blockedMessageAr, canAddCustomers, canAddSales (+58 more)

### Community 7 - "kit.dart"
Cohesion: 0.03
Nodes (58): actions, autofocus, backLabel, block, bold, BtnKind, BtnSize, build (+50 more)

### Community 8 - "fake_admin.dart"
Cohesion: 0.03
Nodes (56): activeTheme, addedBy, approve, approveUser, authEvents, b, codes, confirmEmail (+48 more)

### Community 9 - "sale_form_logic.dart"
Cohesion: 0.03
Nodes (55): amountText, calc, cid, copyWith, currency, customerId, date, e (+47 more)

### Community 10 - "header_chips.dart"
Cohesion: 0.06
Nodes (48): activeSeasonalThemeProvider, AccountChip, _AccountSheet, _AccountSheetState, build, _busy, child, createState (+40 more)

### Community 11 - "pdf_report.dart"
Cohesion: 0.04
Nodes (41): _Align, buildSalesPdf, bytes, _cardH, _colors, doc, endsWith, finishPage (+33 more)

### Community 12 - "data/providers.dart"
Cohesion: 0.06
Nodes (49): _GoldShopAppState, AuthState, SyncState, activity, activityRepoProvider, admin, auth, authServiceProvider (+41 more)

### Community 13 - "day_picker_dialog.dart"
Cohesion: 0.04
Nodes (42): _autovalidate, build, _calendarKey, _calendarLandscapeSize, _calendarPortraitSize, color, _counts, createState (+34 more)

### Community 14 - "shopConfigProvider"
Cohesion: 0.07
Nodes (41): shopConfigProvider, UpdateInfo, _AboutPageState, build, _check, appBuildProvider, appVersionProvider, updateCheckerProvider (+33 more)

### Community 15 - "GeneratedPluginRegistrant.swift"
Cohesion: 0.05
Nodes (20): app_links, Cocoa, Flutter, FlutterMacOS, Foundation, AppDelegate, SceneDelegate, RunnerTests (+12 more)

### Community 16 - "exchange_view.dart"
Cohesion: 0.04
Nodes (40): accent, _AddNew, _Chosen, createState, digits, dispose, id, matchCustomers (+32 more)

### Community 17 - "dart:io"
Cohesion: 0.05
Nodes (29): code, expectLater, f, main, _pump, pumpWidget, shop, _withRequests (+21 more)

### Community 18 - "sale_form.dart"
Cohesion: 0.04
Nodes (43): PayLineDraft, SaleFormPreview, _addLine, amount, _amountFocus, _amounts, _bump, _busy (+35 more)

### Community 19 - "package:gold_shop_app/data/data.dart"
Cohesion: 0.05
Nodes (24): activityPeople, filterActivity, main, make, sp, tg, main, advance (+16 more)

### Community 20 - "free_explainer.dart"
Cohesion: 0.04
Nodes (44): _apps, _AppScreen, at, badge, _bar, build, _c, caption (+36 more)

### Community 21 - "ConsumerState"
Cohesion: 0.10
Nodes (43): clockProvider, pricesStateProvider, purchasesRepoProvider, salesRepoProvider, settingsRepoProvider, shopSettingsProvider, _PresenceCardState, _RecordFormState (+35 more)

### Community 22 - "StatelessWidget"
Cohesion: 0.05
Nodes (43): Extension on SmallText, AppInput, Badge2, CardTitle, ErrText, Field, GCard, HeroBox (+35 more)

### Community 23 - "ConsumerWidget"
Cohesion: 0.09
Nodes (39): DesktopSidePanel, AppShell, LiraAmount, currentRoleProvider, numbersMaskedProvider, build, CustomerDetailScreen, build (+31 more)

### Community 24 - "export_rows.dart"
Cohesion: 0.05
Nodes (42): base, buildComparison, buildLedger, buildPurchases, bw, c, cells, changeUsd (+34 more)

### Community 25 - "package:flutter_riverpod/flutter_riverpod.dart"
Cohesion: 0.06
Nodes (26): on, seasonalRefreshEvery, watch, _container, main, _MovableClock, now, _shop (+18 more)

### Community 26 - "write_lock.dart"
Cohesion: 0.05
Nodes (35): activeGraceUntil, _change, clock, clockMessageAr, clockSkew, code, currentBuild, dispose (+27 more)

### Community 27 - "doc_image.dart"
Cohesion: 0.05
Nodes (37): align, bd, bg, _C, card, cardTop, dark, decodeLogo (+29 more)

### Community 28 - "sales_providers.dart"
Cohesion: 0.07
Nodes (39): TodayNotifier, todayProvider, ReportMonth, allSalesProvider, build, close, create, customerDebtsProvider (+31 more)

### Community 29 - "update_service.dart"
Cohesion: 0.05
Nodes (39): build, buildOf, check, client, comingSoon, currentVersion, downloadPageUrl, downloadUrl (+31 more)

### Community 30 - "sale.dart"
Cohesion: 0.05
Nodes (34): calc_, copyWith, counts, create, createdAt, createdBy, createdByEmail, customerId (+26 more)

### Community 31 - "seasonal_theme_test.dart"
Cohesion: 0.06
Nodes (27): BiometricAuth, LocalAuthBiometric, _NoBiometric, _NoBiometric, _NoBiometric, _NoBiometric, _NoBiometric, authenticate (+19 more)

### Community 32 - "format.dart"
Cohesion: 0.06
Nodes (35): b, body, d, digits, exp, _expand, f2, f4 (+27 more)

### Community 33 - "prices_card.dart"
Cohesion: 0.06
Nodes (31): b, _busy, chevron, conv, _cream, createState, didUpdateWidget, dispose (+23 more)

### Community 34 - "admin_backend.dart"
Cohesion: 0.06
Nodes (31): LicenseState, approveUser, authEvents, clock, confirmEmail, current, db, _hub (+23 more)

### Community 35 - "preview_test.dart"
Cohesion: 0.06
Nodes (33): authenticate, available, base, canInstallPackages, _desktop, download, downloadDir, exitApp (+25 more)

### Community 36 - "invoice_image.dart"
Cohesion: 0.06
Nodes (28): _brandLine, buildInvoiceSpec, buildStatementSpec, cid, debts, deliver, delivery, fx (+20 more)

### Community 37 - "app.dart"
Cohesion: 0.06
Nodes (23): build, createState, didChangeAppLifecycleState, dispose, GoldShopApp, initState, _midnight, _recheck (+15 more)

### Community 38 - "debt_forms.dart"
Cohesion: 0.06
Nodes (29): a, _amount, _amounts, build, _busy, createState, customer, _date (+21 more)

### Community 39 - "app_updater.dart"
Cohesion: 0.06
Nodes (29): canInstallPackages, _channel, clean, download, downloadDir, DownloadProgress, exitApp, file (+21 more)

### Community 40 - "20261130000001_schema.sql"
Cohesion: 0.10
Nodes (31): activity_log_shop_at_idx, cash_closes_shop_date_idx, customers_shop_idx, debt_payments_customer_idx, debt_payments_sale_idx, debt_payments_shop_idx, members_shop_email_uq, members_shop_user_uq (+23 more)

### Community 41 - "models/prices.dart"
Cohesion: 0.06
Nodes (30): convSide, copyWith, fallbackNotice, formatChanged, formatChangedMessage, fromJson, fromKey, fromRow (+22 more)

### Community 42 - "common.dart"
Cohesion: 0.07
Nodes (31): AppClock, AppClockX, b, code, contains, DateRange, day, dtOrNull (+23 more)

### Community 43 - "admin_screen.dart"
Cohesion: 0.07
Nodes (27): LicenseType, adminRepoProvider, _save, adminRun, _busy, createState, dispose, error (+19 more)

### Community 44 - "numbers.dart"
Cohesion: 0.06
Nodes (26): align, build, child, children, color, gap, grams, label (+18 more)

### Community 45 - "package:material_ui/material_ui.dart"
Cohesion: 0.07
Nodes (14): build, note, PlaceholderView, title, _chips, compact, height, _openFreeVersion (+6 more)

### Community 46 - "app_lock.dart"
Cohesion: 0.06
Nodes (24): _auth, authenticate, _available, _bio, BiometricKind, _busy, checkPin, _config (+16 more)

### Community 47 - "updater_providers.dart"
Cohesion: 0.07
Nodes (26): UpdatePlatform, AppUpdater, build, forcedUpdateBlocks, formatMb, install, _installing, _isCurrent (+18 more)

### Community 48 - "employees_page.dart"
Cohesion: 0.08
Nodes (27): JoinRequest, membersRepoProvider, accessUntilLabel, AccessUntilPicker, _busy, code, createState, dispose (+19 more)

### Community 49 - "updater_test.dart"
Cohesion: 0.07
Nodes (25): _apk, authenticate, available, bytes, c, calls, canInstall, canInstallPackages (+17 more)

### Community 50 - "live_prices_service.dart"
Cohesion: 0.07
Nodes (28): PriceSnapshotsRepository, PricesService, SettingsRepository, FakePricesService, _FakeSettings, _FakeSnapshots, PricesState, c (+20 more)

### Community 51 - "admin_members.dart"
Cohesion: 0.08
Nodes (26): AdminMember, PendingUser, ShopLicense, _act, _addMember, _AddMemberSheet, _AddMemberSheetState, _approve (+18 more)

### Community 52 - "sync_queue.dart"
Cohesion: 0.08
Nodes (26): attempts, data, dir, enqueue, error, _f, FileStore, flush (+18 more)

### Community 53 - "access_flow_test.dart"
Cohesion: 0.08
Nodes (20): DataException, AuthException, UpdateDownloadException, main, authenticate, available, line, m (+12 more)

### Community 54 - "login_screen.dart"
Cohesion: 0.07
Nodes (24): _busy, _code, createState, dispose, _email, _emailMode, _err, _error (+16 more)

### Community 55 - "settings_screen.dart"
Cohesion: 0.07
Nodes (17): badge, chevron, createState, _EyeToggle, _Group, _GroupTile, icon, id (+9 more)

### Community 56 - "20261130200000_admin_license.sql"
Cohesion: 0.09
Nodes (14): auth_events_at_idx, auth_events_email_idx, members_guard_block, private.admin_members(), private.admin_remove_member(), private.guard_license(), private.guard_member_block(), private.has_role() (+6 more)

### Community 57 - "xlsx_report.dart"
Cohesion: 0.07
Nodes (23): all, blank, book, buildLedgerXlsx, _cell, cm, d2, _fill (+15 more)

### Community 58 - "20261202000000_v100_invites_min_build.sql"
Cohesion: 0.09
Nodes (9): client_sessions_user_idx, private.client_build_ok(), private.owner_create_invite(), private.redeem_invite(), public.client_sessions, public.shop_invites, shop_invites_shop_idx, private.client_build_ok() (+1 more)

### Community 59 - "snow_overlay.dart"
Cohesion: 0.07
Nodes (23): build, child, createState, didChangeAppLifecycleState, dispose, enabled, _Flake, flakeCount (+15 more)

### Community 60 - "exchange_logic.dart"
Cohesion: 0.07
Nodes (24): buildExchange, d, difference, direct, ex, excess, excessGrams, excessPerGram (+16 more)

### Community 61 - "public.shops"
Cohesion: 0.09
Nodes (12): public.shops, private.admin_shops(), private.license_json(), private.license_ok(), private.license_json(), private.license_ok(), private.access_status(), private.access_status() (+4 more)

### Community 62 - "lock_gate.dart"
Cohesion: 0.09
Nodes (21): AuthRefresh, AppLockController, AppLockGate, _AppLockGateState, _bio, build, _c, child (+13 more)

### Community 63 - "settings.dart"
Cohesion: 0.08
Nodes (22): autoRefresh, convSide, copyWith, expenseCategories, extra, fromKey, fromKv, key (+14 more)

### Community 64 - "steps"
Cohesion: 0.08
Nodes (24): runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, jobs, check (+16 more)

### Community 65 - "pill_button.dart"
Cohesion: 0.08
Nodes (23): build, busy, createState, didChangeDependencies, didUpdateWidget, dispose, expand, fontSize (+15 more)

### Community 66 - "account_sheets.dart"
Cohesion: 0.09
Nodes (24): AccountCard, _authErr, build, _busy, controller, createState, ctx, dispose (+16 more)

### Community 67 - "public.members"
Cohesion: 0.10
Nodes (14): public.members, members_guard_owner, private.guard_last_owner(), private.log_auth_event(), members_guard_limits, private.admin_unconfirmed_users(), private.guard_member_limits(), private.license_json() (+6 more)

### Community 68 - "gold_logo.dart"
Cohesion: 0.09
Nodes (23): _angle, animate, aspect, _bandProgress, _bandShader, _bandVisible, _baseShader, build (+15 more)

### Community 69 - "expenses_page.dart"
Cohesion: 0.09
Nodes (23): Expense, expensesRepoProvider, _add, _amount, _cat, _categories, createState, _date (+15 more)

### Community 70 - "calc.dart"
Cohesion: 0.08
Nodes (22): base, calc_, count, f, fee, feeGrams, finite, grossGrams (+14 more)

### Community 71 - "free_version_page.dart"
Cohesion: 0.09
Nodes (16): _bar, c, createState, dispose, _done, _error, FreeVersionPage, initState (+8 more)

### Community 72 - "words.dart"
Cohesion: 0.09
Nodes (20): _below1000, c, dayNameAr, daysAr, gi, h, _hunds, i (+12 more)

### Community 73 - "router.dart"
Cohesion: 0.09
Nodes (14): atLogin, authRedirect, build, buildRouter, dispose, refresh, SplashScreen, state (+6 more)

### Community 74 - "State"
Cohesion: 0.14
Nodes (20): HoverBuilder, _HoverBuilderState, SnowField, _SnowFieldState, RoundIconButton, _RoundIconButtonState, DayPickerDialog, _DayPickerDialogState (+12 more)

### Community 75 - "report_stats.dart"
Cohesion: 0.09
Nodes (22): byI, byK, compare, d, expenses, grossProfit, ItemRank, items (+14 more)

### Community 76 - "telegram_fx.dart"
Cohesion: 0.10
Nodes (21): FxRate, buy, FxFormatError, FxMissing, FxOk, FxParse, fxPostTitle, hashCode (+13 more)

### Community 77 - "20261130000002_functions_triggers.sql"
Cohesion: 0.14
Nodes (21): expenses_shop_date_idx, public.expenses, cash_closes_stamp, customers_stamp, debt_payments_stamp, expenses_log, expenses_stamp, members_link (+13 more)

### Community 78 - "public.join_requests"
Cohesion: 0.11
Nodes (13): join_requests_shop_idx, private.owner_join_requests(), private.owner_reject_request(), public.join_requests, private.owner_approve_request(), private.owner_join_requests(), private.owner_reject_request(), private.signup_candidate_email() (+5 more)

### Community 79 - "privacy_mode_test.dart"
Cohesion: 0.09
Nodes (18): _asDeveloper, authenticate, available, _count, _devMember, _leaks, main, _num (+10 more)

### Community 80 - "password_field.dart"
Cohesion: 0.10
Nodes (16): autofillHints, build, controller, createState, decoration, fieldKey, focusNode, hideLabel (+8 more)

### Community 81 - "payments.dart"
Cohesion: 0.09
Nodes (20): amount, b, code, Currency, fromCode, fromJson, fromKey, isChange (+12 more)

### Community 82 - "license_gate.dart"
Cohesion: 0.09
Nodes (21): LicenseCheck, LicenseInfo, check, checking, child, createState, d, date (+13 more)

### Community 83 - "admin_password.dart"
Cohesion: 0.10
Nodes (20): AdminAccountMenu, build, _busy, _confirm, confirmed, createState, dispose, email (+12 more)

### Community 84 - "customer_records.dart"
Cohesion: 0.09
Nodes (21): again, build, _busy, confirmDeleteCustomer, createState, _date, dispose, _error (+13 more)

### Community 85 - "purchases_view.dart"
Cohesion: 0.09
Nodes (19): _auto, c, _CompareSummary, createState, ctx, _customerId, _date, dispose (+11 more)

### Community 86 - "sales_screen.dart"
Cohesion: 0.09
Nodes (12): _BarDelegate, _buyFormKey, createState, _desktop, dispose, maxExtent, minExtent, _saleFormKey (+4 more)

### Community 87 - "cash_logic.dart"
Cohesion: 0.09
Nodes (21): alwaysShown, bucketKeyOf, cashBuckets, cashDiff, closeDifferences, currency, diffText, exp (+13 more)

### Community 88 - "purchases.dart"
Cohesion: 0.09
Nodes (21): avg, boughtV, boughtW, date, diff, extra, m, MonthCompare (+13 more)

### Community 89 - "admin_presence.dart"
Cohesion: 0.10
Nodes (19): PresenceEntry, ago, b, createState, d, didChangeAppLifecycleState, dispose, e (+11 more)

### Community 90 - "bool get"
Cohesion: 0.10
Nodes (10): MainActivity, _ch, expiry, _hasProfile, isIos, kRenewShortcutName, platformFreeVersion, renew (+2 more)

### Community 91 - "export_service.dart"
Cohesion: 0.10
Nodes (13): c, cu, customers, e, emit, expenses, message, ok (+5 more)

### Community 92 - "settings_providers.dart"
Cohesion: 0.11
Nodes (18): cashClosesRepoProvider, UpdateChecker, build, CashClosePage, _CashClosePageState, _save, allPurchasesProvider, allSalesProvider (+10 more)

### Community 93 - "win32_window.cpp"
Cohesion: 0.14
Nodes (8): EnableNonClientDpiScaling, Scale(), Win32Window::Win32Window(), WindowClassRegistrar, class_registered_, WindowClassRegistrar::GetWindowClass(), instance_, WindowClassRegistrar::UnregisterWindowClass()

### Community 94 - "number_mask.dart"
Cohesion: 0.10
Nodes (19): build, child, createState, dispose, HiddenDataCard, hiddenDataText, listsHidden, m (+11 more)

### Community 95 - "pages.yml"
Cohesion: 0.10
Nodes (20): concurrency, cancel-in-progress, group, runs-on, steps, SITE_TOKEN, jobs, deploy (+12 more)

### Community 96 - "Win32Window"
Cohesion: 0.18
Nodes (5): EnableFullDpiSupportIfAvailable(), Win32Window, child_content_, quit_on_close_, window_handle_

### Community 97 - "auth.users"
Cohesion: 0.14
Nodes (11): private.admin_approve_user(), private.admin_pending_users(), private.admin_reject_user(), public.signup_rejections, private.require_owner(), private.access_status(), private.admin_presence(), public.client_presence (+3 more)

### Community 98 - "lock_store.dart"
Cohesion: 0.11
Nodes (18): any, biometric, _cfg, copyWith, _defaultFile, face, FileLockStore, finger (+10 more)

### Community 99 - "privacy_lists_test.dart"
Cohesion: 0.10
Nodes (17): _asDeveloper, authenticate, available, _demoNames, _devMember, _hidden, main, _nameLeaks (+9 more)

### Community 100 - "src/prices.dart"
Cohesion: 0.10
Nodes (19): buy, byKarat, fromJson, GoldPrices, hashCode, KaratPrice, karats, operator (+11 more)

### Community 101 - "dependencies"
Cohesion: 0.10
Nodes (20): dependencies, cupertino_icons, drift, drift_flutter, excel, flutter_riverpod, go_router, intl (+12 more)

### Community 102 - "main.dart"
Cohesion: 0.11
Nodes (6): build, ConfigErrorApp, info, main, overrides, shop

### Community 103 - "seasonal_theme.dart"
Cohesion: 0.11
Nodes (16): ShopTokensX, buildShopTheme, copyWith, id, lerp, nameAr, palette, parse (+8 more)

### Community 104 - "core/config/shop_config.dart"
Cohesion: 0.11
Nodes (14): colors, copyWith, customerNo, fromJson, googleEnabled, hasBackend, _hex, ivory (+6 more)

### Community 105 - "derive_android_key.py"
Cohesion: 0.18
Nodes (5): derive(), Drbg, is_probable_prime(), main(), prime()

### Community 106 - "prices_page.dart"
Cohesion: 0.11
Nodes (18): PricesSourcePref, _c, createState, _ctl, dispose, _error, freshness, fx (+10 more)

### Community 107 - "seasonal_theme_store.dart"
Cohesion: 0.11
Nodes (17): active, current, enabled, hashCode, _hub, _key, load, operator (+9 more)

### Community 108 - "admin_events.dart"
Cohesion: 0.12
Nodes (14): AuthEvent, AuthEventsSection, _AuthEventsSectionState, build, createState, _days, dispose, e (+6 more)

### Community 109 - "file_delivery.dart"
Cohesion: 0.12
Nodes (14): base, cancelled, deliver, DeliveryResult, FileDelivery, fileDeliveryProvider, _isDesktop, message (+6 more)

### Community 110 - "stock_page.dart"
Cohesion: 0.12
Nodes (15): canEdit, _commit, createState, _ctl, dispose, _draft, _fmt, _focus (+7 more)

### Community 111 - "free_logic.dart"
Cohesion: 0.11
Nodes (14): d, days, expired, fraction, FreeLeft, freePeriod, label, low (+6 more)

### Community 112 - "FlutterWindow"
Cohesion: 0.12
Nodes (4): FlutterWindow, flutter_controller_, FlutterWindow::FlutterWindow(), project_

### Community 113 - "snow_cap.dart"
Cohesion: 0.11
Nodes (15): build, buildPath, child, fillColor, _forSize, h, paint, _path (+7 more)

### Community 114 - "customer_form.dart"
Cohesion: 0.12
Nodes (16): Customer, customersRepoProvider, build, createState, customer, _CustomerForm, _CustomerFormState, dispose (+8 more)

### Community 115 - "month_chart.dart"
Cohesion: 0.11
Nodes (17): build, c, chartValue, geometry, masked, MonthChart, monthRow, negBottom (+9 more)

### Community 116 - "customer_detail_screen.dart"
Cohesion: 0.12
Nodes (10): Debt, Sale, customerId, debt, onEdit, onInvoice, sale, _SaleTile (+2 more)

### Community 117 - "export_card.dart"
Cohesion: 0.12
Nodes (15): ExportKind, ExportOutcome, build, _busy, createState, didUpdateWidget, ExportCard, _ExportCardState (+7 more)

### Community 118 - "env"
Cohesion: 0.16
Nodes (17): env, env, ANDROID_KEY_ALIAS, ANDROID_KEY_PASSWORD, ANDROID_KEY_SEED, ANDROID_KEYSTORE_BASE64, ANDROID_KEYSTORE_PASSWORD, BUILD (+9 more)

### Community 119 - "List"
Cohesion: 0.14
Nodes (11): BottomNav, build, _icon, index, onTap, tabs, build, index (+3 more)

### Community 120 - "export_models.dart"
Cohesion: 0.12
Nodes (16): c, compareSales, customerNameOf, customerNames, defaultRate, empty, expenses, itemLabel (+8 more)

### Community 121 - "write_lock_ui_test.dart"
Cohesion: 0.12
Nodes (15): authenticate, available, b, graceTests, l, load, main, _manifest (+7 more)

### Community 122 - "cash_close_page.dart"
Cohesion: 0.13
Nodes (13): CashBucket, bucket, _BucketRow, _BucketRowState, _ck, controller, createState, _ctl (+5 more)

### Community 123 - "static const"
Cohesion: 0.12
Nodes (12): admin, customers, login, main, reports, Routes, settings, splash (+4 more)

### Community 124 - "core/theme/app_theme.dart"
Cohesion: 0.12
Nodes (13): AppFonts, base, body, buildTheme, c, copyWith, heading, lerp (+5 more)

### Community 125 - "shell.dart"
Cohesion: 0.13
Nodes (9): activeIcon, allTabs, AppTab, branch, build, label, settingsBranch, shell (+1 more)

### Community 126 - "invoice_image_test.dart"
Cohesion: 0.13
Nodes (10): bytes, d, deliver, _DiskBundle, l, load, _loadFont, main (+2 more)

### Community 127 - "reports_screen.dart"
Cohesion: 0.13
Nodes (6): _Card, child, cur, data, desktop, title

### Community 128 - "day_picker_test.dart"
Cohesion: 0.13
Nodes (10): SnowCapPainter, SnowPainter, _StarPainter, _GPainter, MonthChartPainter, SalesRingPainter, _host, main (+2 more)

### Community 129 - "activity_page.dart"
Cohesion: 0.13
Nodes (11): ActivityEntry, _actions, ActivityPage, _chips, createState, entry, first, _LogLine (+3 more)

### Community 130 - "android_preview"
Cohesion: 0.13
Nodes (15): default, description, type, android_preview, shop, on, push, workflow_dispatch (+7 more)

### Community 131 - "tab_transitions.dart"
Cohesion: 0.14
Nodes (12): _anim, build, children, createState, currentIndex, didUpdateWidget, dispose, _enterSide (+4 more)

### Community 132 - "sp_today.dart"
Cohesion: 0.14
Nodes (13): byKarat, _card, _comment, detail, fetch, GoldPageParser, GoldPriceSource, page (+5 more)

### Community 133 - "VoidCallback"
Cohesion: 0.14
Nodes (11): biometricLabel, _buf, build, createState, didUpdateWidget, dispose, errorTick, onBiometric (+3 more)

### Community 134 - "DateTime"
Cohesion: 0.18
Nodes (4): find(), load(), pubspec_build(), save()

### Community 135 - "ConsumerStatefulWidget"
Cohesion: 0.14
Nodes (13): adminShopsProvider, AdminScreen, _AdminScreenState, build, _DebtForm, _DebtPaymentForm, SiteWarnBanner, SaleFormCard (+5 more)

### Community 136 - "sales_view.dart"
Cohesion: 0.15
Nodes (9): _Empty, formKey, homeExportSlotProvider, _reveal, SalesSummaryCard, SalesView, scrollToTop, text (+1 more)

### Community 137 - "adaptive.dart"
Cohesion: 0.14
Nodes (11): barrierDismissible, build, createState, cursor, desktopBreakpoint, desktopDialogWidth, desktopPageWidth, _hover (+3 more)

### Community 138 - "admin_providers.dart"
Cohesion: 0.19
Nodes (13): AdminMembersSection, build, build, adminDate, adminDateTime, adminMembersProvider, adminPendingProvider, adminPresenceProvider (+5 more)

### Community 139 - "return"
Cohesion: 0.14
Nodes (12): d, digits, filterCustomers, invoiceText, null, open, owed, q (+4 more)

### Community 140 - "sale_card.dart"
Cohesion: 0.14
Nodes (12): date, DayRow, expanded, _ltr, ltrSpan, name, ok, onDelete (+4 more)

### Community 141 - "public"
Cohesion: 0.19
Nodes (7): public.shop_settings, private.admin_save_member(), private.min_build(), public.app_config, private.sync_min_build_from_manifest(), public.admin_set_theme(), private.sync_min_build_from_manifest()

### Community 142 - "release_policy.py"
Cohesion: 0.21
Nodes (6): _as_bool(), file_required(), _int(), next_min_build(), parse_override(), NextMinBuild

### Community 143 - "utils.cpp"
Cohesion: 0.19
Nodes (4): wWinMain(), CreateAndAttachConsole(), GetCommandLineArguments(), Utf8FromUtf16()

### Community 144 - "package:gold_core/gold_core.dart"
Cohesion: 0.19
Nodes (9): GoldFormatError, GoldOk, GoldParse, main, pdfSales, base, _fixture, main (+1 more)

### Community 146 - "Widget"
Cohesion: 0.21
Nodes (7): build, createState, DesktopFormDialogHost, _DesktopFormDialogHostState, _open, provider, _show

### Community 147 - "export_assets.dart"
Cohesion: 0.17
Nodes (8): bold, ExportAssets, FontAssets, load, logo, medium, naskh, regular

### Community 148 - "sha256.dart"
Cohesion: 0.17
Nodes (10): bitLen, data, h, _k, map, msg, padded, _rotr (+2 more)

### Community 149 - "double get"
Cohesion: 0.17
Nodes (10): _cg, current, karat, opening, out, pin, purchased, sold (+2 more)

### Community 150 - "publish"
Cohesion: 0.17
Nodes (11): concurrency, cancel-in-progress, group, publish, name, permissions, contents, if (+3 more)

### Community 151 - "release-ios.yml"
Cohesion: 0.17
Nodes (11): concurrency, cancel-in-progress, group, name, on, push, workflow_dispatch, branches (+3 more)

### Community 152 - "settings_logic_test.dart"
Cohesion: 0.18
Nodes (6): UpdateAvailable, UpdateResult, UpdateUnknown, UpToDate, main, sale

### Community 153 - "security_page.dart"
Cohesion: 0.18
Nodes (8): _askNewPin, createState, _done, _err, _first, _msg, _NewPinSheet, _NewPinSheetState

### Community 154 - "parse_num.dart"
Cohesion: 0.17
Nodes (11): _arDigits, b, _faDigits, normDigits, parse, parseNum, s, _sep (+3 more)

### Community 155 - "sp_today_fx.dart"
Cohesion: 0.17
Nodes (8): _card, _faq, _noise, _num, page, parse, SpTodayFxParser, _tags

### Community 156 - "flutter_launcher_icons"
Cohesion: 0.17
Nodes (12): flutter_launcher_icons, adaptive_icon_background, adaptive_icon_foreground, adaptive_icon_foreground_inset, android, image_path, ios, remove_alpha_ios (+4 more)

### Community 157 - "check_live_auth.dart"
Cohesion: 0.17
Nodes (11): b1, c, email, key, main, r, res, s1 (+3 more)

### Community 159 - "about_page.dart"
Cohesion: 0.18
Nodes (6): AboutPage, _checking, _CheckResult, createState, _result, version

### Community 160 - "slide_transitions.dart"
Cohesion: 0.18
Nodes (6): kSlideCurve, kSlideDuration, kSlideParallax, slidePageTransitionsTheme, StartSideSlidePageTransitionsBuilder, transitionDuration

### Community 161 - "build"
Cohesion: 0.20
Nodes (10): developerEmailsProvider, invitesRepoProvider, _redeem, _ApproveJoinSheet, _ApproveJoinSheetState, build, JoinRequestsCard, joinRequestsProvider (+2 more)

### Community 163 - "customers_screen.dart"
Cohesion: 0.20
Nodes (3): createState, CustomersScreen, _q

### Community 165 - "steps"
Cohesion: 0.31
Nodes (10): steps, SITE_TOKEN, steps, steps, env, id, name, run (+2 more)

### Community 166 - "env"
Cohesion: 0.24
Nodes (10): env, BUILD, REQUIRED, SHOP, SUPABASE_ANON_KEY, SUPABASE_URL, TAG, VERSION (+2 more)

### Community 167 - "steps"
Cohesion: 0.27
Nodes (10): SITE_TOKEN, steps, steps, steps, env, id, if, name (+2 more)

### Community 168 - "with"
Cohesion: 0.20
Nodes (10): with, cache, channel, distribution, if-no-files-found, java-version, merge-multiple, name (+2 more)

### Community 169 - "purchases_providers.dart"
Cohesion: 0.22
Nodes (9): Purchase, allPurchasesProvider, build, BuyMonthNotifier, close, editing, open, PurchaseFormNotifier (+1 more)

### Community 170 - "pricesServiceProvider"
Cohesion: 0.20
Nodes (10): pricesServiceProvider, exportOptionsOf, _PriceEditForm, _PriceEditFormState, _refresh, _RefreshButton, _RefreshButtonState, _save (+2 more)

### Community 171 - "support_access_store.dart"
Cohesion: 0.20
Nodes (7): _hub, _key, load, store, SupportAccessStore, _visible, watch

### Community 172 - "dates.dart"
Cohesion: 0.20
Nodes (9): d, hmOf, monthLabel, p, parseYmd, _two, ymdOf, ymOf (+1 more)

### Community 173 - "gold_core/pubspec.yaml"
Cohesion: 0.20
Nodes (9): description, dev_dependencies, lints, test, environment, sdk, name, publish_to (+1 more)

### Community 174 - "@immutable"
Cohesion: 0.25
Nodes (7): ShopColors, ShopConfig, ShopTokens, SeasonalDecor, ExportData, ExportOptions, LockConfig

### Community 175 - "home_export_slot.dart"
Cohesion: 0.25
Nodes (6): build, createState, _HomeExport, homeExportSlotBuilder, _HomeExportState, _open

### Community 177 - "core/config/env.dart"
Cohesion: 0.22
Nodes (8): appBuild, demo, Env, n, resolveAppBuild, shop, supabaseAnonKey, supabaseUrl

### Community 178 - "make_app_icon.py"
Cohesion: 0.28
Nodes (3): compose(), emblem(), write_ico()

### Community 179 - "seed.dart"
Cohesion: 0.22
Nodes (6): customers, f, seedData, testAssets, testOptions, testShop

### Community 181 - "android"
Cohesion: 0.25
Nodes (8): if, needs, runs-on, timeout-minutes, jobs, android, prepare, runs-on

### Community 182 - "windows"
Cohesion: 0.25
Nodes (8): run, windows, shell, defaults, if, needs, runs-on, timeout-minutes

### Community 183 - "ios"
Cohesion: 0.25
Nodes (8): if, needs, runs-on, timeout-minutes, jobs, ios, prepare, runs-on

### Community 185 - "UpdateFlow"
Cohesion: 0.25
Nodes (8): UpdateDownloading, UpdateFailed, UpdateFlow, UpdateFlowInfo, UpdateIdle, UpdateInstalling, UpdateNeedsPermission, UpdateReady

### Community 186 - "dev_dependencies"
Cohesion: 0.25
Nodes (8): dev_dependencies, build_runner, drift_dev, flutter_launcher_icons, flutter_lints, flutter_test, test, sdk

### Community 187 - "flutter"
Cohesion: 0.25
Nodes (8): flutter, assets, fonts, uses-material-design, asset, family, fonts, weight

### Community 188 - "Point"
Cohesion: 0.21
Nodes (6): Point, x, y, Size, height, width

### Community 189 - "publish_ios"
Cohesion: 0.29
Nodes (7): publish_ios, permissions, contents, if, needs, permissions, runs-on

### Community 190 - "outputs"
Cohesion: 0.29
Nodes (7): build, go, required, shop, tag, version, outputs

### Community 191 - "with"
Cohesion: 0.29
Nodes (7): with, cache, channel, if-no-files-found, name, path, ref

### Community 192 - "outputs"
Cohesion: 0.29
Nodes (7): build, go, required, shop, tag, version, outputs

### Community 193 - "pubspec.yaml"
Cohesion: 0.29
Nodes (6): description, environment, sdk, name, publish_to, version

### Community 194 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 195 - "public.customer_debts"
Cohesion: 0.60
Nodes (5): customer_debts_customer_idx, customer_debts_log, customer_debts_shop_idx, customer_debts_stamp, public.customer_debts

### Community 197 - "required"
Cohesion: 0.40
Nodes (5): required, default, description, options, type

### Community 198 - "required"
Cohesion: 0.40
Nodes (5): required, default, description, options, type

### Community 199 - "js_num.dart"
Cohesion: 0.40
Nodes (4): f, jsFloorInt, jsIsFinite, jsRound

### Community 206 - "tags"
Cohesion: 0.50
Nodes (3): skip, tags, screenshots

### Community 207 - "android_preview"
Cohesion: 0.50
Nodes (4): default, description, type, android_preview

### Community 208 - "shop"
Cohesion: 0.50
Nodes (4): shop, default, description, required

### Community 209 - "AuthService"
Cohesion: 0.50
Nodes (4): AuthPermissions, AuthService, FakeAuthService, SupabaseAuthService

### Community 210 - "UpdateDownloader"
Cohesion: 0.50
Nodes (4): HttpUpdateDownloader, UpdateDownloader, _FakeDownloader, _HeldDownloader

### Community 211 - "UpdatePlatformOps"
Cohesion: 0.50
Nodes (4): RealUpdatePlatformOps, UpdatePlatformOps, _FakeOps, _ShotOps

### Community 213 - "ActivityRepository"
Cohesion: 0.67
Nodes (3): ActivityRepository, _FakeActivity, _RemoteActivity

### Community 214 - "AdminRepository"
Cohesion: 0.67
Nodes (3): AdminRepository, FakeAdminRepository, SupabaseAdminRepository

### Community 215 - "FreeVersionService"
Cohesion: 0.67
Nodes (3): FreeVersionService, FakeFreeVersionService, ProvisionFreeVersionService

### Community 216 - "InvitesRepository"
Cohesion: 0.67
Nodes (3): InvitesRepository, FakeInvitesRepository, SupabaseInvitesRepository

### Community 217 - "LicenseService"
Cohesion: 0.67
Nodes (3): LicenseService, FakeLicenseService, SupabaseLicenseService

### Community 218 - "SupportAccessService"
Cohesion: 0.67
Nodes (3): SupportAccessService, FakeSupportAccess, SupabaseSupportAccess

### Community 219 - "SyncService"
Cohesion: 0.67
Nodes (3): SyncService, FakeSyncService, SyncEngine

## Knowledge Gaps
- **2869 isolated node(s):** `accounts`, `activity`, `activityT`, `add`, `addDebt` (+2864 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 3494 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **31 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LiraMode` connect `settings.dart` to `format.dart`, `prices_card.dart`, `ui.dart`, `prices_page.dart`, `numbers.dart`, `export_models.dart`, `sales_providers.dart`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._
- **What connects `accounts`, `activity`, `activityT` to the rest of the system?**
  _2869 weakly-connected nodes found - possible missing edges._
- **Should `fake_backend.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.015710919088766692 - nodes in this community are weakly interconnected._
- **Why does `LicenseState` connect `admin_backend.dart` to `fake_admin.dart`, `admin.dart`, `data/providers.dart`?**
  _High betweenness centrality (0.007) - this node is a cross-community bridge._
- **Should `admin.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.021052631578947368 - nodes in this community are weakly interconnected._
- **Why does `SaleTotals` connect `sale_card.dart` to `report_stats.dart`, `sales_providers.dart`, `calc.dart`?**
  _High betweenness centrality (0.007) - this node is a cross-community bridge._
- **Should `contracts.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.021505376344086023 - nodes in this community are weakly interconnected._