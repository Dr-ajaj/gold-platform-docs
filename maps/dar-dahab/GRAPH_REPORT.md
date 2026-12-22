# Graph Report - gold-shop-app  (2026-12-22)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 6079 nodes · 9223 edges · 255 communities (231 shown, 24 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 20 edges (avg confidence: 0.8)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- fake_backend.dart
- contracts.dart
- admin.dart
- supabase_backend.dart
- ui.dart
- tools.dart
- sale_form_logic.dart
- data/providers.dart
- records.dart
- session.dart
- purchases_view.dart
- fake_admin.dart
- package:flutter_riverpod/flutter_riverpod.dart
- sale_form.dart
- kit.dart
- workshops_view.dart
- package:gold_shop_app/data/data.dart
- todayProvider
- package:material_ui/material_ui.dart
- pdf_report.dart
- fetch-prices-index.ts
- GeneratedPluginRegistrant.swift
- export_rows.dart
- day_picker_dialog.dart
- invoice_image.dart
- free_explainer.dart
- app_updater.dart
- write_lock.dart
- StatelessWidget
- doc_image.dart
- Win32Window
- admin_backend.dart
- ConsumerWidget
- feature_store.dart
- prices_card.dart
- settings.dart
- sale.dart
- update_service.dart
- access_flow_test.dart
- display_currency.dart
- orders_view.dart
- customer_detail_screen.dart
- showcase_windows_test.dart
- privacy_mode_test.dart
- backup_files.dart
- login_screen.dart
- sales_providers.dart
- format.dart
- admin_screen.dart
- steps
- debt_forms.dart
- preview_test.dart
- models/prices.dart
- write_lock_ui_test.dart
- employees_page.dart
- updater_test.dart
- exchange_view.dart
- common.dart
- live_prices_service.dart
- settings_screen.dart
- seasonal_theme_test.dart
- license_gate.dart
- prices_page.dart
- updater_providers.dart
- showcase.dart
- numbers.dart
- deploy-functions.yml
- shopConfigProvider
- app_lock.dart
- backup_data.dart
- sync_queue.dart
- fake_tools.dart
- sale_card.dart
- numbersMaskedProvider
- xlsx_report.dart
- payments.dart
- snow_overlay.dart
- exchange_logic.dart
- package:gold_shop_app/core/config/shop_config.dart
- admin_members.dart
- String
- cash_logic.dart
- zakat_logic.dart
- whats_new_sheet.dart
- web_lock_web.dart
- free_version_page.dart
- steps
- header_chips.dart
- locked_tool.dart
- admin_presence.dart
- lock_gate.dart
- telegram_fx.dart
- pill_button.dart
- report_stats.dart
- account_sheets.dart
- calc.dart
- core/config/shop_config.dart
- update_sheet.dart
- words.dart
- gold_logo.dart
- whats_new_store.dart
- customer_records.dart
- index.ts
- ConsumerState
- month_chart.dart
- purchases.dart
- password_field.dart
- expenses_page.dart
- State
- workshop_page.dart
- storage.dart
- admin_password.dart
- lock_store.dart
- src/prices.dart
- dependencies
- main.dart
- DateTime
- customer_picker.dart
- export_service.dart
- free_logic.dart
- with
- desktop_panel.dart
- sales_screen.dart
- parsers.ts
- FlutterWindow
- dart:convert
- stock_page.dart
- required
- package:gold_core/gold_core.dart
- storage_page.dart
- seasonal_theme.dart
- adaptive.dart
- derive_android_key.py
- file_delivery.dart
- settings_providers.dart
- workshop_screen.dart
- support_chat_page.dart
- seasonal_theme_store.dart
- privacy_lists_test.dart
- admin_events.dart
- reports_screen.dart
- export_card.dart
- cash_close_page.dart
- number_mask.dart
- liberation_ribbon.dart
- saudi_pay_preview_test.dart
- sp_today.dart
- zakat_preview_test.dart
- workshop_rates_preview_test.dart
- storage_test.dart
- android
- static const
- snow_cap.dart
- export_models.dart
- shell.dart
- env
- required
- core/theme/app_theme.dart
- customer_form.dart
- settings_logic_test.dart
- return
- manifest.json
- pin_pad.dart
- security_page.dart
- about_page.dart
- tab_transitions.dart
- storage_banner.dart
- Widget
- @immutable
- export_assets.dart
- sha256.dart
- zakat_page.dart
- double get
- pages.yml
- support_chat.dart
- admin_providers.dart
- package:gold_shop_app/core/widgets/display_currency.dart
- parse_num.dart
- sp_today_fx.dart
- flutter_launcher_icons
- parsers_test.mjs
- check_live_auth.dart
- bool get
- VoidCallback
- zatca_qr.dart
- dev_access_lock_test.dart
- MainActivity.kt
- generated_plugin_registrant.cc
- release_required
- slide_transitions.dart
- env
- steps
- core/config/env.dart
- whats_new_providers.dart
- gold_core/pubspec.yaml
- home_export_slot.dart
- UpdateManifests
- steps
- build
- write_lock_banner.dart
- workshop_providers.dart
- make_app_icon.py
- day_picker_test.dart
- CustomPainter
- release-ios.yml
- test_release_policy.py
- windows
- ios
- with
- invitesRepoProvider
- dev_dependencies
- flutter
- WindowClassRegistrar
- dart:async
- release.yml
- publish_ios
- outputs
- outputs
- seasonal_providers.dart
- customersRepoProvider
- pubspec.yaml
- analysis_options.yaml
- web_lock_io.dart
- next_min_build
- web
- core/widgets/placeholder_view.dart
- membersRepoProvider
- web_token_io.dart
- customers_logic_test.dart
- js_num.dart
- tags
- push
- UpdateDownloader
- steps
- Point
- ActivityRepository
- Role
- flutter
- flutter_localizations
- gold_core
- run.sh

## God Nodes (most connected - your core abstractions)
1. `todayProvider` - 40 edges
2. `shopConfigProvider` - 32 edges
3. `clockProvider` - 31 edges
4. `numbersMaskedProvider` - 28 edges
5. `Win32Window` - 27 edges
6. `_SettingsScreenState` - 27 edges
7. `pricesStateProvider` - 26 edges
8. `dependencies` - 25 edges
9. `currentRoleProvider` - 24 edges
10. `build` - 21 edges

## Surprising Connections (you probably didn't know these)
- `_MovableClock` --implements--> `AppClock`  [EXTRACTED]
  test/data/today_rollover_test.dart → lib/data/models/common.dart
- `main` --references--> `shopConfigProvider`  [EXTRACTED]
  test/features/storage/storage_test.dart → lib/core/providers.dart
- `pump` --references--> `shopConfigProvider`  [EXTRACTED]
  test/features/storage/storage_test.dart → lib/core/providers.dart
- `_Clock` --implements--> `AppClock`  [EXTRACTED]
  test/data/dev_access_lock_test.dart → lib/data/models/common.dart
- `_Recorder` --implements--> `FileDelivery`  [EXTRACTED]
  test/features/export/invoice_image_test.dart → lib/features/export/file_delivery.dart

## Import Cycles
- None detected.

## Communities (255 total, 24 thin omitted)

### Community 0 - "fake_backend.dart"
Cohesion: 0.01
Nodes (172): CashClosesRepository, CustomersRepository, ExpensesRepository, MembersRepository, PriceSnapshotsRepository, PurchasesRepository, SalesRepository, SettingsRepository (+164 more)

### Community 1 - "contracts.dart"
Cohesion: 0.02
Nodes (98): add, addDebt, addDebtPayment, addMove, adminMinPasswordLength, approve, approveUser, authEvents (+90 more)

### Community 2 - "admin.dart"
Cohesion: 0.02
Nodes (96): AccessStatus, active, activeTheme, added, addedByEmail, appVersion, at, AuthEventFilter (+88 more)

### Community 3 - "supabase_backend.dart"
Cohesion: 0.02
Nodes (85): appBuild, approve, appVersion, auth, _autoAskPush, b, changeEmail, changePassword (+77 more)

### Community 4 - "ui.dart"
Cohesion: 0.02
Nodes (81): align, amount, askConfirm, b, below, bold, BtnKind, build (+73 more)

### Community 5 - "tools.dart"
Cohesion: 0.03
Nodes (78): above, amount, b, base, below, _blank, _c, code (+70 more)

### Community 6 - "sale_form_logic.dart"
Cohesion: 0.03
Nodes (68): amountText, BasketPiece, calc, change, cid, copyWith, currency, customerId (+60 more)

### Community 7 - "data/providers.dart"
Cohesion: 0.03
Nodes (61): PricesService, SyncService, FakePricesService, FakePush, FakeStorageService, FakeSupportChat, FakeSyncService, LivePricesService (+53 more)

### Community 8 - "records.dart"
Cohesion: 0.03
Nodes (69): accessUntil, action, active, ActivityAction, activitySummary, addedBy, amount, amountUsd (+61 more)

### Community 9 - "session.dart"
Cohesion: 0.03
Nodes (67): accessExpiredAr, allSynced, AppUser, AuthErrorKind, AuthState, AuthStatus, blockedMessageAr, canAddCustomers (+59 more)

### Community 10 - "purchases_view.dart"
Cohesion: 0.04
Nodes (62): Purchase, ScrapDiscount, ScrapPurchase, purchasesRepoProvider, scrapRepoProvider, _save, _save, allPurchasesProvider (+54 more)

### Community 11 - "fake_admin.dart"
Cohesion: 0.03
Nodes (64): InvitesRepository, SupportAccessService, activeTheme, addedBy, approve, approveUser, authEvents, b (+56 more)

### Community 12 - "package:flutter_riverpod/flutter_riverpod.dart"
Cohesion: 0.04
Nodes (39): main, _container, main, _MovableClock, now, _shop, t, _addFromPicker (+31 more)

### Community 13 - "sale_form.dart"
Cohesion: 0.03
Nodes (60): _addLine, _addPiece, amount, _amountFocus, _amounts, _bump, _busy, createState (+52 more)

### Community 14 - "kit.dart"
Cohesion: 0.03
Nodes (59): actions, autofocus, backLabel, block, bold, BtnKind, BtnSize, build (+51 more)

### Community 15 - "workshops_view.dart"
Cohesion: 0.03
Nodes (60): MoveKind, WageBasis, WageUnit, Workshop, WorkshopBalance, WorkshopMove, _amount, bal (+52 more)

### Community 16 - "package:gold_shop_app/data/data.dart"
Cohesion: 0.04
Nodes (34): activityPeople, filterActivity, ch, main, main, make, sp, tg (+26 more)

### Community 17 - "todayProvider"
Cohesion: 0.07
Nodes (53): _refreshToday, AppShell, build, build, LiraAmount, clockProvider, currentRoleProvider, featureOpenProvider (+45 more)

### Community 18 - "package:material_ui/material_ui.dart"
Cohesion: 0.05
Nodes (31): atLogin, authRedirect, build, buildRouter, dispose, refresh, settingsNav, SplashScreen (+23 more)

### Community 19 - "pdf_report.dart"
Cohesion: 0.04
Nodes (41): _Align, buildSalesPdf, bytes, _cardH, _colors, doc, endsWith, finishPage (+33 more)

### Community 20 - "fetch-prices-index.ts"
Cohesion: 0.06
Nodes (45): CORS, cronSecret(), fetchFx(), Fx, FX_CARD, FX_FAQ, FX_POST_TITLE, FxParse (+37 more)

### Community 21 - "GeneratedPluginRegistrant.swift"
Cohesion: 0.05
Nodes (21): app_links, Cocoa, Flutter, FlutterMacOS, Foundation, AppDelegate, SceneDelegate, RunnerTests (+13 more)

### Community 22 - "export_rows.dart"
Cohesion: 0.04
Nodes (47): base, buildComparison, buildLedger, buildPurchases, bw, c, cells, changeUsd (+39 more)

### Community 23 - "day_picker_dialog.dart"
Cohesion: 0.04
Nodes (42): _autovalidate, build, _calendarKey, _calendarLandscapeSize, _calendarPortraitSize, color, _counts, createState (+34 more)

### Community 24 - "invoice_image.dart"
Cohesion: 0.04
Nodes (40): _brandLine, buildBasketInvoiceSpec, buildInvoiceSpec, buildStatementSpec, cid, debts, deliver, delivery (+32 more)

### Community 25 - "free_explainer.dart"
Cohesion: 0.04
Nodes (45): _apps, _AppScreen, at, badge, _bar, _c, caption, child (+37 more)

### Community 26 - "app_updater.dart"
Cohesion: 0.05
Nodes (41): canInstallPackages, _channel, clean, download, downloadDir, DownloadProgress, exitApp, file (+33 more)

### Community 27 - "write_lock.dart"
Cohesion: 0.05
Nodes (40): activeGraceUntil, _change, clock, clockMessageAr, clockSkew, code, currentBuild, devAccess (+32 more)

### Community 28 - "StatelessWidget"
Cohesion: 0.05
Nodes (43): Extension on SmallText, AppInput, Badge2, CardTitle, ErrText, Field, GCard, HeroBox (+35 more)

### Community 29 - "doc_image.dart"
Cohesion: 0.05
Nodes (39): align, bd, bg, _C, card, cardTop, dark, decodeLogo (+31 more)

### Community 30 - "Win32Window"
Cohesion: 0.09
Nodes (17): FlutterWindow::OnCreate(), Win32Window::Destroy(), Win32Window::GetClientArea(), Win32Window::GetHandle(), Win32Window::OnCreate(), Win32Window::Show(), EnableFullDpiSupportIfAvailable(), EnableNonClientDpiScaling (+9 more)

### Community 31 - "admin_backend.dart"
Cohesion: 0.05
Nodes (38): AdminRepository, LicenseService, FakeAdminRepository, FakeLicenseService, LicenseState, approveUser, authEvents, clock (+30 more)

### Community 32 - "ConsumerWidget"
Cohesion: 0.09
Nodes (35): salesRepoProvider, lastBasketProvider, liraModeProvider, monthSalesProvider, openSaleCardProvider, saleFormProvider, saleModeProvider, scopeSalesProvider (+27 more)

### Community 33 - "feature_store.dart"
Cohesion: 0.05
Nodes (38): apply, autoPrices, customOrders, defaultOpen, effective, Features, FeatureStore, _fetchedAt (+30 more)

### Community 34 - "prices_card.dart"
Cohesion: 0.05
Nodes (36): b, _busy, chevron, _cream, createState, didUpdateWidget, dispose, _err (+28 more)

### Community 35 - "settings.dart"
Cohesion: 0.06
Nodes (36): autoRefresh, code, convSide, copyWith, currencyRate, defaultRate, DisplayCurrencyX, expenseCategories (+28 more)

### Community 36 - "sale.dart"
Cohesion: 0.05
Nodes (36): calc_, copyWith, counts, create, createdAt, createdBy, createdByEmail, customerId (+28 more)

### Community 37 - "update_service.dart"
Cohesion: 0.05
Nodes (39): build, buildOf, check, client, comingSoon, currentVersion, downloadPageUrl, downloadUrl (+31 more)

### Community 38 - "access_flow_test.dart"
Cohesion: 0.06
Nodes (29): DataException, AuthException, UpdateDownloadException, main, authenticate, available, line, m (+21 more)

### Community 39 - "display_currency.dart"
Cohesion: 0.05
Nodes (32): amt, c, cashLine, child, createState, cur, DispCur, DisplayCurrencyScope (+24 more)

### Community 40 - "orders_view.dart"
Cohesion: 0.06
Nodes (35): OrderKind, ShopOrder, ordersRepoProvider, _advance, _busy, createState, _delete, _deposit (+27 more)

### Community 41 - "customer_detail_screen.dart"
Cohesion: 0.07
Nodes (22): Debt, build, CustomerDetailScreen, customerId, debt, onEdit, onInvoice, sale (+14 more)

### Community 42 - "showcase_windows_test.dart"
Cohesion: 0.06
Nodes (29): BiometricAuth, LocalAuthBiometric, _NoBiometric, _NoBiometric, _NoBiometric, _NoBiometric, _NoBiometric, authenticate (+21 more)

### Community 43 - "privacy_mode_test.dart"
Cohesion: 0.06
Nodes (28): _asDeveloper, authenticate, available, _count, _devMember, _leaks, main, _num (+20 more)

### Community 44 - "backup_files.dart"
Cohesion: 0.06
Nodes (32): a, add, backupStamp, BackupZip, base, blank, body, book (+24 more)

### Community 45 - "login_screen.dart"
Cohesion: 0.07
Nodes (32): authServiceProvider, authStateProvider, dataBackendProvider, _logout, build, _busy, _code, createState (+24 more)

### Community 46 - "sales_providers.dart"
Cohesion: 0.07
Nodes (33): TodayNotifier, BuyMonthNotifier, ReportMonth, allSalesProvider, clear, close, create, customerDebtsProvider (+25 more)

### Community 47 - "format.dart"
Cohesion: 0.06
Nodes (35): b, body, d, digits, exp, _expand, f2, f4 (+27 more)

### Community 48 - "admin_screen.dart"
Cohesion: 0.07
Nodes (30): LicenseType, adminRepoProvider, seasonalThemeStoreProvider, _save, adminRun, _busy, createState, dispose (+22 more)

### Community 49 - "steps"
Cohesion: 0.08
Nodes (34): job, pool, steps, job, pool, steps, job, pool (+26 more)

### Community 50 - "debt_forms.dart"
Cohesion: 0.06
Nodes (30): a, _amount, _amounts, build, _busy, createState, customer, _date (+22 more)

### Community 51 - "preview_test.dart"
Cohesion: 0.06
Nodes (33): authenticate, available, base, canInstallPackages, _desktop, download, downloadDir, exitApp (+25 more)

### Community 52 - "models/prices.dart"
Cohesion: 0.06
Nodes (30): convSide, copyWith, fallbackNotice, formatChanged, formatChangedMessage, fromJson, fromKey, fromRow (+22 more)

### Community 53 - "write_lock_ui_test.dart"
Cohesion: 0.07
Nodes (27): main, t0, advance, c, l, load, main, _newer (+19 more)

### Community 54 - "employees_page.dart"
Cohesion: 0.06
Nodes (30): JoinRequest, UnconfirmedStaff, accessUntilLabel, AccessUntilPicker, account, _busy, code, createState (+22 more)

### Community 55 - "updater_test.dart"
Cohesion: 0.06
Nodes (26): main, _apk, authenticate, available, bytes, c, calls, canInstall (+18 more)

### Community 56 - "exchange_view.dart"
Cohesion: 0.07
Nodes (30): build, displayCurrencyProvider, _autoPrice, build, _busy, _calc, _changed, createState (+22 more)

### Community 57 - "common.dart"
Cohesion: 0.07
Nodes (31): AppClock, AppClockX, b, code, contains, DateRange, day, dtOrNull (+23 more)

### Community 58 - "live_prices_service.dart"
Cohesion: 0.06
Nodes (30): PricesState, c, clearManual, clock, dispose, Fetch, _fetchFx, fromResponse (+22 more)

### Community 59 - "settings_screen.dart"
Cohesion: 0.06
Nodes (20): supportAccessServiceProvider, badge, chevron, createState, _EyeToggle, _Group, _GroupTile, icon (+12 more)

### Community 60 - "seasonal_theme_test.dart"
Cohesion: 0.07
Nodes (19): createState, didChangeAppLifecycleState, dispose, _midnight, _recheck, router, _scheduleMidnight, authenticate (+11 more)

### Community 61 - "license_gate.dart"
Cohesion: 0.08
Nodes (30): initState, LicenseCheck, LicenseInfo, licenseServiceProvider, licenseStateProvider, writeLockProvider, writeLockReasonProvider, build (+22 more)

### Community 62 - "prices_page.dart"
Cohesion: 0.07
Nodes (30): DisplayCurrency, PricesSourcePref, _c, createState, _ctl, current, d, dispose (+22 more)

### Community 63 - "updater_providers.dart"
Cohesion: 0.07
Nodes (27): UpdatePlatform, AppUpdater, build, formatMb, grace, install, _installing, _isCurrent (+19 more)

### Community 64 - "showcase.dart"
Cohesion: 0.07
Nodes (22): FreeVersionService, FakeFreeVersionService, active, email, isShowcase, matches, password, _seedDay (+14 more)

### Community 65 - "numbers.dart"
Cohesion: 0.07
Nodes (25): align, child, children, color, gap, grams, label, mode (+17 more)

### Community 66 - "deploy-functions.yml"
Cohesion: 0.07
Nodes (29): concurrency, cancel-in-progress, group, env, runs-on, steps, timeout-minutes, ALL_SECRETS (+21 more)

### Community 67 - "shopConfigProvider"
Cohesion: 0.10
Nodes (27): build, shopConfigProvider, build, AboutPage, _AboutPageState, _check, build, appBuildProvider (+19 more)

### Community 68 - "app_lock.dart"
Cohesion: 0.07
Nodes (24): _auth, authenticate, _available, _bio, BiometricKind, _busy, checkPin, _config (+16 more)

### Community 69 - "backup_data.dart"
Cohesion: 0.07
Nodes (28): BackupData, BackupTable, balances, byDate, closes, collectBackup, columns, cust (+20 more)

### Community 70 - "sync_queue.dart"
Cohesion: 0.08
Nodes (26): attempts, data, dir, enqueue, error, _f, FileStore, flush (+18 more)

### Community 71 - "fake_tools.dart"
Cohesion: 0.07
Nodes (26): OrdersRepository, ScrapRepository, WorkshopRepository, FakeBackend, add, addMove, b, _canSee (+18 more)

### Community 72 - "sale_card.dart"
Cohesion: 0.08
Nodes (21): activeSeasonalThemeProvider, monthNetProvider, build, _chips, compact, height, HomeHeader, MonthNetBar (+13 more)

### Community 73 - "numbersMaskedProvider"
Cohesion: 0.09
Nodes (24): build, ActivityEntry, numbersMaskedProvider, build, CustomerPickerField, _PickerSheet, _PickerSheetState, customersProvider (+16 more)

### Community 74 - "xlsx_report.dart"
Cohesion: 0.07
Nodes (24): all, blank, book, buildLedgerXlsx, _cell, cm, d2, _fill (+16 more)

### Community 75 - "payments.dart"
Cohesion: 0.07
Nodes (25): amount, approx, b, code, fromCode, fromJson, fromKey, isChange (+17 more)

### Community 76 - "snow_overlay.dart"
Cohesion: 0.07
Nodes (23): build, child, createState, didChangeAppLifecycleState, dispose, enabled, _Flake, flakeCount (+15 more)

### Community 77 - "exchange_logic.dart"
Cohesion: 0.07
Nodes (24): buildExchange, d, difference, direct, ex, excess, excessGrams, excessPerGram (+16 more)

### Community 78 - "package:gold_shop_app/core/config/shop_config.dart"
Cohesion: 0.08
Nodes (20): RoleSelect, _answer, b, main, _now, _pump, pumpAndSettle, pumpWidget (+12 more)

### Community 79 - "admin_members.dart"
Cohesion: 0.08
Nodes (24): AdminMember, PendingUser, ShopLicense, _act, _addMember, _AddMemberSheet, _AddMemberSheetState, _approve (+16 more)

### Community 80 - "String"
Cohesion: 0.11
Nodes (5): Extension on String, wWinMain(), CreateAndAttachConsole(), GetCommandLineArguments(), Utf8FromUtf16()

### Community 81 - "cash_logic.dart"
Cohesion: 0.08
Nodes (25): _allBuckets, alwaysShown, bucketKeyOf, cashBuckets, cashDiff, closeDifferences, currency, diffText (+17 more)

### Community 82 - "zakat_logic.dart"
Cohesion: 0.08
Nodes (25): approx, code, computeZakat, due, missingForNisab, name, nisab, p (+17 more)

### Community 83 - "whats_new_sheet.dart"
Cohesion: 0.09
Nodes (20): whatsNewProvider, build, createState, _ctl, dispose, _ended, _exists, _failed (+12 more)

### Community 84 - "web_lock_web.dart"
Cohesion: 0.10
Nodes (21): _autoAsk, _permission, _supported, _token, webPushAutoAsk, webPushPermission, webPushSupported, webPushToken (+13 more)

### Community 85 - "free_version_page.dart"
Cohesion: 0.10
Nodes (20): FreeBadge, freeVersionServiceProvider, _bar, build, c, createState, dispose, _done (+12 more)

### Community 86 - "steps"
Cohesion: 0.08
Nodes (24): runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, jobs, check (+16 more)

### Community 87 - "header_chips.dart"
Cohesion: 0.10
Nodes (21): AccountChip, _AccountSheet, _AccountSheetState, build, _busy, child, createState, expand (+13 more)

### Community 88 - "locked_tool.dart"
Cohesion: 0.08
Nodes (23): about, build, child, createState, _down, icon, LockBadge, locked (+15 more)

### Community 89 - "admin_presence.dart"
Cohesion: 0.09
Nodes (22): PresenceEntry, ago, b, build, createState, d, didChangeAppLifecycleState, dispose (+14 more)

### Community 90 - "lock_gate.dart"
Cohesion: 0.09
Nodes (20): AuthRefresh, AppLockController, AppLockGate, _AppLockGateState, _bio, _c, child, controller (+12 more)

### Community 91 - "telegram_fx.dart"
Cohesion: 0.09
Nodes (21): FxRate, buy, FxFormatError, FxMissing, FxOk, FxParse, fxPostTitle, hashCode (+13 more)

### Community 92 - "pill_button.dart"
Cohesion: 0.08
Nodes (23): build, busy, createState, didChangeDependencies, didUpdateWidget, dispose, expand, fontSize (+15 more)

### Community 93 - "report_stats.dart"
Cohesion: 0.08
Nodes (23): byI, byK, compare, d, expenses, grossProfit, ItemRank, items (+15 more)

### Community 94 - "account_sheets.dart"
Cohesion: 0.09
Nodes (23): AccountCard, _authErr, build, _busy, controller, createState, ctx, dispose (+15 more)

### Community 95 - "calc.dart"
Cohesion: 0.08
Nodes (22): base, calc_, count, f, fee, feeGrams, finite, grossGrams (+14 more)

### Community 96 - "core/config/shop_config.dart"
Cohesion: 0.09
Nodes (17): colors, copyWith, customerNo, fromJson, googleEnabled, hasBackend, hasHub, _hex (+9 more)

### Community 97 - "update_sheet.dart"
Cohesion: 0.11
Nodes (20): UpdateInfo, appUpdaterProvider, KnownUpdate, knownUpdateProvider, updateBadgeProvider, autoInstall, build, child (+12 more)

### Community 98 - "words.dart"
Cohesion: 0.09
Nodes (20): _below1000, c, dayNameAr, daysAr, gi, h, _hunds, i (+12 more)

### Community 99 - "gold_logo.dart"
Cohesion: 0.09
Nodes (22): _angle, animate, aspect, _bandProgress, _bandShader, _bandVisible, _baseShader, _c (+14 more)

### Community 100 - "whats_new_store.dart"
Cohesion: 0.09
Nodes (21): apply, build, _hub, items, _key, load, markSeen, _save (+13 more)

### Community 101 - "customer_records.dart"
Cohesion: 0.09
Nodes (22): again, build, _busy, confirmDeleteCustomer, createState, _date, dispose, _error (+14 more)

### Community 102 - "index.ts"
Cohesion: 0.16
Nodes (20): CORS, cronSecret(), fetchFx(), get(), jumped(), memo, near(), page() (+12 more)

### Community 103 - "ConsumerState"
Cohesion: 0.12
Nodes (20): GoldShopApp, _GoldShopAppState, NumberMaskScope, _NumberMaskScopeState, pricesServiceProvider, _ApproveSheet, _ApproveSheetState, adminShopsProvider (+12 more)

### Community 104 - "month_chart.dart"
Cohesion: 0.09
Nodes (19): build, c, chartValue, geometry, masked, MonthChart, monthRow, negBottom (+11 more)

### Community 105 - "purchases.dart"
Cohesion: 0.09
Nodes (20): avg, boughtV, boughtW, date, diff, extra, m, MonthSale (+12 more)

### Community 106 - "password_field.dart"
Cohesion: 0.10
Nodes (16): autofillHints, build, controller, createState, decoration, fieldKey, focusNode, hideLabel (+8 more)

### Community 107 - "expenses_page.dart"
Cohesion: 0.10
Nodes (20): Expense, expensesRepoProvider, _add, _amount, _cat, createState, _date, _delete (+12 more)

### Community 108 - "State"
Cohesion: 0.15
Nodes (18): SlidingBranchContainer, _SlidingBranchContainerState, SnowField, _SnowFieldState, RoundIconButton, _RoundIconButtonState, DayPickerDialog, _DayPickerDialogState (+10 more)

### Community 109 - "workshop_page.dart"
Cohesion: 0.10
Nodes (18): StatementLine, workshopRepoProvider, backLabel, child, createState, _deleteMove, _deleteWorkshop, _form (+10 more)

### Community 110 - "storage.dart"
Cohesion: 0.09
Nodes (20): critPct, dataBytes, dbBytes, fromJson, level, limitBytes, logsBytes, oldestLogAt (+12 more)

### Community 111 - "admin_password.dart"
Cohesion: 0.10
Nodes (20): AdminAccountMenu, build, _busy, _confirm, confirmed, createState, dispose, email (+12 more)

### Community 112 - "lock_store.dart"
Cohesion: 0.10
Nodes (20): any, biometric, _cfg, copyWith, _defaultFile, face, FileLockStore, finger (+12 more)

### Community 113 - "src/prices.dart"
Cohesion: 0.09
Nodes (21): buy, byKarat, fromJson, GoldPrices, hashCode, KaratPrice, karats, operator (+13 more)

### Community 114 - "dependencies"
Cohesion: 0.09
Nodes (22): dependencies, cupertino_icons, drift, drift_flutter, excel, flutter_riverpod, go_router, http (+14 more)

### Community 115 - "main.dart"
Cohesion: 0.10
Nodes (7): build, ConfigErrorApp, info, main, overrides, shop, ShowcaseHost

### Community 116 - "DateTime"
Cohesion: 0.14
Nodes (7): _as_bool(), file_required(), parse_override(), find(), load(), pubspec_build(), save()

### Community 117 - "customer_picker.dart"
Cohesion: 0.10
Nodes (18): accent, _AddNew, _Chosen, createState, digits, dispose, id, matchCustomers (+10 more)

### Community 118 - "export_service.dart"
Cohesion: 0.10
Nodes (13): c, cu, customers, e, emit, expenses, message, ok (+5 more)

### Community 119 - "free_logic.dart"
Cohesion: 0.10
Nodes (16): enable, permission, d, days, expired, fraction, FreeLeft, freePeriod (+8 more)

### Community 120 - "with"
Cohesion: 0.17
Nodes (21): steps, GH_TOKEN, SITE_TOKEN, T, steps, steps, env, id (+13 more)

### Community 121 - "desktop_panel.dart"
Cohesion: 0.11
Nodes (13): BottomNav, build, _icon, index, locked, onTap, tabs, DesktopSidePanel (+5 more)

### Community 122 - "sales_screen.dart"
Cohesion: 0.10
Nodes (11): _BarDelegate, _buyFormKey, createState, _desktop, dispose, maxExtent, minExtent, _saleFormKey (+3 more)

### Community 123 - "parsers.ts"
Cohesion: 0.11
Nodes (20): Fx, FX_CARD, FX_FAQ, FxParse, Gold, KaratPrice, KARATS, normDigits() (+12 more)

### Community 124 - "FlutterWindow"
Cohesion: 0.11
Nodes (6): FlutterWindow::OnDestroy(), FlutterWindow, flutter_controller_, FlutterWindow::FlutterWindow(), project_, Win32Window::OnDestroy()

### Community 125 - "dart:convert"
Cohesion: 0.10
Nodes (14): main, _app, b, c, _container, main, _row, _settle (+6 more)

### Community 126 - "stock_page.dart"
Cohesion: 0.11
Nodes (18): canEdit, _commit, confirmSave, createState, _ctl, dispose, _draft, _fmt (+10 more)

### Community 127 - "required"
Cohesion: 0.10
Nodes (20): default, description, type, android_preview, required, shop, on, push (+12 more)

### Community 128 - "package:gold_core/gold_core.dart"
Cohesion: 0.11
Nodes (15): d, hmOf, monthLabel, p, parseYmd, _two, ymdOf, ymOf (+7 more)

### Community 129 - "storage_page.dart"
Cohesion: 0.12
Nodes (14): storageServiceProvider, _backup, _busy, createState, _keepDays, _keepLabel, _offerBackup, _prune (+6 more)

### Community 130 - "seasonal_theme.dart"
Cohesion: 0.11
Nodes (16): ShopTokensX, buildShopTheme, copyWith, id, lerp, nameAr, palette, parse (+8 more)

### Community 131 - "adaptive.dart"
Cohesion: 0.11
Nodes (15): barrierDismissible, build, closeButton, closeInset, createState, cursor, desktopBreakpoint, desktopDialogWidth (+7 more)

### Community 132 - "derive_android_key.py"
Cohesion: 0.18
Nodes (5): derive(), Drbg, is_probable_prime(), main(), prime()

### Community 133 - "file_delivery.dart"
Cohesion: 0.12
Nodes (15): runExport, base, cancelled, deliver, DeliveryResult, FileDelivery, fileDeliveryProvider, _isDesktop (+7 more)

### Community 134 - "settings_providers.dart"
Cohesion: 0.13
Nodes (16): UpdateChecker, build, CashClosePage, _CashClosePageState, allPurchasesProvider, allSalesProvider, biometricProvider, c (+8 more)

### Community 135 - "workshop_screen.dart"
Cohesion: 0.11
Nodes (15): createState, _examples, last, _locked, _lockedTap, _MoveLook, name, phone (+7 more)

### Community 136 - "support_chat_page.dart"
Cohesion: 0.12
Nodes (16): supportChatProvider, _Bubble, build, _busy, createState, dispose, _error, initState (+8 more)

### Community 137 - "seasonal_theme_store.dart"
Cohesion: 0.11
Nodes (17): active, current, enabled, hashCode, _hub, _key, load, operator (+9 more)

### Community 138 - "privacy_lists_test.dart"
Cohesion: 0.11
Nodes (17): _asDeveloper, authenticate, available, _demoNames, _devMember, _hidden, main, _nameLeaks (+9 more)

### Community 139 - "admin_events.dart"
Cohesion: 0.12
Nodes (14): AuthEvent, AuthEventsSection, _AuthEventsSectionState, build, createState, _days, dispose, e (+6 more)

### Community 140 - "reports_screen.dart"
Cohesion: 0.14
Nodes (11): exportDataProvider, _Body, build, _Card, child, cur, data, desktop (+3 more)

### Community 141 - "export_card.dart"
Cohesion: 0.12
Nodes (15): ExportKind, ExportOutcome, build, _busy, createState, didUpdateWidget, ExportCard, _ExportCardState (+7 more)

### Community 142 - "cash_close_page.dart"
Cohesion: 0.12
Nodes (15): cashClosesRepoProvider, CashBucket, bucket, _BucketRow, _BucketRowState, _ck, controller, createState (+7 more)

### Community 143 - "number_mask.dart"
Cohesion: 0.11
Nodes (16): child, createState, dispose, HiddenDataCard, hiddenDataText, listsHidden, m, margin (+8 more)

### Community 144 - "liberation_ribbon.dart"
Cohesion: 0.11
Nodes (15): build, _center, child, _edge, LiberationRibbon, _n, _normal, _p0 (+7 more)

### Community 145 - "saudi_pay_preview_test.dart"
Cohesion: 0.11
Nodes (17): PayLineRow, f, families, icons, input, _loadFonts, main, openForm (+9 more)

### Community 146 - "sp_today.dart"
Cohesion: 0.13
Nodes (16): byKarat, _card, _comment, detail, fetch, GoldFormatError, GoldOk, GoldPageParser (+8 more)

### Community 147 - "zakat_preview_test.dart"
Cohesion: 0.11
Nodes (16): authenticate, available, f, families, icons, _loadFonts, main, out (+8 more)

### Community 148 - "workshop_rates_preview_test.dart"
Cohesion: 0.11
Nodes (16): authenticate, available, f, families, icons, _loadFonts, main, out (+8 more)

### Community 149 - "storage_test.dart"
Cohesion: 0.12
Nodes (8): labelHeight, main, mixes, monthTop, p, main, _mb, pump

### Community 150 - "android"
Cohesion: 0.12
Nodes (17): if, needs, permissions, runs-on, timeout-minutes, jobs, android, prepare (+9 more)

### Community 151 - "static const"
Cohesion: 0.12
Nodes (13): admin, customers, login, main, reports, Routes, settings, splash (+5 more)

### Community 152 - "snow_cap.dart"
Cohesion: 0.12
Nodes (15): build, buildPath, child, fillColor, _forSize, h, paint, _path (+7 more)

### Community 153 - "export_models.dart"
Cohesion: 0.12
Nodes (16): c, compareSales, customerNameOf, customerNames, defaultRate, empty, expenses, itemLabel (+8 more)

### Community 154 - "shell.dart"
Cohesion: 0.12
Nodes (10): activeIcon, allTabs, AppTab, branch, label, settingsBranch, settingsNav, shell (+2 more)

### Community 155 - "env"
Cohesion: 0.20
Nodes (16): env, ANDROID_KEY_ALIAS, ANDROID_KEY_PASSWORD, ANDROID_KEY_SEED, ANDROID_KEYSTORE_BASE64, ANDROID_KEYSTORE_PASSWORD, BUILD, REQUIRED (+8 more)

### Community 156 - "required"
Cohesion: 0.12
Nodes (16): default, description, type, android_preview, required, shop, on, workflow_dispatch (+8 more)

### Community 157 - "core/theme/app_theme.dart"
Cohesion: 0.12
Nodes (13): AppFonts, base, body, buildTheme, c, copyWith, heading, lerp (+5 more)

### Community 158 - "customer_form.dart"
Cohesion: 0.14
Nodes (13): Customer, build, createState, customer, _CustomerForm, _CustomerFormState, dispose, _error (+5 more)

### Community 159 - "settings_logic_test.dart"
Cohesion: 0.16
Nodes (7): UpdateAvailable, UpdateResult, UpdateUnknown, UpToDate, main, main, sale

### Community 160 - "return"
Cohesion: 0.14
Nodes (12): d, digits, filterCustomers, invoiceText, null, open, owed, q (+4 more)

### Community 161 - "manifest.json"
Cohesion: 0.14
Nodes (13): background_color, dir, display, icons, id, lang, name, orientation (+5 more)

### Community 162 - "pin_pad.dart"
Cohesion: 0.15
Nodes (11): biometricLabel, _buf, build, createState, didUpdateWidget, dispose, errorTick, onBiometric (+3 more)

### Community 163 - "security_page.dart"
Cohesion: 0.17
Nodes (9): _askNewPin, build, createState, _done, _err, _first, _msg, SecurityPage (+1 more)

### Community 164 - "about_page.dart"
Cohesion: 0.17
Nodes (8): build, _checking, _CheckResult, createState, _result, UpdatePage, version, updateStatusProvider

### Community 165 - "tab_transitions.dart"
Cohesion: 0.15
Nodes (10): _anim, build, children, createState, currentIndex, didUpdateWidget, dispose, _enterSide (+2 more)

### Community 166 - "storage_banner.dart"
Cohesion: 0.18
Nodes (11): build, child, createState, didChangeAppLifecycleState, dispose, initState, StorageBanner, _StorageBannerState (+3 more)

### Community 168 - "Widget"
Cohesion: 0.21
Nodes (7): build, createState, DesktopFormDialogHost, _DesktopFormDialogHostState, _open, provider, _show

### Community 169 - "@immutable"
Cohesion: 0.18
Nodes (9): ShopColors, ShopConfig, ShopTokens, SeasonalDecor, StorageStatus, ExportData, ExportOptions, LockConfig (+1 more)

### Community 170 - "export_assets.dart"
Cohesion: 0.17
Nodes (8): bold, ExportAssets, FontAssets, load, logo, medium, naskh, regular

### Community 171 - "sha256.dart"
Cohesion: 0.17
Nodes (10): bitLen, data, h, _k, map, msg, padded, _rotr (+2 more)

### Community 172 - "zakat_page.dart"
Cohesion: 0.17
Nodes (9): ZakatCurrency, createState, _ctls, _cur, dispose, _nisab, _side, _since (+1 more)

### Community 173 - "double get"
Cohesion: 0.17
Nodes (10): _cg, current, karat, opening, out, pin, purchased, sold (+2 more)

### Community 174 - "pages.yml"
Cohesion: 0.17
Nodes (11): concurrency, cancel-in-progress, group, name, on, push, workflow_dispatch, permissions (+3 more)

### Community 175 - "support_chat.dart"
Cohesion: 0.17
Nodes (10): at, body, fromDeveloper, fromJson, id, readAt, send, supportMaxLength (+2 more)

### Community 176 - "admin_providers.dart"
Cohesion: 0.23
Nodes (11): AdminMembersSection, build, adminDate, adminDateTime, adminMembersProvider, adminPendingProvider, adminUnconfirmedProvider, chk (+3 more)

### Community 177 - "package:gold_shop_app/core/widgets/display_currency.dart"
Cohesion: 0.20
Nodes (9): build, alerts, build, _num, priceAlertHits, priceAlertHitsProvider, PriceAlertStrip, priceHitText (+1 more)

### Community 178 - "parse_num.dart"
Cohesion: 0.17
Nodes (11): _arDigits, b, _faDigits, normDigits, parse, parseNum, s, _sep (+3 more)

### Community 179 - "sp_today_fx.dart"
Cohesion: 0.17
Nodes (8): _card, _faq, _noise, _num, page, parse, SpTodayFxParser, _tags

### Community 180 - "flutter_launcher_icons"
Cohesion: 0.17
Nodes (12): flutter_launcher_icons, adaptive_icon_background, adaptive_icon_foreground, adaptive_icon_foreground_inset, android, image_path, ios, remove_alpha_ios (+4 more)

### Community 181 - "parsers_test.mjs"
Cohesion: 0.17
Nodes (5): FX_POST_TITLE, karatOf(), okPair(), parsePma(), put()

### Community 182 - "check_live_auth.dart"
Cohesion: 0.17
Nodes (11): b1, c, email, key, main, r, res, s1 (+3 more)

### Community 183 - "bool get"
Cohesion: 0.18
Nodes (7): _hub, _key, load, store, SupportAccessStore, _visible, watch

### Community 184 - "VoidCallback"
Cohesion: 0.18
Nodes (5): build, CloseX, onPressed, withCloseX, main

### Community 185 - "zatca_qr.dart"
Cohesion: 0.18
Nodes (10): encode, name, out, saudiVat, showcase, tlv, vatNumber, vatOf (+2 more)

### Community 186 - "dev_access_lock_test.dart"
Cohesion: 0.18
Nodes (10): advance, c, _Clock, l, load, main, now, s (+2 more)

### Community 190 - "slide_transitions.dart"
Cohesion: 0.20
Nodes (6): kSlideCurve, kSlideDuration, kSlideParallax, slidePageTransitionsTheme, StartSideSlidePageTransitionsBuilder, transitionDuration

### Community 191 - "env"
Cohesion: 0.24
Nodes (10): env, BUILD, REQUIRED, SHOP, SUPABASE_ANON_KEY, SUPABASE_URL, TAG, VERSION (+2 more)

### Community 192 - "steps"
Cohesion: 0.27
Nodes (10): SITE_TOKEN, steps, steps, steps, env, id, if, name (+2 more)

### Community 193 - "core/config/env.dart"
Cohesion: 0.20
Nodes (9): appBuild, demo, Env, n, resolveAppBuild, shop, supabaseAnonKey, supabaseUrl (+1 more)

### Community 194 - "whats_new_providers.dart"
Cohesion: 0.20
Nodes (8): WhatsNewItem, defaultWhatsNewVideoUrl, item, newest, running, s, shopId, videoUrl

### Community 195 - "gold_core/pubspec.yaml"
Cohesion: 0.20
Nodes (9): description, dev_dependencies, lints, test, environment, sdk, name, publish_to (+1 more)

### Community 196 - "home_export_slot.dart"
Cohesion: 0.25
Nodes (6): build, createState, _HomeExport, homeExportSlotBuilder, _HomeExportState, _open

### Community 198 - "steps"
Cohesion: 0.22
Nodes (9): runs-on, steps, SITE_TOKEN, jobs, deploy, env, name, run (+1 more)

### Community 199 - "build"
Cohesion: 0.25
Nodes (9): developerEmailsProvider, build, EmployeesPage, _EmployeesPageState, JoinRequestsCard, joinRequestsProvider, UnconfirmedStaffCard, unconfirmedStaffProvider (+1 more)

### Community 200 - "write_lock_banner.dart"
Cohesion: 0.25
Nodes (7): child, createState, didChangeAppLifecycleState, dispose, _tick, WriteLockBanner, _WriteLockBannerState

### Community 201 - "workshop_providers.dart"
Cohesion: 0.31
Nodes (8): build, balancesOf, by, workshopMovesProvider, workshopsProvider, build, WorkshopsView, _WorkshopsViewState

### Community 202 - "make_app_icon.py"
Cohesion: 0.28
Nodes (3): compose(), emblem(), write_ico()

### Community 203 - "day_picker_test.dart"
Cohesion: 0.25
Nodes (4): _host, main, _rings, _shop

### Community 204 - "CustomPainter"
Cohesion: 0.25
Nodes (7): _RibbonPainter, SnowCapPainter, SnowPainter, _StarPainter, _GPainter, MonthChartPainter, SalesRingPainter

### Community 205 - "release-ios.yml"
Cohesion: 0.29
Nodes (6): gitauth(), publish_site.sh script, concurrency, cancel-in-progress, group, name

### Community 207 - "windows"
Cohesion: 0.25
Nodes (8): run, windows, shell, defaults, if, needs, runs-on, timeout-minutes

### Community 208 - "ios"
Cohesion: 0.25
Nodes (8): if, needs, runs-on, timeout-minutes, jobs, ios, prepare, runs-on

### Community 209 - "with"
Cohesion: 0.25
Nodes (8): with, cache, channel, if-no-files-found, name, path, ref, retention-days

### Community 211 - "invitesRepoProvider"
Cohesion: 0.25
Nodes (8): invitesRepoProvider, _redeem, _ApproveJoinSheet, _ApproveJoinSheetState, _ConfirmAccountSheet, _ConfirmAccountSheetState, _save, showInviteQr

### Community 212 - "dev_dependencies"
Cohesion: 0.25
Nodes (8): dev_dependencies, build_runner, drift_dev, flutter_launcher_icons, flutter_lints, flutter_test, test, sdk

### Community 213 - "flutter"
Cohesion: 0.25
Nodes (8): flutter, assets, fonts, uses-material-design, asset, family, fonts, weight

### Community 214 - "WindowClassRegistrar"
Cohesion: 0.25
Nodes (3): WindowClassRegistrar, class_registered_, instance_

### Community 215 - "dart:async"
Cohesion: 0.29
Nodes (4): ChangeHub, _changes, dispose, notify

### Community 216 - "release.yml"
Cohesion: 0.29
Nodes (6): concurrency, cancel-in-progress, group, env, name, permissions

### Community 217 - "publish_ios"
Cohesion: 0.29
Nodes (7): publish_ios, permissions, contents, if, needs, permissions, runs-on

### Community 218 - "outputs"
Cohesion: 0.29
Nodes (7): build, go, required, shop, tag, version, outputs

### Community 219 - "outputs"
Cohesion: 0.29
Nodes (7): build, go, required, shop, tag, version, outputs

### Community 220 - "seasonal_providers.dart"
Cohesion: 0.29
Nodes (5): build, on, seasonalRefreshEvery, shownSeasonalThemeProvider, watch

### Community 221 - "customersRepoProvider"
Cohesion: 0.29
Nodes (7): customersRepoProvider, _save, _DebtForm, _DebtFormState, _DebtPaymentForm, _DebtPaymentFormState, _save

### Community 222 - "pubspec.yaml"
Cohesion: 0.29
Nodes (6): description, environment, sdk, name, publish_to, version

### Community 223 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 224 - "web_lock_io.dart"
Cohesion: 0.33
Nodes (3): authenticate, available, WebPasskeyBiometric

### Community 225 - "next_min_build"
Cohesion: 0.40
Nodes (3): _int(), next_min_build(), NextMinBuild

### Community 227 - "web"
Cohesion: 0.40
Nodes (5): web, if, needs, runs-on, timeout-minutes

### Community 228 - "core/widgets/placeholder_view.dart"
Cohesion: 0.40
Nodes (4): build, note, PlaceholderView, title

### Community 229 - "membersRepoProvider"
Cohesion: 0.40
Nodes (5): membersRepoProvider, _editAccess, _invite, _remove, _setRole

### Community 230 - "web_token_io.dart"
Cohesion: 0.40
Nodes (4): webPushAutoAsk, webPushPermission, webPushSupported, webPushToken

### Community 231 - "customers_logic_test.dart"
Cohesion: 0.40
Nodes (3): all, cb, main

### Community 232 - "js_num.dart"
Cohesion: 0.40
Nodes (4): f, jsFloorInt, jsIsFinite, jsRound

### Community 233 - "tags"
Cohesion: 0.50
Nodes (3): skip, tags, screenshots

### Community 234 - "push"
Cohesion: 0.50
Nodes (4): push, branches, paths, tags

### Community 235 - "UpdateDownloader"
Cohesion: 0.50
Nodes (4): HttpUpdateDownloader, UpdateDownloader, _FakeDownloader, _HeldDownloader

### Community 236 - "steps"
Cohesion: 0.50
Nodes (3): steps, displayName, pwsh

### Community 238 - "Point"
Cohesion: 0.50
Nodes (3): Point, x, y

### Community 239 - "ActivityRepository"
Cohesion: 0.67
Nodes (3): ActivityRepository, _FakeActivity, _RemoteActivity

## Knowledge Gaps
- **3756 isolated node(s):** `accounts`, `activity`, `activityT`, `add`, `addDebt` (+3751 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 4437 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **24 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `publish_site.sh script` connect `release-ios.yml` to `release.yml`, `pages.yml`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **What connects `accounts`, `activity`, `activityT` to the rest of the system?**
  _3756 weakly-connected nodes found - possible missing edges._
- **Should `fake_backend.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.012019704433497537 - nodes in this community are weakly interconnected._
- **Why does `jobs` connect `android` to `release.yml`, `web`, `windows`?**
  _High betweenness centrality (0.023) - this node is a cross-community bridge._
- **Should `contracts.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.018518518518518517 - nodes in this community are weakly interconnected._
- **Why does `jobs` connect `ios` to `publish_ios`, `release-ios.yml`?**
  _High betweenness centrality (0.015) - this node is a cross-community bridge._
- **Should `admin.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.02040816326530612 - nodes in this community are weakly interconnected._