# Graph Report - gold-shop-app  (2026-12-19)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 5768 nodes · 8692 edges · 244 communities (219 shown, 25 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 20 edges (avg confidence: 0.8)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- fake_backend.dart
- contracts.dart
- admin.dart
- supabase_backend.dart
- ui.dart
- tools.dart
- data/providers.dart
- records.dart
- session.dart
- package:flutter_riverpod/flutter_riverpod.dart
- fake_admin.dart
- kit.dart
- sale_form_logic.dart
- purchases_view.dart
- workshops_view.dart
- updater_providers.dart
- pdf_report.dart
- fetch-prices-index.ts
- day_picker_dialog.dart
- dart:convert
- GeneratedPluginRegistrant.swift
- clockProvider
- sale_form.dart
- write_lock.dart
- export_rows.dart
- StatelessWidget
- free_explainer.dart
- common.dart
- orders_view.dart
- shopConfigProvider
- admin_backend.dart
- feature_store.dart
- doc_image.dart
- app_updater.dart
- update_service.dart
- live_prices_service.dart
- seasonal_theme_test.dart
- sale.dart
- String
- login_screen.dart
- ConsumerState
- admin_password_test.dart
- employees_page.dart
- admin_screen.dart
- package:material_ui/material_ui.dart
- backup_files.dart
- format.dart
- lock_gate.dart
- steps
- prices_card.dart
- write_lock_ui_test.dart
- app_lock.dart
- invoice_image.dart
- privacy_lists_test.dart
- preview_test.dart
- sales_screen.dart
- ConsumerWidget
- models/prices.dart
- debt_forms.dart
- settings.dart
- settings_screen.dart
- numbers.dart
- deploy-functions.yml
- workshop_page.dart
- updater_test.dart
- package:gold_shop_app/data/data.dart
- backup_data.dart
- sync_queue.dart
- fake_tools.dart
- xlsx_report.dart
- snow_overlay.dart
- prices_page.dart
- exchange_logic.dart
- admin_members.dart
- expenses_page.dart
- whats_new_sheet.dart
- free_version_page.dart
- steps
- router.dart
- customer_records.dart
- telegram_fx.dart
- header_chips.dart
- pill_button.dart
- account_sheets.dart
- calc.dart
- customer_picker.dart
- numbersMaskedProvider
- win32_window.cpp
- app.dart
- words.dart
- whats_new_store.dart
- report_stats.dart
- locked_tool.dart
- src/prices.dart
- index.ts
- admin_presence.dart
- gold_logo.dart
- core/config/shop_config.dart
- month_chart.dart
- password_field.dart
- payments.dart
- storage.dart
- admin_password.dart
- cash_logic.dart
- purchases.dart
- dependencies
- main.dart
- export_service.dart
- sale_card.dart
- free_logic.dart
- exchange_view.dart
- with
- List
- license_gate.dart
- privacy_mode_test.dart
- parsers.ts
- update_manifests.py
- FlutterWindow
- workshop_screen.dart
- number_mask.dart
- required
- lock_store.dart
- package:gold_core/gold_core.dart
- admin_events.dart
- storage_page.dart
- seasonal_theme.dart
- derive_android_key.py
- settings_providers.dart
- State
- seasonal_theme_store.dart
- plan_switches_test.dart
- cash_close_page.dart
- stock_page.dart
- access_flow_test.dart
- liberation_ribbon.dart
- support_chat_page.dart
- sp_today.dart
- workshop_rates_preview_test.dart
- export_card.dart
- dart:async
- file_delivery.dart
- activity_page.dart
- android
- static const
- snow_cap.dart
- export_models.dart
- force_update_gate.dart
- shell.dart
- env
- required
- adaptive.dart
- core/theme/app_theme.dart
- invoice_image_test.dart
- customer_detail_screen.dart
- customer_form.dart
- admin_providers.dart
- showcase.dart
- utils.cpp
- return
- Win32Window
- manifest.json
- build
- VoidCallback
- Widget
- export_assets.dart
- sha256.dart
- double get
- pages.yml
- tab_transitions.dart
- support_chat.dart
- parse_num.dart
- sp_today_fx.dart
- flutter_launcher_icons
- parsers_test.mjs
- check_live_auth.dart
- @immutable
- web_token_web.dart
- bool get
- customers_screen.dart
- settings_logic_test.dart
- MainActivity.kt
- generated_plugin_registrant.cc
- release_required
- slide_transitions.dart
- env
- steps
- app/routes.dart
- pricesServiceProvider
- support_access_store.dart
- whats_new_providers.dart
- gold_core/pubspec.yaml
- .MessageHandler
- _save
- home_export_slot.dart
- UpdateManifests
- steps
- make_app_icon.py
- day_picker_test.dart
- CustomPainter
- release-ios.yml
- test_release_policy.py
- windows
- ios
- with
- dev_dependencies
- flutter
- release.yml
- publish_ios
- outputs
- outputs
- customersRepoProvider
- pubspec.yaml
- analysis_options.yaml
- next_min_build
- web
- membersRepoProvider
- web_token_io.dart
- js_num.dart
- tags
- push
- UpdateDownloader
- UpdatePlatformOps
- steps
- Point
- Size
- Role
- _SiteWarnBannerState
- flutter
- flutter_localizations
- gold_core
- run.sh

## God Nodes (most connected - your core abstractions)
1. `todayProvider` - 38 edges
2. `shopConfigProvider` - 32 edges
3. `clockProvider` - 31 edges
4. `numbersMaskedProvider` - 28 edges
5. `Win32Window` - 27 edges
6. `dependencies` - 25 edges
7. `_SettingsScreenState` - 25 edges
8. `currentRoleProvider` - 24 edges
9. `pricesStateProvider` - 23 edges
10. `build` - 21 edges

## Surprising Connections (you probably didn't know these)
- `_Clock` --implements--> `AppClock`  [EXTRACTED]
  test/features/admin/admin_logic_test.dart → lib/data/models/common.dart
- `main` --references--> `shopConfigProvider`  [EXTRACTED]
  test/features/storage/storage_test.dart → lib/core/providers.dart
- `pump` --references--> `shopConfigProvider`  [EXTRACTED]
  test/features/storage/storage_test.dart → lib/core/providers.dart
- `_Recorder` --implements--> `FileDelivery`  [EXTRACTED]
  test/features/export/invoice_image_test.dart → lib/features/export/file_delivery.dart
- `_FakeDownloader` --implements--> `UpdateDownloader`  [EXTRACTED]
  test/features/settings/updater_test.dart → lib/features/settings/data/app_updater.dart

## Import Cycles
- None detected.

## Communities (244 total, 25 thin omitted)

### Community 0 - "fake_backend.dart"
Cohesion: 0.01
Nodes (166): CashClosesRepository, CustomersRepository, ExpensesRepository, MembersRepository, PurchasesRepository, SalesRepository, StockRepository, accounts (+158 more)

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
Nodes (77): align, amount, askConfirm, b, below, bold, BtnKind, build (+69 more)

### Community 5 - "tools.dart"
Cohesion: 0.03
Nodes (78): above, amount, b, base, below, _blank, _c, code (+70 more)

### Community 6 - "data/providers.dart"
Cohesion: 0.03
Nodes (64): ActivityRepository, FreeVersionService, SyncService, _FakeActivity, FakeFreeVersionService, FakePush, FakeStorageService, FakeSupportChat (+56 more)

### Community 7 - "records.dart"
Cohesion: 0.03
Nodes (69): accessUntil, action, active, ActivityAction, activitySummary, addedBy, amount, amountUsd (+61 more)

### Community 8 - "session.dart"
Cohesion: 0.03
Nodes (67): accessExpiredAr, allSynced, AppUser, AuthErrorKind, AuthState, AuthStatus, blockedMessageAr, canAddCustomers (+59 more)

### Community 9 - "package:flutter_riverpod/flutter_riverpod.dart"
Cohesion: 0.04
Nodes (44): balancesOf, by, _container, main, now, _shop, t, _addFromPicker (+36 more)

### Community 10 - "fake_admin.dart"
Cohesion: 0.03
Nodes (64): InvitesRepository, SupportAccessService, activeTheme, addedBy, approve, approveUser, authEvents, b (+56 more)

### Community 11 - "kit.dart"
Cohesion: 0.03
Nodes (58): actions, autofocus, backLabel, block, bold, BtnKind, BtnSize, build (+50 more)

### Community 12 - "sale_form_logic.dart"
Cohesion: 0.03
Nodes (55): amountText, calc, cid, copyWith, currency, customerId, date, e (+47 more)

### Community 13 - "purchases_view.dart"
Cohesion: 0.05
Nodes (54): Purchase, ScrapDiscount, ScrapPurchase, scrapRepoProvider, allPurchasesProvider, allScrapProvider, buyMonthProvider, close (+46 more)

### Community 14 - "workshops_view.dart"
Cohesion: 0.03
Nodes (56): MoveKind, WageBasis, WageUnit, Workshop, WorkshopBalance, WorkshopMove, _amount, bal (+48 more)

### Community 15 - "updater_providers.dart"
Cohesion: 0.05
Nodes (46): UpdatePlatform, AppUpdater, appUpdaterProvider, build, formatMb, grace, install, _installing (+38 more)

### Community 16 - "pdf_report.dart"
Cohesion: 0.04
Nodes (41): _Align, buildSalesPdf, bytes, _cardH, _colors, doc, endsWith, finishPage (+33 more)

### Community 17 - "fetch-prices-index.ts"
Cohesion: 0.06
Nodes (45): CORS, cronSecret(), fetchFx(), Fx, FX_CARD, FX_FAQ, FX_POST_TITLE, FxParse (+37 more)

### Community 18 - "day_picker_dialog.dart"
Cohesion: 0.04
Nodes (44): _autovalidate, build, _calendarKey, _calendarLandscapeSize, _calendarPortraitSize, color, _counts, createState (+36 more)

### Community 19 - "dart:convert"
Cohesion: 0.05
Nodes (35): RoleSelect, _answer, b, main, _now, _pump, pumpAndSettle, pumpWidget (+27 more)

### Community 20 - "GeneratedPluginRegistrant.swift"
Cohesion: 0.05
Nodes (21): app_links, Cocoa, Flutter, FlutterMacOS, Foundation, AppDelegate, SceneDelegate, RunnerTests (+13 more)

### Community 21 - "clockProvider"
Cohesion: 0.07
Nodes (46): AppShell, build, build, LiraAmount, clockProvider, currentRoleProvider, featureOpenProvider, pricesStateProvider (+38 more)

### Community 22 - "sale_form.dart"
Cohesion: 0.04
Nodes (43): PayLineDraft, SaleFormPreview, monthSalesProvider, _addLine, amount, _amountFocus, _amounts, _bump (+35 more)

### Community 23 - "write_lock.dart"
Cohesion: 0.05
Nodes (40): activeGraceUntil, _change, clock, clockMessageAr, clockSkew, code, currentBuild, devAccess (+32 more)

### Community 24 - "export_rows.dart"
Cohesion: 0.05
Nodes (43): base, buildComparison, buildLedger, buildPurchases, bw, c, cells, changeUsd (+35 more)

### Community 25 - "StatelessWidget"
Cohesion: 0.05
Nodes (43): Extension on SmallText, AppInput, Badge2, CardTitle, ErrText, Field, GCard, HeroBox (+35 more)

### Community 26 - "free_explainer.dart"
Cohesion: 0.05
Nodes (43): _apps, _AppScreen, at, badge, _bar, _c, caption, child (+35 more)

### Community 27 - "common.dart"
Cohesion: 0.05
Nodes (41): AppClock, AppClockX, b, code, contains, DateRange, day, dtOrNull (+33 more)

### Community 28 - "orders_view.dart"
Cohesion: 0.05
Nodes (39): OrderKind, ShopOrder, ordersRepoProvider, _advance, build, _busy, createState, _delete (+31 more)

### Community 29 - "shopConfigProvider"
Cohesion: 0.08
Nodes (37): build, shopConfigProvider, build, AccountChip, FreeBadge, currentUserProvider, freeVersionServiceProvider, supportNumbersVisibleProvider (+29 more)

### Community 30 - "admin_backend.dart"
Cohesion: 0.05
Nodes (38): AdminRepository, LicenseService, FakeAdminRepository, FakeLicenseService, LicenseState, approveUser, authEvents, clock (+30 more)

### Community 31 - "feature_store.dart"
Cohesion: 0.05
Nodes (38): apply, autoPrices, customOrders, defaultOpen, effective, Features, FeatureStore, _fetchedAt (+30 more)

### Community 32 - "doc_image.dart"
Cohesion: 0.05
Nodes (37): align, bd, bg, _C, card, cardTop, dark, decodeLogo (+29 more)

### Community 33 - "app_updater.dart"
Cohesion: 0.06
Nodes (37): canInstallPackages, _channel, clean, download, downloadDir, DownloadProgress, exitApp, file (+29 more)

### Community 34 - "update_service.dart"
Cohesion: 0.05
Nodes (39): build, buildOf, check, client, comingSoon, currentVersion, downloadPageUrl, downloadUrl (+31 more)

### Community 35 - "live_prices_service.dart"
Cohesion: 0.05
Nodes (37): PriceSnapshotsRepository, PricesService, SettingsRepository, FakePricesService, _FakeSettings, _FakeSnapshots, PricesState, c (+29 more)

### Community 36 - "seasonal_theme_test.dart"
Cohesion: 0.06
Nodes (28): BiometricAuth, LocalAuthBiometric, _NoBiometric, _NoBiometric, _NoBiometric, _NoBiometric, _NoBiometric, authenticate (+20 more)

### Community 37 - "sale.dart"
Cohesion: 0.05
Nodes (34): calc_, copyWith, counts, create, createdAt, createdBy, createdByEmail, customerId (+26 more)

### Community 38 - "String"
Cohesion: 0.07
Nodes (35): Extension on String, TodayNotifier, todayProvider, build, BuyMonthNotifier, ReportMonth, allSalesProvider, build (+27 more)

### Community 39 - "login_screen.dart"
Cohesion: 0.06
Nodes (30): authServiceProvider, dataBackendProvider, _logout, build, _busy, _code, createState, dispose (+22 more)

### Community 40 - "ConsumerState"
Cohesion: 0.09
Nodes (32): GoldShopApp, _GoldShopAppState, GoldLogo, _GoldLogoState, authStateProvider, licenseServiceProvider, licenseStateProvider, writeLockProvider (+24 more)

### Community 41 - "admin_password_test.dart"
Cohesion: 0.06
Nodes (24): main, pump, pumpAndSettle, pumpWidget, shop, main, now, pump (+16 more)

### Community 42 - "employees_page.dart"
Cohesion: 0.06
Nodes (34): JoinRequest, UnconfirmedStaff, accessUntilLabel, AccessUntilPicker, account, _busy, code, _ConfirmAccountSheet (+26 more)

### Community 43 - "admin_screen.dart"
Cohesion: 0.07
Nodes (31): LicenseType, adminRepoProvider, seasonalThemeStoreProvider, _save, adminRun, _busy, createState, dispose (+23 more)

### Community 44 - "package:material_ui/material_ui.dart"
Cohesion: 0.07
Nodes (18): build, note, PlaceholderView, title, alerts, _num, priceAlertHits, priceHitText (+10 more)

### Community 45 - "backup_files.dart"
Cohesion: 0.06
Nodes (32): a, add, backupStamp, BackupZip, base, blank, body, book (+24 more)

### Community 46 - "format.dart"
Cohesion: 0.06
Nodes (35): b, body, d, digits, exp, _expand, f2, f4 (+27 more)

### Community 47 - "lock_gate.dart"
Cohesion: 0.06
Nodes (27): _askNewPin, build, createState, _done, _err, _first, _msg, _NewPinSheet (+19 more)

### Community 48 - "steps"
Cohesion: 0.08
Nodes (34): job, pool, steps, job, pool, steps, job, pool (+26 more)

### Community 49 - "prices_card.dart"
Cohesion: 0.06
Nodes (31): b, _busy, chevron, _cream, createState, didUpdateWidget, dispose, _err (+23 more)

### Community 50 - "write_lock_ui_test.dart"
Cohesion: 0.06
Nodes (28): main, t0, main, advance, c, l, load, main (+20 more)

### Community 51 - "app_lock.dart"
Cohesion: 0.06
Nodes (26): AuthRefresh, AppLockController, _auth, authenticate, _available, _bio, BiometricKind, _busy (+18 more)

### Community 52 - "invoice_image.dart"
Cohesion: 0.06
Nodes (28): _brandLine, buildInvoiceSpec, buildStatementSpec, cid, debts, deliver, delivery, fx (+20 more)

### Community 53 - "privacy_lists_test.dart"
Cohesion: 0.06
Nodes (26): DataException, AuthException, UpdateDownloadException, main, _Clock, main, now, t (+18 more)

### Community 54 - "preview_test.dart"
Cohesion: 0.06
Nodes (33): authenticate, available, base, canInstallPackages, _desktop, download, downloadDir, exitApp (+25 more)

### Community 55 - "sales_screen.dart"
Cohesion: 0.07
Nodes (21): build, CustomerDetailScreen, customerDebtsProvider, customerProvider, customerPurchasesProvider, customerSalesProvider, mainSegmentProvider, _BarDelegate (+13 more)

### Community 56 - "ConsumerWidget"
Cohesion: 0.10
Nodes (26): _PurchaseList, monthNetProvider, openSaleCardProvider, saleFormProvider, saleModeProvider, scopeSalesProvider, selDateProvider, build (+18 more)

### Community 57 - "models/prices.dart"
Cohesion: 0.06
Nodes (30): convSide, copyWith, fallbackNotice, formatChanged, formatChangedMessage, fromJson, fromKey, fromRow (+22 more)

### Community 58 - "debt_forms.dart"
Cohesion: 0.06
Nodes (28): a, _amount, _amounts, build, _busy, createState, customer, _date (+20 more)

### Community 59 - "settings.dart"
Cohesion: 0.07
Nodes (27): autoRefresh, convSide, copyWith, expenseCategories, extra, fromKey, fromKv, key (+19 more)

### Community 60 - "settings_screen.dart"
Cohesion: 0.06
Nodes (20): supportAccessServiceProvider, badge, chevron, createState, _EyeToggle, _Group, _GroupTile, icon (+12 more)

### Community 61 - "numbers.dart"
Cohesion: 0.07
Nodes (25): align, child, children, color, gap, grams, label, mode (+17 more)

### Community 62 - "deploy-functions.yml"
Cohesion: 0.07
Nodes (29): concurrency, cancel-in-progress, group, env, runs-on, steps, timeout-minutes, ALL_SECRETS (+21 more)

### Community 63 - "workshop_page.dart"
Cohesion: 0.08
Nodes (26): StatementLine, workshopRepoProvider, backLabel, build, child, createState, _deleteMove, _deleteWorkshop (+18 more)

### Community 64 - "updater_test.dart"
Cohesion: 0.07
Nodes (25): _apk, authenticate, available, bytes, c, calls, canInstall, canInstallPackages (+17 more)

### Community 65 - "package:gold_shop_app/data/data.dart"
Cohesion: 0.08
Nodes (11): activityPeople, filterActivity, main, mv0, all, cb, main, main (+3 more)

### Community 66 - "backup_data.dart"
Cohesion: 0.07
Nodes (28): BackupData, BackupTable, balances, byDate, closes, collectBackup, columns, cust (+20 more)

### Community 67 - "sync_queue.dart"
Cohesion: 0.08
Nodes (26): attempts, data, dir, enqueue, error, _f, FileStore, flush (+18 more)

### Community 68 - "fake_tools.dart"
Cohesion: 0.07
Nodes (26): OrdersRepository, ScrapRepository, WorkshopRepository, FakeBackend, add, addMove, b, _canSee (+18 more)

### Community 69 - "xlsx_report.dart"
Cohesion: 0.07
Nodes (24): all, blank, book, buildLedgerXlsx, _cell, cm, d2, _fill (+16 more)

### Community 70 - "snow_overlay.dart"
Cohesion: 0.07
Nodes (23): build, child, createState, didChangeAppLifecycleState, dispose, enabled, _Flake, flakeCount (+15 more)

### Community 71 - "prices_page.dart"
Cohesion: 0.08
Nodes (26): PricesSourcePref, _c, createState, _ctl, current, dispose, _error, freshness (+18 more)

### Community 72 - "exchange_logic.dart"
Cohesion: 0.07
Nodes (24): buildExchange, d, difference, direct, ex, excess, excessGrams, excessPerGram (+16 more)

### Community 73 - "admin_members.dart"
Cohesion: 0.08
Nodes (24): AdminMember, PendingUser, ShopLicense, _act, _addMember, _AddMemberSheet, _AddMemberSheetState, _approve (+16 more)

### Community 74 - "expenses_page.dart"
Cohesion: 0.09
Nodes (24): Expense, expensesRepoProvider, _add, _amount, build, _cat, createState, _date (+16 more)

### Community 75 - "whats_new_sheet.dart"
Cohesion: 0.09
Nodes (20): whatsNewProvider, build, createState, _ctl, dispose, _ended, _exists, _failed (+12 more)

### Community 76 - "free_version_page.dart"
Cohesion: 0.09
Nodes (17): _bar, build, c, createState, dispose, _done, _error, FreeVersionPage (+9 more)

### Community 77 - "steps"
Cohesion: 0.08
Nodes (24): runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, jobs, check (+16 more)

### Community 78 - "router.dart"
Cohesion: 0.08
Nodes (13): atLogin, authRedirect, build, buildRouter, dispose, refresh, SplashScreen, state (+5 more)

### Community 79 - "customer_records.dart"
Cohesion: 0.08
Nodes (24): Sale, again, build, _busy, confirmDeleteCustomer, createState, _date, dispose (+16 more)

### Community 80 - "telegram_fx.dart"
Cohesion: 0.09
Nodes (21): FxRate, buy, FxFormatError, FxMissing, FxOk, FxParse, fxPostTitle, hashCode (+13 more)

### Community 81 - "header_chips.dart"
Cohesion: 0.11
Nodes (20): activeSeasonalThemeProvider, _AccountSheet, _AccountSheetState, build, _busy, child, createState, expand (+12 more)

### Community 82 - "pill_button.dart"
Cohesion: 0.08
Nodes (23): build, busy, createState, didChangeDependencies, didUpdateWidget, dispose, expand, fontSize (+15 more)

### Community 83 - "account_sheets.dart"
Cohesion: 0.09
Nodes (23): AccountCard, _authErr, build, _busy, controller, createState, ctx, dispose (+15 more)

### Community 84 - "calc.dart"
Cohesion: 0.08
Nodes (22): base, calc_, count, f, fee, feeGrams, finite, grossGrams (+14 more)

### Community 85 - "customer_picker.dart"
Cohesion: 0.10
Nodes (20): accent, _AddNew, _Chosen, createState, digits, dispose, id, matchCustomers (+12 more)

### Community 86 - "numbersMaskedProvider"
Cohesion: 0.11
Nodes (15): build, numbersMaskedProvider, exportDataProvider, runExport, fileDeliveryProvider, _Body, build, _Card (+7 more)

### Community 87 - "win32_window.cpp"
Cohesion: 0.11
Nodes (8): Win32Window::Destroy(), Win32Window::Show(), EnableNonClientDpiScaling, Scale(), Win32Window::Win32Window(), WindowClassRegistrar, class_registered_, instance_

### Community 88 - "app.dart"
Cohesion: 0.09
Nodes (14): build, createState, didChangeAppLifecycleState, dispose, initState, _midnight, _recheck, _refreshToday (+6 more)

### Community 89 - "words.dart"
Cohesion: 0.09
Nodes (20): _below1000, c, dayNameAr, daysAr, gi, h, _hunds, i (+12 more)

### Community 90 - "whats_new_store.dart"
Cohesion: 0.09
Nodes (21): apply, build, _hub, items, _key, load, markSeen, _save (+13 more)

### Community 91 - "report_stats.dart"
Cohesion: 0.09
Nodes (22): byI, byK, compare, d, expenses, grossProfit, ItemRank, items (+14 more)

### Community 92 - "locked_tool.dart"
Cohesion: 0.09
Nodes (21): about, build, child, createState, _down, icon, LockBadge, locked (+13 more)

### Community 93 - "src/prices.dart"
Cohesion: 0.09
Nodes (22): buy, byKarat, fromJson, GoldPrices, hashCode, KaratPrice, karats, operator (+14 more)

### Community 94 - "index.ts"
Cohesion: 0.16
Nodes (20): CORS, cronSecret(), fetchFx(), get(), jumped(), memo, near(), page() (+12 more)

### Community 95 - "admin_presence.dart"
Cohesion: 0.09
Nodes (20): PresenceEntry, ago, b, build, createState, d, didChangeAppLifecycleState, dispose (+12 more)

### Community 96 - "gold_logo.dart"
Cohesion: 0.09
Nodes (20): _angle, animate, aspect, _bandProgress, _bandShader, _bandVisible, _baseShader, _c (+12 more)

### Community 97 - "core/config/shop_config.dart"
Cohesion: 0.09
Nodes (16): colors, copyWith, customerNo, fromJson, googleEnabled, hasBackend, hasHub, _hex (+8 more)

### Community 98 - "month_chart.dart"
Cohesion: 0.09
Nodes (19): build, c, chartValue, geometry, masked, MonthChart, monthRow, negBottom (+11 more)

### Community 99 - "password_field.dart"
Cohesion: 0.10
Nodes (16): autofillHints, build, controller, createState, decoration, fieldKey, focusNode, hideLabel (+8 more)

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

### Community 105 - "dependencies"
Cohesion: 0.09
Nodes (22): dependencies, cupertino_icons, drift, drift_flutter, excel, flutter_riverpod, go_router, http (+14 more)

### Community 106 - "main.dart"
Cohesion: 0.10
Nodes (7): build, ConfigErrorApp, info, main, overrides, shop, ShowcaseHost

### Community 107 - "export_service.dart"
Cohesion: 0.10
Nodes (13): c, cu, customers, e, emit, expenses, message, ok (+5 more)

### Community 108 - "sale_card.dart"
Cohesion: 0.10
Nodes (18): build, CustomerPickerField, customersProvider, build, _CustomerLine, date, DayRow, expanded (+10 more)

### Community 109 - "free_logic.dart"
Cohesion: 0.10
Nodes (16): enable, permission, d, days, expired, fraction, FreeLeft, freePeriod (+8 more)

### Community 110 - "exchange_view.dart"
Cohesion: 0.10
Nodes (18): _autoPrice, _busy, _calc, _changed, createState, _customerId, _date, dispose (+10 more)

### Community 111 - "with"
Cohesion: 0.17
Nodes (21): steps, GH_TOKEN, SITE_TOKEN, T, steps, steps, env, id (+13 more)

### Community 112 - "List"
Cohesion: 0.12
Nodes (13): BottomNav, build, _icon, index, locked, onTap, tabs, DesktopSidePanel (+5 more)

### Community 113 - "license_gate.dart"
Cohesion: 0.10
Nodes (20): LicenseCheck, LicenseInfo, check, checking, child, createState, d, date (+12 more)

### Community 114 - "privacy_mode_test.dart"
Cohesion: 0.10
Nodes (18): _asDeveloper, authenticate, available, _count, _devMember, _leaks, main, _num (+10 more)

### Community 115 - "parsers.ts"
Cohesion: 0.11
Nodes (20): Fx, FX_CARD, FX_FAQ, FxParse, Gold, KaratPrice, KARATS, normDigits() (+12 more)

### Community 116 - "update_manifests.py"
Cohesion: 0.15
Nodes (7): _as_bool(), file_required(), parse_override(), find(), load(), pubspec_build(), save()

### Community 117 - "FlutterWindow"
Cohesion: 0.11
Nodes (6): FlutterWindow::OnDestroy(), FlutterWindow, flutter_controller_, FlutterWindow::FlutterWindow(), project_, Win32Window::OnDestroy()

### Community 118 - "workshop_screen.dart"
Cohesion: 0.11
Nodes (16): build, createState, _examples, last, _locked, _lockedTap, _MoveLook, name (+8 more)

### Community 119 - "number_mask.dart"
Cohesion: 0.11
Nodes (18): child, createState, dispose, HiddenDataCard, hiddenDataText, listsHidden, m, margin (+10 more)

### Community 120 - "required"
Cohesion: 0.10
Nodes (20): default, description, type, android_preview, required, shop, on, push (+12 more)

### Community 121 - "lock_store.dart"
Cohesion: 0.11
Nodes (18): any, biometric, _cfg, copyWith, _defaultFile, face, FileLockStore, finger (+10 more)

### Community 122 - "package:gold_core/gold_core.dart"
Cohesion: 0.11
Nodes (15): d, hmOf, monthLabel, p, parseYmd, _two, ymdOf, ymOf (+7 more)

### Community 123 - "admin_events.dart"
Cohesion: 0.12
Nodes (14): AuthEvent, AuthEventsSection, _AuthEventsSectionState, build, createState, _days, dispose, e (+6 more)

### Community 124 - "storage_page.dart"
Cohesion: 0.12
Nodes (14): storageServiceProvider, _backup, _busy, createState, _keepDays, _keepLabel, _offerBackup, _prune (+6 more)

### Community 125 - "seasonal_theme.dart"
Cohesion: 0.11
Nodes (16): ShopTokensX, buildShopTheme, copyWith, id, lerp, nameAr, palette, parse (+8 more)

### Community 126 - "derive_android_key.py"
Cohesion: 0.18
Nodes (5): derive(), Drbg, is_probable_prime(), main(), prime()

### Community 127 - "settings_providers.dart"
Cohesion: 0.13
Nodes (16): UpdateChecker, build, CashClosePage, _CashClosePageState, allPurchasesProvider, allSalesProvider, biometricProvider, c (+8 more)

### Community 128 - "State"
Cohesion: 0.18
Nodes (16): SlidingBranchContainer, _SlidingBranchContainerState, SnowField, _SnowFieldState, RoundIconButton, _RoundIconButtonState, _MonthPicker, _MonthPickerState (+8 more)

### Community 129 - "seasonal_theme_store.dart"
Cohesion: 0.11
Nodes (17): active, current, enabled, hashCode, _hub, _key, load, operator (+9 more)

### Community 130 - "plan_switches_test.dart"
Cohesion: 0.11
Nodes (14): main, make, sp, tg, _allKeys, b, _basic, _basicShop (+6 more)

### Community 131 - "cash_close_page.dart"
Cohesion: 0.12
Nodes (15): cashClosesRepoProvider, CashBucket, bucket, _BucketRow, _BucketRowState, _ck, controller, createState (+7 more)

### Community 132 - "stock_page.dart"
Cohesion: 0.12
Nodes (15): canEdit, _commit, createState, _ctl, dispose, _draft, _fmt, _focus (+7 more)

### Community 133 - "access_flow_test.dart"
Cohesion: 0.11
Nodes (13): authenticate, available, line, m, main, _overrides, _pubspecVersion, pump (+5 more)

### Community 134 - "liberation_ribbon.dart"
Cohesion: 0.11
Nodes (15): build, _center, child, _edge, LiberationRibbon, _n, _normal, _p0 (+7 more)

### Community 135 - "support_chat_page.dart"
Cohesion: 0.13
Nodes (16): supportChatProvider, _Bubble, build, _busy, createState, dispose, _error, initState (+8 more)

### Community 136 - "sp_today.dart"
Cohesion: 0.13
Nodes (16): byKarat, _card, _comment, detail, fetch, GoldFormatError, GoldOk, GoldPageParser (+8 more)

### Community 137 - "workshop_rates_preview_test.dart"
Cohesion: 0.11
Nodes (16): authenticate, available, f, families, icons, _loadFonts, main, out (+8 more)

### Community 138 - "export_card.dart"
Cohesion: 0.12
Nodes (15): ExportKind, ExportOutcome, build, _busy, createState, didUpdateWidget, ExportCard, _ExportCardState (+7 more)

### Community 139 - "dart:async"
Cohesion: 0.12
Nodes (12): ChangeHub, _changes, dispose, notify, child, createState, didChangeAppLifecycleState, dispose (+4 more)

### Community 140 - "file_delivery.dart"
Cohesion: 0.13
Nodes (13): base, cancelled, deliver, DeliveryResult, FileDelivery, _isDesktop, message, path (+5 more)

### Community 141 - "activity_page.dart"
Cohesion: 0.13
Nodes (14): ActivityEntry, _actions, ActivityPage, _ActivityPageState, build, _chips, createState, entry (+6 more)

### Community 142 - "android"
Cohesion: 0.12
Nodes (17): if, needs, permissions, runs-on, timeout-minutes, jobs, android, prepare (+9 more)

### Community 143 - "static const"
Cohesion: 0.12
Nodes (13): appBuild, demo, Env, n, resolveAppBuild, shop, supabaseAnonKey, supabaseUrl (+5 more)

### Community 144 - "snow_cap.dart"
Cohesion: 0.12
Nodes (15): build, buildPath, child, fillColor, _forSize, h, paint, _path (+7 more)

### Community 145 - "export_models.dart"
Cohesion: 0.12
Nodes (16): c, compareSales, customerNameOf, customerNames, defaultRate, empty, expenses, itemLabel (+8 more)

### Community 146 - "force_update_gate.dart"
Cohesion: 0.12
Nodes (14): UpdateInfo, forcedUpdateProvider, KnownUpdate, build, _checking, child, createState, didChangeAppLifecycleState (+6 more)

### Community 147 - "shell.dart"
Cohesion: 0.12
Nodes (9): activeIcon, allTabs, AppTab, branch, label, settingsBranch, shell, tabsFor (+1 more)

### Community 148 - "env"
Cohesion: 0.20
Nodes (16): env, ANDROID_KEY_ALIAS, ANDROID_KEY_PASSWORD, ANDROID_KEY_SEED, ANDROID_KEYSTORE_BASE64, ANDROID_KEYSTORE_PASSWORD, BUILD, REQUIRED (+8 more)

### Community 149 - "required"
Cohesion: 0.12
Nodes (16): default, description, type, android_preview, required, shop, on, workflow_dispatch (+8 more)

### Community 150 - "adaptive.dart"
Cohesion: 0.13
Nodes (13): barrierDismissible, build, createState, cursor, desktopBreakpoint, desktopDialogWidth, desktopPageWidth, _hover (+5 more)

### Community 151 - "core/theme/app_theme.dart"
Cohesion: 0.12
Nodes (13): AppFonts, base, body, buildTheme, c, copyWith, heading, lerp (+5 more)

### Community 152 - "invoice_image_test.dart"
Cohesion: 0.13
Nodes (10): bytes, d, deliver, _DiskBundle, l, load, _loadFont, main (+2 more)

### Community 153 - "customer_detail_screen.dart"
Cohesion: 0.13
Nodes (8): Debt, customerId, debt, onEdit, onInvoice, sale, _SaleTile, _share

### Community 154 - "customer_form.dart"
Cohesion: 0.14
Nodes (13): Customer, build, createState, customer, _CustomerForm, _CustomerFormState, dispose, _error (+5 more)

### Community 155 - "admin_providers.dart"
Cohesion: 0.18
Nodes (14): AdminMembersSection, _ApproveSheet, _ApproveSheetState, build, adminDate, adminDateTime, adminMembersProvider, adminPendingProvider (+6 more)

### Community 156 - "showcase.dart"
Cohesion: 0.14
Nodes (9): active, email, matches, password, _seedDay, Showcase, start, stop (+1 more)

### Community 157 - "utils.cpp"
Cohesion: 0.18
Nodes (4): wWinMain(), CreateAndAttachConsole(), GetCommandLineArguments(), Utf8FromUtf16()

### Community 158 - "return"
Cohesion: 0.14
Nodes (12): d, digits, filterCustomers, invoiceText, null, open, owed, q (+4 more)

### Community 159 - "Win32Window"
Cohesion: 0.18
Nodes (7): FlutterWindow::OnCreate(), Win32Window::GetClientArea(), Win32Window::OnCreate(), Win32Window, child_content_, quit_on_close_, window_handle_

### Community 160 - "manifest.json"
Cohesion: 0.14
Nodes (13): background_color, dir, display, icons, id, lang, name, orientation (+5 more)

### Community 161 - "build"
Cohesion: 0.18
Nodes (13): developerEmailsProvider, invitesRepoProvider, _redeem, _ApproveJoinSheet, _ApproveJoinSheetState, build, EmployeesPage, _EmployeesPageState (+5 more)

### Community 162 - "VoidCallback"
Cohesion: 0.15
Nodes (11): biometricLabel, _buf, build, createState, didUpdateWidget, dispose, errorTick, onBiometric (+3 more)

### Community 164 - "Widget"
Cohesion: 0.21
Nodes (7): build, createState, DesktopFormDialogHost, _DesktopFormDialogHostState, _open, provider, _show

### Community 165 - "export_assets.dart"
Cohesion: 0.17
Nodes (8): bold, ExportAssets, FontAssets, load, logo, medium, naskh, regular

### Community 166 - "sha256.dart"
Cohesion: 0.17
Nodes (10): bitLen, data, h, _k, map, msg, padded, _rotr (+2 more)

### Community 167 - "double get"
Cohesion: 0.17
Nodes (10): _cg, current, karat, opening, out, pin, purchased, sold (+2 more)

### Community 168 - "pages.yml"
Cohesion: 0.17
Nodes (11): concurrency, cancel-in-progress, group, name, on, push, workflow_dispatch, permissions (+3 more)

### Community 169 - "tab_transitions.dart"
Cohesion: 0.17
Nodes (10): _anim, build, children, createState, currentIndex, didUpdateWidget, dispose, _enterSide (+2 more)

### Community 170 - "support_chat.dart"
Cohesion: 0.17
Nodes (10): at, body, fromDeveloper, fromJson, id, readAt, send, supportMaxLength (+2 more)

### Community 171 - "parse_num.dart"
Cohesion: 0.17
Nodes (11): _arDigits, b, _faDigits, normDigits, parse, parseNum, s, _sep (+3 more)

### Community 172 - "sp_today_fx.dart"
Cohesion: 0.17
Nodes (8): _card, _faq, _noise, _num, page, parse, SpTodayFxParser, _tags

### Community 173 - "flutter_launcher_icons"
Cohesion: 0.17
Nodes (12): flutter_launcher_icons, adaptive_icon_background, adaptive_icon_foreground, adaptive_icon_foreground_inset, android, image_path, ios, remove_alpha_ios (+4 more)

### Community 174 - "parsers_test.mjs"
Cohesion: 0.17
Nodes (5): FX_POST_TITLE, karatOf(), okPair(), parsePma(), put()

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
Nodes (9): _ch, expiry, _hasProfile, isIos, kRenewShortcutName, platformFreeVersion, renew, renewShortcutUrl (+1 more)

### Community 179 - "customers_screen.dart"
Cohesion: 0.22
Nodes (6): customerBalancesProvider, build, createState, CustomersScreen, _CustomersScreenState, _q

### Community 180 - "settings_logic_test.dart"
Cohesion: 0.20
Nodes (6): UpdateAvailable, UpdateResult, UpdateUnknown, UpToDate, main, sale

### Community 185 - "slide_transitions.dart"
Cohesion: 0.20
Nodes (6): kSlideCurve, kSlideDuration, kSlideParallax, slidePageTransitionsTheme, StartSideSlidePageTransitionsBuilder, transitionDuration

### Community 186 - "env"
Cohesion: 0.24
Nodes (10): env, BUILD, REQUIRED, SHOP, SUPABASE_ANON_KEY, SUPABASE_URL, TAG, VERSION (+2 more)

### Community 187 - "steps"
Cohesion: 0.27
Nodes (10): SITE_TOKEN, steps, steps, steps, env, id, if, name (+2 more)

### Community 188 - "app/routes.dart"
Cohesion: 0.20
Nodes (9): admin, customers, login, main, reports, Routes, settings, splash (+1 more)

### Community 189 - "pricesServiceProvider"
Cohesion: 0.20
Nodes (10): pricesServiceProvider, exportOptionsOf, _PriceEditForm, _PriceEditFormState, _refresh, _RefreshButton, _RefreshButtonState, _save (+2 more)

### Community 190 - "support_access_store.dart"
Cohesion: 0.20
Nodes (7): _hub, _key, load, store, SupportAccessStore, _visible, watch

### Community 191 - "whats_new_providers.dart"
Cohesion: 0.20
Nodes (8): WhatsNewItem, defaultWhatsNewVideoUrl, item, newest, running, s, shopId, videoUrl

### Community 192 - "gold_core/pubspec.yaml"
Cohesion: 0.20
Nodes (9): description, dev_dependencies, lints, test, environment, sdk, name, publish_to (+1 more)

### Community 194 - "_save"
Cohesion: 0.31
Nodes (7): stockRepoProvider, _autoPrice, _lastFee, _save, build, StockPage, stockOpeningProvider

### Community 195 - "home_export_slot.dart"
Cohesion: 0.25
Nodes (6): build, createState, _HomeExport, homeExportSlotBuilder, _HomeExportState, _open

### Community 197 - "steps"
Cohesion: 0.22
Nodes (9): runs-on, steps, SITE_TOKEN, jobs, deploy, env, name, run (+1 more)

### Community 198 - "make_app_icon.py"
Cohesion: 0.28
Nodes (3): compose(), emblem(), write_ico()

### Community 199 - "day_picker_test.dart"
Cohesion: 0.25
Nodes (4): _host, main, _rings, _shop

### Community 200 - "CustomPainter"
Cohesion: 0.25
Nodes (7): _RibbonPainter, SnowCapPainter, SnowPainter, _StarPainter, _GPainter, MonthChartPainter, SalesRingPainter

### Community 201 - "release-ios.yml"
Cohesion: 0.29
Nodes (6): gitauth(), publish_site.sh script, concurrency, cancel-in-progress, group, name

### Community 203 - "windows"
Cohesion: 0.25
Nodes (8): run, windows, shell, defaults, if, needs, runs-on, timeout-minutes

### Community 204 - "ios"
Cohesion: 0.25
Nodes (8): if, needs, runs-on, timeout-minutes, jobs, ios, prepare, runs-on

### Community 205 - "with"
Cohesion: 0.25
Nodes (8): with, cache, channel, if-no-files-found, name, path, ref, retention-days

### Community 207 - "dev_dependencies"
Cohesion: 0.25
Nodes (8): dev_dependencies, build_runner, drift_dev, flutter_launcher_icons, flutter_lints, flutter_test, test, sdk

### Community 208 - "flutter"
Cohesion: 0.25
Nodes (8): flutter, assets, fonts, uses-material-design, asset, family, fonts, weight

### Community 209 - "release.yml"
Cohesion: 0.29
Nodes (6): concurrency, cancel-in-progress, group, env, name, permissions

### Community 210 - "publish_ios"
Cohesion: 0.29
Nodes (7): publish_ios, permissions, contents, if, needs, permissions, runs-on

### Community 211 - "outputs"
Cohesion: 0.29
Nodes (7): build, go, required, shop, tag, version, outputs

### Community 212 - "outputs"
Cohesion: 0.29
Nodes (7): build, go, required, shop, tag, version, outputs

### Community 213 - "customersRepoProvider"
Cohesion: 0.29
Nodes (7): customersRepoProvider, _save, _DebtForm, _DebtFormState, _DebtPaymentForm, _DebtPaymentFormState, _save

### Community 214 - "pubspec.yaml"
Cohesion: 0.29
Nodes (6): description, environment, sdk, name, publish_to, version

### Community 215 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 216 - "next_min_build"
Cohesion: 0.40
Nodes (3): _int(), next_min_build(), NextMinBuild

### Community 218 - "web"
Cohesion: 0.40
Nodes (5): web, if, needs, runs-on, timeout-minutes

### Community 219 - "membersRepoProvider"
Cohesion: 0.40
Nodes (5): membersRepoProvider, _editAccess, _invite, _remove, _setRole

### Community 220 - "web_token_io.dart"
Cohesion: 0.40
Nodes (4): webPushAutoAsk, webPushPermission, webPushSupported, webPushToken

### Community 221 - "js_num.dart"
Cohesion: 0.40
Nodes (4): f, jsFloorInt, jsIsFinite, jsRound

### Community 222 - "tags"
Cohesion: 0.50
Nodes (3): skip, tags, screenshots

### Community 223 - "push"
Cohesion: 0.50
Nodes (4): push, branches, paths, tags

### Community 224 - "UpdateDownloader"
Cohesion: 0.50
Nodes (4): HttpUpdateDownloader, UpdateDownloader, _FakeDownloader, _HeldDownloader

### Community 225 - "UpdatePlatformOps"
Cohesion: 0.50
Nodes (4): RealUpdatePlatformOps, UpdatePlatformOps, _FakeOps, _ShotOps

### Community 226 - "steps"
Cohesion: 0.50
Nodes (3): steps, displayName, pwsh

### Community 227 - "Point"
Cohesion: 0.50
Nodes (3): Point, x, y

### Community 228 - "Size"
Cohesion: 0.50
Nodes (3): Size, height, width

## Knowledge Gaps
- **3526 isolated node(s):** `accounts`, `activity`, `activityT`, `add`, `addDebt` (+3521 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 4191 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **25 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Win32Window` connect `Win32Window` to `.MessageHandler`, `Point`, `Size`, `FlutterWindow`, `win32_window.cpp`, `flutter_window.h`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **What connects `accounts`, `activity`, `activityT` to the rest of the system?**
  _3526 weakly-connected nodes found - possible missing edges._
- **Should `fake_backend.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.01232741617357002 - nodes in this community are weakly interconnected._
- **Why does `jobs` connect `ios` to `release-ios.yml`, `publish_ios`?**
  _High betweenness centrality (0.016) - this node is a cross-community bridge._
- **Should `contracts.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.018518518518518517 - nodes in this community are weakly interconnected._
- **Why does `publish_ios` connect `publish_ios` to `env`, `steps`, `ios`?**
  _High betweenness centrality (0.012) - this node is a cross-community bridge._
- **Should `admin.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.02040816326530612 - nodes in this community are weakly interconnected._