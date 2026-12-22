# Graph Report - gold-shop-app  (2026-12-22)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 5990 nodes · 9054 edges · 261 communities (233 shown, 28 thin omitted)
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
- kit.dart
- sale_form_logic.dart
- purchases_view.dart
- fake_admin.dart
- workshops_view.dart
- package:flutter_riverpod/flutter_riverpod.dart
- sale_form.dart
- pdf_report.dart
- sales_view.dart
- fetch-prices-index.ts
- day_picker_dialog.dart
- data/providers.dart
- GeneratedPluginRegistrant.swift
- prices_card.dart
- ConsumerState
- clockProvider
- package:flutter_test/flutter_test.dart
- invoice_image.dart
- free_explainer.dart
- write_lock.dart
- export_rows.dart
- StatelessWidget
- doc_image.dart
- feature_store.dart
- app_updater.dart
- showcase.dart
- dart:convert
- seasonal_theme_test.dart
- update_service.dart
- live_prices_service.dart
- orders_view.dart
- settings.dart
- package:material_ui/material_ui.dart
- sale.dart
- employees_page.dart
- month_chart.dart
- showcase_windows_test.dart
- debt_forms.dart
- admin_screen.dart
- backup_files.dart
- router.dart
- admin_backend.dart
- package:gold_shop_app/core/providers.dart
- format.dart
- steps
- privacy_mode_test.dart
- sales_providers.dart
- preview_test.dart
- invoice_image_test.dart
- models/prices.dart
- ConsumerWidget
- numbers.dart
- about_page.dart
- common.dart
- prices_page.dart
- updater_providers.dart
- main.dart
- owner_signup_requests_test.dart
- deploy-functions.yml
- settings_screen.dart
- updater_test.dart
- app_lock.dart
- backup_data.dart
- admin_members.dart
- Widget
- sync_queue.dart
- fake_tools.dart
- xlsx_report.dart
- snow_overlay.dart
- login_screen.dart
- exchange_logic.dart
- whats_new_sheet.dart
- sp_today.dart
- _SettingsScreenState
- locked_tool.dart
- zakat_logic.dart
- customer_detail_screen.dart
- steps
- header_chips.dart
- storage.dart
- account_sheets.dart
- exchange_view.dart
- telegram_fx.dart
- gold_logo.dart
- pill_button.dart
- report_stats.dart
- calc.dart
- core/config/shop_config.dart
- win32_window.cpp
- words.dart
- expenses_page.dart
- whats_new_store.dart
- index.ts
- customer_picker.dart
- purchases.dart
- password_field.dart
- payments.dart
- license_gate.dart
- workshop_page.dart
- admin_password.dart
- customer_records.dart
- cash_logic.dart
- src/prices.dart
- dependencies
- admin_presence.dart
- export_service.dart
- free_logic.dart
- number_mask.dart
- with
- State
- parsers.ts
- lock_gate.dart
- update_manifests.py
- FlutterWindow
- stock_page.dart
- workshop_screen.dart
- required
- display_currency.dart
- sales_screen.dart
- home_header.dart
- seasonal_theme.dart
- adaptive.dart
- derive_android_key.py
- seasonal_theme_store.dart
- privacy_lists_test.dart
- admin_events.dart
- storage_page.dart
- file_delivery.dart
- access_flow_test.dart
- liberation_ribbon.dart
- snow_cap.dart
- customer_form.dart
- support_chat_page.dart
- zakat_preview_test.dart
- workshop_rates_preview_test.dart
- activity_page.dart
- free_version_page.dart
- export_card.dart
- android
- static const
- export_models.dart
- lock_store.dart
- shell.dart
- settings_providers.dart
- day_picker_test.dart
- cash_close_page.dart
- env
- required
- core/theme/app_theme.dart
- sale_card.dart
- web_token_web.dart
- settings_logic_test.dart
- tab_transitions.dart
- ConsumerStatefulWidget
- update_sheet.dart
- utils.cpp
- admin_providers.dart
- return
- Win32Window
- manifest.json
- String
- pin_pad.dart
- package:gold_core/gold_core.dart
- @immutable
- export_assets.dart
- sha256.dart
- zakat_page.dart
- double get
- pages.yml
- support_chat.dart
- parse_num.dart
- flutter_launcher_icons
- parsers_test.mjs
- check_live_auth.dart
- bool get
- DateTime
- VoidCallback
- zatca_qr.dart
- MainActivity.kt
- generated_plugin_registrant.cc
- release_required
- slide_transitions.dart
- env
- steps
- core/config/env.dart
- web_lock_web.dart
- dates.dart
- gold_core/pubspec.yaml
- .MessageHandler
- home_export_slot.dart
- UpdateManifests
- steps
- workshop_providers.dart
- make_app_icon.py
- release-ios.yml
- test_release_policy.py
- windows
- ios
- with
- _CashClosePageState
- dev_dependencies
- flutter
- release.yml
- publish_ios
- outputs
- outputs
- pubspec.yaml
- analysis_options.yaml
- web_lock_io.dart
- next_min_build
- web
- web_token_io.dart
- LockStore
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
- InvitesRepository
- LicenseService
- SupportAccessService
- SyncService
- PushService
- SupportChatService
- Role
- _BarDelegate
- UpdateInfo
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
6. `pricesStateProvider` - 26 edges
7. `dependencies` - 25 edges
8. `_SettingsScreenState` - 25 edges
9. `currentRoleProvider` - 24 edges
10. `build` - 21 edges

## Surprising Connections (you probably didn't know these)
- `_MovableClock` --implements--> `AppClock`  [EXTRACTED]
  test/data/today_rollover_test.dart → lib/data/models/common.dart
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

## Communities (261 total, 28 thin omitted)

### Community 0 - "fake_backend.dart"
Cohesion: 0.01
Nodes (166): CashClosesRepository, CustomersRepository, ExpensesRepository, MembersRepository, PurchasesRepository, SalesRepository, StockRepository, accounts (+158 more)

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
Nodes (80): align, amount, askConfirm, b, below, bold, BtnKind, build (+72 more)

### Community 5 - "tools.dart"
Cohesion: 0.03
Nodes (78): above, amount, b, base, below, _blank, _c, code (+70 more)

### Community 6 - "records.dart"
Cohesion: 0.03
Nodes (69): accessUntil, action, active, ActivityAction, activitySummary, addedBy, amount, amountUsd (+61 more)

### Community 7 - "session.dart"
Cohesion: 0.03
Nodes (67): accessExpiredAr, allSynced, AppUser, AuthErrorKind, AuthState, AuthStatus, blockedMessageAr, canAddCustomers (+59 more)

### Community 8 - "kit.dart"
Cohesion: 0.03
Nodes (59): actions, autofocus, backLabel, block, bold, BtnKind, BtnSize, build (+51 more)

### Community 9 - "sale_form_logic.dart"
Cohesion: 0.03
Nodes (57): amountText, calc, cid, copyWith, currency, customerId, date, e (+49 more)

### Community 10 - "purchases_view.dart"
Cohesion: 0.04
Nodes (56): Purchase, ScrapDiscount, ScrapPurchase, scrapRepoProvider, allPurchasesProvider, allScrapProvider, build, buyMonthProvider (+48 more)

### Community 11 - "fake_admin.dart"
Cohesion: 0.03
Nodes (58): activeTheme, addedBy, approve, approveUser, authEvents, b, codes, confirmAccount (+50 more)

### Community 12 - "workshops_view.dart"
Cohesion: 0.03
Nodes (57): MoveKind, WageBasis, WageUnit, Workshop, WorkshopBalance, WorkshopMove, _amount, bal (+49 more)

### Community 13 - "package:flutter_riverpod/flutter_riverpod.dart"
Cohesion: 0.05
Nodes (39): on, seasonalRefreshEvery, watch, activityPeople, filterActivity, _container, main, _MovableClock (+31 more)

### Community 14 - "sale_form.dart"
Cohesion: 0.04
Nodes (49): BasketPiece, PayLineDraft, SaleFormPreview, _addLine, _addPiece, amount, _amountFocus, _amounts (+41 more)

### Community 15 - "pdf_report.dart"
Cohesion: 0.04
Nodes (41): _Align, buildSalesPdf, bytes, _cardH, _colors, doc, endsWith, finishPage (+33 more)

### Community 16 - "sales_view.dart"
Cohesion: 0.07
Nodes (42): purchasesRepoProvider, salesRepoProvider, build, CustomerDetailScreen, _RecordFormState, _save, customerDebtsProvider, customerProvider (+34 more)

### Community 17 - "fetch-prices-index.ts"
Cohesion: 0.06
Nodes (45): CORS, cronSecret(), fetchFx(), Fx, FX_CARD, FX_FAQ, FX_POST_TITLE, FxParse (+37 more)

### Community 18 - "day_picker_dialog.dart"
Cohesion: 0.04
Nodes (44): _autovalidate, build, _calendarKey, _calendarLandscapeSize, _calendarPortraitSize, color, _counts, createState (+36 more)

### Community 19 - "data/providers.dart"
Cohesion: 0.04
Nodes (48): activity, activityRepoProvider, admin, auth, build, cashCloses, clock, customers (+40 more)

### Community 20 - "GeneratedPluginRegistrant.swift"
Cohesion: 0.05
Nodes (21): app_links, Cocoa, Flutter, FlutterMacOS, Foundation, AppDelegate, SceneDelegate, RunnerTests (+13 more)

### Community 21 - "prices_card.dart"
Cohesion: 0.05
Nodes (44): pricesServiceProvider, exportOptionsOf, b, _busy, chevron, _cream, createState, didUpdateWidget (+36 more)

### Community 22 - "ConsumerState"
Cohesion: 0.09
Nodes (46): build, _GoldShopAppState, shopConfigProvider, shownSeasonalThemeProvider, authServiceProvider, authStateProvider, dataBackendProvider, invitesRepoProvider (+38 more)

### Community 23 - "clockProvider"
Cohesion: 0.08
Nodes (47): AppShell, build, LiraAmount, clockProvider, currentRoleProvider, developerEmailsProvider, featureOpenProvider, pricesStateProvider (+39 more)

### Community 24 - "package:flutter_test/flutter_test.dart"
Cohesion: 0.05
Nodes (33): main, t0, main, main, mv0, advance, c, l (+25 more)

### Community 25 - "invoice_image.dart"
Cohesion: 0.04
Nodes (40): _brandLine, buildBasketInvoiceSpec, buildInvoiceSpec, buildStatementSpec, cid, debts, deliver, delivery (+32 more)

### Community 26 - "free_explainer.dart"
Cohesion: 0.04
Nodes (44): _apps, _AppScreen, at, badge, _bar, build, _c, caption (+36 more)

### Community 27 - "write_lock.dart"
Cohesion: 0.05
Nodes (40): activeGraceUntil, _change, clock, clockMessageAr, clockSkew, code, currentBuild, devAccess (+32 more)

### Community 28 - "export_rows.dart"
Cohesion: 0.05
Nodes (43): base, buildComparison, buildLedger, buildPurchases, bw, c, cells, changeUsd (+35 more)

### Community 29 - "StatelessWidget"
Cohesion: 0.05
Nodes (43): Extension on SmallText, AppInput, Badge2, CardTitle, ErrText, Field, GCard, HeroBox (+35 more)

### Community 30 - "doc_image.dart"
Cohesion: 0.05
Nodes (39): align, bd, bg, _C, card, cardTop, dark, decodeLogo (+31 more)

### Community 31 - "feature_store.dart"
Cohesion: 0.05
Nodes (38): apply, autoPrices, customOrders, defaultOpen, effective, Features, FeatureStore, _fetchedAt (+30 more)

### Community 32 - "app_updater.dart"
Cohesion: 0.06
Nodes (37): canInstallPackages, _channel, clean, download, downloadDir, DownloadProgress, exitApp, file (+29 more)

### Community 33 - "showcase.dart"
Cohesion: 0.05
Nodes (22): FreeVersionService, FakeFreeVersionService, active, email, isShowcase, matches, password, _seedDay (+14 more)

### Community 34 - "dart:convert"
Cohesion: 0.06
Nodes (27): main, make, sp, tg, customers, f, seedData, testAssets (+19 more)

### Community 35 - "seasonal_theme_test.dart"
Cohesion: 0.05
Nodes (26): createState, didChangeAppLifecycleState, dispose, GoldShopApp, initState, _midnight, _recheck, _refreshToday (+18 more)

### Community 36 - "update_service.dart"
Cohesion: 0.05
Nodes (39): build, buildOf, check, client, comingSoon, currentVersion, downloadPageUrl, downloadUrl (+31 more)

### Community 37 - "live_prices_service.dart"
Cohesion: 0.05
Nodes (37): PriceSnapshotsRepository, PricesService, SettingsRepository, FakePricesService, _FakeSettings, _FakeSnapshots, PricesState, c (+29 more)

### Community 38 - "orders_view.dart"
Cohesion: 0.05
Nodes (35): OrderKind, ShopOrder, ordersRepoProvider, _advance, _busy, createState, _delete, _deposit (+27 more)

### Community 39 - "settings.dart"
Cohesion: 0.06
Nodes (34): autoRefresh, code, convSide, copyWith, currencyRate, defaultRate, DisplayCurrencyX, expenseCategories (+26 more)

### Community 40 - "package:material_ui/material_ui.dart"
Cohesion: 0.06
Nodes (19): build, note, PlaceholderView, title, showShamCashQr, alerts, _num, priceAlertHits (+11 more)

### Community 41 - "sale.dart"
Cohesion: 0.05
Nodes (34): calc_, copyWith, counts, create, createdAt, createdBy, createdByEmail, customerId (+26 more)

### Community 42 - "employees_page.dart"
Cohesion: 0.06
Nodes (35): JoinRequest, UnconfirmedStaff, membersRepoProvider, accessUntilLabel, AccessUntilPicker, account, _busy, code (+27 more)

### Community 43 - "month_chart.dart"
Cohesion: 0.06
Nodes (26): build, c, chartValue, geometry, masked, MonthChart, monthRow, negBottom (+18 more)

### Community 44 - "showcase_windows_test.dart"
Cohesion: 0.06
Nodes (29): BiometricAuth, LocalAuthBiometric, _NoBiometric, _NoBiometric, _NoBiometric, _NoBiometric, _NoBiometric, authenticate (+21 more)

### Community 45 - "debt_forms.dart"
Cohesion: 0.06
Nodes (33): a, _amount, _amounts, build, _busy, createState, customer, _date (+25 more)

### Community 46 - "admin_screen.dart"
Cohesion: 0.06
Nodes (31): LicenseType, adminRepoProvider, _save, adminRun, AdminScreen, _busy, createState, dispose (+23 more)

### Community 47 - "backup_files.dart"
Cohesion: 0.06
Nodes (32): a, add, backupStamp, BackupZip, base, blank, body, book (+24 more)

### Community 48 - "router.dart"
Cohesion: 0.06
Nodes (23): BottomNav, build, _icon, index, locked, onTap, tabs, build (+15 more)

### Community 49 - "admin_backend.dart"
Cohesion: 0.06
Nodes (32): LicenseState, approveUser, authEvents, clock, confirmEmail, current, db, _hub (+24 more)

### Community 50 - "package:gold_shop_app/core/providers.dart"
Cohesion: 0.07
Nodes (20): main, pump, pumpAndSettle, pumpWidget, shop, main, pump, pumpWidget (+12 more)

### Community 51 - "format.dart"
Cohesion: 0.06
Nodes (35): b, body, d, digits, exp, _expand, f2, f4 (+27 more)

### Community 52 - "steps"
Cohesion: 0.08
Nodes (34): job, pool, steps, job, pool, steps, job, pool (+26 more)

### Community 53 - "privacy_mode_test.dart"
Cohesion: 0.06
Nodes (28): _asDeveloper, authenticate, available, _count, _devMember, _leaks, main, _num (+20 more)

### Community 54 - "sales_providers.dart"
Cohesion: 0.07
Nodes (31): TodayNotifier, BuyMonthNotifier, allSalesProvider, clear, close, create, customerDebtsProvider, customerId (+23 more)

### Community 55 - "preview_test.dart"
Cohesion: 0.06
Nodes (33): authenticate, available, base, canInstallPackages, _desktop, download, downloadDir, exitApp (+25 more)

### Community 56 - "invoice_image_test.dart"
Cohesion: 0.07
Nodes (18): ch, main, bytes, d, deliver, _DiskBundle, l, load (+10 more)

### Community 57 - "models/prices.dart"
Cohesion: 0.06
Nodes (30): convSide, copyWith, fallbackNotice, formatChanged, formatChangedMessage, fromJson, fromKey, fromRow (+22 more)

### Community 58 - "ConsumerWidget"
Cohesion: 0.09
Nodes (32): DesktopSidePanel, activeSeasonalThemeProvider, numbersMaskedProvider, todayProvider, build, CustomerPickerField, _PickerSheetState, exportDataProvider (+24 more)

### Community 59 - "numbers.dart"
Cohesion: 0.06
Nodes (28): align, build, child, children, color, gap, grams, label (+20 more)

### Community 60 - "about_page.dart"
Cohesion: 0.07
Nodes (23): WhatsNewItem, AboutPage, _checking, _CheckResult, createState, _result, version, defaultWhatsNewVideoUrl (+15 more)

### Community 61 - "common.dart"
Cohesion: 0.07
Nodes (32): AppClock, AppClockX, b, code, contains, DateRange, day, dtOrNull (+24 more)

### Community 62 - "prices_page.dart"
Cohesion: 0.07
Nodes (31): DisplayCurrency, PricesSourcePref, _c, createState, _ctl, current, d, dispose (+23 more)

### Community 63 - "updater_providers.dart"
Cohesion: 0.07
Nodes (28): UpdatePlatform, AppUpdater, build, formatMb, grace, install, _installing, _isCurrent (+20 more)

### Community 64 - "main.dart"
Cohesion: 0.07
Nodes (13): createState, DesktopFormDialogHost, _DesktopFormDialogHostState, _open, provider, _show, build, ConfigErrorApp (+5 more)

### Community 65 - "owner_signup_requests_test.dart"
Cohesion: 0.07
Nodes (23): DataException, AuthException, UpdateDownloadException, RoleSelect, main, _answer, b, main (+15 more)

### Community 66 - "deploy-functions.yml"
Cohesion: 0.07
Nodes (29): concurrency, cancel-in-progress, group, env, runs-on, steps, timeout-minutes, ALL_SECRETS (+21 more)

### Community 67 - "settings_screen.dart"
Cohesion: 0.07
Nodes (18): badge, chevron, createState, _EyeToggle, _Group, _GroupTile, icon, id (+10 more)

### Community 68 - "updater_test.dart"
Cohesion: 0.07
Nodes (25): _apk, authenticate, available, bytes, c, calls, canInstall, canInstallPackages (+17 more)

### Community 69 - "app_lock.dart"
Cohesion: 0.07
Nodes (24): _auth, authenticate, _available, _bio, BiometricKind, _busy, checkPin, _config (+16 more)

### Community 70 - "backup_data.dart"
Cohesion: 0.07
Nodes (28): BackupData, BackupTable, balances, byDate, closes, collectBackup, columns, cust (+20 more)

### Community 71 - "admin_members.dart"
Cohesion: 0.08
Nodes (26): AdminMember, PendingUser, ShopLicense, _act, _addMember, _AddMemberSheet, _AddMemberSheetState, _approve (+18 more)

### Community 72 - "Widget"
Cohesion: 0.08
Nodes (20): build, ChangeHub, _changes, dispose, notify, child, createState, didChangeAppLifecycleState (+12 more)

### Community 73 - "sync_queue.dart"
Cohesion: 0.08
Nodes (26): attempts, data, dir, enqueue, error, _f, FileStore, flush (+18 more)

### Community 74 - "fake_tools.dart"
Cohesion: 0.07
Nodes (26): OrdersRepository, ScrapRepository, WorkshopRepository, FakeBackend, add, addMove, b, _canSee (+18 more)

### Community 75 - "xlsx_report.dart"
Cohesion: 0.07
Nodes (24): all, blank, book, buildLedgerXlsx, _cell, cm, d2, _fill (+16 more)

### Community 76 - "snow_overlay.dart"
Cohesion: 0.07
Nodes (23): build, child, createState, didChangeAppLifecycleState, dispose, enabled, _Flake, flakeCount (+15 more)

### Community 77 - "login_screen.dart"
Cohesion: 0.07
Nodes (23): _busy, _code, createState, dispose, _email, _emailMode, _err, _error (+15 more)

### Community 78 - "exchange_logic.dart"
Cohesion: 0.07
Nodes (24): buildExchange, d, difference, direct, ex, excess, excessGrams, excessPerGram (+16 more)

### Community 79 - "whats_new_sheet.dart"
Cohesion: 0.09
Nodes (20): whatsNewProvider, build, createState, _ctl, dispose, _ended, _exists, _failed (+12 more)

### Community 80 - "sp_today.dart"
Cohesion: 0.08
Nodes (21): byKarat, _card, _comment, detail, fetch, _card, _faq, _noise (+13 more)

### Community 81 - "_SettingsScreenState"
Cohesion: 0.15
Nodes (23): FreeBadge, currentUserProvider, freeVersionServiceProvider, stockRepoProvider, supportNumbersVisibleProvider, adminShopsProvider, _AdminScreenState, build (+15 more)

### Community 82 - "locked_tool.dart"
Cohesion: 0.08
Nodes (23): about, build, child, createState, _down, icon, LockBadge, locked (+15 more)

### Community 83 - "zakat_logic.dart"
Cohesion: 0.08
Nodes (25): approx, code, computeZakat, due, missingForNisab, name, nisab, p (+17 more)

### Community 84 - "customer_detail_screen.dart"
Cohesion: 0.09
Nodes (11): Debt, customerId, debt, onEdit, onInvoice, sale, _SaleTile, _share (+3 more)

### Community 85 - "steps"
Cohesion: 0.08
Nodes (24): runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, jobs, check (+16 more)

### Community 86 - "header_chips.dart"
Cohesion: 0.10
Nodes (21): AccountChip, _AccountSheet, _AccountSheetState, build, _busy, child, createState, expand (+13 more)

### Community 87 - "storage.dart"
Cohesion: 0.08
Nodes (23): FakeStorageService, critPct, dataBytes, dbBytes, fromJson, level, limitBytes, logsBytes (+15 more)

### Community 88 - "account_sheets.dart"
Cohesion: 0.09
Nodes (24): AccountCard, _authErr, build, _busy, controller, createState, ctx, dispose (+16 more)

### Community 89 - "exchange_view.dart"
Cohesion: 0.08
Nodes (21): _autoPrice, build, _busy, _calc, _changed, createState, _customerId, _date (+13 more)

### Community 90 - "telegram_fx.dart"
Cohesion: 0.09
Nodes (21): FxRate, buy, FxFormatError, FxMissing, FxOk, FxParse, fxPostTitle, hashCode (+13 more)

### Community 91 - "gold_logo.dart"
Cohesion: 0.09
Nodes (23): _angle, animate, aspect, _bandProgress, _bandShader, _bandVisible, _baseShader, build (+15 more)

### Community 92 - "pill_button.dart"
Cohesion: 0.08
Nodes (23): build, busy, createState, didChangeDependencies, didUpdateWidget, dispose, expand, fontSize (+15 more)

### Community 93 - "report_stats.dart"
Cohesion: 0.08
Nodes (23): byI, byK, compare, d, expenses, grossProfit, ItemRank, items (+15 more)

### Community 94 - "calc.dart"
Cohesion: 0.08
Nodes (22): base, calc_, count, f, fee, feeGrams, finite, grossGrams (+14 more)

### Community 95 - "core/config/shop_config.dart"
Cohesion: 0.09
Nodes (17): colors, copyWith, customerNo, fromJson, googleEnabled, hasBackend, hasHub, _hex (+9 more)

### Community 96 - "win32_window.cpp"
Cohesion: 0.11
Nodes (8): Win32Window::Destroy(), Win32Window::Show(), EnableNonClientDpiScaling, Scale(), Win32Window::Win32Window(), WindowClassRegistrar, class_registered_, instance_

### Community 97 - "words.dart"
Cohesion: 0.09
Nodes (20): _below1000, c, dayNameAr, daysAr, gi, h, _hunds, i (+12 more)

### Community 98 - "expenses_page.dart"
Cohesion: 0.09
Nodes (22): Expense, expensesRepoProvider, _add, _amount, _cat, _categories, createState, _date (+14 more)

### Community 99 - "whats_new_store.dart"
Cohesion: 0.09
Nodes (21): apply, build, _hub, items, _key, load, markSeen, _save (+13 more)

### Community 100 - "index.ts"
Cohesion: 0.16
Nodes (20): CORS, cronSecret(), fetchFx(), get(), jumped(), memo, near(), page() (+12 more)

### Community 101 - "customer_picker.dart"
Cohesion: 0.10
Nodes (19): accent, _AddNew, _Chosen, createState, digits, dispose, id, matchCustomers (+11 more)

### Community 102 - "purchases.dart"
Cohesion: 0.09
Nodes (20): avg, boughtV, boughtW, date, diff, extra, m, MonthSale (+12 more)

### Community 103 - "password_field.dart"
Cohesion: 0.10
Nodes (16): autofillHints, build, controller, createState, decoration, fieldKey, focusNode, hideLabel (+8 more)

### Community 104 - "payments.dart"
Cohesion: 0.09
Nodes (20): amount, b, code, Currency, fromCode, fromJson, fromKey, isChange (+12 more)

### Community 105 - "license_gate.dart"
Cohesion: 0.09
Nodes (21): LicenseCheck, LicenseInfo, check, checking, child, createState, d, date (+13 more)

### Community 106 - "workshop_page.dart"
Cohesion: 0.10
Nodes (18): StatementLine, workshopRepoProvider, backLabel, child, createState, _deleteMove, _deleteWorkshop, _form (+10 more)

### Community 107 - "admin_password.dart"
Cohesion: 0.10
Nodes (20): AdminAccountMenu, build, _busy, _confirm, confirmed, createState, dispose, email (+12 more)

### Community 108 - "customer_records.dart"
Cohesion: 0.09
Nodes (21): again, build, _busy, confirmDeleteCustomer, createState, _date, dispose, _error (+13 more)

### Community 109 - "cash_logic.dart"
Cohesion: 0.09
Nodes (21): alwaysShown, bucketKeyOf, cashBuckets, cashDiff, closeDifferences, currency, diffText, exp (+13 more)

### Community 110 - "src/prices.dart"
Cohesion: 0.09
Nodes (21): buy, byKarat, fromJson, GoldPrices, hashCode, KaratPrice, karats, operator (+13 more)

### Community 111 - "dependencies"
Cohesion: 0.09
Nodes (22): dependencies, cupertino_icons, drift, drift_flutter, excel, flutter_riverpod, go_router, http (+14 more)

### Community 112 - "admin_presence.dart"
Cohesion: 0.10
Nodes (19): PresenceEntry, ago, b, createState, d, didChangeAppLifecycleState, dispose, e (+11 more)

### Community 113 - "export_service.dart"
Cohesion: 0.10
Nodes (13): c, cu, customers, e, emit, expenses, message, ok (+5 more)

### Community 114 - "free_logic.dart"
Cohesion: 0.10
Nodes (16): enable, permission, d, days, expired, fraction, FreeLeft, freePeriod (+8 more)

### Community 115 - "number_mask.dart"
Cohesion: 0.10
Nodes (19): build, child, createState, dispose, HiddenDataCard, hiddenDataText, listsHidden, m (+11 more)

### Community 116 - "with"
Cohesion: 0.17
Nodes (21): steps, GH_TOKEN, SITE_TOKEN, T, steps, steps, env, id (+13 more)

### Community 117 - "State"
Cohesion: 0.16
Nodes (18): SlidingBranchContainer, _SlidingBranchContainerState, SnowField, _SnowFieldState, RoundIconButton, _RoundIconButtonState, _MonthPicker, _MonthPickerState (+10 more)

### Community 118 - "parsers.ts"
Cohesion: 0.11
Nodes (20): Fx, FX_CARD, FX_FAQ, FxParse, Gold, KaratPrice, KARATS, normDigits() (+12 more)

### Community 119 - "lock_gate.dart"
Cohesion: 0.11
Nodes (17): _bio, build, _c, child, controller, _Cover, createState, didChangeAppLifecycleState (+9 more)

### Community 120 - "update_manifests.py"
Cohesion: 0.15
Nodes (7): _as_bool(), file_required(), parse_override(), find(), load(), pubspec_build(), save()

### Community 121 - "FlutterWindow"
Cohesion: 0.11
Nodes (6): FlutterWindow::OnDestroy(), FlutterWindow, flutter_controller_, FlutterWindow::FlutterWindow(), project_, Win32Window::OnDestroy()

### Community 122 - "stock_page.dart"
Cohesion: 0.11
Nodes (18): canEdit, _commit, confirmSave, createState, _ctl, dispose, _draft, _fmt (+10 more)

### Community 123 - "workshop_screen.dart"
Cohesion: 0.11
Nodes (16): build, createState, _examples, last, _locked, _lockedTap, _MoveLook, name (+8 more)

### Community 124 - "required"
Cohesion: 0.10
Nodes (20): default, description, type, android_preview, required, shop, on, push (+12 more)

### Community 125 - "display_currency.dart"
Cohesion: 0.12
Nodes (16): amt, build, c, child, createState, cur, DispCur, displayCurrencyProvider (+8 more)

### Community 126 - "sales_screen.dart"
Cohesion: 0.10
Nodes (11): _buyFormKey, createState, _desktop, dispose, maxExtent, minExtent, _saleFormKey, SalesScreen (+3 more)

### Community 127 - "home_header.dart"
Cohesion: 0.10
Nodes (12): _chips, compact, height, _openFreeVersion, _app, b, c, _container (+4 more)

### Community 128 - "seasonal_theme.dart"
Cohesion: 0.11
Nodes (16): ShopTokensX, buildShopTheme, copyWith, id, lerp, nameAr, palette, parse (+8 more)

### Community 129 - "adaptive.dart"
Cohesion: 0.11
Nodes (15): barrierDismissible, build, closeButton, closeInset, createState, cursor, desktopBreakpoint, desktopDialogWidth (+7 more)

### Community 130 - "derive_android_key.py"
Cohesion: 0.18
Nodes (5): derive(), Drbg, is_probable_prime(), main(), prime()

### Community 131 - "seasonal_theme_store.dart"
Cohesion: 0.11
Nodes (17): active, current, enabled, hashCode, _hub, _key, load, operator (+9 more)

### Community 132 - "privacy_lists_test.dart"
Cohesion: 0.11
Nodes (17): _asDeveloper, authenticate, available, _demoNames, _devMember, _hidden, main, _nameLeaks (+9 more)

### Community 133 - "admin_events.dart"
Cohesion: 0.12
Nodes (14): AuthEvent, AuthEventsSection, _AuthEventsSectionState, build, createState, _days, dispose, e (+6 more)

### Community 134 - "storage_page.dart"
Cohesion: 0.12
Nodes (13): storageServiceProvider, _backup, _busy, createState, _keepDays, _keepLabel, _offerBackup, _prune (+5 more)

### Community 135 - "file_delivery.dart"
Cohesion: 0.12
Nodes (14): base, cancelled, deliver, DeliveryResult, FileDelivery, fileDeliveryProvider, _isDesktop, message (+6 more)

### Community 136 - "access_flow_test.dart"
Cohesion: 0.11
Nodes (13): authenticate, available, line, m, main, _overrides, _pubspecVersion, pump (+5 more)

### Community 137 - "liberation_ribbon.dart"
Cohesion: 0.11
Nodes (15): build, _center, child, _edge, LiberationRibbon, _n, _normal, _p0 (+7 more)

### Community 138 - "snow_cap.dart"
Cohesion: 0.11
Nodes (15): build, buildPath, child, fillColor, _forSize, h, paint, _path (+7 more)

### Community 139 - "customer_form.dart"
Cohesion: 0.12
Nodes (16): Customer, customersRepoProvider, build, createState, customer, _CustomerForm, _CustomerFormState, dispose (+8 more)

### Community 140 - "support_chat_page.dart"
Cohesion: 0.13
Nodes (16): supportChatProvider, _Bubble, build, _busy, createState, dispose, _error, initState (+8 more)

### Community 141 - "zakat_preview_test.dart"
Cohesion: 0.11
Nodes (16): authenticate, available, f, families, icons, _loadFonts, main, out (+8 more)

### Community 142 - "workshop_rates_preview_test.dart"
Cohesion: 0.11
Nodes (16): authenticate, available, f, families, icons, _loadFonts, main, out (+8 more)

### Community 143 - "activity_page.dart"
Cohesion: 0.13
Nodes (14): ActivityEntry, _actions, ActivityPage, _ActivityPageState, build, _chips, createState, entry (+6 more)

### Community 144 - "free_version_page.dart"
Cohesion: 0.12
Nodes (14): _bar, c, createState, dispose, _done, _error, FreeVersionPage, initState (+6 more)

### Community 145 - "export_card.dart"
Cohesion: 0.12
Nodes (15): ExportKind, ExportOutcome, build, _busy, createState, didUpdateWidget, ExportCard, _ExportCardState (+7 more)

### Community 146 - "android"
Cohesion: 0.12
Nodes (17): if, needs, permissions, runs-on, timeout-minutes, jobs, android, prepare (+9 more)

### Community 147 - "static const"
Cohesion: 0.12
Nodes (13): admin, customers, login, main, reports, Routes, settings, splash (+5 more)

### Community 148 - "export_models.dart"
Cohesion: 0.12
Nodes (16): c, compareSales, customerNameOf, customerNames, defaultRate, empty, expenses, itemLabel (+8 more)

### Community 149 - "lock_store.dart"
Cohesion: 0.12
Nodes (15): any, biometric, _cfg, copyWith, _defaultFile, face, finger, _hash (+7 more)

### Community 150 - "shell.dart"
Cohesion: 0.12
Nodes (10): activeIcon, allTabs, AppTab, branch, label, settingsBranch, settingsNav, shell (+2 more)

### Community 151 - "settings_providers.dart"
Cohesion: 0.12
Nodes (12): AuthRefresh, AppLockController, UpdateChecker, allPurchasesProvider, allSalesProvider, biometricProvider, c, freeExpiryProvider (+4 more)

### Community 152 - "day_picker_test.dart"
Cohesion: 0.12
Nodes (11): _RibbonPainter, SnowCapPainter, SnowPainter, _StarPainter, _GPainter, MonthChartPainter, SalesRingPainter, _host (+3 more)

### Community 153 - "cash_close_page.dart"
Cohesion: 0.13
Nodes (13): CashBucket, bucket, _BucketRow, _BucketRowState, _ck, controller, createState, _ctl (+5 more)

### Community 154 - "env"
Cohesion: 0.20
Nodes (16): env, ANDROID_KEY_ALIAS, ANDROID_KEY_PASSWORD, ANDROID_KEY_SEED, ANDROID_KEYSTORE_BASE64, ANDROID_KEYSTORE_PASSWORD, BUILD, REQUIRED (+8 more)

### Community 155 - "required"
Cohesion: 0.12
Nodes (16): default, description, type, android_preview, required, shop, on, workflow_dispatch (+8 more)

### Community 156 - "core/theme/app_theme.dart"
Cohesion: 0.12
Nodes (13): AppFonts, base, body, buildTheme, c, copyWith, heading, lerp (+5 more)

### Community 157 - "sale_card.dart"
Cohesion: 0.12
Nodes (14): Sale, SaleExportX, date, DayRow, expanded, _ltr, ltrSpan, name (+6 more)

### Community 158 - "web_token_web.dart"
Cohesion: 0.16
Nodes (12): _autoAsk, _permission, _supported, _token, webPushAutoAsk, webPushPermission, webPushSupported, webPushToken (+4 more)

### Community 159 - "settings_logic_test.dart"
Cohesion: 0.16
Nodes (7): UpdateAvailable, UpdateResult, UpdateUnknown, UpToDate, main, main, sale

### Community 160 - "tab_transitions.dart"
Cohesion: 0.14
Nodes (10): _anim, build, children, createState, currentIndex, didUpdateWidget, dispose, _enterSide (+2 more)

### Community 161 - "ConsumerStatefulWidget"
Cohesion: 0.14
Nodes (13): PurchaseFormCard, SiteWarnBanner, SaleFormCard, _ApproveJoinSheet, _ConfirmAccountSheet, EmployeesPage, ExpensesPage, FreeExplainer (+5 more)

### Community 162 - "update_sheet.dart"
Cohesion: 0.14
Nodes (11): autoInstall, child, createState, didChangeAppLifecycleState, dispose, idleLabel, info, initState (+3 more)

### Community 163 - "utils.cpp"
Cohesion: 0.18
Nodes (4): wWinMain(), CreateAndAttachConsole(), GetCommandLineArguments(), Utf8FromUtf16()

### Community 164 - "admin_providers.dart"
Cohesion: 0.19
Nodes (13): AdminMembersSection, build, build, adminDate, adminDateTime, adminMembersProvider, adminPendingProvider, adminPresenceProvider (+5 more)

### Community 165 - "return"
Cohesion: 0.14
Nodes (12): d, digits, filterCustomers, invoiceText, null, open, owed, q (+4 more)

### Community 166 - "Win32Window"
Cohesion: 0.18
Nodes (7): FlutterWindow::OnCreate(), Win32Window::GetClientArea(), Win32Window::OnCreate(), Win32Window, child_content_, quit_on_close_, window_handle_

### Community 167 - "manifest.json"
Cohesion: 0.14
Nodes (13): background_color, dir, display, icons, id, lang, name, orientation (+5 more)

### Community 168 - "String"
Cohesion: 0.15
Nodes (8): Extension on String, _askNewPin, build, createState, _done, _err, _first, _msg

### Community 169 - "pin_pad.dart"
Cohesion: 0.15
Nodes (11): biometricLabel, _buf, build, createState, didUpdateWidget, dispose, errorTick, onBiometric (+3 more)

### Community 170 - "package:gold_core/gold_core.dart"
Cohesion: 0.19
Nodes (9): GoldFormatError, GoldOk, GoldParse, main, pdfSales, base, _fixture, main (+1 more)

### Community 172 - "@immutable"
Cohesion: 0.18
Nodes (9): ShopColors, ShopConfig, ShopTokens, SeasonalDecor, StorageStatus, ExportData, ExportOptions, LockConfig (+1 more)

### Community 173 - "export_assets.dart"
Cohesion: 0.17
Nodes (8): bold, ExportAssets, FontAssets, load, logo, medium, naskh, regular

### Community 174 - "sha256.dart"
Cohesion: 0.17
Nodes (10): bitLen, data, h, _k, map, msg, padded, _rotr (+2 more)

### Community 175 - "zakat_page.dart"
Cohesion: 0.17
Nodes (10): ZakatCurrency, createState, _ctls, _cur, dispose, _nisab, _side, _since (+2 more)

### Community 176 - "double get"
Cohesion: 0.17
Nodes (10): _cg, current, karat, opening, out, pin, purchased, sold (+2 more)

### Community 177 - "pages.yml"
Cohesion: 0.17
Nodes (11): concurrency, cancel-in-progress, group, name, on, push, workflow_dispatch, permissions (+3 more)

### Community 178 - "support_chat.dart"
Cohesion: 0.17
Nodes (10): at, body, fromDeveloper, fromJson, id, readAt, send, supportMaxLength (+2 more)

### Community 179 - "parse_num.dart"
Cohesion: 0.17
Nodes (11): _arDigits, b, _faDigits, normDigits, parse, parseNum, s, _sep (+3 more)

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

### Community 184 - "DateTime"
Cohesion: 0.18
Nodes (9): advance, c, l, load, main, now, s, t (+1 more)

### Community 185 - "VoidCallback"
Cohesion: 0.18
Nodes (5): build, CloseX, onPressed, withCloseX, main

### Community 186 - "zatca_qr.dart"
Cohesion: 0.18
Nodes (10): encode, name, out, saudiVat, showcase, tlv, vatNumber, vatOf (+2 more)

### Community 191 - "slide_transitions.dart"
Cohesion: 0.20
Nodes (6): kSlideCurve, kSlideDuration, kSlideParallax, slidePageTransitionsTheme, StartSideSlidePageTransitionsBuilder, transitionDuration

### Community 192 - "env"
Cohesion: 0.24
Nodes (10): env, BUILD, REQUIRED, SHOP, SUPABASE_ANON_KEY, SUPABASE_URL, TAG, VERSION (+2 more)

### Community 193 - "steps"
Cohesion: 0.27
Nodes (10): SITE_TOKEN, steps, steps, steps, env, id, if, name (+2 more)

### Community 194 - "core/config/env.dart"
Cohesion: 0.20
Nodes (9): appBuild, demo, Env, n, resolveAppBuild, shop, supabaseAnonKey, supabaseUrl (+1 more)

### Community 195 - "web_lock_web.dart"
Cohesion: 0.20
Nodes (9): authenticate, available, _g, loadConfig, loadPinHash, _s, saveConfig, savePinHash (+1 more)

### Community 196 - "dates.dart"
Cohesion: 0.20
Nodes (9): d, hmOf, monthLabel, p, parseYmd, _two, ymdOf, ymOf (+1 more)

### Community 197 - "gold_core/pubspec.yaml"
Cohesion: 0.20
Nodes (9): description, dev_dependencies, lints, test, environment, sdk, name, publish_to (+1 more)

### Community 199 - "home_export_slot.dart"
Cohesion: 0.25
Nodes (6): build, createState, _HomeExport, homeExportSlotBuilder, _HomeExportState, _open

### Community 201 - "steps"
Cohesion: 0.22
Nodes (9): runs-on, steps, SITE_TOKEN, jobs, deploy, env, name, run (+1 more)

### Community 202 - "workshop_providers.dart"
Cohesion: 0.31
Nodes (8): build, balancesOf, by, workshopMovesProvider, workshopsProvider, build, WorkshopsView, _WorkshopsViewState

### Community 203 - "make_app_icon.py"
Cohesion: 0.28
Nodes (3): compose(), emblem(), write_ico()

### Community 204 - "release-ios.yml"
Cohesion: 0.29
Nodes (6): gitauth(), publish_site.sh script, concurrency, cancel-in-progress, group, name

### Community 206 - "windows"
Cohesion: 0.25
Nodes (8): run, windows, shell, defaults, if, needs, runs-on, timeout-minutes

### Community 207 - "ios"
Cohesion: 0.25
Nodes (8): if, needs, runs-on, timeout-minutes, jobs, ios, prepare, runs-on

### Community 208 - "with"
Cohesion: 0.25
Nodes (8): with, cache, channel, if-no-files-found, name, path, ref, retention-days

### Community 210 - "_CashClosePageState"
Cohesion: 0.32
Nodes (8): cashClosesRepoProvider, build, CashClosePage, _CashClosePageState, _save, closeOfDayProvider, debtPaymentsOfDayProvider, salesOfDayProvider

### Community 211 - "dev_dependencies"
Cohesion: 0.25
Nodes (8): dev_dependencies, build_runner, drift_dev, flutter_launcher_icons, flutter_lints, flutter_test, test, sdk

### Community 212 - "flutter"
Cohesion: 0.25
Nodes (8): flutter, assets, fonts, uses-material-design, asset, family, fonts, weight

### Community 213 - "release.yml"
Cohesion: 0.29
Nodes (6): concurrency, cancel-in-progress, group, env, name, permissions

### Community 214 - "publish_ios"
Cohesion: 0.29
Nodes (7): publish_ios, permissions, contents, if, needs, permissions, runs-on

### Community 215 - "outputs"
Cohesion: 0.29
Nodes (7): build, go, required, shop, tag, version, outputs

### Community 216 - "outputs"
Cohesion: 0.29
Nodes (7): build, go, required, shop, tag, version, outputs

### Community 217 - "pubspec.yaml"
Cohesion: 0.29
Nodes (6): description, environment, sdk, name, publish_to, version

### Community 218 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 219 - "web_lock_io.dart"
Cohesion: 0.33
Nodes (3): authenticate, available, WebPasskeyBiometric

### Community 220 - "next_min_build"
Cohesion: 0.40
Nodes (3): _int(), next_min_build(), NextMinBuild

### Community 222 - "web"
Cohesion: 0.40
Nodes (5): web, if, needs, runs-on, timeout-minutes

### Community 223 - "web_token_io.dart"
Cohesion: 0.40
Nodes (4): webPushAutoAsk, webPushPermission, webPushSupported, webPushToken

### Community 224 - "LockStore"
Cohesion: 0.40
Nodes (5): FileLockStore, InMemoryLockStore, LockStore, WebLockStore, WebLockStore

### Community 225 - "customers_logic_test.dart"
Cohesion: 0.40
Nodes (3): all, cb, main

### Community 226 - "js_num.dart"
Cohesion: 0.40
Nodes (4): f, jsFloorInt, jsIsFinite, jsRound

### Community 227 - "tags"
Cohesion: 0.50
Nodes (3): skip, tags, screenshots

### Community 228 - "push"
Cohesion: 0.50
Nodes (4): push, branches, paths, tags

### Community 229 - "AuthService"
Cohesion: 0.50
Nodes (4): AuthPermissions, AuthService, FakeAuthService, SupabaseAuthService

### Community 230 - "UpdateDownloader"
Cohesion: 0.50
Nodes (4): HttpUpdateDownloader, UpdateDownloader, _FakeDownloader, _HeldDownloader

### Community 231 - "UpdatePlatformOps"
Cohesion: 0.50
Nodes (4): RealUpdatePlatformOps, UpdatePlatformOps, _FakeOps, _ShotOps

### Community 232 - "steps"
Cohesion: 0.50
Nodes (3): steps, displayName, pwsh

### Community 234 - "Point"
Cohesion: 0.50
Nodes (3): Point, x, y

### Community 235 - "Size"
Cohesion: 0.50
Nodes (3): Size, height, width

### Community 236 - "ActivityRepository"
Cohesion: 0.67
Nodes (3): ActivityRepository, _FakeActivity, _RemoteActivity

### Community 237 - "AdminRepository"
Cohesion: 0.67
Nodes (3): AdminRepository, FakeAdminRepository, SupabaseAdminRepository

### Community 238 - "InvitesRepository"
Cohesion: 0.67
Nodes (3): InvitesRepository, FakeInvitesRepository, SupabaseInvitesRepository

### Community 239 - "LicenseService"
Cohesion: 0.67
Nodes (3): LicenseService, FakeLicenseService, SupabaseLicenseService

### Community 240 - "SupportAccessService"
Cohesion: 0.67
Nodes (3): SupportAccessService, FakeSupportAccess, SupabaseSupportAccess

### Community 241 - "SyncService"
Cohesion: 0.67
Nodes (3): SyncService, FakeSyncService, SyncEngine

### Community 242 - "PushService"
Cohesion: 0.67
Nodes (3): FakePush, PushService, SupabasePush

### Community 243 - "SupportChatService"
Cohesion: 0.67
Nodes (3): FakeSupportChat, SupabaseSupportChat, SupportChatService

## Knowledge Gaps
- **3676 isolated node(s):** `accounts`, `activity`, `activityT`, `add`, `addDebt` (+3671 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 4356 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **28 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `jobs` connect `android` to `windows`, `release.yml`, `web`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **What connects `accounts`, `activity`, `activityT` to the rest of the system?**
  _3676 weakly-connected nodes found - possible missing edges._
- **Should `fake_backend.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.01232741617357002 - nodes in this community are weakly interconnected._
- **Why does `publish_site.sh script` connect `release-ios.yml` to `pages.yml`, `release.yml`?**
  _High betweenness centrality (0.013) - this node is a cross-community bridge._
- **Should `contracts.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.01904761904761905 - nodes in this community are weakly interconnected._
- **Why does `web` connect `web` to `android`, `with`, `env`?**
  _High betweenness centrality (0.012) - this node is a cross-community bridge._
- **Should `admin.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.02040816326530612 - nodes in this community are weakly interconnected._