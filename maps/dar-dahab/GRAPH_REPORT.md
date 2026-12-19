# Graph Report - gold-shop-app  (2026-12-19)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 5719 nodes · 8569 edges · 251 communities (226 shown, 25 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 17 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- fake_backend.dart
- contracts.dart
- admin.dart
- supabase_backend.dart
- ui.dart
- tools.dart
- session.dart
- records.dart
- package:flutter_riverpod/flutter_riverpod.dart
- data/providers.dart
- purchases_view.dart
- kit.dart
- workshops_view.dart
- fake_admin.dart
- sale_form_logic.dart
- router.dart
- pdf_report.dart
- day_picker_dialog.dart
- app_updater.dart
- GeneratedPluginRegistrant.swift
- fetch-prices-index.ts
- free_explainer.dart
- clockProvider
- write_lock.dart
- StatelessWidget
- orders_view.dart
- export_rows.dart
- sale_form.dart
- feature_store.dart
- doc_image.dart
- sales_providers.dart
- update_service.dart
- sale.dart
- package:gold_shop_app/data/data.dart
- prices_card.dart
- access_flow_test.dart
- package:material_ui/material_ui.dart
- admin_backend.dart
- debt_forms.dart
- write_lock_ui_test.dart
- format.dart
- admin_screen.dart
- steps
- backup_files.dart
- invoice_image.dart
- privacy_lists_test.dart
- preview_test.dart
- sales_screen.dart
- employees_page.dart
- ConsumerState
- models/prices.dart
- common.dart
- live_prices_service.dart
- dart:convert
- seasonal_theme_test.dart
- settings_screen.dart
- app_lock.dart
- updater_providers.dart
- numbers.dart
- deploy-functions.yml
- login_screen.dart
- settings.dart
- updater_test.dart
- ConsumerWidget
- backup_data.dart
- sync_queue.dart
- fake_tools.dart
- shopConfigProvider
- xlsx_report.dart
- snow_overlay.dart
- exchange_logic.dart
- prices_page.dart
- numbersMaskedProvider
- expenses_page.dart
- workshop_page.dart
- settings_providers.dart
- steps
- write_lock_banner.dart
- admin_presence.dart
- lock_gate.dart
- telegram_fx.dart
- State
- header_chips.dart
- pill_button.dart
- account_sheets.dart
- whats_new_sheet.dart
- locked_tool.dart
- calc.dart
- index.ts
- customer_picker.dart
- free_version_page.dart
- android
- words.dart
- gold_logo.dart
- whats_new_store.dart
- customer_records.dart
- report_stats.dart
- src/prices.dart
- core/config/shop_config.dart
- month_chart.dart
- payments.dart
- storage.dart
- admin_password.dart
- cash_logic.dart
- purchases.dart
- parsers.ts
- export_service.dart
- sale_card.dart
- update_sheet.dart
- free_logic.dart
- win32_window.cpp
- exchange_view.dart
- pages.yml
- privacy_mode_test.dart
- dependencies
- Win32Window
- update_manifests.py
- storage_page.dart
- about_page.dart
- workshop_screen.dart
- number_mask.dart
- password_field.dart
- required
- T
- desktop_panel.dart
- storage_banner.dart
- license_gate.dart
- home_header.dart
- main.dart
- seasonal_theme.dart
- reports_screen.dart
- derive_android_key.py
- file_delivery.dart
- seasonal_theme_store.dart
- lock_store.dart
- admin_events.dart
- stock_page.dart
- FlutterWindow
- env
- liberation_ribbon.dart
- List
- force_update_gate.dart
- workshop_rates_preview_test.dart
- customer_detail_screen.dart
- activity_page.dart
- export_card.dart
- static const
- snow_cap.dart
- customer_form.dart
- export_models.dart
- adaptive.dart
- core/theme/app_theme.dart
- shell.dart
- invoice_image_test.dart
- free_version.dart
- settings_logic_test.dart
- sp_today.dart
- tab_transitions.dart
- return
- manifest.json
- package:gold_shop_app/core/widgets/number_mask.dart
- utils.cpp
- VoidCallback
- package:gold_core/gold_core.dart
- Widget
- export_assets.dart
- sha256.dart
- double get
- release-ios.yml
- support_chat.dart
- admin_providers.dart
- parse_num.dart
- sp_today_fx.dart
- flutter_launcher_icons
- check_live_auth.dart
- @immutable
- web_token_web.dart
- bool get
- parsers_test.mjs
- MainActivity.kt
- generated_plugin_registrant.cc
- release_required
- slide_transitions.dart
- env
- steps
- app/routes.dart
- pricesServiceProvider
- dates.dart
- gold_core/pubspec.yaml
- dev_access_lock_test.dart
- _save
- home_export_slot.dart
- UpdateManifests
- _GoldShopAppState
- build
- make_app_icon.py
- day_picker_test.dart
- CustomPainter
- test_release_policy.py
- windows
- ios
- with
- invitesRepoProvider
- dev_dependencies
- flutter
- Point
- dart:async
- publish_ios
- outputs
- outputs
- pubspec.yaml
- analysis_options.yaml
- next_min_build
- required
- publish
- membersRepoProvider
- web_token_io.dart
- customers_logic_test.dart
- js_num.dart
- tags
- android_preview
- shop
- AuthService
- steps
- publish_site.sh
- ActivityRepository
- AdminRepository
- LicenseService
- PricesService
- SyncService
- PushService
- StorageService
- flutter
- flutter_localizations
- gold_core
- run.sh

## God Nodes (most connected - your core abstractions)
1. `todayProvider` - 38 edges
2. `clockProvider` - 31 edges
3. `shopConfigProvider` - 30 edges
4. `numbersMaskedProvider` - 28 edges
5. `_SettingsScreenState` - 25 edges
6. `dependencies` - 24 edges
7. `currentRoleProvider` - 24 edges
8. `pricesStateProvider` - 23 edges
9. `Win32Window` - 21 edges
10. `build` - 21 edges

## Surprising Connections (you probably didn't know these)
- `main` --references--> `shopConfigProvider`  [EXTRACTED]
  test/features/storage/storage_test.dart → lib/core/providers.dart
- `pump` --references--> `shopConfigProvider`  [EXTRACTED]
  test/features/storage/storage_test.dart → lib/core/providers.dart
- `_Clock` --implements--> `AppClock`  [EXTRACTED]
  test/data/write_lock_test.dart → lib/data/models/common.dart
- `_Clock` --implements--> `AppClock`  [EXTRACTED]
  test/features/admin/admin_logic_test.dart → lib/data/models/common.dart
- `_Recorder` --implements--> `FileDelivery`  [EXTRACTED]
  test/features/export/invoice_image_test.dart → lib/features/export/file_delivery.dart

## Import Cycles
- None detected.

## Communities (251 total, 25 thin omitted)

### Community 0 - "fake_backend.dart"
Cohesion: 0.01
Nodes (161): CashClosesRepository, CustomersRepository, ExpensesRepository, MembersRepository, PriceSnapshotsRepository, PurchasesRepository, SalesRepository, SettingsRepository (+153 more)

### Community 1 - "contracts.dart"
Cohesion: 0.02
Nodes (94): add, addDebt, addDebtPayment, addMove, adminMinPasswordLength, approve, approveUser, authEvents (+86 more)

### Community 2 - "admin.dart"
Cohesion: 0.02
Nodes (96): AccessStatus, active, activeTheme, added, addedByEmail, appVersion, at, AuthEventFilter (+88 more)

### Community 3 - "supabase_backend.dart"
Cohesion: 0.02
Nodes (84): appBuild, approve, appVersion, auth, _autoAskPush, b, changeEmail, changePassword (+76 more)

### Community 4 - "ui.dart"
Cohesion: 0.02
Nodes (77): align, amount, askConfirm, b, below, bold, BtnKind, build (+69 more)

### Community 5 - "tools.dart"
Cohesion: 0.03
Nodes (78): above, amount, b, base, below, _blank, _c, code (+70 more)

### Community 6 - "session.dart"
Cohesion: 0.03
Nodes (70): Role, accessExpiredAr, allSynced, AppUser, AuthErrorKind, AuthState, AuthStatus, blockedMessageAr (+62 more)

### Community 7 - "records.dart"
Cohesion: 0.03
Nodes (69): accessUntil, action, active, ActivityAction, activitySummary, addedBy, amount, amountUsd (+61 more)

### Community 8 - "package:flutter_riverpod/flutter_riverpod.dart"
Cohesion: 0.04
Nodes (44): balancesOf, by, _container, main, now, _shop, t, _addFromPicker (+36 more)

### Community 9 - "data/providers.dart"
Cohesion: 0.03
Nodes (55): InvitesRepository, SupportAccessService, FakeInvitesRepository, FakeSupportAccess, FakeSupportChat, activity, activityRepoProvider, admin (+47 more)

### Community 10 - "purchases_view.dart"
Cohesion: 0.04
Nodes (58): Purchase, ScrapDiscount, ScrapPurchase, scrapRepoProvider, allPurchasesProvider, allScrapProvider, buyMonthProvider, close (+50 more)

### Community 11 - "kit.dart"
Cohesion: 0.03
Nodes (58): actions, autofocus, backLabel, block, bold, BtnKind, BtnSize, build (+50 more)

### Community 12 - "workshops_view.dart"
Cohesion: 0.03
Nodes (60): MoveKind, WageBasis, WageUnit, Workshop, WorkshopBalance, WorkshopMove, _amount, bal (+52 more)

### Community 13 - "fake_admin.dart"
Cohesion: 0.03
Nodes (58): activeTheme, addedBy, approve, approveUser, authEvents, b, codes, confirmAccount (+50 more)

### Community 14 - "sale_form_logic.dart"
Cohesion: 0.03
Nodes (55): amountText, calc, cid, copyWith, currency, customerId, date, e (+47 more)

### Community 15 - "router.dart"
Cohesion: 0.04
Nodes (37): atLogin, authRedirect, build, buildRouter, dispose, refresh, SplashScreen, state (+29 more)

### Community 16 - "pdf_report.dart"
Cohesion: 0.04
Nodes (41): _Align, buildSalesPdf, bytes, _cardH, _colors, doc, endsWith, finishPage (+33 more)

### Community 17 - "day_picker_dialog.dart"
Cohesion: 0.04
Nodes (44): _autovalidate, build, _calendarKey, _calendarLandscapeSize, _calendarPortraitSize, color, _counts, createState (+36 more)

### Community 18 - "app_updater.dart"
Cohesion: 0.05
Nodes (45): canInstallPackages, _channel, clean, download, downloadDir, DownloadProgress, exitApp, file (+37 more)

### Community 19 - "GeneratedPluginRegistrant.swift"
Cohesion: 0.05
Nodes (21): app_links, Cocoa, Flutter, FlutterMacOS, Foundation, AppDelegate, SceneDelegate, RunnerTests (+13 more)

### Community 20 - "fetch-prices-index.ts"
Cohesion: 0.07
Nodes (44): CORS, cronSecret(), fetchFx(), Fx, FX_CARD, FX_FAQ, FX_POST_TITLE, FxParse (+36 more)

### Community 21 - "free_explainer.dart"
Cohesion: 0.04
Nodes (45): _apps, _AppScreen, at, badge, _bar, _c, caption, child (+37 more)

### Community 22 - "clockProvider"
Cohesion: 0.08
Nodes (44): AppShell, build, build, LiraAmount, clockProvider, currentRoleProvider, featureOpenProvider, pricesStateProvider (+36 more)

### Community 23 - "write_lock.dart"
Cohesion: 0.05
Nodes (40): activeGraceUntil, _change, clock, clockMessageAr, clockSkew, code, currentBuild, devAccess (+32 more)

### Community 24 - "StatelessWidget"
Cohesion: 0.05
Nodes (43): Extension on SmallText, AppInput, Badge2, CardTitle, ErrText, Field, GCard, HeroBox (+35 more)

### Community 25 - "orders_view.dart"
Cohesion: 0.05
Nodes (39): OrderKind, ShopOrder, ordersRepoProvider, _advance, build, _busy, createState, _delete (+31 more)

### Community 26 - "export_rows.dart"
Cohesion: 0.05
Nodes (42): base, buildComparison, buildLedger, buildPurchases, bw, c, cells, changeUsd (+34 more)

### Community 27 - "sale_form.dart"
Cohesion: 0.05
Nodes (40): PayLineDraft, SaleFormPreview, _addLine, amount, _amountFocus, _amounts, _bump, _busy (+32 more)

### Community 28 - "feature_store.dart"
Cohesion: 0.05
Nodes (38): apply, autoPrices, customOrders, defaultOpen, effective, Features, FeatureStore, _fetchedAt (+30 more)

### Community 29 - "doc_image.dart"
Cohesion: 0.05
Nodes (37): align, bd, bg, _C, card, cardTop, dark, decodeLogo (+29 more)

### Community 30 - "sales_providers.dart"
Cohesion: 0.07
Nodes (38): TodayNotifier, todayProvider, build, BuyMonthNotifier, ReportMonth, allSalesProvider, build, close (+30 more)

### Community 31 - "update_service.dart"
Cohesion: 0.05
Nodes (39): build, buildOf, check, client, comingSoon, currentVersion, downloadPageUrl, downloadUrl (+31 more)

### Community 32 - "sale.dart"
Cohesion: 0.05
Nodes (34): calc_, copyWith, counts, create, createdAt, createdBy, createdByEmail, customerId (+26 more)

### Community 33 - "package:gold_shop_app/data/data.dart"
Cohesion: 0.06
Nodes (20): activityPeople, filterActivity, main, make, sp, tg, main, mv0 (+12 more)

### Community 34 - "prices_card.dart"
Cohesion: 0.06
Nodes (33): b, _busy, chevron, _cream, createState, didUpdateWidget, dispose, _err (+25 more)

### Community 35 - "access_flow_test.dart"
Cohesion: 0.06
Nodes (28): BiometricAuth, LocalAuthBiometric, authenticate, available, line, m, main, _NoBiometric (+20 more)

### Community 36 - "package:material_ui/material_ui.dart"
Cohesion: 0.07
Nodes (18): build, note, PlaceholderView, title, alerts, _num, priceAlertHits, priceHitText (+10 more)

### Community 37 - "admin_backend.dart"
Cohesion: 0.06
Nodes (32): LicenseState, approveUser, authEvents, clock, confirmEmail, current, db, _hub (+24 more)

### Community 38 - "debt_forms.dart"
Cohesion: 0.06
Nodes (32): a, _amount, _amounts, build, _busy, createState, customer, _date (+24 more)

### Community 39 - "write_lock_ui_test.dart"
Cohesion: 0.06
Nodes (29): main, t0, main, advance, c, _Clock, l, load (+21 more)

### Community 40 - "format.dart"
Cohesion: 0.06
Nodes (35): b, body, d, digits, exp, _expand, f2, f4 (+27 more)

### Community 41 - "admin_screen.dart"
Cohesion: 0.07
Nodes (30): LicenseType, adminRepoProvider, seasonalThemeStoreProvider, _save, adminRun, _busy, createState, dispose (+22 more)

### Community 42 - "steps"
Cohesion: 0.08
Nodes (34): job, pool, steps, job, pool, steps, job, pool (+26 more)

### Community 43 - "backup_files.dart"
Cohesion: 0.06
Nodes (31): a, add, backupStamp, BackupZip, base, blank, body, book (+23 more)

### Community 44 - "invoice_image.dart"
Cohesion: 0.06
Nodes (28): _brandLine, buildInvoiceSpec, buildStatementSpec, cid, debts, deliver, delivery, fx (+20 more)

### Community 45 - "privacy_lists_test.dart"
Cohesion: 0.06
Nodes (26): DataException, AuthException, UpdateDownloadException, main, _Clock, main, now, t (+18 more)

### Community 46 - "preview_test.dart"
Cohesion: 0.06
Nodes (33): authenticate, available, base, canInstallPackages, _desktop, download, downloadDir, exitApp (+25 more)

### Community 47 - "sales_screen.dart"
Cohesion: 0.07
Nodes (21): build, CustomerDetailScreen, customerDebtsProvider, customerProvider, customerPurchasesProvider, customerSalesProvider, mainSegmentProvider, _BarDelegate (+13 more)

### Community 48 - "employees_page.dart"
Cohesion: 0.06
Nodes (30): JoinRequest, UnconfirmedStaff, accessUntilLabel, AccessUntilPicker, account, _busy, code, createState (+22 more)

### Community 49 - "ConsumerState"
Cohesion: 0.08
Nodes (28): AdminMember, PendingUser, ShopLicense, _act, _addMember, _AddMemberSheet, _AddMemberSheetState, _approve (+20 more)

### Community 50 - "models/prices.dart"
Cohesion: 0.06
Nodes (30): convSide, copyWith, fallbackNotice, formatChanged, formatChangedMessage, fromJson, fromKey, fromRow (+22 more)

### Community 51 - "common.dart"
Cohesion: 0.07
Nodes (31): AppClock, AppClockX, b, code, contains, DateRange, day, dtOrNull (+23 more)

### Community 52 - "live_prices_service.dart"
Cohesion: 0.06
Nodes (30): PricesState, c, clearManual, clock, dispose, Fetch, _fetchFx, fromResponse (+22 more)

### Community 53 - "dart:convert"
Cohesion: 0.07
Nodes (22): RoleSelect, _answer, b, main, _now, _pump, pumpAndSettle, pumpWidget (+14 more)

### Community 54 - "seasonal_theme_test.dart"
Cohesion: 0.07
Nodes (20): createState, didChangeAppLifecycleState, dispose, _midnight, _recheck, _refreshToday, router, _scheduleMidnight (+12 more)

### Community 55 - "settings_screen.dart"
Cohesion: 0.06
Nodes (20): supportAccessServiceProvider, badge, chevron, createState, _EyeToggle, _Group, _GroupTile, icon (+12 more)

### Community 56 - "app_lock.dart"
Cohesion: 0.06
Nodes (24): _auth, authenticate, _available, _bio, BiometricKind, _busy, checkPin, _config (+16 more)

### Community 57 - "updater_providers.dart"
Cohesion: 0.07
Nodes (27): UpdatePlatform, AppUpdater, build, formatMb, grace, install, _installing, _isCurrent (+19 more)

### Community 58 - "numbers.dart"
Cohesion: 0.07
Nodes (25): align, child, children, color, gap, grams, label, mode (+17 more)

### Community 59 - "deploy-functions.yml"
Cohesion: 0.07
Nodes (29): concurrency, cancel-in-progress, group, env, runs-on, steps, timeout-minutes, ALL_SECRETS (+21 more)

### Community 60 - "login_screen.dart"
Cohesion: 0.07
Nodes (26): authServiceProvider, _logout, _busy, _code, createState, dispose, _email, _emailMode (+18 more)

### Community 61 - "settings.dart"
Cohesion: 0.07
Nodes (25): autoRefresh, convSide, copyWith, expenseCategories, extra, fromKey, fromKv, key (+17 more)

### Community 62 - "updater_test.dart"
Cohesion: 0.07
Nodes (25): _apk, authenticate, available, bytes, c, calls, canInstall, canInstallPackages (+17 more)

### Community 63 - "ConsumerWidget"
Cohesion: 0.10
Nodes (23): _PurchaseList, openSaleCardProvider, saleFormProvider, saleModeProvider, scopeSalesProvider, SaleCard, _Results, build (+15 more)

### Community 64 - "backup_data.dart"
Cohesion: 0.07
Nodes (28): BackupData, BackupTable, balances, byDate, closes, collectBackup, columns, cust (+20 more)

### Community 65 - "sync_queue.dart"
Cohesion: 0.08
Nodes (26): attempts, data, dir, enqueue, error, _f, FileStore, flush (+18 more)

### Community 66 - "fake_tools.dart"
Cohesion: 0.07
Nodes (26): OrdersRepository, ScrapRepository, WorkshopRepository, FakeBackend, add, addMove, b, _canSee (+18 more)

### Community 67 - "shopConfigProvider"
Cohesion: 0.12
Nodes (27): build, DesktopSidePanel, shopConfigProvider, build, FreeBadge, freeVersionServiceProvider, supportNumbersVisibleProvider, AboutPage (+19 more)

### Community 68 - "xlsx_report.dart"
Cohesion: 0.07
Nodes (24): all, blank, book, buildLedgerXlsx, _cell, cm, d2, _fill (+16 more)

### Community 69 - "snow_overlay.dart"
Cohesion: 0.07
Nodes (23): build, child, createState, didChangeAppLifecycleState, dispose, enabled, _Flake, flakeCount (+15 more)

### Community 70 - "exchange_logic.dart"
Cohesion: 0.07
Nodes (24): buildExchange, d, difference, direct, ex, excess, excessGrams, excessPerGram (+16 more)

### Community 71 - "prices_page.dart"
Cohesion: 0.08
Nodes (26): _c, createState, _ctl, current, dispose, _error, freshness, fx (+18 more)

### Community 72 - "numbersMaskedProvider"
Cohesion: 0.10
Nodes (23): build, cashClosesRepoProvider, numbersMaskedProvider, CashBucket, bucket, _BucketRow, _BucketRowState, build (+15 more)

### Community 73 - "expenses_page.dart"
Cohesion: 0.09
Nodes (24): Expense, expensesRepoProvider, _add, _amount, build, _cat, createState, _date (+16 more)

### Community 74 - "workshop_page.dart"
Cohesion: 0.10
Nodes (22): StatementLine, workshopRepoProvider, backLabel, build, child, createState, _deleteMove, _deleteWorkshop (+14 more)

### Community 75 - "settings_providers.dart"
Cohesion: 0.09
Nodes (19): UpdateChecker, _askNewPin, build, createState, _done, _err, _first, _msg (+11 more)

### Community 76 - "steps"
Cohesion: 0.08
Nodes (24): runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, jobs, check (+16 more)

### Community 77 - "write_lock_banner.dart"
Cohesion: 0.12
Nodes (23): initState, authStateProvider, dataBackendProvider, licenseServiceProvider, licenseStateProvider, writeLockProvider, writeLockReasonProvider, build (+15 more)

### Community 78 - "admin_presence.dart"
Cohesion: 0.09
Nodes (22): PresenceEntry, ago, b, build, createState, d, didChangeAppLifecycleState, dispose (+14 more)

### Community 79 - "lock_gate.dart"
Cohesion: 0.09
Nodes (20): AuthRefresh, AppLockController, AppLockGate, _AppLockGateState, _bio, _c, child, controller (+12 more)

### Community 80 - "telegram_fx.dart"
Cohesion: 0.09
Nodes (21): FxRate, buy, FxFormatError, FxMissing, FxOk, FxParse, fxPostTitle, hashCode (+13 more)

### Community 81 - "State"
Cohesion: 0.14
Nodes (20): SlidingBranchContainer, _SlidingBranchContainerState, SnowField, _SnowFieldState, PasswordField, _PasswordFieldState, RoundIconButton, _RoundIconButtonState (+12 more)

### Community 82 - "header_chips.dart"
Cohesion: 0.11
Nodes (20): activeSeasonalThemeProvider, _AccountSheet, _AccountSheetState, build, _busy, child, createState, expand (+12 more)

### Community 83 - "pill_button.dart"
Cohesion: 0.08
Nodes (23): build, busy, createState, didChangeDependencies, didUpdateWidget, dispose, expand, fontSize (+15 more)

### Community 84 - "account_sheets.dart"
Cohesion: 0.09
Nodes (23): AccountCard, _authErr, build, _busy, controller, createState, ctx, dispose (+15 more)

### Community 85 - "whats_new_sheet.dart"
Cohesion: 0.10
Nodes (18): whatsNewProvider, build, createState, _ctl, dispose, _ended, _failed, initState (+10 more)

### Community 86 - "locked_tool.dart"
Cohesion: 0.09
Nodes (22): about, build, child, createState, _down, icon, LockBadge, locked (+14 more)

### Community 87 - "calc.dart"
Cohesion: 0.08
Nodes (22): base, calc_, count, f, fee, feeGrams, finite, grossGrams (+14 more)

### Community 88 - "index.ts"
Cohesion: 0.13
Nodes (19): CORS, cronSecret(), get(), jumped(), memo, near(), page(), pmaEnabled() (+11 more)

### Community 89 - "customer_picker.dart"
Cohesion: 0.10
Nodes (20): accent, _AddNew, _Chosen, createState, digits, dispose, id, matchCustomers (+12 more)

### Community 90 - "free_version_page.dart"
Cohesion: 0.09
Nodes (16): _bar, c, createState, dispose, _done, _error, FreeVersionPage, _FreeVersionPageState (+8 more)

### Community 91 - "android"
Cohesion: 0.09
Nodes (22): if, needs, permissions, runs-on, timeout-minutes, concurrency, cancel-in-progress, group (+14 more)

### Community 92 - "words.dart"
Cohesion: 0.09
Nodes (20): _below1000, c, dayNameAr, daysAr, gi, h, _hunds, i (+12 more)

### Community 93 - "gold_logo.dart"
Cohesion: 0.09
Nodes (22): _angle, animate, aspect, _bandProgress, _bandShader, _bandVisible, _baseShader, _c (+14 more)

### Community 94 - "whats_new_store.dart"
Cohesion: 0.09
Nodes (21): apply, build, _hub, items, _key, load, markSeen, _save (+13 more)

### Community 95 - "customer_records.dart"
Cohesion: 0.09
Nodes (22): again, build, _busy, confirmDeleteCustomer, createState, _date, dispose, _error (+14 more)

### Community 96 - "report_stats.dart"
Cohesion: 0.09
Nodes (22): byI, byK, compare, d, expenses, grossProfit, ItemRank, items (+14 more)

### Community 97 - "src/prices.dart"
Cohesion: 0.09
Nodes (22): buy, byKarat, fromJson, GoldPrices, hashCode, KaratPrice, karats, operator (+14 more)

### Community 98 - "core/config/shop_config.dart"
Cohesion: 0.09
Nodes (16): colors, copyWith, customerNo, fromJson, googleEnabled, hasBackend, hasHub, _hex (+8 more)

### Community 99 - "month_chart.dart"
Cohesion: 0.09
Nodes (19): build, c, chartValue, geometry, masked, MonthChart, monthRow, negBottom (+11 more)

### Community 100 - "payments.dart"
Cohesion: 0.09
Nodes (20): amount, b, code, Currency, fromCode, fromJson, fromKey, isChange (+12 more)

### Community 101 - "storage.dart"
Cohesion: 0.09
Nodes (20): critPct, dataBytes, dbBytes, fromJson, level, limitBytes, logsBytes, oldestLogAt (+12 more)

### Community 102 - "admin_password.dart"
Cohesion: 0.10
Nodes (20): AdminAccountMenu, build, _busy, _confirm, confirmed, createState, dispose, email (+12 more)

### Community 103 - "cash_logic.dart"
Cohesion: 0.09
Nodes (21): alwaysShown, bucketKeyOf, cashBuckets, cashDiff, closeDifferences, currency, diffText, exp (+13 more)

### Community 104 - "purchases.dart"
Cohesion: 0.09
Nodes (21): avg, boughtV, boughtW, date, diff, extra, m, MonthCompare (+13 more)

### Community 105 - "parsers.ts"
Cohesion: 0.12
Nodes (21): Fx, FX_CARD, FX_FAQ, FxParse, karatOf(), KaratPrice, KARATS, normDigits() (+13 more)

### Community 106 - "export_service.dart"
Cohesion: 0.10
Nodes (13): c, cu, customers, e, emit, expenses, message, ok (+5 more)

### Community 107 - "sale_card.dart"
Cohesion: 0.10
Nodes (18): build, CustomerPickerField, customersProvider, build, _CustomerLine, date, DayRow, expanded (+10 more)

### Community 108 - "update_sheet.dart"
Cohesion: 0.13
Nodes (18): appUpdaterProvider, knownUpdateProvider, updateBadgeProvider, autoInstall, build, child, createState, didChangeAppLifecycleState (+10 more)

### Community 109 - "free_logic.dart"
Cohesion: 0.10
Nodes (16): enable, permission, d, days, expired, fraction, FreeLeft, freePeriod (+8 more)

### Community 110 - "win32_window.cpp"
Cohesion: 0.14
Nodes (8): EnableNonClientDpiScaling, Scale(), Win32Window::Win32Window(), WindowClassRegistrar, class_registered_, WindowClassRegistrar::GetWindowClass(), instance_, WindowClassRegistrar::UnregisterWindowClass()

### Community 111 - "exchange_view.dart"
Cohesion: 0.10
Nodes (18): _autoPrice, _busy, _calc, _changed, createState, _customerId, _date, dispose (+10 more)

### Community 112 - "pages.yml"
Cohesion: 0.10
Nodes (20): concurrency, cancel-in-progress, group, runs-on, steps, SITE_TOKEN, jobs, deploy (+12 more)

### Community 113 - "privacy_mode_test.dart"
Cohesion: 0.10
Nodes (18): _asDeveloper, authenticate, available, _count, _devMember, _leaks, main, _num (+10 more)

### Community 114 - "dependencies"
Cohesion: 0.10
Nodes (21): dependencies, cupertino_icons, drift, drift_flutter, excel, flutter_riverpod, go_router, intl (+13 more)

### Community 115 - "Win32Window"
Cohesion: 0.18
Nodes (5): EnableFullDpiSupportIfAvailable(), Win32Window, child_content_, quit_on_close_, window_handle_

### Community 116 - "update_manifests.py"
Cohesion: 0.15
Nodes (7): _as_bool(), file_required(), parse_override(), find(), load(), pubspec_build(), save()

### Community 117 - "storage_page.dart"
Cohesion: 0.12
Nodes (14): storageServiceProvider, _backup, _busy, createState, _keepDays, _keepLabel, _offerBackup, _prune (+6 more)

### Community 118 - "about_page.dart"
Cohesion: 0.11
Nodes (13): WhatsNewItem, _checking, _CheckResult, createState, _result, version, defaultWhatsNewVideoUrl, item (+5 more)

### Community 119 - "workshop_screen.dart"
Cohesion: 0.11
Nodes (16): build, createState, _examples, last, _locked, _lockedTap, _MoveLook, name (+8 more)

### Community 120 - "number_mask.dart"
Cohesion: 0.11
Nodes (18): child, createState, dispose, HiddenDataCard, hiddenDataText, listsHidden, m, margin (+10 more)

### Community 121 - "password_field.dart"
Cohesion: 0.10
Nodes (14): autofillHints, build, controller, createState, decoration, fieldKey, focusNode, hideLabel (+6 more)

### Community 122 - "required"
Cohesion: 0.10
Nodes (20): default, description, type, android_preview, required, shop, on, push (+12 more)

### Community 123 - "T"
Cohesion: 0.18
Nodes (20): steps, SITE_TOKEN, T, steps, steps, env, id, if (+12 more)

### Community 124 - "desktop_panel.dart"
Cohesion: 0.12
Nodes (12): BottomNav, build, _icon, index, locked, onTap, tabs, index (+4 more)

### Community 125 - "storage_banner.dart"
Cohesion: 0.13
Nodes (18): AccountChip, currentUserProvider, adminShopsProvider, _AdminScreenState, build, _logout, build, child (+10 more)

### Community 126 - "license_gate.dart"
Cohesion: 0.10
Nodes (19): LicenseCheck, LicenseInfo, check, checking, child, createState, d, date (+11 more)

### Community 127 - "home_header.dart"
Cohesion: 0.10
Nodes (12): _chips, compact, height, _openFreeVersion, _app, b, c, _container (+4 more)

### Community 128 - "main.dart"
Cohesion: 0.11
Nodes (6): build, ConfigErrorApp, info, main, overrides, shop

### Community 129 - "seasonal_theme.dart"
Cohesion: 0.11
Nodes (16): ShopTokensX, buildShopTheme, copyWith, id, lerp, nameAr, palette, parse (+8 more)

### Community 130 - "reports_screen.dart"
Cohesion: 0.13
Nodes (11): exportDataProvider, _Body, build, _Card, child, cur, data, desktop (+3 more)

### Community 131 - "derive_android_key.py"
Cohesion: 0.18
Nodes (5): derive(), Drbg, is_probable_prime(), main(), prime()

### Community 132 - "file_delivery.dart"
Cohesion: 0.12
Nodes (15): runExport, base, cancelled, deliver, DeliveryResult, FileDelivery, fileDeliveryProvider, _isDesktop (+7 more)

### Community 133 - "seasonal_theme_store.dart"
Cohesion: 0.11
Nodes (17): active, current, enabled, hashCode, _hub, _key, load, operator (+9 more)

### Community 134 - "lock_store.dart"
Cohesion: 0.12
Nodes (18): any, biometric, _cfg, copyWith, _defaultFile, face, FileLockStore, finger (+10 more)

### Community 135 - "admin_events.dart"
Cohesion: 0.12
Nodes (14): AuthEvent, AuthEventsSection, _AuthEventsSectionState, build, createState, _days, dispose, e (+6 more)

### Community 136 - "stock_page.dart"
Cohesion: 0.12
Nodes (15): canEdit, _commit, createState, _ctl, dispose, _draft, _fmt, _focus (+7 more)

### Community 137 - "FlutterWindow"
Cohesion: 0.12
Nodes (4): FlutterWindow, flutter_controller_, FlutterWindow::FlutterWindow(), project_

### Community 138 - "env"
Cohesion: 0.17
Nodes (18): env, env, ANDROID_KEY_ALIAS, ANDROID_KEY_PASSWORD, ANDROID_KEY_SEED, ANDROID_KEYSTORE_BASE64, ANDROID_KEYSTORE_PASSWORD, BUILD (+10 more)

### Community 139 - "liberation_ribbon.dart"
Cohesion: 0.11
Nodes (15): build, _center, child, _edge, LiberationRibbon, _n, _normal, _p0 (+7 more)

### Community 140 - "List"
Cohesion: 0.13
Nodes (16): supportChatProvider, _Bubble, build, _busy, createState, dispose, _error, initState (+8 more)

### Community 141 - "force_update_gate.dart"
Cohesion: 0.12
Nodes (14): UpdateInfo, forcedUpdateProvider, KnownUpdate, build, _checking, child, createState, didChangeAppLifecycleState (+6 more)

### Community 142 - "workshop_rates_preview_test.dart"
Cohesion: 0.11
Nodes (16): authenticate, available, f, families, icons, _loadFonts, main, out (+8 more)

### Community 143 - "customer_detail_screen.dart"
Cohesion: 0.12
Nodes (10): Debt, Sale, customerId, debt, onEdit, onInvoice, sale, _SaleTile (+2 more)

### Community 144 - "activity_page.dart"
Cohesion: 0.13
Nodes (14): ActivityEntry, _actions, ActivityPage, _ActivityPageState, build, _chips, createState, entry (+6 more)

### Community 145 - "export_card.dart"
Cohesion: 0.12
Nodes (15): ExportKind, ExportOutcome, build, _busy, createState, didUpdateWidget, ExportCard, _ExportCardState (+7 more)

### Community 146 - "static const"
Cohesion: 0.12
Nodes (13): appBuild, demo, Env, n, resolveAppBuild, shop, supabaseAnonKey, supabaseUrl (+5 more)

### Community 147 - "snow_cap.dart"
Cohesion: 0.12
Nodes (15): build, buildPath, child, fillColor, _forSize, h, paint, _path (+7 more)

### Community 148 - "customer_form.dart"
Cohesion: 0.13
Nodes (16): Customer, customersRepoProvider, build, createState, customer, _CustomerForm, _CustomerFormState, dispose (+8 more)

### Community 149 - "export_models.dart"
Cohesion: 0.12
Nodes (16): c, compareSales, customerNameOf, customerNames, defaultRate, empty, expenses, itemLabel (+8 more)

### Community 150 - "adaptive.dart"
Cohesion: 0.13
Nodes (13): barrierDismissible, build, createState, cursor, desktopBreakpoint, desktopDialogWidth, desktopPageWidth, _hover (+5 more)

### Community 151 - "core/theme/app_theme.dart"
Cohesion: 0.12
Nodes (13): AppFonts, base, body, buildTheme, c, copyWith, heading, lerp (+5 more)

### Community 152 - "shell.dart"
Cohesion: 0.13
Nodes (9): activeIcon, allTabs, AppTab, branch, label, settingsBranch, shell, tabsFor (+1 more)

### Community 153 - "invoice_image_test.dart"
Cohesion: 0.13
Nodes (10): bytes, d, deliver, _DiskBundle, l, load, _loadFont, main (+2 more)

### Community 154 - "free_version.dart"
Cohesion: 0.13
Nodes (12): FreeVersionService, FakeFreeVersionService, _ch, expiry, _hasProfile, isIos, kRenewShortcutName, platformFreeVersion (+4 more)

### Community 155 - "settings_logic_test.dart"
Cohesion: 0.16
Nodes (7): UpdateAvailable, UpdateResult, UpdateUnknown, UpToDate, main, main, sale

### Community 156 - "sp_today.dart"
Cohesion: 0.14
Nodes (13): byKarat, _card, _comment, detail, fetch, GoldPageParser, GoldPriceSource, page (+5 more)

### Community 157 - "tab_transitions.dart"
Cohesion: 0.14
Nodes (10): _anim, build, children, createState, currentIndex, didUpdateWidget, dispose, _enterSide (+2 more)

### Community 158 - "return"
Cohesion: 0.14
Nodes (12): d, digits, filterCustomers, invoiceText, null, open, owed, q (+4 more)

### Community 159 - "manifest.json"
Cohesion: 0.14
Nodes (13): background_color, dir, display, icons, id, lang, name, orientation (+5 more)

### Community 160 - "package:gold_shop_app/core/widgets/number_mask.dart"
Cohesion: 0.18
Nodes (6): customerBalancesProvider, build, createState, CustomersScreen, _CustomersScreenState, _q

### Community 161 - "utils.cpp"
Cohesion: 0.19
Nodes (4): wWinMain(), CreateAndAttachConsole(), GetCommandLineArguments(), Utf8FromUtf16()

### Community 162 - "VoidCallback"
Cohesion: 0.15
Nodes (11): biometricLabel, _buf, build, createState, didUpdateWidget, dispose, errorTick, onBiometric (+3 more)

### Community 163 - "package:gold_core/gold_core.dart"
Cohesion: 0.19
Nodes (9): GoldFormatError, GoldOk, GoldParse, main, pdfSales, base, _fixture, main (+1 more)

### Community 165 - "Widget"
Cohesion: 0.21
Nodes (7): build, createState, DesktopFormDialogHost, _DesktopFormDialogHostState, _open, provider, _show

### Community 166 - "export_assets.dart"
Cohesion: 0.17
Nodes (8): bold, ExportAssets, FontAssets, load, logo, medium, naskh, regular

### Community 167 - "sha256.dart"
Cohesion: 0.17
Nodes (10): bitLen, data, h, _k, map, msg, padded, _rotr (+2 more)

### Community 168 - "double get"
Cohesion: 0.17
Nodes (10): _cg, current, karat, opening, out, pin, purchased, sold (+2 more)

### Community 169 - "release-ios.yml"
Cohesion: 0.17
Nodes (11): concurrency, cancel-in-progress, group, name, on, push, workflow_dispatch, branches (+3 more)

### Community 170 - "support_chat.dart"
Cohesion: 0.17
Nodes (10): at, body, fromDeveloper, fromJson, id, readAt, send, supportMaxLength (+2 more)

### Community 171 - "admin_providers.dart"
Cohesion: 0.23
Nodes (11): AdminMembersSection, build, adminDate, adminDateTime, adminMembersProvider, adminPendingProvider, adminUnconfirmedProvider, chk (+3 more)

### Community 172 - "parse_num.dart"
Cohesion: 0.17
Nodes (11): _arDigits, b, _faDigits, normDigits, parse, parseNum, s, _sep (+3 more)

### Community 173 - "sp_today_fx.dart"
Cohesion: 0.17
Nodes (8): _card, _faq, _noise, _num, page, parse, SpTodayFxParser, _tags

### Community 174 - "flutter_launcher_icons"
Cohesion: 0.17
Nodes (12): flutter_launcher_icons, adaptive_icon_background, adaptive_icon_foreground, adaptive_icon_foreground_inset, android, image_path, ios, remove_alpha_ios (+4 more)

### Community 175 - "check_live_auth.dart"
Cohesion: 0.17
Nodes (11): b1, c, email, key, main, r, res, s1 (+3 more)

### Community 176 - "@immutable"
Cohesion: 0.20
Nodes (9): ShopColors, ShopConfig, ShopTokens, SeasonalDecor, StorageStatus, ExportData, ExportOptions, LockConfig (+1 more)

### Community 177 - "web_token_web.dart"
Cohesion: 0.24
Nodes (8): _autoAsk, _permission, _supported, _token, webPushAutoAsk, webPushPermission, webPushSupported, webPushToken

### Community 178 - "bool get"
Cohesion: 0.18
Nodes (7): _hub, _key, load, store, SupportAccessStore, _visible, watch

### Community 180 - "parsers_test.mjs"
Cohesion: 0.20
Nodes (4): fetchFx(), FX_POST_TITLE, parseSpFx(), telegramPreviewPosts()

### Community 184 - "slide_transitions.dart"
Cohesion: 0.20
Nodes (6): kSlideCurve, kSlideDuration, kSlideParallax, slidePageTransitionsTheme, StartSideSlidePageTransitionsBuilder, transitionDuration

### Community 185 - "env"
Cohesion: 0.24
Nodes (10): env, BUILD, REQUIRED, SHOP, SUPABASE_ANON_KEY, SUPABASE_URL, TAG, VERSION (+2 more)

### Community 186 - "steps"
Cohesion: 0.27
Nodes (10): SITE_TOKEN, steps, steps, steps, env, id, if, name (+2 more)

### Community 187 - "app/routes.dart"
Cohesion: 0.20
Nodes (9): admin, customers, login, main, reports, Routes, settings, splash (+1 more)

### Community 188 - "pricesServiceProvider"
Cohesion: 0.20
Nodes (10): pricesServiceProvider, exportOptionsOf, _PriceEditForm, _PriceEditFormState, _refresh, _RefreshButton, _RefreshButtonState, _save (+2 more)

### Community 189 - "dates.dart"
Cohesion: 0.20
Nodes (9): d, hmOf, monthLabel, p, parseYmd, _two, ymdOf, ymOf (+1 more)

### Community 190 - "gold_core/pubspec.yaml"
Cohesion: 0.20
Nodes (9): description, dev_dependencies, lints, test, environment, sdk, name, publish_to (+1 more)

### Community 191 - "dev_access_lock_test.dart"
Cohesion: 0.20
Nodes (9): advance, c, l, load, main, now, s, t (+1 more)

### Community 192 - "_save"
Cohesion: 0.31
Nodes (7): stockRepoProvider, _autoPrice, _lastFee, _save, build, StockPage, stockOpeningProvider

### Community 193 - "home_export_slot.dart"
Cohesion: 0.25
Nodes (6): build, createState, _HomeExport, homeExportSlotBuilder, _HomeExportState, _open

### Community 195 - "_GoldShopAppState"
Cohesion: 0.22
Nodes (7): build, GoldShopApp, _GoldShopAppState, on, seasonalRefreshEvery, shownSeasonalThemeProvider, watch

### Community 196 - "build"
Cohesion: 0.25
Nodes (9): developerEmailsProvider, build, EmployeesPage, _EmployeesPageState, JoinRequestsCard, joinRequestsProvider, UnconfirmedStaffCard, unconfirmedStaffProvider (+1 more)

### Community 197 - "make_app_icon.py"
Cohesion: 0.28
Nodes (3): compose(), emblem(), write_ico()

### Community 198 - "day_picker_test.dart"
Cohesion: 0.25
Nodes (4): _host, main, _rings, _shop

### Community 199 - "CustomPainter"
Cohesion: 0.25
Nodes (7): _RibbonPainter, SnowCapPainter, SnowPainter, _StarPainter, _GPainter, MonthChartPainter, SalesRingPainter

### Community 201 - "windows"
Cohesion: 0.25
Nodes (8): run, windows, shell, defaults, if, needs, runs-on, timeout-minutes

### Community 202 - "ios"
Cohesion: 0.25
Nodes (8): if, needs, runs-on, timeout-minutes, jobs, ios, prepare, runs-on

### Community 203 - "with"
Cohesion: 0.25
Nodes (8): with, cache, channel, if-no-files-found, name, path, ref, retention-days

### Community 205 - "invitesRepoProvider"
Cohesion: 0.25
Nodes (8): invitesRepoProvider, _redeem, _ApproveJoinSheet, _ApproveJoinSheetState, _ConfirmAccountSheet, _ConfirmAccountSheetState, _save, showInviteQr

### Community 206 - "dev_dependencies"
Cohesion: 0.25
Nodes (8): dev_dependencies, build_runner, drift_dev, flutter_launcher_icons, flutter_lints, flutter_test, test, sdk

### Community 207 - "flutter"
Cohesion: 0.25
Nodes (8): flutter, assets, fonts, uses-material-design, asset, family, fonts, weight

### Community 208 - "Point"
Cohesion: 0.21
Nodes (6): Point, x, y, Size, height, width

### Community 209 - "dart:async"
Cohesion: 0.33
Nodes (4): ChangeHub, _changes, dispose, notify

### Community 210 - "publish_ios"
Cohesion: 0.29
Nodes (7): publish_ios, permissions, contents, if, needs, permissions, runs-on

### Community 211 - "outputs"
Cohesion: 0.29
Nodes (7): build, go, required, shop, tag, version, outputs

### Community 212 - "outputs"
Cohesion: 0.29
Nodes (7): build, go, required, shop, tag, version, outputs

### Community 213 - "pubspec.yaml"
Cohesion: 0.29
Nodes (6): description, environment, sdk, name, publish_to, version

### Community 214 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 215 - "next_min_build"
Cohesion: 0.40
Nodes (3): _int(), next_min_build(), NextMinBuild

### Community 217 - "required"
Cohesion: 0.40
Nodes (5): required, default, description, options, type

### Community 218 - "publish"
Cohesion: 0.40
Nodes (5): publish, if, needs, permissions, runs-on

### Community 219 - "membersRepoProvider"
Cohesion: 0.40
Nodes (5): membersRepoProvider, _editAccess, _invite, _remove, _setRole

### Community 220 - "web_token_io.dart"
Cohesion: 0.40
Nodes (4): webPushAutoAsk, webPushPermission, webPushSupported, webPushToken

### Community 221 - "customers_logic_test.dart"
Cohesion: 0.40
Nodes (3): all, cb, main

### Community 222 - "js_num.dart"
Cohesion: 0.40
Nodes (4): f, jsFloorInt, jsIsFinite, jsRound

### Community 223 - "tags"
Cohesion: 0.50
Nodes (3): skip, tags, screenshots

### Community 224 - "android_preview"
Cohesion: 0.50
Nodes (4): default, description, type, android_preview

### Community 225 - "shop"
Cohesion: 0.50
Nodes (4): shop, default, description, required

### Community 226 - "AuthService"
Cohesion: 0.50
Nodes (4): AuthPermissions, AuthService, FakeAuthService, SupabaseAuthService

### Community 227 - "steps"
Cohesion: 0.50
Nodes (3): steps, displayName, pwsh

### Community 229 - "ActivityRepository"
Cohesion: 0.67
Nodes (3): ActivityRepository, _FakeActivity, _RemoteActivity

### Community 230 - "AdminRepository"
Cohesion: 0.67
Nodes (3): AdminRepository, FakeAdminRepository, SupabaseAdminRepository

### Community 231 - "LicenseService"
Cohesion: 0.67
Nodes (3): LicenseService, FakeLicenseService, SupabaseLicenseService

### Community 232 - "PricesService"
Cohesion: 0.67
Nodes (3): PricesService, FakePricesService, LivePricesService

### Community 233 - "SyncService"
Cohesion: 0.67
Nodes (3): SyncService, FakeSyncService, SyncEngine

### Community 234 - "PushService"
Cohesion: 0.67
Nodes (3): FakePush, PushService, SupabasePush

### Community 235 - "StorageService"
Cohesion: 0.67
Nodes (3): FakeStorageService, StorageService, SupabaseStorageService

## Knowledge Gaps
- **3498 isolated node(s):** `accounts`, `activity`, `activityT`, `add`, `addDebt` (+3493 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 4149 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **25 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `T` connect `T` to `supabase_backend.dart`, `ui.dart`, `admin_backend.dart`, `Widget`, `kit.dart`, `static const`, `adaptive.dart`, `slide_transitions.dart`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **What connects `accounts`, `activity`, `activityT` to the rest of the system?**
  _3498 weakly-connected nodes found - possible missing edges._
- **Should `fake_backend.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.012868472243004638 - nodes in this community are weakly interconnected._
- **Why does `LiraMode` connect `settings.dart` to `prices_card.dart`, `ui.dart`, `prices_page.dart`, `format.dart`, `export_models.dart`, `numbers.dart`, `sales_providers.dart`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Should `contracts.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.01904761904761905 - nodes in this community are weakly interconnected._
- **Why does `env` connect `T` to `env`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Should `admin.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.02040816326530612 - nodes in this community are weakly interconnected._