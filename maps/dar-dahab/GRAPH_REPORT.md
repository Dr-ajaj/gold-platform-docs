# Graph Report - gold-shop-app  (2026-12-17)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 5733 nodes · 8632 edges · 246 communities (221 shown, 25 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 20 edges (avg confidence: 0.8)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- fake_backend.dart
- contracts.dart
- admin.dart
- supabase_backend.dart
- ui.dart
- tools.dart
- records.dart
- session.dart
- package:flutter_riverpod/flutter_riverpod.dart
- data/providers.dart
- String
- purchases_view.dart
- kit.dart
- fake_admin.dart
- sale_form_logic.dart
- workshops_view.dart
- preview_test.dart
- dart:convert
- employees_page.dart
- updater_providers.dart
- pdf_report.dart
- fetch-prices-index.ts
- day_picker_dialog.dart
- GeneratedPluginRegistrant.swift
- ConsumerState
- prices_card.dart
- free_explainer.dart
- write_lock.dart
- export_rows.dart
- StatelessWidget
- sale_form.dart
- seasonal_theme_test.dart
- feature_store.dart
- doc_image.dart
- stock_page.dart
- update_service.dart
- ConsumerWidget
- sale.dart
- orders_view.dart
- return
- admin_screen.dart
- currentRoleProvider
- package:material_ui/material_ui.dart
- backup_files.dart
- admin_backend.dart
- debt_forms.dart
- package:gold_shop_app/data/data.dart
- write_lock_ui_test.dart
- format.dart
- steps
- invoice_image.dart
- numbersMaskedProvider
- app_updater.dart
- invoice_image_test.dart
- models/prices.dart
- live_prices_service.dart
- expenses_page.dart
- settings_screen.dart
- app_lock.dart
- numbers.dart
- deploy-functions.yml
- updater_test.dart
- workshop_rates_preview_test.dart
- backup_data.dart
- admin_members.dart
- settings.dart
- sync_queue.dart
- access_flow_test.dart
- fake_tools.dart
- xlsx_report.dart
- snow_overlay.dart
- exchange_logic.dart
- sp_today.dart
- State
- settings_providers.dart
- steps
- prices_page.dart
- admin_presence.dart
- lock_gate.dart
- cash_close_page.dart
- telegram_fx.dart
- locked_tool.dart
- header_chips.dart
- pill_button.dart
- common.dart
- login_screen.dart
- account_sheets.dart
- whats_new_sheet.dart
- calc.dart
- win32_window.cpp
- exchange_view.dart
- words.dart
- gold_logo.dart
- whats_new_store.dart
- report_stats.dart
- sales_screen.dart
- src/prices.dart
- index.ts
- core/config/shop_config.dart
- month_chart.dart
- free_version_page.dart
- payments.dart
- storage.dart
- admin_password.dart
- cash_logic.dart
- purchases.dart
- customer_picker.dart
- export_service.dart
- free_logic.dart
- number_mask.dart
- with
- desktop_panel.dart
- customer_records.dart
- privacy_mode_test.dart
- dependencies
- parsers.ts
- update_manifests.py
- FlutterWindow
- about_page.dart
- workshop_screen.dart
- password_field.dart
- required
- write_lock_banner.dart
- license_gate.dart
- home_header.dart
- lock_store.dart
- privacy_lists_test.dart
- admin_events.dart
- main.dart
- storage_page.dart
- seasonal_theme.dart
- reports_screen.dart
- derive_android_key.py
- customer_form.dart
- support_chat_page.dart
- seasonal_theme_store.dart
- file_delivery.dart
- liberation_ribbon.dart
- export_card.dart
- activity_page.dart
- android
- static const
- snow_cap.dart
- export_models.dart
- VoidCallback
- env
- required
- adaptive.dart
- core/theme/app_theme.dart
- sale_card.dart
- free_version.dart
- customer_detail_screen.dart
- settings_logic_test.dart
- utils.cpp
- Win32Window
- manifest.json
- List
- package:gold_core/gold_core.dart
- Widget
- build
- sha256.dart
- double get
- pages.yml
- authServiceProvider
- support_chat.dart
- admin_providers.dart
- parse_num.dart
- flutter_launcher_icons
- parsers_test.mjs
- check_live_auth.dart
- @immutable
- web_token_web.dart
- bool get
- MainActivity.kt
- generated_plugin_registrant.cc
- release_required
- slide_transitions.dart
- env
- steps
- core/config/env.dart
- dates.dart
- storage_banner.dart
- gold_core/pubspec.yaml
- .MessageHandler
- home_export_slot.dart
- UpdateManifests
- steps
- make_app_icon.py
- seed.dart
- day_picker_test.dart
- CustomPainter
- release-ios.yml
- test_release_policy.py
- windows
- ios
- with
- AppClock
- UpdateFlow
- dev_dependencies
- flutter
- release.yml
- publish_ios
- outputs
- outputs
- seasonal_providers.dart
- pubspec.yaml
- analysis_options.yaml
- next_min_build
- web
- web_token_io.dart
- customers_logic_test.dart
- js_num.dart
- tags
- push
- AuthService
- UpdateDownloader
- UpdatePlatformOps
- steps
- Point
- Size
- ActivityRepository
- AdminRepository
- LicenseService
- PricesService
- SupportAccessService
- SyncService
- PushService
- Role
- flutter
- flutter_localizations
- gold_core
- run.sh

## God Nodes (most connected - your core abstractions)
1. `todayProvider` - 38 edges
2. `clockProvider` - 31 edges
3. `shopConfigProvider` - 30 edges
4. `numbersMaskedProvider` - 28 edges
5. `Win32Window` - 27 edges
6. `_SettingsScreenState` - 25 edges
7. `dependencies` - 24 edges
8. `currentRoleProvider` - 24 edges
9. `pricesStateProvider` - 23 edges
10. `build` - 21 edges

## Surprising Connections (you probably didn't know these)
- `_MovableClock` --implements--> `AppClock`  [EXTRACTED]
  test/data/today_rollover_test.dart → lib/data/models/common.dart
- `_Clock` --implements--> `AppClock`  [EXTRACTED]
  test/data/write_lock_test.dart → lib/data/models/common.dart
- `main` --references--> `shopConfigProvider`  [EXTRACTED]
  test/features/storage/storage_test.dart → lib/core/providers.dart
- `pump` --references--> `shopConfigProvider`  [EXTRACTED]
  test/features/storage/storage_test.dart → lib/core/providers.dart
- `_Recorder` --implements--> `FileDelivery`  [EXTRACTED]
  test/features/export/invoice_image_test.dart → lib/features/export/file_delivery.dart

## Import Cycles
- None detected.

## Communities (246 total, 25 thin omitted)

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
Nodes (85): appBuild, approve, appVersion, auth, _autoAskPush, b, changeEmail, changePassword (+77 more)

### Community 4 - "ui.dart"
Cohesion: 0.02
Nodes (77): align, amount, askConfirm, b, below, bold, BtnKind, build (+69 more)

### Community 5 - "tools.dart"
Cohesion: 0.03
Nodes (78): above, amount, b, base, below, _blank, _c, code (+70 more)

### Community 6 - "records.dart"
Cohesion: 0.03
Nodes (69): accessUntil, action, active, ActivityAction, activitySummary, addedBy, amount, amountUsd (+61 more)

### Community 7 - "session.dart"
Cohesion: 0.03
Nodes (67): accessExpiredAr, allSynced, AppUser, AuthErrorKind, AuthState, AuthStatus, blockedMessageAr, canAddCustomers (+59 more)

### Community 8 - "package:flutter_riverpod/flutter_riverpod.dart"
Cohesion: 0.04
Nodes (45): balancesOf, by, _container, main, _MovableClock, now, _shop, t (+37 more)

### Community 9 - "data/providers.dart"
Cohesion: 0.03
Nodes (55): InvitesRepository, FakeInvitesRepository, FakeStorageService, FakeSupportChat, activity, activityRepoProvider, admin, auth (+47 more)

### Community 10 - "String"
Cohesion: 0.05
Nodes (55): Extension on String, TodayNotifier, todayProvider, build, BuyMonthNotifier, ReportMonth, allSalesProvider, build (+47 more)

### Community 11 - "purchases_view.dart"
Cohesion: 0.05
Nodes (58): Purchase, ScrapDiscount, ScrapPurchase, purchasesRepoProvider, scrapRepoProvider, _save, allPurchasesProvider, allScrapProvider (+50 more)

### Community 12 - "kit.dart"
Cohesion: 0.03
Nodes (58): actions, autofocus, backLabel, block, bold, BtnKind, BtnSize, build (+50 more)

### Community 13 - "fake_admin.dart"
Cohesion: 0.03
Nodes (58): activeTheme, addedBy, approve, approveUser, authEvents, b, codes, confirmAccount (+50 more)

### Community 14 - "sale_form_logic.dart"
Cohesion: 0.03
Nodes (55): amountText, calc, cid, copyWith, currency, customerId, date, e (+47 more)

### Community 15 - "workshops_view.dart"
Cohesion: 0.03
Nodes (56): MoveKind, WageBasis, WageUnit, Workshop, WorkshopBalance, WorkshopMove, _amount, bal (+48 more)

### Community 16 - "preview_test.dart"
Cohesion: 0.04
Nodes (46): atLogin, authRedirect, build, buildRouter, dispose, refresh, SplashScreen, state (+38 more)

### Community 17 - "dart:convert"
Cohesion: 0.05
Nodes (36): main, pump, pumpAndSettle, pumpWidget, shop, main, pump, pumpWidget (+28 more)

### Community 18 - "employees_page.dart"
Cohesion: 0.05
Nodes (52): JoinRequest, UnconfirmedStaff, developerEmailsProvider, invitesRepoProvider, membersRepoProvider, _redeem, accessUntilLabel, AccessUntilPicker (+44 more)

### Community 19 - "updater_providers.dart"
Cohesion: 0.05
Nodes (45): UpdatePlatform, AppUpdater, appUpdaterProvider, build, formatMb, grace, install, _installing (+37 more)

### Community 20 - "pdf_report.dart"
Cohesion: 0.04
Nodes (41): _Align, buildSalesPdf, bytes, _cardH, _colors, doc, endsWith, finishPage (+33 more)

### Community 21 - "fetch-prices-index.ts"
Cohesion: 0.06
Nodes (45): CORS, cronSecret(), fetchFx(), Fx, FX_CARD, FX_FAQ, FX_POST_TITLE, FxParse (+37 more)

### Community 22 - "day_picker_dialog.dart"
Cohesion: 0.04
Nodes (44): _autovalidate, build, _calendarKey, _calendarLandscapeSize, _calendarPortraitSize, color, _counts, createState (+36 more)

### Community 23 - "GeneratedPluginRegistrant.swift"
Cohesion: 0.05
Nodes (21): app_links, Cocoa, Flutter, FlutterMacOS, Foundation, AppDelegate, SceneDelegate, RunnerTests (+13 more)

### Community 24 - "ConsumerState"
Cohesion: 0.07
Nodes (46): GoldShopApp, _GoldShopAppState, clockProvider, pricesStateProvider, refresh, salesRepoProvider, _PickerSheet, _RecordForm (+38 more)

### Community 25 - "prices_card.dart"
Cohesion: 0.05
Nodes (43): pricesServiceProvider, settingsRepoProvider, exportOptionsOf, b, _busy, chevron, _cream, createState (+35 more)

### Community 26 - "free_explainer.dart"
Cohesion: 0.04
Nodes (45): _apps, _AppScreen, at, badge, _bar, _c, caption, child (+37 more)

### Community 27 - "write_lock.dart"
Cohesion: 0.05
Nodes (40): activeGraceUntil, _change, clock, clockMessageAr, clockSkew, code, currentBuild, devAccess (+32 more)

### Community 28 - "export_rows.dart"
Cohesion: 0.05
Nodes (43): base, buildComparison, buildLedger, buildPurchases, bw, c, cells, changeUsd (+35 more)

### Community 29 - "StatelessWidget"
Cohesion: 0.05
Nodes (43): Extension on SmallText, AppInput, Badge2, CardTitle, ErrText, Field, GCard, HeroBox (+35 more)

### Community 30 - "sale_form.dart"
Cohesion: 0.05
Nodes (40): PayLineDraft, SaleFormPreview, _addLine, amount, _amountFocus, _amounts, _bump, _busy (+32 more)

### Community 31 - "seasonal_theme_test.dart"
Cohesion: 0.05
Nodes (25): createState, didChangeAppLifecycleState, dispose, _midnight, _recheck, _refreshToday, router, _scheduleMidnight (+17 more)

### Community 32 - "feature_store.dart"
Cohesion: 0.05
Nodes (38): apply, autoPrices, customOrders, defaultOpen, effective, Features, FeatureStore, _fetchedAt (+30 more)

### Community 33 - "doc_image.dart"
Cohesion: 0.05
Nodes (37): align, bd, bg, _C, card, cardTop, dark, decodeLogo (+29 more)

### Community 34 - "stock_page.dart"
Cohesion: 0.07
Nodes (35): AccountChip, currentUserProvider, stockRepoProvider, supportNumbersVisibleProvider, adminShopsProvider, AdminScreen, _AdminScreenState, build (+27 more)

### Community 35 - "update_service.dart"
Cohesion: 0.05
Nodes (39): build, buildOf, check, client, comingSoon, currentVersion, downloadPageUrl, downloadUrl (+31 more)

### Community 36 - "ConsumerWidget"
Cohesion: 0.08
Nodes (34): DesktopSidePanel, shopConfigProvider, build, UpdateInfo, AboutPage, _AboutPageState, build, _check (+26 more)

### Community 37 - "sale.dart"
Cohesion: 0.05
Nodes (34): calc_, copyWith, counts, create, createdAt, createdBy, createdByEmail, customerId (+26 more)

### Community 38 - "orders_view.dart"
Cohesion: 0.06
Nodes (34): OrderKind, ShopOrder, ordersRepoProvider, _advance, _busy, createState, _delete, _deposit (+26 more)

### Community 39 - "return"
Cohesion: 0.05
Nodes (31): d, digits, filterCustomers, invoiceText, null, open, owed, q (+23 more)

### Community 40 - "admin_screen.dart"
Cohesion: 0.07
Nodes (31): LicenseType, adminRepoProvider, seasonalThemeStoreProvider, _save, adminRun, _busy, createState, dispose (+23 more)

### Community 41 - "currentRoleProvider"
Cohesion: 0.07
Nodes (24): activeIcon, allTabs, AppShell, AppTab, branch, build, label, settingsBranch (+16 more)

### Community 42 - "package:material_ui/material_ui.dart"
Cohesion: 0.07
Nodes (18): build, note, PlaceholderView, title, alerts, _num, priceAlertHits, priceHitText (+10 more)

### Community 43 - "backup_files.dart"
Cohesion: 0.06
Nodes (32): a, add, backupStamp, BackupZip, base, blank, body, book (+24 more)

### Community 44 - "admin_backend.dart"
Cohesion: 0.06
Nodes (32): LicenseState, approveUser, authEvents, clock, confirmEmail, current, db, _hub (+24 more)

### Community 45 - "debt_forms.dart"
Cohesion: 0.06
Nodes (32): a, _amount, _amounts, build, _busy, createState, customer, _date (+24 more)

### Community 46 - "package:gold_shop_app/data/data.dart"
Cohesion: 0.06
Nodes (20): activityPeople, filterActivity, advance, c, l, load, main, now (+12 more)

### Community 47 - "write_lock_ui_test.dart"
Cohesion: 0.06
Nodes (29): main, t0, main, advance, c, _Clock, l, load (+21 more)

### Community 48 - "format.dart"
Cohesion: 0.06
Nodes (35): b, body, d, digits, exp, _expand, f2, f4 (+27 more)

### Community 49 - "steps"
Cohesion: 0.08
Nodes (34): job, pool, steps, job, pool, steps, job, pool (+26 more)

### Community 50 - "invoice_image.dart"
Cohesion: 0.06
Nodes (28): _brandLine, buildInvoiceSpec, buildStatementSpec, cid, debts, deliver, delivery, fx (+20 more)

### Community 51 - "numbersMaskedProvider"
Cohesion: 0.09
Nodes (31): StatementLine, numbersMaskedProvider, workshopRepoProvider, build, CustomerPickerField, _PickerSheetState, customersProvider, build (+23 more)

### Community 52 - "app_updater.dart"
Cohesion: 0.06
Nodes (29): canInstallPackages, _channel, clean, download, downloadDir, DownloadProgress, exitApp, file (+21 more)

### Community 53 - "invoice_image_test.dart"
Cohesion: 0.06
Nodes (20): bold, ExportAssets, FontAssets, load, logo, medium, naskh, regular (+12 more)

### Community 54 - "models/prices.dart"
Cohesion: 0.06
Nodes (30): convSide, copyWith, fallbackNotice, formatChanged, formatChangedMessage, fromJson, fromKey, fromRow (+22 more)

### Community 55 - "live_prices_service.dart"
Cohesion: 0.06
Nodes (30): PricesState, c, clearManual, clock, dispose, Fetch, _fetchFx, fromResponse (+22 more)

### Community 56 - "expenses_page.dart"
Cohesion: 0.08
Nodes (30): build, LiraAmount, Expense, expensesRepoProvider, shopSettingsProvider, SelKaratNotifier, _autoPrice, _add (+22 more)

### Community 57 - "settings_screen.dart"
Cohesion: 0.06
Nodes (20): supportAccessServiceProvider, badge, chevron, createState, _EyeToggle, _Group, _GroupTile, icon (+12 more)

### Community 58 - "app_lock.dart"
Cohesion: 0.06
Nodes (24): _auth, authenticate, _available, _bio, BiometricKind, _busy, checkPin, _config (+16 more)

### Community 59 - "numbers.dart"
Cohesion: 0.07
Nodes (25): align, child, children, color, gap, grams, label, mode (+17 more)

### Community 60 - "deploy-functions.yml"
Cohesion: 0.07
Nodes (29): concurrency, cancel-in-progress, group, env, runs-on, steps, timeout-minutes, ALL_SECRETS (+21 more)

### Community 61 - "updater_test.dart"
Cohesion: 0.07
Nodes (25): _apk, authenticate, available, bytes, c, calls, canInstall, canInstallPackages (+17 more)

### Community 62 - "workshop_rates_preview_test.dart"
Cohesion: 0.07
Nodes (27): BiometricAuth, LocalAuthBiometric, _NoBiometric, _NoBiometric, _NoBiometric, _NoBiometric, _NoBiometric, _NoBiometric (+19 more)

### Community 63 - "backup_data.dart"
Cohesion: 0.07
Nodes (28): BackupData, BackupTable, balances, byDate, closes, collectBackup, columns, cust (+20 more)

### Community 64 - "admin_members.dart"
Cohesion: 0.08
Nodes (26): AdminMember, PendingUser, ShopLicense, _act, _addMember, _AddMemberSheet, _AddMemberSheetState, _approve (+18 more)

### Community 65 - "settings.dart"
Cohesion: 0.08
Nodes (24): autoRefresh, convSide, copyWith, expenseCategories, extra, fromKey, fromKv, key (+16 more)

### Community 66 - "sync_queue.dart"
Cohesion: 0.08
Nodes (26): attempts, data, dir, enqueue, error, _f, FileStore, flush (+18 more)

### Community 67 - "access_flow_test.dart"
Cohesion: 0.08
Nodes (20): DataException, AuthException, UpdateDownloadException, main, authenticate, available, line, m (+12 more)

### Community 68 - "fake_tools.dart"
Cohesion: 0.07
Nodes (26): OrdersRepository, ScrapRepository, WorkshopRepository, FakeBackend, add, addMove, b, _canSee (+18 more)

### Community 69 - "xlsx_report.dart"
Cohesion: 0.07
Nodes (24): all, blank, book, buildLedgerXlsx, _cell, cm, d2, _fill (+16 more)

### Community 70 - "snow_overlay.dart"
Cohesion: 0.07
Nodes (23): build, child, createState, didChangeAppLifecycleState, dispose, enabled, _Flake, flakeCount (+15 more)

### Community 71 - "exchange_logic.dart"
Cohesion: 0.07
Nodes (24): buildExchange, d, difference, direct, ex, excess, excessGrams, excessPerGram (+16 more)

### Community 72 - "sp_today.dart"
Cohesion: 0.08
Nodes (21): byKarat, _card, _comment, detail, fetch, _card, _faq, _noise (+13 more)

### Community 73 - "State"
Cohesion: 0.12
Nodes (22): SlidingBranchContainer, _SlidingBranchContainerState, SnowField, _SnowFieldState, PasswordField, _PasswordFieldState, RoundIconButton, _RoundIconButtonState (+14 more)

### Community 74 - "settings_providers.dart"
Cohesion: 0.09
Nodes (19): UpdateChecker, _askNewPin, build, createState, _done, _err, _first, _msg (+11 more)

### Community 75 - "steps"
Cohesion: 0.08
Nodes (24): runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, jobs, check (+16 more)

### Community 76 - "prices_page.dart"
Cohesion: 0.08
Nodes (24): PricesSourcePref, _c, createState, _ctl, current, dispose, _error, freshness (+16 more)

### Community 77 - "admin_presence.dart"
Cohesion: 0.09
Nodes (22): PresenceEntry, ago, b, build, createState, d, didChangeAppLifecycleState, dispose (+14 more)

### Community 78 - "lock_gate.dart"
Cohesion: 0.09
Nodes (20): AuthRefresh, AppLockController, AppLockGate, _AppLockGateState, _bio, _c, child, controller (+12 more)

### Community 79 - "cash_close_page.dart"
Cohesion: 0.11
Nodes (21): cashClosesRepoProvider, CashBucket, bucket, _BucketRow, _BucketRowState, build, CashClosePage, _CashClosePageState (+13 more)

### Community 80 - "telegram_fx.dart"
Cohesion: 0.09
Nodes (21): FxRate, buy, FxFormatError, FxMissing, FxOk, FxParse, fxPostTitle, hashCode (+13 more)

### Community 81 - "locked_tool.dart"
Cohesion: 0.09
Nodes (21): about, build, child, createState, _down, icon, LockBadge, locked (+13 more)

### Community 82 - "header_chips.dart"
Cohesion: 0.11
Nodes (20): activeSeasonalThemeProvider, _AccountSheet, _AccountSheetState, build, _busy, child, createState, expand (+12 more)

### Community 83 - "pill_button.dart"
Cohesion: 0.08
Nodes (23): build, busy, createState, didChangeDependencies, didUpdateWidget, dispose, expand, fontSize (+15 more)

### Community 84 - "common.dart"
Cohesion: 0.08
Nodes (23): b, code, contains, DateRange, day, dtOrNull, from, h (+15 more)

### Community 85 - "login_screen.dart"
Cohesion: 0.08
Nodes (20): _busy, _code, createState, dispose, _email, _emailMode, _err, _error (+12 more)

### Community 86 - "account_sheets.dart"
Cohesion: 0.09
Nodes (23): AccountCard, _authErr, build, _busy, controller, createState, ctx, dispose (+15 more)

### Community 87 - "whats_new_sheet.dart"
Cohesion: 0.10
Nodes (18): whatsNewProvider, build, createState, _ctl, dispose, _ended, _failed, initState (+10 more)

### Community 88 - "calc.dart"
Cohesion: 0.08
Nodes (22): base, calc_, count, f, fee, feeGrams, finite, grossGrams (+14 more)

### Community 89 - "win32_window.cpp"
Cohesion: 0.11
Nodes (8): Win32Window::Destroy(), Win32Window::Show(), EnableNonClientDpiScaling, Scale(), Win32Window::Win32Window(), WindowClassRegistrar, class_registered_, instance_

### Community 90 - "exchange_view.dart"
Cohesion: 0.09
Nodes (20): _autoPrice, build, _busy, _calc, _changed, createState, _customerId, _date (+12 more)

### Community 91 - "words.dart"
Cohesion: 0.09
Nodes (20): _below1000, c, dayNameAr, daysAr, gi, h, _hunds, i (+12 more)

### Community 92 - "gold_logo.dart"
Cohesion: 0.09
Nodes (22): _angle, animate, aspect, _bandProgress, _bandShader, _bandVisible, _baseShader, _c (+14 more)

### Community 93 - "whats_new_store.dart"
Cohesion: 0.09
Nodes (21): apply, build, _hub, items, _key, load, markSeen, _save (+13 more)

### Community 94 - "report_stats.dart"
Cohesion: 0.09
Nodes (22): byI, byK, compare, d, expenses, grossProfit, ItemRank, items (+14 more)

### Community 95 - "sales_screen.dart"
Cohesion: 0.09
Nodes (13): mainSegmentProvider, _BarDelegate, build, _buyFormKey, createState, _desktop, dispose, maxExtent (+5 more)

### Community 96 - "src/prices.dart"
Cohesion: 0.09
Nodes (22): buy, byKarat, fromJson, GoldPrices, hashCode, KaratPrice, karats, operator (+14 more)

### Community 97 - "index.ts"
Cohesion: 0.16
Nodes (20): CORS, cronSecret(), fetchFx(), get(), jumped(), memo, near(), page() (+12 more)

### Community 98 - "core/config/shop_config.dart"
Cohesion: 0.09
Nodes (16): colors, copyWith, customerNo, fromJson, googleEnabled, hasBackend, hasHub, _hex (+8 more)

### Community 99 - "month_chart.dart"
Cohesion: 0.09
Nodes (19): build, c, chartValue, geometry, masked, MonthChart, monthRow, negBottom (+11 more)

### Community 100 - "free_version_page.dart"
Cohesion: 0.10
Nodes (18): FreeBadge, freeVersionServiceProvider, _bar, build, c, createState, dispose, _done (+10 more)

### Community 101 - "payments.dart"
Cohesion: 0.09
Nodes (20): amount, b, code, Currency, fromCode, fromJson, fromKey, isChange (+12 more)

### Community 102 - "storage.dart"
Cohesion: 0.09
Nodes (20): critPct, dataBytes, dbBytes, fromJson, level, limitBytes, logsBytes, oldestLogAt (+12 more)

### Community 103 - "admin_password.dart"
Cohesion: 0.10
Nodes (20): AdminAccountMenu, build, _busy, _confirm, confirmed, createState, dispose, email (+12 more)

### Community 104 - "cash_logic.dart"
Cohesion: 0.09
Nodes (21): alwaysShown, bucketKeyOf, cashBuckets, cashDiff, closeDifferences, currency, diffText, exp (+13 more)

### Community 105 - "purchases.dart"
Cohesion: 0.09
Nodes (21): avg, boughtV, boughtW, date, diff, extra, m, MonthCompare (+13 more)

### Community 106 - "customer_picker.dart"
Cohesion: 0.10
Nodes (18): accent, _AddNew, _Chosen, createState, digits, dispose, id, matchCustomers (+10 more)

### Community 107 - "export_service.dart"
Cohesion: 0.10
Nodes (13): c, cu, customers, e, emit, expenses, message, ok (+5 more)

### Community 108 - "free_logic.dart"
Cohesion: 0.10
Nodes (16): enable, permission, d, days, expired, fraction, FreeLeft, freePeriod (+8 more)

### Community 109 - "number_mask.dart"
Cohesion: 0.10
Nodes (19): build, child, createState, dispose, HiddenDataCard, hiddenDataText, listsHidden, m (+11 more)

### Community 110 - "with"
Cohesion: 0.17
Nodes (21): steps, GH_TOKEN, SITE_TOKEN, T, steps, steps, env, id (+13 more)

### Community 111 - "desktop_panel.dart"
Cohesion: 0.11
Nodes (13): BottomNav, build, _icon, index, locked, onTap, tabs, build (+5 more)

### Community 112 - "customer_records.dart"
Cohesion: 0.10
Nodes (20): again, build, _busy, confirmDeleteCustomer, createState, _date, dispose, _error (+12 more)

### Community 113 - "privacy_mode_test.dart"
Cohesion: 0.10
Nodes (18): _asDeveloper, authenticate, available, _count, _devMember, _leaks, main, _num (+10 more)

### Community 114 - "dependencies"
Cohesion: 0.10
Nodes (21): dependencies, cupertino_icons, drift, drift_flutter, excel, flutter_riverpod, go_router, intl (+13 more)

### Community 115 - "parsers.ts"
Cohesion: 0.11
Nodes (20): Fx, FX_CARD, FX_FAQ, FxParse, Gold, KaratPrice, KARATS, normDigits() (+12 more)

### Community 116 - "update_manifests.py"
Cohesion: 0.15
Nodes (7): _as_bool(), file_required(), parse_override(), find(), load(), pubspec_build(), save()

### Community 117 - "FlutterWindow"
Cohesion: 0.11
Nodes (6): FlutterWindow::OnDestroy(), FlutterWindow, flutter_controller_, FlutterWindow::FlutterWindow(), project_, Win32Window::OnDestroy()

### Community 118 - "about_page.dart"
Cohesion: 0.11
Nodes (13): WhatsNewItem, _checking, _CheckResult, createState, _result, version, defaultWhatsNewVideoUrl, item (+5 more)

### Community 119 - "workshop_screen.dart"
Cohesion: 0.11
Nodes (15): createState, _examples, last, _locked, _lockedTap, _MoveLook, name, phone (+7 more)

### Community 120 - "password_field.dart"
Cohesion: 0.10
Nodes (14): autofillHints, build, controller, createState, decoration, fieldKey, focusNode, hideLabel (+6 more)

### Community 121 - "required"
Cohesion: 0.10
Nodes (20): default, description, type, android_preview, required, shop, on, push (+12 more)

### Community 122 - "write_lock_banner.dart"
Cohesion: 0.14
Nodes (18): initState, licenseServiceProvider, licenseStateProvider, writeLockProvider, writeLockReasonProvider, build, didChangeAppLifecycleState, LicenseGate (+10 more)

### Community 123 - "license_gate.dart"
Cohesion: 0.10
Nodes (19): LicenseCheck, LicenseInfo, check, checking, child, createState, d, date (+11 more)

### Community 124 - "home_header.dart"
Cohesion: 0.10
Nodes (12): _chips, compact, height, _openFreeVersion, _app, b, c, _container (+4 more)

### Community 125 - "lock_store.dart"
Cohesion: 0.11
Nodes (18): any, biometric, _cfg, copyWith, _defaultFile, face, FileLockStore, finger (+10 more)

### Community 126 - "privacy_lists_test.dart"
Cohesion: 0.10
Nodes (17): _asDeveloper, authenticate, available, _demoNames, _devMember, _hidden, main, _nameLeaks (+9 more)

### Community 127 - "admin_events.dart"
Cohesion: 0.12
Nodes (14): AuthEvent, AuthEventsSection, _AuthEventsSectionState, build, createState, _days, dispose, e (+6 more)

### Community 128 - "main.dart"
Cohesion: 0.11
Nodes (6): build, ConfigErrorApp, info, main, overrides, shop

### Community 129 - "storage_page.dart"
Cohesion: 0.12
Nodes (14): storageServiceProvider, _backup, _busy, createState, _keepDays, _keepLabel, _offerBackup, _prune (+6 more)

### Community 130 - "seasonal_theme.dart"
Cohesion: 0.11
Nodes (16): ShopTokensX, buildShopTheme, copyWith, id, lerp, nameAr, palette, parse (+8 more)

### Community 131 - "reports_screen.dart"
Cohesion: 0.13
Nodes (11): exportDataProvider, _Body, build, _Card, child, cur, data, desktop (+3 more)

### Community 132 - "derive_android_key.py"
Cohesion: 0.18
Nodes (5): derive(), Drbg, is_probable_prime(), main(), prime()

### Community 133 - "customer_form.dart"
Cohesion: 0.12
Nodes (16): Customer, customersRepoProvider, build, createState, customer, _CustomerForm, _CustomerFormState, dispose (+8 more)

### Community 134 - "support_chat_page.dart"
Cohesion: 0.12
Nodes (16): supportChatProvider, _Bubble, build, _busy, createState, dispose, _error, initState (+8 more)

### Community 135 - "seasonal_theme_store.dart"
Cohesion: 0.11
Nodes (17): active, current, enabled, hashCode, _hub, _key, load, operator (+9 more)

### Community 136 - "file_delivery.dart"
Cohesion: 0.12
Nodes (15): runExport, base, cancelled, deliver, DeliveryResult, FileDelivery, fileDeliveryProvider, _isDesktop (+7 more)

### Community 137 - "liberation_ribbon.dart"
Cohesion: 0.11
Nodes (15): build, _center, child, _edge, LiberationRibbon, _n, _normal, _p0 (+7 more)

### Community 138 - "export_card.dart"
Cohesion: 0.12
Nodes (15): ExportKind, ExportOutcome, build, _busy, createState, didUpdateWidget, ExportCard, _ExportCardState (+7 more)

### Community 139 - "activity_page.dart"
Cohesion: 0.13
Nodes (14): ActivityEntry, _actions, ActivityPage, _ActivityPageState, build, _chips, createState, entry (+6 more)

### Community 140 - "android"
Cohesion: 0.12
Nodes (17): if, needs, permissions, runs-on, timeout-minutes, jobs, android, prepare (+9 more)

### Community 141 - "static const"
Cohesion: 0.12
Nodes (13): admin, customers, login, main, reports, Routes, settings, splash (+5 more)

### Community 142 - "snow_cap.dart"
Cohesion: 0.12
Nodes (15): build, buildPath, child, fillColor, _forSize, h, paint, _path (+7 more)

### Community 143 - "export_models.dart"
Cohesion: 0.12
Nodes (16): c, compareSales, customerNameOf, customerNames, defaultRate, empty, expenses, itemLabel (+8 more)

### Community 144 - "VoidCallback"
Cohesion: 0.13
Nodes (13): biometricLabel, _buf, build, createState, didUpdateWidget, dispose, errorTick, onBiometric (+5 more)

### Community 145 - "env"
Cohesion: 0.20
Nodes (16): env, ANDROID_KEY_ALIAS, ANDROID_KEY_PASSWORD, ANDROID_KEY_SEED, ANDROID_KEYSTORE_BASE64, ANDROID_KEYSTORE_PASSWORD, BUILD, REQUIRED (+8 more)

### Community 146 - "required"
Cohesion: 0.12
Nodes (16): default, description, type, android_preview, required, shop, on, workflow_dispatch (+8 more)

### Community 147 - "adaptive.dart"
Cohesion: 0.13
Nodes (13): barrierDismissible, build, createState, cursor, desktopBreakpoint, desktopDialogWidth, desktopPageWidth, _hover (+5 more)

### Community 148 - "core/theme/app_theme.dart"
Cohesion: 0.12
Nodes (13): AppFonts, base, body, buildTheme, c, copyWith, heading, lerp (+5 more)

### Community 149 - "sale_card.dart"
Cohesion: 0.12
Nodes (14): Sale, SaleExportX, date, DayRow, expanded, _ltr, ltrSpan, name (+6 more)

### Community 150 - "free_version.dart"
Cohesion: 0.13
Nodes (12): FreeVersionService, FakeFreeVersionService, _ch, expiry, _hasProfile, isIos, kRenewShortcutName, platformFreeVersion (+4 more)

### Community 151 - "customer_detail_screen.dart"
Cohesion: 0.13
Nodes (8): Debt, customerId, debt, onEdit, onInvoice, sale, _SaleTile, _share

### Community 152 - "settings_logic_test.dart"
Cohesion: 0.16
Nodes (7): UpdateAvailable, UpdateResult, UpdateUnknown, UpToDate, main, main, sale

### Community 153 - "utils.cpp"
Cohesion: 0.18
Nodes (4): wWinMain(), CreateAndAttachConsole(), GetCommandLineArguments(), Utf8FromUtf16()

### Community 154 - "Win32Window"
Cohesion: 0.18
Nodes (7): FlutterWindow::OnCreate(), Win32Window::GetClientArea(), Win32Window::OnCreate(), Win32Window, child_content_, quit_on_close_, window_handle_

### Community 155 - "manifest.json"
Cohesion: 0.14
Nodes (13): background_color, dir, display, icons, id, lang, name, orientation (+5 more)

### Community 156 - "List"
Cohesion: 0.15
Nodes (10): _anim, build, children, createState, currentIndex, didUpdateWidget, dispose, _enterSide (+2 more)

### Community 157 - "package:gold_core/gold_core.dart"
Cohesion: 0.19
Nodes (9): GoldFormatError, GoldOk, GoldParse, main, pdfSales, base, _fixture, main (+1 more)

### Community 159 - "Widget"
Cohesion: 0.21
Nodes (7): build, createState, DesktopFormDialogHost, _DesktopFormDialogHostState, _open, provider, _show

### Community 160 - "build"
Cohesion: 0.24
Nodes (9): build, CustomerDetailScreen, customerDebtsProvider, customerProvider, customerPurchasesProvider, customerSalesProvider, build, _CustomerLine (+1 more)

### Community 161 - "sha256.dart"
Cohesion: 0.17
Nodes (10): bitLen, data, h, _k, map, msg, padded, _rotr (+2 more)

### Community 162 - "double get"
Cohesion: 0.17
Nodes (10): _cg, current, karat, opening, out, pin, purchased, sold (+2 more)

### Community 163 - "pages.yml"
Cohesion: 0.17
Nodes (11): concurrency, cancel-in-progress, group, name, on, push, workflow_dispatch, permissions (+3 more)

### Community 164 - "authServiceProvider"
Cohesion: 0.20
Nodes (12): authServiceProvider, authStateProvider, dataBackendProvider, _logout, build, _forgot, _leavePending, LoginScreen (+4 more)

### Community 165 - "support_chat.dart"
Cohesion: 0.17
Nodes (10): at, body, fromDeveloper, fromJson, id, readAt, send, supportMaxLength (+2 more)

### Community 166 - "admin_providers.dart"
Cohesion: 0.23
Nodes (11): AdminMembersSection, build, adminDate, adminDateTime, adminMembersProvider, adminPendingProvider, adminUnconfirmedProvider, chk (+3 more)

### Community 167 - "parse_num.dart"
Cohesion: 0.17
Nodes (11): _arDigits, b, _faDigits, normDigits, parse, parseNum, s, _sep (+3 more)

### Community 168 - "flutter_launcher_icons"
Cohesion: 0.17
Nodes (12): flutter_launcher_icons, adaptive_icon_background, adaptive_icon_foreground, adaptive_icon_foreground_inset, android, image_path, ios, remove_alpha_ios (+4 more)

### Community 169 - "parsers_test.mjs"
Cohesion: 0.17
Nodes (5): FX_POST_TITLE, karatOf(), okPair(), parsePma(), put()

### Community 170 - "check_live_auth.dart"
Cohesion: 0.17
Nodes (11): b1, c, email, key, main, r, res, s1 (+3 more)

### Community 171 - "@immutable"
Cohesion: 0.20
Nodes (9): ShopColors, ShopConfig, ShopTokens, SeasonalDecor, StorageStatus, ExportData, ExportOptions, LockConfig (+1 more)

### Community 172 - "web_token_web.dart"
Cohesion: 0.24
Nodes (8): _autoAsk, _permission, _supported, _token, webPushAutoAsk, webPushPermission, webPushSupported, webPushToken

### Community 173 - "bool get"
Cohesion: 0.18
Nodes (7): _hub, _key, load, store, SupportAccessStore, _visible, watch

### Community 178 - "slide_transitions.dart"
Cohesion: 0.20
Nodes (6): kSlideCurve, kSlideDuration, kSlideParallax, slidePageTransitionsTheme, StartSideSlidePageTransitionsBuilder, transitionDuration

### Community 179 - "env"
Cohesion: 0.24
Nodes (10): env, BUILD, REQUIRED, SHOP, SUPABASE_ANON_KEY, SUPABASE_URL, TAG, VERSION (+2 more)

### Community 180 - "steps"
Cohesion: 0.27
Nodes (10): SITE_TOKEN, steps, steps, steps, env, id, if, name (+2 more)

### Community 181 - "core/config/env.dart"
Cohesion: 0.20
Nodes (9): appBuild, demo, Env, n, resolveAppBuild, shop, supabaseAnonKey, supabaseUrl (+1 more)

### Community 182 - "dates.dart"
Cohesion: 0.20
Nodes (9): d, hmOf, monthLabel, p, parseYmd, _two, ymdOf, ymOf (+1 more)

### Community 183 - "storage_banner.dart"
Cohesion: 0.22
Nodes (8): child, createState, didChangeAppLifecycleState, dispose, initState, StorageBanner, _StorageBannerState, _tick

### Community 184 - "gold_core/pubspec.yaml"
Cohesion: 0.20
Nodes (9): description, dev_dependencies, lints, test, environment, sdk, name, publish_to (+1 more)

### Community 186 - "home_export_slot.dart"
Cohesion: 0.25
Nodes (6): build, createState, _HomeExport, homeExportSlotBuilder, _HomeExportState, _open

### Community 188 - "steps"
Cohesion: 0.22
Nodes (9): runs-on, steps, SITE_TOKEN, jobs, deploy, env, name, run (+1 more)

### Community 189 - "make_app_icon.py"
Cohesion: 0.28
Nodes (3): compose(), emblem(), write_ico()

### Community 190 - "seed.dart"
Cohesion: 0.22
Nodes (6): customers, f, seedData, testAssets, testOptions, testShop

### Community 191 - "day_picker_test.dart"
Cohesion: 0.25
Nodes (4): _host, main, _rings, _shop

### Community 192 - "CustomPainter"
Cohesion: 0.25
Nodes (7): _RibbonPainter, SnowCapPainter, SnowPainter, _StarPainter, _GPainter, MonthChartPainter, SalesRingPainter

### Community 193 - "release-ios.yml"
Cohesion: 0.29
Nodes (6): gitauth(), publish_site.sh script, concurrency, cancel-in-progress, group, name

### Community 195 - "windows"
Cohesion: 0.25
Nodes (8): run, windows, shell, defaults, if, needs, runs-on, timeout-minutes

### Community 196 - "ios"
Cohesion: 0.25
Nodes (8): if, needs, runs-on, timeout-minutes, jobs, ios, prepare, runs-on

### Community 197 - "with"
Cohesion: 0.25
Nodes (8): with, cache, channel, if-no-files-found, name, path, ref, retention-days

### Community 199 - "AppClock"
Cohesion: 0.25
Nodes (8): AppClock, AppClockX, FixedDayClock, SystemClock, _Clock, _Clock, _Clock, _ShiftClock

### Community 200 - "UpdateFlow"
Cohesion: 0.25
Nodes (8): UpdateDownloading, UpdateFailed, UpdateFlow, UpdateFlowInfo, UpdateIdle, UpdateInstalling, UpdateNeedsPermission, UpdateReady

### Community 201 - "dev_dependencies"
Cohesion: 0.25
Nodes (8): dev_dependencies, build_runner, drift_dev, flutter_launcher_icons, flutter_lints, flutter_test, test, sdk

### Community 202 - "flutter"
Cohesion: 0.25
Nodes (8): flutter, assets, fonts, uses-material-design, asset, family, fonts, weight

### Community 203 - "release.yml"
Cohesion: 0.29
Nodes (6): concurrency, cancel-in-progress, group, env, name, permissions

### Community 204 - "publish_ios"
Cohesion: 0.29
Nodes (7): publish_ios, permissions, contents, if, needs, permissions, runs-on

### Community 205 - "outputs"
Cohesion: 0.29
Nodes (7): build, go, required, shop, tag, version, outputs

### Community 206 - "outputs"
Cohesion: 0.29
Nodes (7): build, go, required, shop, tag, version, outputs

### Community 207 - "seasonal_providers.dart"
Cohesion: 0.29
Nodes (5): build, on, seasonalRefreshEvery, shownSeasonalThemeProvider, watch

### Community 208 - "pubspec.yaml"
Cohesion: 0.29
Nodes (6): description, environment, sdk, name, publish_to, version

### Community 209 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 210 - "next_min_build"
Cohesion: 0.40
Nodes (3): _int(), next_min_build(), NextMinBuild

### Community 212 - "web"
Cohesion: 0.40
Nodes (5): web, if, needs, runs-on, timeout-minutes

### Community 213 - "web_token_io.dart"
Cohesion: 0.40
Nodes (4): webPushAutoAsk, webPushPermission, webPushSupported, webPushToken

### Community 214 - "customers_logic_test.dart"
Cohesion: 0.40
Nodes (3): all, cb, main

### Community 215 - "js_num.dart"
Cohesion: 0.40
Nodes (4): f, jsFloorInt, jsIsFinite, jsRound

### Community 216 - "tags"
Cohesion: 0.50
Nodes (3): skip, tags, screenshots

### Community 217 - "push"
Cohesion: 0.50
Nodes (4): push, branches, paths, tags

### Community 218 - "AuthService"
Cohesion: 0.50
Nodes (4): AuthPermissions, AuthService, FakeAuthService, SupabaseAuthService

### Community 219 - "UpdateDownloader"
Cohesion: 0.50
Nodes (4): HttpUpdateDownloader, UpdateDownloader, _FakeDownloader, _HeldDownloader

### Community 220 - "UpdatePlatformOps"
Cohesion: 0.50
Nodes (4): RealUpdatePlatformOps, UpdatePlatformOps, _FakeOps, _ShotOps

### Community 221 - "steps"
Cohesion: 0.50
Nodes (3): steps, displayName, pwsh

### Community 222 - "Point"
Cohesion: 0.50
Nodes (3): Point, x, y

### Community 223 - "Size"
Cohesion: 0.50
Nodes (3): Size, height, width

### Community 224 - "ActivityRepository"
Cohesion: 0.67
Nodes (3): ActivityRepository, _FakeActivity, _RemoteActivity

### Community 225 - "AdminRepository"
Cohesion: 0.67
Nodes (3): AdminRepository, FakeAdminRepository, SupabaseAdminRepository

### Community 226 - "LicenseService"
Cohesion: 0.67
Nodes (3): LicenseService, FakeLicenseService, SupabaseLicenseService

### Community 227 - "PricesService"
Cohesion: 0.67
Nodes (3): PricesService, FakePricesService, LivePricesService

### Community 228 - "SupportAccessService"
Cohesion: 0.67
Nodes (3): SupportAccessService, FakeSupportAccess, SupabaseSupportAccess

### Community 229 - "SyncService"
Cohesion: 0.67
Nodes (3): SyncService, FakeSyncService, SyncEngine

### Community 230 - "PushService"
Cohesion: 0.67
Nodes (3): FakePush, PushService, SupabasePush

## Knowledge Gaps
- **3502 isolated node(s):** `accounts`, `activity`, `activityT`, `add`, `addDebt` (+3497 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 4162 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **25 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `publish_site.sh script` connect `release-ios.yml` to `pages.yml`, `release.yml`?**
  _High betweenness centrality (0.032) - this node is a cross-community bridge._
- **What connects `accounts`, `activity`, `activityT` to the rest of the system?**
  _3502 weakly-connected nodes found - possible missing edges._
- **Should `fake_backend.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.012868472243004638 - nodes in this community are weakly interconnected._
- **Why does `jobs` connect `android` to `release.yml`, `web`, `windows`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **Should `contracts.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.01904761904761905 - nodes in this community are weakly interconnected._
- **Why does `jobs` connect `steps` to `pages.yml`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._
- **Should `admin.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.02040816326530612 - nodes in this community are weakly interconnected._