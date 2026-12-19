# Graph Report - gold-shop-app  (2026-12-19)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 5759 nodes · 8675 edges · 252 communities (228 shown, 24 thin omitted)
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
- privacy_mode_test.dart
- kit.dart
- fake_admin.dart
- purchases_view.dart
- workshops_view.dart
- sale_form_logic.dart
- ConsumerState
- employees_page.dart
- pdf_report.dart
- fetch-prices-index.ts
- GeneratedPluginRegistrant.swift
- day_picker_dialog.dart
- sale_form.dart
- settings_providers.dart
- prices_card.dart
- free_explainer.dart
- write_lock.dart
- export_rows.dart
- StatelessWidget
- dart:convert
- feature_store.dart
- doc_image.dart
- app_updater.dart
- update_service.dart
- orders_view.dart
- sale.dart
- package:flutter_test/flutter_test.dart
- debt_forms.dart
- admin_screen.dart
- package:material_ui/material_ui.dart
- backup_files.dart
- admin_backend.dart
- sales_providers.dart
- write_lock_ui_test.dart
- format.dart
- steps
- ConsumerWidget
- invoice_image.dart
- clockProvider
- preview_test.dart
- numbers.dart
- seasonal_theme_test.dart
- models/prices.dart
- live_prices_service.dart
- settings_screen.dart
- updater_providers.dart
- ConsumerStatefulWidget
- app_lock.dart
- String
- deploy-functions.yml
- updater_test.dart
- access_flow_test.dart
- backup_data.dart
- admin_members.dart
- sync_queue.dart
- fake_tools.dart
- login_screen.dart
- settings.dart
- xlsx_report.dart
- router.dart
- currentRoleProvider
- snow_overlay.dart
- numbersMaskedProvider
- exchange_logic.dart
- prices_page.dart
- header_chips.dart
- package:gold_shop_app/data/data.dart
- steps
- expenses_page.dart
- account_sheets.dart
- locked_tool.dart
- customer_detail_screen.dart
- utils.cpp
- exchange_view.dart
- telegram_fx.dart
- gold_logo.dart
- pill_button.dart
- common.dart
- report_stats.dart
- whats_new_sheet.dart
- calc.dart
- words.dart
- State
- whats_new_store.dart
- sales_screen.dart
- src/prices.dart
- index.ts
- customer_picker.dart
- core/config/shop_config.dart
- purchases.dart
- payments.dart
- snow_cap.dart
- license_gate.dart
- storage.dart
- admin_password.dart
- customer_records.dart
- cash_logic.dart
- admin_presence.dart
- main.dart
- export_service.dart
- number_mask.dart
- with
- dependencies
- Win32Window
- parsers.ts
- update_manifests.py
- FlutterWindow
- workshop_screen.dart
- password_field.dart
- required
- lock_store.dart
- settings_logic_test.dart
- owner_signup_requests_test.dart
- seasonal_theme.dart
- reports_screen.dart
- derive_android_key.py
- win32_window.cpp
- workshop_page.dart
- support_chat_page.dart
- seasonal_theme_store.dart
- admin_events.dart
- storage_page.dart
- file_delivery.dart
- cash_close_page.dart
- List
- liberation_ribbon.dart
- customer_form.dart
- month_chart.dart
- workshop_rates_preview_test.dart
- package:flutter/services.dart
- free_version_page.dart
- stock_page.dart
- free_logic.dart
- android
- static const
- export_models.dart
- env
- required
- adaptive.dart
- core/theme/app_theme.dart
- sale_card.dart
- export_card.dart
- force_update_gate.dart
- shell.dart
- invoice_image_test.dart
- sp_today.dart
- tab_transitions.dart
- showcase.dart
- return
- manifest.json
- VoidCallback
- package:gold_core/gold_core.dart
- Widget
- sha256.dart
- double get
- pages.yml
- support_chat.dart
- admin_providers.dart
- parse_num.dart
- sp_today_fx.dart
- flutter_launcher_icons
- parsers_test.mjs
- check_live_auth.dart
- @immutable
- web_token_web.dart
- bool get
- about_page.dart
- owner_confirm_staff_test.dart
- WindowClassRegistrar
- MainActivity.kt
- generated_plugin_registrant.cc
- release_required
- slide_transitions.dart
- env
- steps
- core/config/env.dart
- support_access_store.dart
- whats_new_providers.dart
- dates.dart
- storage_banner.dart
- gold_core/pubspec.yaml
- home_export_slot.dart
- UpdateManifests
- steps
- write_lock_banner.dart
- make_app_icon.py
- day_picker_test.dart
- CustomPainter
- release-ios.yml
- test_release_policy.py
- windows
- ios
- with
- AppClock
- dev_dependencies
- flutter
- dart:async
- release.yml
- publish_ios
- outputs
- outputs
- pubspec.yaml
- analysis_options.yaml
- next_min_build
- InvitesRepository
- web
- web_token_io.dart
- showcase_test.dart
- js_num.dart
- tags
- push
- AuthService
- String get
- UpdateDownloader
- UpdatePlatformOps
- steps
- Point
- ActivityRepository
- AdminRepository
- FreeVersionService
- LicenseService
- PricesService
- SyncService
- StorageService
- SupportChatService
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
- `main` --references--> `shopConfigProvider`  [EXTRACTED]
  test/features/storage/storage_test.dart → lib/core/providers.dart
- `pump` --references--> `shopConfigProvider`  [EXTRACTED]
  test/features/storage/storage_test.dart → lib/core/providers.dart
- `_Clock` --implements--> `AppClock`  [EXTRACTED]
  test/data/write_lock_test.dart → lib/data/models/common.dart
- `_Clock` --implements--> `AppClock`  [EXTRACTED]
  test/features/admin/admin_logic_test.dart → lib/data/models/common.dart
- `_NoBiometric` --implements--> `BiometricAuth`  [EXTRACTED]
  test/features/access/access_flow_test.dart → lib/features/settings/data/app_lock.dart

## Import Cycles
- None detected.

## Communities (252 total, 24 thin omitted)

### Community 0 - "fake_backend.dart"
Cohesion: 0.01
Nodes (164): ExpensesRepository, MembersRepository, PriceSnapshotsRepository, SalesRepository, SettingsRepository, StockRepository, accounts, activity (+156 more)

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
Nodes (44): balancesOf, by, _container, main, now, _shop, t, _addFromPicker (+36 more)

### Community 9 - "data/providers.dart"
Cohesion: 0.03
Nodes (56): CashClosesRepository, CustomersRepository, PurchasesRepository, _FakeCashCloses, _FakeCustomers, _FakePurchases, FakePush, activity (+48 more)

### Community 10 - "privacy_mode_test.dart"
Cohesion: 0.03
Nodes (51): BiometricAuth, LocalAuthBiometric, _NoBiometric, _NoBiometric, _asDeveloper, authenticate, available, _demoNames (+43 more)

### Community 11 - "kit.dart"
Cohesion: 0.03
Nodes (58): actions, autofocus, backLabel, block, bold, BtnKind, BtnSize, build (+50 more)

### Community 12 - "fake_admin.dart"
Cohesion: 0.03
Nodes (58): activeTheme, addedBy, approve, approveUser, authEvents, b, codes, confirmAccount (+50 more)

### Community 13 - "purchases_view.dart"
Cohesion: 0.05
Nodes (56): Purchase, ScrapDiscount, ScrapPurchase, scrapRepoProvider, allPurchasesProvider, allScrapProvider, build, buyMonthProvider (+48 more)

### Community 14 - "workshops_view.dart"
Cohesion: 0.03
Nodes (59): MoveKind, WageBasis, WageUnit, Workshop, WorkshopBalance, WorkshopMove, _amount, bal (+51 more)

### Community 15 - "sale_form_logic.dart"
Cohesion: 0.03
Nodes (55): amountText, calc, cid, copyWith, currency, customerId, date, e (+47 more)

### Community 16 - "ConsumerState"
Cohesion: 0.08
Nodes (49): build, _GoldShopAppState, shopConfigProvider, shownSeasonalThemeProvider, authServiceProvider, authStateProvider, dataBackendProvider, licenseServiceProvider (+41 more)

### Community 17 - "employees_page.dart"
Cohesion: 0.05
Nodes (49): JoinRequest, UnconfirmedStaff, developerEmailsProvider, invitesRepoProvider, membersRepoProvider, accessUntilLabel, AccessUntilPicker, account (+41 more)

### Community 18 - "pdf_report.dart"
Cohesion: 0.04
Nodes (41): _Align, buildSalesPdf, bytes, _cardH, _colors, doc, endsWith, finishPage (+33 more)

### Community 19 - "fetch-prices-index.ts"
Cohesion: 0.06
Nodes (45): CORS, cronSecret(), fetchFx(), Fx, FX_CARD, FX_FAQ, FX_POST_TITLE, FxParse (+37 more)

### Community 20 - "GeneratedPluginRegistrant.swift"
Cohesion: 0.05
Nodes (21): app_links, Cocoa, Flutter, FlutterMacOS, Foundation, AppDelegate, SceneDelegate, RunnerTests (+13 more)

### Community 21 - "day_picker_dialog.dart"
Cohesion: 0.04
Nodes (42): _autovalidate, build, _calendarKey, _calendarLandscapeSize, _calendarPortraitSize, color, _counts, createState (+34 more)

### Community 22 - "sale_form.dart"
Cohesion: 0.04
Nodes (43): PayLineDraft, SaleFormPreview, _addLine, amount, _amountFocus, _amounts, _bump, _busy (+35 more)

### Community 23 - "settings_providers.dart"
Cohesion: 0.08
Nodes (40): AccountChip, FreeBadge, currentUserProvider, freeVersionServiceProvider, stockRepoProvider, supportNumbersVisibleProvider, adminShopsProvider, _AdminScreenState (+32 more)

### Community 24 - "prices_card.dart"
Cohesion: 0.05
Nodes (41): pricesServiceProvider, exportOptionsOf, b, _busy, chevron, _cream, createState, didUpdateWidget (+33 more)

### Community 25 - "free_explainer.dart"
Cohesion: 0.04
Nodes (44): _apps, _AppScreen, at, badge, _bar, build, _c, caption (+36 more)

### Community 26 - "write_lock.dart"
Cohesion: 0.05
Nodes (40): activeGraceUntil, _change, clock, clockMessageAr, clockSkew, code, currentBuild, devAccess (+32 more)

### Community 27 - "export_rows.dart"
Cohesion: 0.05
Nodes (43): base, buildComparison, buildLedger, buildPurchases, bw, c, cells, changeUsd (+35 more)

### Community 28 - "StatelessWidget"
Cohesion: 0.05
Nodes (43): Extension on SmallText, AppInput, Badge2, CardTitle, ErrText, Field, GCard, HeroBox (+35 more)

### Community 29 - "dart:convert"
Cohesion: 0.06
Nodes (29): main, pump, pumpAndSettle, pumpWidget, shop, main, now, pump (+21 more)

### Community 30 - "feature_store.dart"
Cohesion: 0.05
Nodes (38): apply, autoPrices, customOrders, defaultOpen, effective, Features, FeatureStore, _fetchedAt (+30 more)

### Community 31 - "doc_image.dart"
Cohesion: 0.05
Nodes (37): align, bd, bg, _C, card, cardTop, dark, decodeLogo (+29 more)

### Community 32 - "app_updater.dart"
Cohesion: 0.06
Nodes (37): canInstallPackages, _channel, clean, download, downloadDir, DownloadProgress, exitApp, file (+29 more)

### Community 33 - "update_service.dart"
Cohesion: 0.05
Nodes (39): build, buildOf, check, client, comingSoon, currentVersion, downloadPageUrl, downloadUrl (+31 more)

### Community 34 - "orders_view.dart"
Cohesion: 0.05
Nodes (35): OrderKind, ShopOrder, ordersRepoProvider, _advance, _busy, createState, _delete, _deposit (+27 more)

### Community 35 - "sale.dart"
Cohesion: 0.05
Nodes (34): calc_, copyWith, counts, create, createdAt, createdBy, createdByEmail, customerId (+26 more)

### Community 36 - "package:flutter_test/flutter_test.dart"
Cohesion: 0.06
Nodes (19): main, make, sp, tg, main, mv0, main, main (+11 more)

### Community 37 - "debt_forms.dart"
Cohesion: 0.06
Nodes (33): a, _amount, _amounts, build, _busy, createState, customer, _date (+25 more)

### Community 38 - "admin_screen.dart"
Cohesion: 0.06
Nodes (31): LicenseType, adminRepoProvider, _save, adminRun, AdminScreen, _busy, createState, dispose (+23 more)

### Community 39 - "package:material_ui/material_ui.dart"
Cohesion: 0.07
Nodes (18): build, note, PlaceholderView, title, alerts, _num, priceAlertHits, priceHitText (+10 more)

### Community 40 - "backup_files.dart"
Cohesion: 0.06
Nodes (32): a, add, backupStamp, BackupZip, base, blank, body, book (+24 more)

### Community 41 - "admin_backend.dart"
Cohesion: 0.06
Nodes (32): LicenseState, approveUser, authEvents, clock, confirmEmail, current, db, _hub (+24 more)

### Community 42 - "sales_providers.dart"
Cohesion: 0.07
Nodes (34): todayProvider, BuyMonthNotifier, ReportMonth, allSalesProvider, build, close, create, customerDebtsProvider (+26 more)

### Community 43 - "write_lock_ui_test.dart"
Cohesion: 0.06
Nodes (29): main, t0, main, advance, c, _Clock, l, load (+21 more)

### Community 44 - "format.dart"
Cohesion: 0.06
Nodes (35): b, body, d, digits, exp, _expand, f2, f4 (+27 more)

### Community 45 - "steps"
Cohesion: 0.08
Nodes (34): job, pool, steps, job, pool, steps, job, pool (+26 more)

### Community 46 - "ConsumerWidget"
Cohesion: 0.09
Nodes (27): DesktopSidePanel, openSaleCardProvider, saleFormProvider, saleModeProvider, scopeSalesProvider, selDateProvider, MonthNetBar, _CustomerLine (+19 more)

### Community 47 - "invoice_image.dart"
Cohesion: 0.06
Nodes (28): _brandLine, buildInvoiceSpec, buildStatementSpec, cid, debts, deliver, delivery, fx (+20 more)

### Community 48 - "clockProvider"
Cohesion: 0.10
Nodes (34): LiraAmount, clockProvider, pricesStateProvider, purchasesRepoProvider, salesRepoProvider, shopSettingsProvider, TodayNotifier, build (+26 more)

### Community 49 - "preview_test.dart"
Cohesion: 0.06
Nodes (33): authenticate, available, base, canInstallPackages, _desktop, download, downloadDir, exitApp (+25 more)

### Community 50 - "numbers.dart"
Cohesion: 0.06
Nodes (28): align, build, child, children, color, gap, grams, label (+20 more)

### Community 51 - "seasonal_theme_test.dart"
Cohesion: 0.06
Nodes (22): createState, didChangeAppLifecycleState, dispose, GoldShopApp, initState, _midnight, _recheck, _refreshToday (+14 more)

### Community 52 - "models/prices.dart"
Cohesion: 0.06
Nodes (30): convSide, copyWith, fallbackNotice, formatChanged, formatChangedMessage, fromJson, fromKey, fromRow (+22 more)

### Community 53 - "live_prices_service.dart"
Cohesion: 0.06
Nodes (30): PricesState, c, clearManual, clock, dispose, Fetch, _fetchFx, fromResponse (+22 more)

### Community 54 - "settings_screen.dart"
Cohesion: 0.06
Nodes (21): supportAccessServiceProvider, badge, chevron, createState, _EyeToggle, _Group, _GroupTile, icon (+13 more)

### Community 55 - "updater_providers.dart"
Cohesion: 0.07
Nodes (28): UpdatePlatform, AppUpdater, build, formatMb, grace, install, _installing, _isCurrent (+20 more)

### Community 56 - "ConsumerStatefulWidget"
Cohesion: 0.07
Nodes (26): AuthRefresh, PurchaseFormCard, SiteWarnBanner, _SiteWarnBannerState, SaleFormCard, AppLockController, AppLockGate, _bio (+18 more)

### Community 57 - "app_lock.dart"
Cohesion: 0.06
Nodes (24): _auth, authenticate, _available, _bio, BiometricKind, _busy, checkPin, _config (+16 more)

### Community 58 - "String"
Cohesion: 0.07
Nodes (21): ActivityEntry, Extension on String, _actions, ActivityPage, _chips, createState, entry, first (+13 more)

### Community 59 - "deploy-functions.yml"
Cohesion: 0.07
Nodes (29): concurrency, cancel-in-progress, group, env, runs-on, steps, timeout-minutes, ALL_SECRETS (+21 more)

### Community 60 - "updater_test.dart"
Cohesion: 0.07
Nodes (25): _apk, authenticate, available, bytes, c, calls, canInstall, canInstallPackages (+17 more)

### Community 61 - "access_flow_test.dart"
Cohesion: 0.08
Nodes (21): DataException, AuthException, UpdateDownloadException, main, authenticate, available, line, m (+13 more)

### Community 62 - "backup_data.dart"
Cohesion: 0.07
Nodes (28): BackupData, BackupTable, balances, byDate, closes, collectBackup, columns, cust (+20 more)

### Community 63 - "admin_members.dart"
Cohesion: 0.08
Nodes (26): AdminMember, PendingUser, ShopLicense, _act, _addMember, _AddMemberSheet, _AddMemberSheetState, _approve (+18 more)

### Community 64 - "sync_queue.dart"
Cohesion: 0.08
Nodes (26): attempts, data, dir, enqueue, error, _f, FileStore, flush (+18 more)

### Community 65 - "fake_tools.dart"
Cohesion: 0.07
Nodes (26): OrdersRepository, ScrapRepository, WorkshopRepository, FakeBackend, add, addMove, b, _canSee (+18 more)

### Community 66 - "login_screen.dart"
Cohesion: 0.07
Nodes (24): _busy, _code, createState, dispose, _email, _emailMode, _err, _error (+16 more)

### Community 67 - "settings.dart"
Cohesion: 0.08
Nodes (23): autoRefresh, convSide, copyWith, expenseCategories, extra, fromKey, fromKv, key (+15 more)

### Community 68 - "xlsx_report.dart"
Cohesion: 0.07
Nodes (24): all, blank, book, buildLedgerXlsx, _cell, cm, d2, _fill (+16 more)

### Community 69 - "router.dart"
Cohesion: 0.07
Nodes (13): atLogin, authRedirect, build, buildRouter, dispose, refresh, SplashScreen, state (+5 more)

### Community 70 - "currentRoleProvider"
Cohesion: 0.13
Nodes (24): AppShell, build, currentRoleProvider, featureOpenProvider, settingsRepoProvider, build, CustomerDetailScreen, customerBalancesProvider (+16 more)

### Community 71 - "snow_overlay.dart"
Cohesion: 0.07
Nodes (23): build, child, createState, didChangeAppLifecycleState, dispose, enabled, _Flake, flakeCount (+15 more)

### Community 72 - "numbersMaskedProvider"
Cohesion: 0.13
Nodes (27): numbersMaskedProvider, build, CustomerPickerField, _PickerSheetState, exportDataProvider, runExport, _Body, build (+19 more)

### Community 73 - "exchange_logic.dart"
Cohesion: 0.07
Nodes (24): buildExchange, d, difference, direct, ex, excess, excessGrams, excessPerGram (+16 more)

### Community 74 - "prices_page.dart"
Cohesion: 0.08
Nodes (26): _c, createState, _ctl, current, dispose, _error, freshness, fx (+18 more)

### Community 75 - "header_chips.dart"
Cohesion: 0.10
Nodes (22): activeSeasonalThemeProvider, _AccountSheet, _AccountSheetState, build, _busy, child, createState, expand (+14 more)

### Community 76 - "package:gold_shop_app/data/data.dart"
Cohesion: 0.08
Nodes (18): activityPeople, filterActivity, advance, c, l, load, main, now (+10 more)

### Community 77 - "steps"
Cohesion: 0.08
Nodes (24): runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, jobs, check (+16 more)

### Community 78 - "expenses_page.dart"
Cohesion: 0.08
Nodes (23): Expense, expensesRepoProvider, _add, _amount, _cat, _categories, createState, _date (+15 more)

### Community 79 - "account_sheets.dart"
Cohesion: 0.09
Nodes (24): AccountCard, _authErr, build, _busy, controller, createState, ctx, dispose (+16 more)

### Community 80 - "locked_tool.dart"
Cohesion: 0.08
Nodes (23): about, build, child, createState, _down, icon, LockBadge, locked (+15 more)

### Community 81 - "customer_detail_screen.dart"
Cohesion: 0.09
Nodes (11): Debt, customerId, debt, onEdit, onInvoice, sale, _SaleTile, _share (+3 more)

### Community 82 - "utils.cpp"
Cohesion: 0.12
Nodes (4): wWinMain(), CreateAndAttachConsole(), GetCommandLineArguments(), Utf8FromUtf16()

### Community 83 - "exchange_view.dart"
Cohesion: 0.08
Nodes (21): _autoPrice, build, _busy, _calc, _changed, createState, _customerId, _date (+13 more)

### Community 84 - "telegram_fx.dart"
Cohesion: 0.09
Nodes (21): FxRate, buy, FxFormatError, FxMissing, FxOk, FxParse, fxPostTitle, hashCode (+13 more)

### Community 85 - "gold_logo.dart"
Cohesion: 0.09
Nodes (23): _angle, animate, aspect, _bandProgress, _bandShader, _bandVisible, _baseShader, build (+15 more)

### Community 86 - "pill_button.dart"
Cohesion: 0.08
Nodes (23): build, busy, createState, didChangeDependencies, didUpdateWidget, dispose, expand, fontSize (+15 more)

### Community 87 - "common.dart"
Cohesion: 0.08
Nodes (23): b, code, contains, DateRange, day, dtOrNull, from, h (+15 more)

### Community 88 - "report_stats.dart"
Cohesion: 0.08
Nodes (23): byI, byK, compare, d, expenses, grossProfit, ItemRank, items (+15 more)

### Community 89 - "whats_new_sheet.dart"
Cohesion: 0.10
Nodes (18): whatsNewProvider, build, createState, _ctl, dispose, _ended, _failed, initState (+10 more)

### Community 90 - "calc.dart"
Cohesion: 0.08
Nodes (22): base, calc_, count, f, fee, feeGrams, finite, grossGrams (+14 more)

### Community 91 - "words.dart"
Cohesion: 0.09
Nodes (20): _below1000, c, dayNameAr, daysAr, gi, h, _hunds, i (+12 more)

### Community 92 - "State"
Cohesion: 0.15
Nodes (20): SlidingBranchContainer, _SlidingBranchContainerState, SnowField, _SnowFieldState, PasswordField, _PasswordFieldState, RoundIconButton, _RoundIconButtonState (+12 more)

### Community 93 - "whats_new_store.dart"
Cohesion: 0.09
Nodes (21): apply, build, _hub, items, _key, load, markSeen, _save (+13 more)

### Community 94 - "sales_screen.dart"
Cohesion: 0.09
Nodes (13): _BarDelegate, _buyFormKey, createState, _desktop, dispose, maxExtent, minExtent, _saleFormKey (+5 more)

### Community 95 - "src/prices.dart"
Cohesion: 0.09
Nodes (22): buy, byKarat, fromJson, GoldPrices, hashCode, KaratPrice, karats, operator (+14 more)

### Community 96 - "index.ts"
Cohesion: 0.16
Nodes (20): CORS, cronSecret(), fetchFx(), get(), jumped(), memo, near(), page() (+12 more)

### Community 97 - "customer_picker.dart"
Cohesion: 0.10
Nodes (19): accent, _AddNew, _Chosen, createState, digits, dispose, id, matchCustomers (+11 more)

### Community 98 - "core/config/shop_config.dart"
Cohesion: 0.09
Nodes (16): colors, copyWith, customerNo, fromJson, googleEnabled, hasBackend, hasHub, _hex (+8 more)

### Community 99 - "purchases.dart"
Cohesion: 0.09
Nodes (20): avg, boughtV, boughtW, date, diff, extra, m, MonthSale (+12 more)

### Community 100 - "payments.dart"
Cohesion: 0.09
Nodes (20): amount, b, code, Currency, fromCode, fromJson, fromKey, isChange (+12 more)

### Community 101 - "snow_cap.dart"
Cohesion: 0.09
Nodes (18): on, seasonalRefreshEvery, watch, build, buildPath, child, fillColor, _forSize (+10 more)

### Community 102 - "license_gate.dart"
Cohesion: 0.09
Nodes (21): LicenseCheck, LicenseInfo, check, checking, child, createState, d, date (+13 more)

### Community 103 - "storage.dart"
Cohesion: 0.09
Nodes (20): critPct, dataBytes, dbBytes, fromJson, level, limitBytes, logsBytes, oldestLogAt (+12 more)

### Community 104 - "admin_password.dart"
Cohesion: 0.10
Nodes (20): AdminAccountMenu, build, _busy, _confirm, confirmed, createState, dispose, email (+12 more)

### Community 105 - "customer_records.dart"
Cohesion: 0.09
Nodes (21): again, build, _busy, confirmDeleteCustomer, createState, _date, dispose, _error (+13 more)

### Community 106 - "cash_logic.dart"
Cohesion: 0.09
Nodes (21): alwaysShown, bucketKeyOf, cashBuckets, cashDiff, closeDifferences, currency, diffText, exp (+13 more)

### Community 107 - "admin_presence.dart"
Cohesion: 0.10
Nodes (19): PresenceEntry, ago, b, createState, d, didChangeAppLifecycleState, dispose, e (+11 more)

### Community 108 - "main.dart"
Cohesion: 0.10
Nodes (7): build, ConfigErrorApp, info, main, overrides, shop, ShowcaseHost

### Community 109 - "export_service.dart"
Cohesion: 0.10
Nodes (13): c, cu, customers, e, emit, expenses, message, ok (+5 more)

### Community 110 - "number_mask.dart"
Cohesion: 0.10
Nodes (19): build, child, createState, dispose, HiddenDataCard, hiddenDataText, listsHidden, m (+11 more)

### Community 111 - "with"
Cohesion: 0.17
Nodes (21): steps, GH_TOKEN, SITE_TOKEN, T, steps, steps, env, id (+13 more)

### Community 112 - "dependencies"
Cohesion: 0.10
Nodes (21): dependencies, cupertino_icons, drift, drift_flutter, excel, flutter_riverpod, go_router, intl (+13 more)

### Community 113 - "Win32Window"
Cohesion: 0.11
Nodes (12): FlutterWindow::OnCreate(), Win32Window::GetClientArea(), Win32Window::GetHandle(), Win32Window::OnCreate(), Win32Window::Show(), Win32Window, child_content_, quit_on_close_ (+4 more)

### Community 114 - "parsers.ts"
Cohesion: 0.11
Nodes (20): Fx, FX_CARD, FX_FAQ, FxParse, Gold, KaratPrice, KARATS, normDigits() (+12 more)

### Community 115 - "update_manifests.py"
Cohesion: 0.15
Nodes (7): _as_bool(), file_required(), parse_override(), find(), load(), pubspec_build(), save()

### Community 116 - "FlutterWindow"
Cohesion: 0.11
Nodes (6): FlutterWindow::OnDestroy(), FlutterWindow, flutter_controller_, FlutterWindow::FlutterWindow(), project_, Win32Window::OnDestroy()

### Community 117 - "workshop_screen.dart"
Cohesion: 0.11
Nodes (16): build, createState, _examples, last, _locked, _lockedTap, _MoveLook, name (+8 more)

### Community 118 - "password_field.dart"
Cohesion: 0.10
Nodes (14): autofillHints, build, controller, createState, decoration, fieldKey, focusNode, hideLabel (+6 more)

### Community 119 - "required"
Cohesion: 0.10
Nodes (20): default, description, type, android_preview, required, shop, on, push (+12 more)

### Community 120 - "lock_store.dart"
Cohesion: 0.11
Nodes (18): any, biometric, _cfg, copyWith, _defaultFile, face, FileLockStore, finger (+10 more)

### Community 121 - "settings_logic_test.dart"
Cohesion: 0.12
Nodes (10): UpdateAvailable, UpdateResult, UpdateUnknown, UpToDate, all, cb, main, main (+2 more)

### Community 122 - "owner_signup_requests_test.dart"
Cohesion: 0.11
Nodes (13): code, expectLater, f, main, pump, _pump, pumpWidget, shop (+5 more)

### Community 123 - "seasonal_theme.dart"
Cohesion: 0.11
Nodes (16): ShopTokensX, buildShopTheme, copyWith, id, lerp, nameAr, palette, parse (+8 more)

### Community 124 - "reports_screen.dart"
Cohesion: 0.11
Nodes (8): _Card, child, cur, data, desktop, title, u, watch

### Community 125 - "derive_android_key.py"
Cohesion: 0.18
Nodes (5): derive(), Drbg, is_probable_prime(), main(), prime()

### Community 126 - "win32_window.cpp"
Cohesion: 0.20
Nodes (4): EnableFullDpiSupportIfAvailable(), EnableNonClientDpiScaling, Scale(), Win32Window::Win32Window()

### Community 127 - "workshop_page.dart"
Cohesion: 0.11
Nodes (15): StatementLine, workshopRepoProvider, backLabel, child, createState, _deleteMove, _deleteWorkshop, _form (+7 more)

### Community 128 - "support_chat_page.dart"
Cohesion: 0.12
Nodes (16): supportChatProvider, _Bubble, build, _busy, createState, dispose, _error, initState (+8 more)

### Community 129 - "seasonal_theme_store.dart"
Cohesion: 0.11
Nodes (17): active, current, enabled, hashCode, _hub, _key, load, operator (+9 more)

### Community 130 - "admin_events.dart"
Cohesion: 0.12
Nodes (14): AuthEvent, AuthEventsSection, _AuthEventsSectionState, build, createState, _days, dispose, e (+6 more)

### Community 131 - "storage_page.dart"
Cohesion: 0.12
Nodes (13): storageServiceProvider, _backup, _busy, createState, _keepDays, _keepLabel, _offerBackup, _prune (+5 more)

### Community 132 - "file_delivery.dart"
Cohesion: 0.12
Nodes (14): base, cancelled, deliver, DeliveryResult, FileDelivery, fileDeliveryProvider, _isDesktop, message (+6 more)

### Community 133 - "cash_close_page.dart"
Cohesion: 0.12
Nodes (15): cashClosesRepoProvider, CashBucket, bucket, _BucketRow, _BucketRowState, _ck, controller, createState (+7 more)

### Community 134 - "List"
Cohesion: 0.12
Nodes (13): BottomNav, build, _icon, index, locked, onTap, tabs, build (+5 more)

### Community 135 - "liberation_ribbon.dart"
Cohesion: 0.11
Nodes (15): build, _center, child, _edge, LiberationRibbon, _n, _normal, _p0 (+7 more)

### Community 136 - "customer_form.dart"
Cohesion: 0.12
Nodes (16): Customer, customersRepoProvider, build, createState, customer, _CustomerForm, _CustomerFormState, dispose (+8 more)

### Community 137 - "month_chart.dart"
Cohesion: 0.11
Nodes (17): build, c, chartValue, geometry, masked, MonthChart, monthRow, negBottom (+9 more)

### Community 138 - "workshop_rates_preview_test.dart"
Cohesion: 0.11
Nodes (16): authenticate, available, f, families, icons, _loadFonts, main, out (+8 more)

### Community 139 - "package:flutter/services.dart"
Cohesion: 0.12
Nodes (10): bold, ExportAssets, FontAssets, load, logo, medium, naskh, regular (+2 more)

### Community 140 - "free_version_page.dart"
Cohesion: 0.12
Nodes (14): _bar, c, createState, dispose, _done, _error, FreeVersionPage, initState (+6 more)

### Community 141 - "stock_page.dart"
Cohesion: 0.12
Nodes (15): canEdit, _commit, createState, _ctl, dispose, _draft, _fmt, _focus (+7 more)

### Community 142 - "free_logic.dart"
Cohesion: 0.12
Nodes (14): d, days, expired, fraction, FreeLeft, freePeriod, label, low (+6 more)

### Community 143 - "android"
Cohesion: 0.12
Nodes (17): if, needs, permissions, runs-on, timeout-minutes, jobs, android, prepare (+9 more)

### Community 144 - "static const"
Cohesion: 0.12
Nodes (13): admin, customers, login, main, reports, Routes, settings, splash (+5 more)

### Community 145 - "export_models.dart"
Cohesion: 0.12
Nodes (16): c, compareSales, customerNameOf, customerNames, defaultRate, empty, expenses, itemLabel (+8 more)

### Community 146 - "env"
Cohesion: 0.20
Nodes (16): env, ANDROID_KEY_ALIAS, ANDROID_KEY_PASSWORD, ANDROID_KEY_SEED, ANDROID_KEYSTORE_BASE64, ANDROID_KEYSTORE_PASSWORD, BUILD, REQUIRED (+8 more)

### Community 147 - "required"
Cohesion: 0.12
Nodes (16): default, description, type, android_preview, required, shop, on, workflow_dispatch (+8 more)

### Community 148 - "adaptive.dart"
Cohesion: 0.13
Nodes (13): barrierDismissible, build, createState, cursor, desktopBreakpoint, desktopDialogWidth, desktopPageWidth, _hover (+5 more)

### Community 149 - "core/theme/app_theme.dart"
Cohesion: 0.12
Nodes (13): AppFonts, base, body, buildTheme, c, copyWith, heading, lerp (+5 more)

### Community 150 - "sale_card.dart"
Cohesion: 0.12
Nodes (14): Sale, SaleExportX, date, DayRow, expanded, _ltr, ltrSpan, name (+6 more)

### Community 151 - "export_card.dart"
Cohesion: 0.13
Nodes (15): ExportKind, ExportOutcome, build, _busy, createState, didUpdateWidget, ExportCard, _ExportCardState (+7 more)

### Community 152 - "force_update_gate.dart"
Cohesion: 0.12
Nodes (13): UpdateInfo, forcedUpdateProvider, KnownUpdate, build, _checking, child, createState, didChangeAppLifecycleState (+5 more)

### Community 153 - "shell.dart"
Cohesion: 0.13
Nodes (9): activeIcon, allTabs, AppTab, branch, label, settingsBranch, shell, tabsFor (+1 more)

### Community 154 - "invoice_image_test.dart"
Cohesion: 0.13
Nodes (10): bytes, d, deliver, _DiskBundle, l, load, _loadFont, main (+2 more)

### Community 155 - "sp_today.dart"
Cohesion: 0.14
Nodes (13): byKarat, _card, _comment, detail, fetch, GoldPageParser, GoldPriceSource, page (+5 more)

### Community 156 - "tab_transitions.dart"
Cohesion: 0.14
Nodes (10): _anim, build, children, createState, currentIndex, didUpdateWidget, dispose, _enterSide (+2 more)

### Community 157 - "showcase.dart"
Cohesion: 0.14
Nodes (9): active, email, matches, password, _seedDay, Showcase, start, stop (+1 more)

### Community 158 - "return"
Cohesion: 0.14
Nodes (12): d, digits, filterCustomers, invoiceText, null, open, owed, q (+4 more)

### Community 159 - "manifest.json"
Cohesion: 0.14
Nodes (13): background_color, dir, display, icons, id, lang, name, orientation (+5 more)

### Community 160 - "VoidCallback"
Cohesion: 0.15
Nodes (11): biometricLabel, _buf, build, createState, didUpdateWidget, dispose, errorTick, onBiometric (+3 more)

### Community 161 - "package:gold_core/gold_core.dart"
Cohesion: 0.19
Nodes (9): GoldFormatError, GoldOk, GoldParse, main, pdfSales, base, _fixture, main (+1 more)

### Community 163 - "Widget"
Cohesion: 0.21
Nodes (7): build, createState, DesktopFormDialogHost, _DesktopFormDialogHostState, _open, provider, _show

### Community 164 - "sha256.dart"
Cohesion: 0.17
Nodes (10): bitLen, data, h, _k, map, msg, padded, _rotr (+2 more)

### Community 165 - "double get"
Cohesion: 0.17
Nodes (10): _cg, current, karat, opening, out, pin, purchased, sold (+2 more)

### Community 166 - "pages.yml"
Cohesion: 0.17
Nodes (11): concurrency, cancel-in-progress, group, name, on, push, workflow_dispatch, permissions (+3 more)

### Community 167 - "support_chat.dart"
Cohesion: 0.17
Nodes (10): at, body, fromDeveloper, fromJson, id, readAt, send, supportMaxLength (+2 more)

### Community 168 - "admin_providers.dart"
Cohesion: 0.23
Nodes (11): AdminMembersSection, build, adminDate, adminDateTime, adminMembersProvider, adminPendingProvider, adminUnconfirmedProvider, chk (+3 more)

### Community 169 - "parse_num.dart"
Cohesion: 0.17
Nodes (11): _arDigits, b, _faDigits, normDigits, parse, parseNum, s, _sep (+3 more)

### Community 170 - "sp_today_fx.dart"
Cohesion: 0.17
Nodes (8): _card, _faq, _noise, _num, page, parse, SpTodayFxParser, _tags

### Community 171 - "flutter_launcher_icons"
Cohesion: 0.17
Nodes (12): flutter_launcher_icons, adaptive_icon_background, adaptive_icon_foreground, adaptive_icon_foreground_inset, android, image_path, ios, remove_alpha_ios (+4 more)

### Community 172 - "parsers_test.mjs"
Cohesion: 0.17
Nodes (5): FX_POST_TITLE, karatOf(), okPair(), parsePma(), put()

### Community 173 - "check_live_auth.dart"
Cohesion: 0.17
Nodes (11): b1, c, email, key, main, r, res, s1 (+3 more)

### Community 174 - "@immutable"
Cohesion: 0.20
Nodes (9): ShopColors, ShopConfig, ShopTokens, SeasonalDecor, StorageStatus, ExportData, ExportOptions, LockConfig (+1 more)

### Community 175 - "web_token_web.dart"
Cohesion: 0.24
Nodes (8): _autoAsk, _permission, _supported, _token, webPushAutoAsk, webPushPermission, webPushSupported, webPushToken

### Community 176 - "bool get"
Cohesion: 0.18
Nodes (9): _ch, expiry, _hasProfile, isIos, kRenewShortcutName, platformFreeVersion, renew, renewShortcutUrl (+1 more)

### Community 177 - "about_page.dart"
Cohesion: 0.18
Nodes (6): AboutPage, _checking, _CheckResult, createState, _result, version

### Community 178 - "owner_confirm_staff_test.dart"
Cohesion: 0.18
Nodes (10): RoleSelect, _answer, b, main, _now, _pump, pumpAndSettle, pumpWidget (+2 more)

### Community 179 - "WindowClassRegistrar"
Cohesion: 0.18
Nodes (4): Win32Window::Destroy(), WindowClassRegistrar, class_registered_, instance_

### Community 183 - "slide_transitions.dart"
Cohesion: 0.20
Nodes (6): kSlideCurve, kSlideDuration, kSlideParallax, slidePageTransitionsTheme, StartSideSlidePageTransitionsBuilder, transitionDuration

### Community 184 - "env"
Cohesion: 0.24
Nodes (10): env, BUILD, REQUIRED, SHOP, SUPABASE_ANON_KEY, SUPABASE_URL, TAG, VERSION (+2 more)

### Community 185 - "steps"
Cohesion: 0.27
Nodes (10): SITE_TOKEN, steps, steps, steps, env, id, if, name (+2 more)

### Community 186 - "core/config/env.dart"
Cohesion: 0.20
Nodes (9): appBuild, demo, Env, n, resolveAppBuild, shop, supabaseAnonKey, supabaseUrl (+1 more)

### Community 187 - "support_access_store.dart"
Cohesion: 0.20
Nodes (7): _hub, _key, load, store, SupportAccessStore, _visible, watch

### Community 188 - "whats_new_providers.dart"
Cohesion: 0.20
Nodes (8): WhatsNewItem, defaultWhatsNewVideoUrl, item, newest, running, s, shopId, videoUrl

### Community 189 - "dates.dart"
Cohesion: 0.20
Nodes (9): d, hmOf, monthLabel, p, parseYmd, _two, ymdOf, ymOf (+1 more)

### Community 190 - "storage_banner.dart"
Cohesion: 0.20
Nodes (8): build, child, createState, didChangeAppLifecycleState, dispose, initState, StorageBanner, _tick

### Community 191 - "gold_core/pubspec.yaml"
Cohesion: 0.20
Nodes (9): description, dev_dependencies, lints, test, environment, sdk, name, publish_to (+1 more)

### Community 192 - "home_export_slot.dart"
Cohesion: 0.25
Nodes (6): build, createState, _HomeExport, homeExportSlotBuilder, _HomeExportState, _open

### Community 194 - "steps"
Cohesion: 0.22
Nodes (9): runs-on, steps, SITE_TOKEN, jobs, deploy, env, name, run (+1 more)

### Community 195 - "write_lock_banner.dart"
Cohesion: 0.22
Nodes (7): child, createState, didChangeAppLifecycleState, dispose, initState, _tick, WriteLockBanner

### Community 196 - "make_app_icon.py"
Cohesion: 0.28
Nodes (3): compose(), emblem(), write_ico()

### Community 197 - "day_picker_test.dart"
Cohesion: 0.25
Nodes (4): _host, main, _rings, _shop

### Community 198 - "CustomPainter"
Cohesion: 0.25
Nodes (7): _RibbonPainter, SnowCapPainter, SnowPainter, _StarPainter, _GPainter, MonthChartPainter, SalesRingPainter

### Community 199 - "release-ios.yml"
Cohesion: 0.29
Nodes (6): gitauth(), publish_site.sh script, concurrency, cancel-in-progress, group, name

### Community 201 - "windows"
Cohesion: 0.25
Nodes (8): run, windows, shell, defaults, if, needs, runs-on, timeout-minutes

### Community 202 - "ios"
Cohesion: 0.25
Nodes (8): if, needs, runs-on, timeout-minutes, jobs, ios, prepare, runs-on

### Community 203 - "with"
Cohesion: 0.25
Nodes (8): with, cache, channel, if-no-files-found, name, path, ref, retention-days

### Community 205 - "AppClock"
Cohesion: 0.25
Nodes (8): AppClock, AppClockX, FixedDayClock, SystemClock, _Clock, _MovableClock, _Clock, _ShiftClock

### Community 206 - "dev_dependencies"
Cohesion: 0.25
Nodes (8): dev_dependencies, build_runner, drift_dev, flutter_launcher_icons, flutter_lints, flutter_test, test, sdk

### Community 207 - "flutter"
Cohesion: 0.25
Nodes (8): flutter, assets, fonts, uses-material-design, asset, family, fonts, weight

### Community 208 - "dart:async"
Cohesion: 0.29
Nodes (4): ChangeHub, _changes, dispose, notify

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

### Community 213 - "pubspec.yaml"
Cohesion: 0.29
Nodes (6): description, environment, sdk, name, publish_to, version

### Community 214 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 215 - "next_min_build"
Cohesion: 0.40
Nodes (3): _int(), next_min_build(), NextMinBuild

### Community 216 - "InvitesRepository"
Cohesion: 0.27
Nodes (6): InvitesRepository, SupportAccessService, FakeInvitesRepository, FakeSupportAccess, SupabaseInvitesRepository, SupabaseSupportAccess

### Community 218 - "web"
Cohesion: 0.40
Nodes (5): web, if, needs, runs-on, timeout-minutes

### Community 219 - "web_token_io.dart"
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

### Community 224 - "AuthService"
Cohesion: 0.50
Nodes (4): AuthPermissions, AuthService, FakeAuthService, SupabaseAuthService

### Community 226 - "UpdateDownloader"
Cohesion: 0.50
Nodes (4): HttpUpdateDownloader, UpdateDownloader, _FakeDownloader, _HeldDownloader

### Community 227 - "UpdatePlatformOps"
Cohesion: 0.50
Nodes (4): RealUpdatePlatformOps, UpdatePlatformOps, _FakeOps, _ShotOps

### Community 228 - "steps"
Cohesion: 0.50
Nodes (3): steps, displayName, pwsh

### Community 229 - "Point"
Cohesion: 0.50
Nodes (3): Point, x, y

### Community 230 - "ActivityRepository"
Cohesion: 0.67
Nodes (3): ActivityRepository, _FakeActivity, _RemoteActivity

### Community 231 - "AdminRepository"
Cohesion: 0.67
Nodes (3): AdminRepository, FakeAdminRepository, SupabaseAdminRepository

### Community 232 - "FreeVersionService"
Cohesion: 0.67
Nodes (3): FreeVersionService, FakeFreeVersionService, ProvisionFreeVersionService

### Community 233 - "LicenseService"
Cohesion: 0.67
Nodes (3): LicenseService, FakeLicenseService, SupabaseLicenseService

### Community 234 - "PricesService"
Cohesion: 0.67
Nodes (3): PricesService, FakePricesService, LivePricesService

### Community 235 - "SyncService"
Cohesion: 0.67
Nodes (3): SyncService, FakeSyncService, SyncEngine

### Community 236 - "StorageService"
Cohesion: 0.67
Nodes (3): FakeStorageService, StorageService, SupabaseStorageService

### Community 237 - "SupportChatService"
Cohesion: 0.67
Nodes (3): FakeSupportChat, SupabaseSupportChat, SupportChatService

## Knowledge Gaps
- **3521 isolated node(s):** `accounts`, `activity`, `activityT`, `add`, `addDebt` (+3516 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 4184 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **24 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `jobs` connect `android` to `release.yml`, `web`, `windows`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **What connects `accounts`, `activity`, `activityT` to the rest of the system?**
  _3521 weakly-connected nodes found - possible missing edges._
- **Should `fake_backend.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.01240891710554794 - nodes in this community are weakly interconnected._
- **Why does `LiraMode` connect `numbers.dart` to `settings.dart`, `ui.dart`, `sales_providers.dart`, `prices_page.dart`, `format.dart`, `export_models.dart`, `prices_card.dart`?**
  _High betweenness centrality (0.017) - this node is a cross-community bridge._
- **Should `contracts.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.01904761904761905 - nodes in this community are weakly interconnected._
- **Why does `publish` connect `android` to `env`, `with`?**
  _High betweenness centrality (0.013) - this node is a cross-community bridge._
- **Should `admin.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.02040816326530612 - nodes in this community are weakly interconnected._