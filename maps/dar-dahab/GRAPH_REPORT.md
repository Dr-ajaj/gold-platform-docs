# Graph Report - gold-shop-app  (2026-12-22)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 6198 nodes · 9448 edges · 262 communities (234 shown, 28 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 20 edges (avg confidence: 0.8)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- fake_backend.dart
- contracts.dart
- admin.dart
- supabase_backend.dart
- ui.dart
- package:flutter_riverpod/flutter_riverpod.dart
- tools.dart
- sale_form.dart
- sale_form_logic.dart
- records.dart
- session.dart
- kit.dart
- fake_admin.dart
- workshops_view.dart
- data/providers.dart
- todayProvider
- dart:convert
- shopConfigProvider
- access_flow_test.dart
- package:gold_shop_app/data/data.dart
- pdf_report.dart
- fetch-prices-index.ts
- employees_page.dart
- day_picker_dialog.dart
- router.dart
- GeneratedPluginRegistrant.swift
- prices_card.dart
- export_rows.dart
- invoice_image.dart
- ConsumerState
- free_explainer.dart
- write_lock.dart
- StatelessWidget
- doc_image.dart
- numbersMaskedProvider
- feature_store.dart
- write_lock_ui_test.dart
- app_updater.dart
- update_service.dart
- settings.dart
- live_prices_service.dart
- orders_view.dart
- sales_providers.dart
- sale.dart
- display_currency.dart
- purchases_view.dart
- debt_forms.dart
- admin_screen.dart
- backup_files.dart
- admin_backend.dart
- format.dart
- steps
- common.dart
- updater_providers.dart
- preview_test.dart
- sales_view.dart
- models/prices.dart
- seasonal_theme_test.dart
- prices_page.dart
- updater_test.dart
- numbers.dart
- deploy-functions.yml
- settings_screen.dart
- owner_signup_requests_test.dart
- snow_overlay.dart
- seasonal_theme_store.dart
- app_lock.dart
- backup_data.dart
- drafts_preview_test.dart
- admin_members.dart
- activity_page.dart
- sync_queue.dart
- fake_tools.dart
- login_screen.dart
- words.dart
- xlsx_report.dart
- payments.dart
- exchange_logic.dart
- sale_drafts.dart
- whats_new_sheet.dart
- sp_today.dart
- ConsumerWidget
- storage.dart
- cash_logic.dart
- zakat_logic.dart
- bool get
- showcase.dart
- steps
- expenses_page.dart
- calc.dart
- account_sheets.dart
- locked_tool.dart
- customer_detail_screen.dart
- package:material_ui/material_ui.dart
- telegram_fx.dart
- pill_button.dart
- customer_records.dart
- report_stats.dart
- core/config/shop_config.dart
- win32_window.cpp
- password_field.dart
- whats_new_store.dart
- index.ts
- customer_picker.dart
- update_sheet.dart
- purchases.dart
- exchange_view.dart
- snow_cap.dart
- gold_logo.dart
- license_gate.dart
- admin_password.dart
- sales_screen.dart
- lock_store.dart
- src/prices.dart
- dependencies
- admin_presence.dart
- lock_gate.dart
- export_service.dart
- settings_providers.dart
- free_logic.dart
- number_mask.dart
- with
- desktop_panel.dart
- static const
- privacy_mode_test.dart
- parsers.ts
- String
- main.dart
- update_manifests.py
- ConsumerStatefulWidget
- FlutterWindow
- stock_page.dart
- workshop_screen.dart
- required
- seasonal_theme.dart
- adaptive.dart
- derive_android_key.py
- displayCurrencyProvider
- State
- privacy_lists_test.dart
- admin_events.dart
- storage_page.dart
- file_delivery.dart
- DateTime
- liberation_ribbon.dart
- customer_form.dart
- export_models.dart
- month_chart.dart
- saudi_pay_preview_test.dart
- zakat_preview_test.dart
- free_version_page.dart
- android
- workshop_rates_preview_test.dart
- web_lock_web.dart
- day_picker_test.dart
- dart:async
- cash_close_page.dart
- env
- required
- core/theme/app_theme.dart
- export_card.dart
- web_token_web.dart
- reports_screen.dart
- utils.cpp
- workshop_page.dart
- return
- sale_card.dart
- Win32Window
- manifest.json
- Widget
- tab_transitions.dart
- purchases_providers.dart
- support_chat_page.dart
- package:gold_core/gold_core.dart
- @immutable
- export_assets.dart
- sha256.dart
- zakat_page.dart
- double get
- pages.yml
- support_chat.dart
- admin_providers.dart
- parse_num.dart
- flutter_launcher_icons
- parsers_test.mjs
- check_live_auth.dart
- VoidCallback
- zatca_qr.dart
- settings_logic_test.dart
- write_lock_test.dart
- MainActivity.kt
- generated_plugin_registrant.cc
- release_required
- slide_transitions.dart
- env
- steps
- core/config/env.dart
- drafts_card.dart
- dates.dart
- storage_banner.dart
- gold_core/pubspec.yaml
- .MessageHandler
- home_export_slot.dart
- UpdateManifests
- steps
- make_app_icon.py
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
- pubspec.yaml
- analysis_options.yaml
- next_min_build
- List
- web
- core/widgets/placeholder_view.dart
- web_token_io.dart
- js_num.dart
- tags
- ../../data/data.dart
- push
- UpdateDownloader
- UpdatePlatformOps
- steps
- Point
- Size
- AppLockController
- ActivityRepository
- AdminRepository
- InvitesRepository
- LicenseService
- SupportAccessService
- SyncService
- PushService
- SupportChatService
- Role
- flutter
- flutter_localizations
- gold_core
- run.sh

## God Nodes (most connected - your core abstractions)
1. `todayProvider` - 40 edges
2. `shopConfigProvider` - 32 edges
3. `clockProvider` - 31 edges
4. `numbersMaskedProvider` - 30 edges
5. `Win32Window` - 27 edges
6. `_SettingsScreenState` - 27 edges
7. `pricesStateProvider` - 26 edges
8. `currentRoleProvider` - 26 edges
9. `dependencies` - 25 edges
10. `build` - 21 edges

## Surprising Connections (you probably didn't know these)
- `_Clock` --implements--> `AppClock`  [EXTRACTED]
  test/features/admin/admin_logic_test.dart → lib/data/models/common.dart
- `main` --references--> `shopConfigProvider`  [EXTRACTED]
  test/features/storage/storage_test.dart → lib/core/providers.dart
- `pump` --references--> `shopConfigProvider`  [EXTRACTED]
  test/features/storage/storage_test.dart → lib/core/providers.dart
- `_MovableClock` --implements--> `AppClock`  [EXTRACTED]
  test/data/today_rollover_test.dart → lib/data/models/common.dart
- `_Recorder` --implements--> `FileDelivery`  [EXTRACTED]
  test/features/export/invoice_image_test.dart → lib/features/export/file_delivery.dart

## Import Cycles
- None detected.

## Communities (262 total, 28 thin omitted)

### Community 0 - "fake_backend.dart"
Cohesion: 0.01
Nodes (168): CashClosesRepository, CustomersRepository, ExpensesRepository, MembersRepository, PurchasesRepository, SalesRepository, StockRepository, accounts (+160 more)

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

### Community 5 - "package:flutter_riverpod/flutter_riverpod.dart"
Cohesion: 0.03
Nodes (58): balancesOf, by, _container, main, _MovableClock, now, _shop, t (+50 more)

### Community 6 - "tools.dart"
Cohesion: 0.02
Nodes (79): above, amount, b, base, below, _blank, _c, code (+71 more)

### Community 7 - "sale_form.dart"
Cohesion: 0.03
Nodes (75): _addLine, _addPiece, amount, _amountFocus, _amounts, _autoDrafts, _autoSave, _bump (+67 more)

### Community 8 - "sale_form_logic.dart"
Cohesion: 0.03
Nodes (68): amountText, BasketPiece, calc, change, cid, copyWith, currency, customerId (+60 more)

### Community 9 - "records.dart"
Cohesion: 0.03
Nodes (69): accessUntil, action, active, ActivityAction, activitySummary, addedBy, amount, amountUsd (+61 more)

### Community 10 - "session.dart"
Cohesion: 0.03
Nodes (67): accessExpiredAr, allSynced, AppUser, AuthErrorKind, AuthState, AuthStatus, blockedMessageAr, canAddCustomers (+59 more)

### Community 11 - "kit.dart"
Cohesion: 0.03
Nodes (59): actions, autofocus, backLabel, block, bold, BtnKind, BtnSize, build (+51 more)

### Community 12 - "fake_admin.dart"
Cohesion: 0.03
Nodes (58): activeTheme, addedBy, approve, approveUser, authEvents, b, codes, confirmAccount (+50 more)

### Community 13 - "workshops_view.dart"
Cohesion: 0.03
Nodes (59): MoveKind, WageBasis, WageUnit, Workshop, WorkshopBalance, WorkshopMove, _amount, bal (+51 more)

### Community 14 - "data/providers.dart"
Cohesion: 0.04
Nodes (58): activeSeasonalThemeProvider, build, SnowToggle, SyncChip, activity, activityRepoProvider, admin, auth (+50 more)

### Community 15 - "todayProvider"
Cohesion: 0.08
Nodes (58): LiraAmount, featureOpenProvider, pricesStateProvider, purchasesRepoProvider, salesRepoProvider, scrapRepoProvider, settingsRepoProvider, shopSettingsProvider (+50 more)

### Community 16 - "dart:convert"
Cohesion: 0.04
Nodes (31): ch, main, bytes, d, deliver, _DiskBundle, l, load (+23 more)

### Community 17 - "shopConfigProvider"
Cohesion: 0.07
Nodes (46): build, _GoldShopAppState, DesktopSidePanel, shopConfigProvider, shownSeasonalThemeProvider, authServiceProvider, authStateProvider, licenseServiceProvider (+38 more)

### Community 18 - "access_flow_test.dart"
Cohesion: 0.04
Nodes (41): BiometricAuth, LocalAuthBiometric, authenticate, available, line, m, main, _NoBiometric (+33 more)

### Community 19 - "package:gold_shop_app/data/data.dart"
Cohesion: 0.04
Nodes (31): activityPeople, filterActivity, alerts, _num, priceAlertHits, priceHitText, ps, main (+23 more)

### Community 20 - "pdf_report.dart"
Cohesion: 0.04
Nodes (41): _Align, buildSalesPdf, bytes, _cardH, _colors, doc, endsWith, finishPage (+33 more)

### Community 21 - "fetch-prices-index.ts"
Cohesion: 0.06
Nodes (45): CORS, cronSecret(), fetchFx(), Fx, FX_CARD, FX_FAQ, FX_POST_TITLE, FxParse (+37 more)

### Community 22 - "employees_page.dart"
Cohesion: 0.05
Nodes (47): JoinRequest, UnconfirmedStaff, invitesRepoProvider, membersRepoProvider, _LoginScreenState, accessUntilLabel, AccessUntilPicker, account (+39 more)

### Community 23 - "day_picker_dialog.dart"
Cohesion: 0.04
Nodes (44): _autovalidate, build, _calendarKey, _calendarLandscapeSize, _calendarPortraitSize, color, _counts, createState (+36 more)

### Community 24 - "router.dart"
Cohesion: 0.05
Nodes (30): atLogin, authRedirect, build, buildRouter, dispose, refresh, settingsNav, SplashScreen (+22 more)

### Community 25 - "GeneratedPluginRegistrant.swift"
Cohesion: 0.05
Nodes (21): app_links, Cocoa, Flutter, FlutterMacOS, Foundation, AppDelegate, SceneDelegate, RunnerTests (+13 more)

### Community 26 - "prices_card.dart"
Cohesion: 0.05
Nodes (44): pricesServiceProvider, exportOptionsOf, b, _busy, chevron, _cream, createState, didUpdateWidget (+36 more)

### Community 27 - "export_rows.dart"
Cohesion: 0.04
Nodes (47): base, buildComparison, buildLedger, buildPurchases, bw, c, cells, changeUsd (+39 more)

### Community 28 - "invoice_image.dart"
Cohesion: 0.04
Nodes (40): _brandLine, buildBasketInvoiceSpec, buildInvoiceSpec, buildStatementSpec, cid, debts, deliver, delivery (+32 more)

### Community 29 - "ConsumerState"
Cohesion: 0.09
Nodes (41): _AccountSheetState, clockProvider, currentUserProvider, developerEmailsProvider, freeVersionServiceProvider, refresh, stockRepoProvider, supportChatProvider (+33 more)

### Community 30 - "free_explainer.dart"
Cohesion: 0.04
Nodes (44): _apps, _AppScreen, at, badge, _bar, build, _c, caption (+36 more)

### Community 31 - "write_lock.dart"
Cohesion: 0.05
Nodes (40): activeGraceUntil, _change, clock, clockMessageAr, clockSkew, code, currentBuild, devAccess (+32 more)

### Community 32 - "StatelessWidget"
Cohesion: 0.05
Nodes (43): _PieceRow, _SettleBox, AppInput, Badge2, CardTitle, ErrText, Field, GCard (+35 more)

### Community 33 - "doc_image.dart"
Cohesion: 0.05
Nodes (39): align, bd, bg, _C, card, cardTop, dark, decodeLogo (+31 more)

### Community 34 - "numbersMaskedProvider"
Cohesion: 0.09
Nodes (38): currentRoleProvider, numbersMaskedProvider, build, CustomerDetailScreen, build, CustomerPickerField, _PickerSheetState, customerBalancesProvider (+30 more)

### Community 35 - "feature_store.dart"
Cohesion: 0.05
Nodes (38): apply, autoPrices, customOrders, defaultOpen, effective, Features, FeatureStore, _fetchedAt (+30 more)

### Community 36 - "write_lock_ui_test.dart"
Cohesion: 0.05
Nodes (29): _chips, compact, height, _openFreeVersion, main, t0, authenticate, available (+21 more)

### Community 37 - "app_updater.dart"
Cohesion: 0.06
Nodes (37): canInstallPackages, _channel, clean, download, downloadDir, DownloadProgress, exitApp, file (+29 more)

### Community 38 - "update_service.dart"
Cohesion: 0.05
Nodes (39): build, buildOf, check, client, comingSoon, currentVersion, downloadPageUrl, downloadUrl (+31 more)

### Community 39 - "settings.dart"
Cohesion: 0.06
Nodes (34): autoRefresh, code, convSide, copyWith, currencyRate, defaultRate, DisplayCurrencyX, expenseCategories (+26 more)

### Community 40 - "live_prices_service.dart"
Cohesion: 0.05
Nodes (37): PriceSnapshotsRepository, PricesService, SettingsRepository, FakePricesService, _FakeSettings, _FakeSnapshots, PricesState, c (+29 more)

### Community 41 - "orders_view.dart"
Cohesion: 0.05
Nodes (35): OrderKind, ShopOrder, ordersRepoProvider, _advance, _busy, createState, _delete, _deposit (+27 more)

### Community 42 - "sales_providers.dart"
Cohesion: 0.06
Nodes (37): TodayNotifier, BuyMonthNotifier, ReportMonth, allSalesProvider, build, clear, close, create (+29 more)

### Community 43 - "sale.dart"
Cohesion: 0.05
Nodes (34): calc_, copyWith, counts, create, createdAt, createdBy, createdByEmail, customerId (+26 more)

### Community 44 - "display_currency.dart"
Cohesion: 0.05
Nodes (31): amt, c, cashLine, child, createState, cur, DispCur, DisplayCurrencyScope (+23 more)

### Community 45 - "purchases_view.dart"
Cohesion: 0.05
Nodes (32): ScrapDiscount, _auto, c, _CompareSummary, createState, ctx, _customerId, _date (+24 more)

### Community 46 - "debt_forms.dart"
Cohesion: 0.06
Nodes (33): a, _amount, _amounts, build, _busy, createState, customer, _date (+25 more)

### Community 47 - "admin_screen.dart"
Cohesion: 0.06
Nodes (31): LicenseType, adminRepoProvider, _save, adminRun, AdminScreen, _busy, createState, dispose (+23 more)

### Community 48 - "backup_files.dart"
Cohesion: 0.06
Nodes (32): a, add, backupStamp, BackupZip, base, blank, body, book (+24 more)

### Community 49 - "admin_backend.dart"
Cohesion: 0.06
Nodes (32): LicenseState, approveUser, authEvents, clock, confirmEmail, current, db, _hub (+24 more)

### Community 50 - "format.dart"
Cohesion: 0.06
Nodes (35): b, body, d, digits, exp, _expand, f2, f4 (+27 more)

### Community 51 - "steps"
Cohesion: 0.08
Nodes (34): job, pool, steps, job, pool, steps, job, pool (+26 more)

### Community 52 - "common.dart"
Cohesion: 0.06
Nodes (33): AppClock, AppClockX, b, code, contains, DateRange, day, dtOrNull (+25 more)

### Community 53 - "updater_providers.dart"
Cohesion: 0.06
Nodes (30): UpdatePlatform, UpdateInfo, AppUpdater, build, formatMb, grace, install, _installing (+22 more)

### Community 54 - "preview_test.dart"
Cohesion: 0.06
Nodes (33): authenticate, available, base, canInstallPackages, _desktop, download, downloadDir, exitApp (+25 more)

### Community 55 - "sales_view.dart"
Cohesion: 0.06
Nodes (21): activeIcon, allTabs, AppTab, branch, label, settingsBranch, settingsNav, shell (+13 more)

### Community 56 - "models/prices.dart"
Cohesion: 0.06
Nodes (30): convSide, copyWith, fallbackNotice, formatChanged, formatChangedMessage, fromJson, fromKey, fromRow (+22 more)

### Community 57 - "seasonal_theme_test.dart"
Cohesion: 0.06
Nodes (22): createState, didChangeAppLifecycleState, dispose, GoldShopApp, initState, _midnight, _recheck, _refreshToday (+14 more)

### Community 58 - "prices_page.dart"
Cohesion: 0.06
Nodes (32): DisplayCurrency, PricesSourcePref, _c, createState, _ctl, current, d, dispose (+24 more)

### Community 59 - "updater_test.dart"
Cohesion: 0.06
Nodes (26): main, _apk, authenticate, available, bytes, c, calls, canInstall (+18 more)

### Community 60 - "numbers.dart"
Cohesion: 0.06
Nodes (26): align, build, child, children, color, gap, grams, label (+18 more)

### Community 61 - "deploy-functions.yml"
Cohesion: 0.07
Nodes (29): concurrency, cancel-in-progress, group, env, runs-on, steps, timeout-minutes, ALL_SECRETS (+21 more)

### Community 62 - "settings_screen.dart"
Cohesion: 0.07
Nodes (18): badge, chevron, createState, _EyeToggle, _Group, _GroupTile, icon, id (+10 more)

### Community 63 - "owner_signup_requests_test.dart"
Cohesion: 0.08
Nodes (23): DataException, AuthException, UpdateDownloadException, RoleSelect, main, _answer, b, main (+15 more)

### Community 64 - "snow_overlay.dart"
Cohesion: 0.07
Nodes (25): build, child, createState, didChangeAppLifecycleState, dispose, enabled, _Flake, flakeCount (+17 more)

### Community 65 - "seasonal_theme_store.dart"
Cohesion: 0.07
Nodes (24): active, current, enabled, hashCode, _hub, _key, load, operator (+16 more)

### Community 66 - "app_lock.dart"
Cohesion: 0.07
Nodes (24): _auth, authenticate, _available, _bio, BiometricKind, _busy, checkPin, _config (+16 more)

### Community 67 - "backup_data.dart"
Cohesion: 0.07
Nodes (28): BackupData, BackupTable, balances, byDate, closes, collectBackup, columns, cust (+20 more)

### Community 68 - "drafts_preview_test.dart"
Cohesion: 0.08
Nodes (17): main, main, main, f, families, icons, _loadFonts, main (+9 more)

### Community 69 - "admin_members.dart"
Cohesion: 0.08
Nodes (26): AdminMember, PendingUser, ShopLicense, _act, _addMember, _AddMemberSheet, _AddMemberSheetState, _approve (+18 more)

### Community 70 - "activity_page.dart"
Cohesion: 0.08
Nodes (20): ActivityEntry, _actions, ActivityPage, _chips, createState, entry, first, _LogLine (+12 more)

### Community 71 - "sync_queue.dart"
Cohesion: 0.08
Nodes (26): attempts, data, dir, enqueue, error, _f, FileStore, flush (+18 more)

### Community 72 - "fake_tools.dart"
Cohesion: 0.07
Nodes (26): OrdersRepository, ScrapRepository, WorkshopRepository, FakeBackend, add, addMove, b, _canSee (+18 more)

### Community 73 - "login_screen.dart"
Cohesion: 0.07
Nodes (24): _busy, _code, createState, dispose, _email, _emailMode, _err, _error (+16 more)

### Community 74 - "words.dart"
Cohesion: 0.07
Nodes (25): _below1000, c, dayNameAr, daysAr, gi, h, _hunds, i (+17 more)

### Community 75 - "xlsx_report.dart"
Cohesion: 0.07
Nodes (24): all, blank, book, buildLedgerXlsx, _cell, cm, d2, _fill (+16 more)

### Community 76 - "payments.dart"
Cohesion: 0.07
Nodes (25): amount, approx, b, code, fromCode, fromJson, fromKey, isChange (+17 more)

### Community 77 - "exchange_logic.dart"
Cohesion: 0.07
Nodes (24): buildExchange, d, difference, direct, ex, excess, excessGrams, excessPerGram (+16 more)

### Community 78 - "sale_drafts.dart"
Cohesion: 0.07
Nodes (23): alive, customerId, date, dateAuto, eurText, feeText, feeUsd, hasContent (+15 more)

### Community 79 - "whats_new_sheet.dart"
Cohesion: 0.09
Nodes (20): whatsNewProvider, build, createState, _ctl, dispose, _ended, _exists, _failed (+12 more)

### Community 80 - "sp_today.dart"
Cohesion: 0.08
Nodes (21): byKarat, _card, _comment, detail, fetch, _card, _faq, _noise (+13 more)

### Community 81 - "ConsumerWidget"
Cohesion: 0.09
Nodes (22): AccountChip, _busy, child, createState, expand, FreeBadge, freeExpiryProvider, _HeaderChip (+14 more)

### Community 82 - "storage.dart"
Cohesion: 0.08
Nodes (24): FakeStorageService, critPct, dataBytes, dbBytes, fromJson, level, limitBytes, logsBytes (+16 more)

### Community 83 - "cash_logic.dart"
Cohesion: 0.08
Nodes (25): _allBuckets, alwaysShown, bucketKeyOf, cashBuckets, cashDiff, closeDifferences, currency, diffText (+17 more)

### Community 84 - "zakat_logic.dart"
Cohesion: 0.08
Nodes (25): approx, code, computeZakat, due, missingForNisab, name, nisab, p (+17 more)

### Community 85 - "bool get"
Cohesion: 0.08
Nodes (20): FreeVersionService, FakeFreeVersionService, _ch, expiry, _hasProfile, isIos, kRenewShortcutName, platformFreeVersion (+12 more)

### Community 86 - "showcase.dart"
Cohesion: 0.08
Nodes (10): active, email, isShowcase, matches, password, _seedDay, Showcase, start (+2 more)

### Community 87 - "steps"
Cohesion: 0.08
Nodes (24): runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, jobs, check (+16 more)

### Community 88 - "expenses_page.dart"
Cohesion: 0.08
Nodes (23): Expense, expensesRepoProvider, _add, _amount, _cat, _categories, createState, _date (+15 more)

### Community 89 - "calc.dart"
Cohesion: 0.08
Nodes (22): base, calc_, count, f, fee, feeGrams, finite, grossGrams (+14 more)

### Community 90 - "account_sheets.dart"
Cohesion: 0.09
Nodes (24): AccountCard, _authErr, build, _busy, controller, createState, ctx, dispose (+16 more)

### Community 91 - "locked_tool.dart"
Cohesion: 0.08
Nodes (23): about, build, child, createState, _down, icon, LockBadge, locked (+15 more)

### Community 92 - "customer_detail_screen.dart"
Cohesion: 0.09
Nodes (11): Debt, customerId, debt, onEdit, onInvoice, sale, _SaleTile, _share (+3 more)

### Community 93 - "package:material_ui/material_ui.dart"
Cohesion: 0.09
Nodes (10): showShamCashQr, labelHeight, main, mixes, monthTop, p, main, main (+2 more)

### Community 94 - "telegram_fx.dart"
Cohesion: 0.09
Nodes (21): FxRate, buy, FxFormatError, FxMissing, FxOk, FxParse, fxPostTitle, hashCode (+13 more)

### Community 95 - "pill_button.dart"
Cohesion: 0.08
Nodes (23): build, busy, createState, didChangeDependencies, didUpdateWidget, dispose, expand, fontSize (+15 more)

### Community 96 - "customer_records.dart"
Cohesion: 0.08
Nodes (23): Sale, again, build, _busy, confirmDeleteCustomer, createState, _date, dispose (+15 more)

### Community 97 - "report_stats.dart"
Cohesion: 0.08
Nodes (23): byI, byK, compare, d, expenses, grossProfit, ItemRank, items (+15 more)

### Community 98 - "core/config/shop_config.dart"
Cohesion: 0.09
Nodes (17): colors, copyWith, customerNo, fromJson, googleEnabled, hasBackend, hasHub, _hex (+9 more)

### Community 99 - "win32_window.cpp"
Cohesion: 0.11
Nodes (8): Win32Window::Destroy(), Win32Window::Show(), EnableNonClientDpiScaling, Scale(), Win32Window::Win32Window(), WindowClassRegistrar, class_registered_, instance_

### Community 100 - "password_field.dart"
Cohesion: 0.09
Nodes (16): autofillHints, build, controller, createState, decoration, fieldKey, focusNode, hideLabel (+8 more)

### Community 101 - "whats_new_store.dart"
Cohesion: 0.09
Nodes (21): apply, build, _hub, items, _key, load, markSeen, _save (+13 more)

### Community 102 - "index.ts"
Cohesion: 0.16
Nodes (20): CORS, cronSecret(), fetchFx(), get(), jumped(), memo, near(), page() (+12 more)

### Community 103 - "customer_picker.dart"
Cohesion: 0.10
Nodes (19): accent, _AddNew, _Chosen, createState, digits, dispose, id, matchCustomers (+11 more)

### Community 104 - "update_sheet.dart"
Cohesion: 0.12
Nodes (18): appUpdaterProvider, knownUpdateProvider, updateBadgeProvider, autoInstall, build, child, createState, didChangeAppLifecycleState (+10 more)

### Community 105 - "purchases.dart"
Cohesion: 0.09
Nodes (20): avg, boughtV, boughtW, date, diff, extra, m, MonthSale (+12 more)

### Community 106 - "exchange_view.dart"
Cohesion: 0.09
Nodes (20): _autoPrice, _busy, _calc, _changed, createState, _customerId, _date, dispose (+12 more)

### Community 107 - "snow_cap.dart"
Cohesion: 0.09
Nodes (18): on, seasonalRefreshEvery, watch, build, buildPath, child, fillColor, _forSize (+10 more)

### Community 108 - "gold_logo.dart"
Cohesion: 0.09
Nodes (21): _angle, animate, aspect, _bandProgress, _bandShader, _bandVisible, _baseShader, build (+13 more)

### Community 109 - "license_gate.dart"
Cohesion: 0.09
Nodes (21): LicenseCheck, LicenseInfo, check, checking, child, createState, d, date (+13 more)

### Community 110 - "admin_password.dart"
Cohesion: 0.10
Nodes (20): AdminAccountMenu, build, _busy, _confirm, confirmed, createState, dispose, email (+12 more)

### Community 111 - "sales_screen.dart"
Cohesion: 0.09
Nodes (12): _BarDelegate, _buyFormKey, createState, _desktop, dispose, maxExtent, minExtent, _saleFormKey (+4 more)

### Community 112 - "lock_store.dart"
Cohesion: 0.10
Nodes (20): any, biometric, _cfg, copyWith, _defaultFile, face, FileLockStore, finger (+12 more)

### Community 113 - "src/prices.dart"
Cohesion: 0.09
Nodes (21): buy, byKarat, fromJson, GoldPrices, hashCode, KaratPrice, karats, operator (+13 more)

### Community 114 - "dependencies"
Cohesion: 0.09
Nodes (22): dependencies, cupertino_icons, drift, drift_flutter, excel, flutter_riverpod, go_router, http (+14 more)

### Community 115 - "admin_presence.dart"
Cohesion: 0.10
Nodes (19): PresenceEntry, ago, b, createState, d, didChangeAppLifecycleState, dispose, e (+11 more)

### Community 116 - "lock_gate.dart"
Cohesion: 0.10
Nodes (18): AppLockGate, _bio, build, _c, child, controller, _Cover, createState (+10 more)

### Community 117 - "export_service.dart"
Cohesion: 0.10
Nodes (13): c, cu, customers, e, emit, expenses, message, ok (+5 more)

### Community 118 - "settings_providers.dart"
Cohesion: 0.11
Nodes (18): cashClosesRepoProvider, UpdateChecker, build, CashClosePage, _CashClosePageState, _save, allPurchasesProvider, allSalesProvider (+10 more)

### Community 119 - "free_logic.dart"
Cohesion: 0.10
Nodes (16): enable, permission, d, days, expired, fraction, FreeLeft, freePeriod (+8 more)

### Community 120 - "number_mask.dart"
Cohesion: 0.10
Nodes (19): build, child, createState, dispose, HiddenDataCard, hiddenDataText, listsHidden, m (+11 more)

### Community 121 - "with"
Cohesion: 0.17
Nodes (21): steps, GH_TOKEN, SITE_TOKEN, T, steps, steps, env, id (+13 more)

### Community 122 - "desktop_panel.dart"
Cohesion: 0.11
Nodes (13): BottomNav, build, _icon, index, locked, onTap, tabs, build (+5 more)

### Community 123 - "static const"
Cohesion: 0.10
Nodes (16): admin, customers, login, main, reports, Routes, settings, splash (+8 more)

### Community 124 - "privacy_mode_test.dart"
Cohesion: 0.10
Nodes (18): _asDeveloper, authenticate, available, _count, _devMember, _leaks, main, _num (+10 more)

### Community 125 - "parsers.ts"
Cohesion: 0.11
Nodes (20): Fx, FX_CARD, FX_FAQ, FxParse, Gold, KaratPrice, KARATS, normDigits() (+12 more)

### Community 126 - "String"
Cohesion: 0.10
Nodes (16): Extension on String, after, all, fetchAllRows, pageSize, biometricLabel, _buf, build (+8 more)

### Community 127 - "main.dart"
Cohesion: 0.10
Nodes (7): build, ConfigErrorApp, info, main, overrides, shop, ShowcaseHost

### Community 128 - "update_manifests.py"
Cohesion: 0.15
Nodes (7): _as_bool(), file_required(), parse_override(), find(), load(), pubspec_build(), save()

### Community 129 - "ConsumerStatefulWidget"
Cohesion: 0.10
Nodes (19): _AccountSheet, workshopRepoProvider, _DebtForm, _DebtFormState, SiteWarnBanner, _SiteWarnBannerState, SaleFormCard, EmployeesPage (+11 more)

### Community 130 - "FlutterWindow"
Cohesion: 0.11
Nodes (6): FlutterWindow::OnDestroy(), FlutterWindow, flutter_controller_, FlutterWindow::FlutterWindow(), project_, Win32Window::OnDestroy()

### Community 131 - "stock_page.dart"
Cohesion: 0.11
Nodes (18): canEdit, _commit, confirmSave, createState, _ctl, dispose, _draft, _fmt (+10 more)

### Community 132 - "workshop_screen.dart"
Cohesion: 0.11
Nodes (16): build, createState, _examples, last, _locked, _lockedTap, _MoveLook, name (+8 more)

### Community 133 - "required"
Cohesion: 0.10
Nodes (20): default, description, type, android_preview, required, shop, on, push (+12 more)

### Community 134 - "seasonal_theme.dart"
Cohesion: 0.11
Nodes (16): ShopTokensX, buildShopTheme, copyWith, id, lerp, nameAr, palette, parse (+8 more)

### Community 135 - "adaptive.dart"
Cohesion: 0.11
Nodes (15): barrierDismissible, build, closeButton, closeInset, createState, cursor, desktopBreakpoint, desktopDialogWidth (+7 more)

### Community 136 - "derive_android_key.py"
Cohesion: 0.18
Nodes (5): derive(), Drbg, is_probable_prime(), main(), prime()

### Community 137 - "displayCurrencyProvider"
Cohesion: 0.15
Nodes (19): AppShell, build, build, displayCurrencyProvider, _DisplayCurrencyScopeState, isShowcaseProvider, build, liraModeProvider (+11 more)

### Community 138 - "State"
Cohesion: 0.17
Nodes (16): SlidingBranchContainer, _SlidingBranchContainerState, GoldLogo, _GoldLogoState, RoundIconButton, _RoundIconButtonState, _MonthPicker, _MonthPickerState (+8 more)

### Community 139 - "privacy_lists_test.dart"
Cohesion: 0.11
Nodes (17): _asDeveloper, authenticate, available, _demoNames, _devMember, _hidden, main, _nameLeaks (+9 more)

### Community 140 - "admin_events.dart"
Cohesion: 0.12
Nodes (14): AuthEvent, AuthEventsSection, _AuthEventsSectionState, build, createState, _days, dispose, e (+6 more)

### Community 141 - "storage_page.dart"
Cohesion: 0.12
Nodes (13): storageServiceProvider, _backup, _busy, createState, _keepDays, _keepLabel, _offerBackup, _prune (+5 more)

### Community 142 - "file_delivery.dart"
Cohesion: 0.12
Nodes (14): base, cancelled, deliver, DeliveryResult, FileDelivery, fileDeliveryProvider, _isDesktop, message (+6 more)

### Community 143 - "DateTime"
Cohesion: 0.11
Nodes (14): advance, c, l, load, main, now, s, t (+6 more)

### Community 144 - "liberation_ribbon.dart"
Cohesion: 0.11
Nodes (15): build, _center, child, _edge, LiberationRibbon, _n, _normal, _p0 (+7 more)

### Community 145 - "customer_form.dart"
Cohesion: 0.12
Nodes (16): Customer, customersRepoProvider, build, createState, customer, _CustomerForm, _CustomerFormState, dispose (+8 more)

### Community 146 - "export_models.dart"
Cohesion: 0.11
Nodes (17): c, compareSales, customerNameOf, customerNames, defaultRate, empty, expenses, itemLabel (+9 more)

### Community 147 - "month_chart.dart"
Cohesion: 0.11
Nodes (17): build, c, chartValue, geometry, masked, MonthChart, monthRow, negBottom (+9 more)

### Community 148 - "saudi_pay_preview_test.dart"
Cohesion: 0.11
Nodes (17): PayLineRow, f, families, icons, input, _loadFonts, main, openForm (+9 more)

### Community 149 - "zakat_preview_test.dart"
Cohesion: 0.11
Nodes (16): authenticate, available, f, families, icons, _loadFonts, main, out (+8 more)

### Community 150 - "free_version_page.dart"
Cohesion: 0.12
Nodes (14): _bar, c, createState, dispose, _done, _error, FreeVersionPage, initState (+6 more)

### Community 151 - "android"
Cohesion: 0.12
Nodes (17): if, needs, permissions, runs-on, timeout-minutes, jobs, android, prepare (+9 more)

### Community 152 - "workshop_rates_preview_test.dart"
Cohesion: 0.12
Nodes (16): authenticate, available, f, families, icons, _loadFonts, main, out (+8 more)

### Community 153 - "web_lock_web.dart"
Cohesion: 0.13
Nodes (12): authenticate, available, WebPasskeyBiometric, authenticate, available, _g, loadConfig, loadPinHash (+4 more)

### Community 154 - "day_picker_test.dart"
Cohesion: 0.12
Nodes (11): _RibbonPainter, SnowCapPainter, SnowPainter, _StarPainter, _GPainter, MonthChartPainter, SalesRingPainter, _host (+3 more)

### Community 155 - "dart:async"
Cohesion: 0.12
Nodes (11): ChangeHub, _changes, dispose, notify, child, createState, didChangeAppLifecycleState, dispose (+3 more)

### Community 156 - "cash_close_page.dart"
Cohesion: 0.13
Nodes (13): CashBucket, bucket, _BucketRow, _BucketRowState, _ck, controller, createState, _ctl (+5 more)

### Community 157 - "env"
Cohesion: 0.20
Nodes (16): env, ANDROID_KEY_ALIAS, ANDROID_KEY_PASSWORD, ANDROID_KEY_SEED, ANDROID_KEYSTORE_BASE64, ANDROID_KEYSTORE_PASSWORD, BUILD, REQUIRED (+8 more)

### Community 158 - "required"
Cohesion: 0.12
Nodes (16): default, description, type, android_preview, required, shop, on, workflow_dispatch (+8 more)

### Community 159 - "core/theme/app_theme.dart"
Cohesion: 0.12
Nodes (13): AppFonts, base, body, buildTheme, c, copyWith, heading, lerp (+5 more)

### Community 160 - "export_card.dart"
Cohesion: 0.13
Nodes (15): ExportKind, ExportOutcome, build, _busy, createState, didUpdateWidget, ExportCard, _ExportCardState (+7 more)

### Community 161 - "web_token_web.dart"
Cohesion: 0.16
Nodes (12): _autoAsk, _permission, _supported, _token, webPushAutoAsk, webPushPermission, webPushSupported, webPushToken (+4 more)

### Community 162 - "reports_screen.dart"
Cohesion: 0.13
Nodes (6): _Card, child, cur, data, desktop, title

### Community 163 - "utils.cpp"
Cohesion: 0.18
Nodes (4): wWinMain(), CreateAndAttachConsole(), GetCommandLineArguments(), Utf8FromUtf16()

### Community 164 - "workshop_page.dart"
Cohesion: 0.14
Nodes (10): StatementLine, backLabel, child, createState, _form, line, onDelete, _StatementTile (+2 more)

### Community 165 - "return"
Cohesion: 0.14
Nodes (12): d, digits, filterCustomers, invoiceText, null, open, owed, q (+4 more)

### Community 166 - "sale_card.dart"
Cohesion: 0.14
Nodes (12): date, DayRow, expanded, _ltr, ltrSpan, name, ok, onDelete (+4 more)

### Community 168 - "Win32Window"
Cohesion: 0.18
Nodes (7): FlutterWindow::OnCreate(), Win32Window::GetClientArea(), Win32Window::OnCreate(), Win32Window, child_content_, quit_on_close_, window_handle_

### Community 169 - "manifest.json"
Cohesion: 0.14
Nodes (13): background_color, dir, display, icons, id, lang, name, orientation (+5 more)

### Community 170 - "Widget"
Cohesion: 0.19
Nodes (7): build, createState, DesktopFormDialogHost, _DesktopFormDialogHostState, _open, provider, _show

### Community 171 - "tab_transitions.dart"
Cohesion: 0.15
Nodes (10): _anim, build, children, createState, currentIndex, didUpdateWidget, dispose, _enterSide (+2 more)

### Community 172 - "purchases_providers.dart"
Cohesion: 0.17
Nodes (12): Purchase, ScrapPurchase, allPurchasesProvider, build, close, editing, editScrap, open (+4 more)

### Community 173 - "support_chat_page.dart"
Cohesion: 0.15
Nodes (10): _Bubble, build, _busy, createState, dispose, _error, initState, m (+2 more)

### Community 174 - "package:gold_core/gold_core.dart"
Cohesion: 0.19
Nodes (9): GoldFormatError, GoldOk, GoldParse, main, pdfSales, base, _fixture, main (+1 more)

### Community 175 - "@immutable"
Cohesion: 0.18
Nodes (9): ShopColors, ShopConfig, ShopTokens, SeasonalDecor, StorageStatus, ExportData, ExportOptions, LockConfig (+1 more)

### Community 176 - "export_assets.dart"
Cohesion: 0.17
Nodes (8): bold, ExportAssets, FontAssets, load, logo, medium, naskh, regular

### Community 177 - "sha256.dart"
Cohesion: 0.17
Nodes (10): bitLen, data, h, _k, map, msg, padded, _rotr (+2 more)

### Community 178 - "zakat_page.dart"
Cohesion: 0.17
Nodes (10): ZakatCurrency, createState, _ctls, _cur, dispose, _nisab, _side, _since (+2 more)

### Community 179 - "double get"
Cohesion: 0.17
Nodes (10): _cg, current, karat, opening, out, pin, purchased, sold (+2 more)

### Community 180 - "pages.yml"
Cohesion: 0.17
Nodes (11): concurrency, cancel-in-progress, group, name, on, push, workflow_dispatch, permissions (+3 more)

### Community 181 - "support_chat.dart"
Cohesion: 0.17
Nodes (10): at, body, fromDeveloper, fromJson, id, readAt, send, supportMaxLength (+2 more)

### Community 182 - "admin_providers.dart"
Cohesion: 0.23
Nodes (11): AdminMembersSection, build, adminDate, adminDateTime, adminMembersProvider, adminPendingProvider, adminUnconfirmedProvider, chk (+3 more)

### Community 183 - "parse_num.dart"
Cohesion: 0.17
Nodes (11): _arDigits, b, _faDigits, normDigits, parse, parseNum, s, _sep (+3 more)

### Community 184 - "flutter_launcher_icons"
Cohesion: 0.17
Nodes (12): flutter_launcher_icons, adaptive_icon_background, adaptive_icon_foreground, adaptive_icon_foreground_inset, android, image_path, ios, remove_alpha_ios (+4 more)

### Community 185 - "parsers_test.mjs"
Cohesion: 0.17
Nodes (5): FX_POST_TITLE, karatOf(), okPair(), parsePma(), put()

### Community 186 - "check_live_auth.dart"
Cohesion: 0.17
Nodes (11): b1, c, email, key, main, r, res, s1 (+3 more)

### Community 187 - "VoidCallback"
Cohesion: 0.18
Nodes (5): build, CloseX, onPressed, withCloseX, main

### Community 188 - "zatca_qr.dart"
Cohesion: 0.18
Nodes (10): encode, name, out, saudiVat, showcase, tlv, vatNumber, vatOf (+2 more)

### Community 189 - "settings_logic_test.dart"
Cohesion: 0.20
Nodes (6): UpdateAvailable, UpdateResult, UpdateUnknown, UpToDate, main, sale

### Community 190 - "write_lock_test.dart"
Cohesion: 0.18
Nodes (10): advance, c, l, load, main, _newer, now, s (+2 more)

### Community 195 - "slide_transitions.dart"
Cohesion: 0.20
Nodes (6): kSlideCurve, kSlideDuration, kSlideParallax, slidePageTransitionsTheme, StartSideSlidePageTransitionsBuilder, transitionDuration

### Community 196 - "env"
Cohesion: 0.24
Nodes (10): env, BUILD, REQUIRED, SHOP, SUPABASE_ANON_KEY, SUPABASE_URL, TAG, VERSION (+2 more)

### Community 197 - "steps"
Cohesion: 0.27
Nodes (10): SITE_TOKEN, steps, steps, steps, env, id, if, name (+2 more)

### Community 198 - "core/config/env.dart"
Cohesion: 0.20
Nodes (9): appBuild, demo, Env, n, resolveAppBuild, shop, supabaseAnonKey, supabaseUrl (+1 more)

### Community 199 - "drafts_card.dart"
Cohesion: 0.20
Nodes (6): SaleDraft, _delete, draft, locked, onDelete, onOpened

### Community 200 - "dates.dart"
Cohesion: 0.20
Nodes (9): d, hmOf, monthLabel, p, parseYmd, _two, ymdOf, ymOf (+1 more)

### Community 201 - "storage_banner.dart"
Cohesion: 0.20
Nodes (8): build, child, createState, didChangeAppLifecycleState, dispose, initState, StorageBanner, _tick

### Community 202 - "gold_core/pubspec.yaml"
Cohesion: 0.20
Nodes (9): description, dev_dependencies, lints, test, environment, sdk, name, publish_to (+1 more)

### Community 204 - "home_export_slot.dart"
Cohesion: 0.25
Nodes (6): build, createState, _HomeExport, homeExportSlotBuilder, _HomeExportState, _open

### Community 206 - "steps"
Cohesion: 0.22
Nodes (9): runs-on, steps, SITE_TOKEN, jobs, deploy, env, name, run (+1 more)

### Community 207 - "make_app_icon.py"
Cohesion: 0.28
Nodes (3): compose(), emblem(), write_ico()

### Community 208 - "release-ios.yml"
Cohesion: 0.29
Nodes (6): gitauth(), publish_site.sh script, concurrency, cancel-in-progress, group, name

### Community 210 - "windows"
Cohesion: 0.25
Nodes (8): run, windows, shell, defaults, if, needs, runs-on, timeout-minutes

### Community 211 - "ios"
Cohesion: 0.25
Nodes (8): if, needs, runs-on, timeout-minutes, jobs, ios, prepare, runs-on

### Community 212 - "with"
Cohesion: 0.25
Nodes (8): with, cache, channel, if-no-files-found, name, path, ref, retention-days

### Community 214 - "dev_dependencies"
Cohesion: 0.25
Nodes (8): dev_dependencies, build_runner, drift_dev, flutter_launcher_icons, flutter_lints, flutter_test, test, sdk

### Community 215 - "flutter"
Cohesion: 0.25
Nodes (8): flutter, assets, fonts, uses-material-design, asset, family, fonts, weight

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

### Community 220 - "pubspec.yaml"
Cohesion: 0.29
Nodes (6): description, environment, sdk, name, publish_to, version

### Community 221 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 222 - "next_min_build"
Cohesion: 0.40
Nodes (3): _int(), next_min_build(), NextMinBuild

### Community 223 - "List"
Cohesion: 0.33
Nodes (5): dataBackendProvider, _submit, build, SaleDraftsNotifier, showWhatsNewSheet

### Community 225 - "web"
Cohesion: 0.40
Nodes (5): web, if, needs, runs-on, timeout-minutes

### Community 226 - "core/widgets/placeholder_view.dart"
Cohesion: 0.40
Nodes (4): build, note, PlaceholderView, title

### Community 227 - "web_token_io.dart"
Cohesion: 0.40
Nodes (4): webPushAutoAsk, webPushPermission, webPushSupported, webPushToken

### Community 228 - "js_num.dart"
Cohesion: 0.40
Nodes (4): f, jsFloorInt, jsIsFinite, jsRound

### Community 229 - "tags"
Cohesion: 0.50
Nodes (3): skip, tags, screenshots

### Community 231 - "push"
Cohesion: 0.50
Nodes (4): push, branches, paths, tags

### Community 232 - "UpdateDownloader"
Cohesion: 0.50
Nodes (4): HttpUpdateDownloader, UpdateDownloader, _FakeDownloader, _HeldDownloader

### Community 233 - "UpdatePlatformOps"
Cohesion: 0.50
Nodes (4): RealUpdatePlatformOps, UpdatePlatformOps, _FakeOps, _ShotOps

### Community 234 - "steps"
Cohesion: 0.50
Nodes (3): steps, displayName, pwsh

### Community 236 - "Point"
Cohesion: 0.50
Nodes (3): Point, x, y

### Community 237 - "Size"
Cohesion: 0.50
Nodes (3): Size, height, width

### Community 239 - "ActivityRepository"
Cohesion: 0.67
Nodes (3): ActivityRepository, _FakeActivity, _RemoteActivity

### Community 240 - "AdminRepository"
Cohesion: 0.67
Nodes (3): AdminRepository, FakeAdminRepository, SupabaseAdminRepository

### Community 241 - "InvitesRepository"
Cohesion: 0.67
Nodes (3): InvitesRepository, FakeInvitesRepository, SupabaseInvitesRepository

### Community 242 - "LicenseService"
Cohesion: 0.67
Nodes (3): LicenseService, FakeLicenseService, SupabaseLicenseService

### Community 243 - "SupportAccessService"
Cohesion: 0.67
Nodes (3): SupportAccessService, FakeSupportAccess, SupabaseSupportAccess

### Community 244 - "SyncService"
Cohesion: 0.67
Nodes (3): SyncService, FakeSyncService, SyncEngine

### Community 245 - "PushService"
Cohesion: 0.67
Nodes (3): FakePush, PushService, SupabasePush

### Community 246 - "SupportChatService"
Cohesion: 0.67
Nodes (3): FakeSupportChat, SupabaseSupportChat, SupportChatService

## Knowledge Gaps
- **3843 isolated node(s):** `accounts`, `activity`, `activityT`, `add`, `addDebt` (+3838 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 4533 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **28 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LiraMode` connect `export_models.dart` to `ui.dart`, `sales_providers.dart`, `format.dart`, `prices_card.dart`, `numbers.dart`?**
  _High betweenness centrality (0.023) - this node is a cross-community bridge._
- **What connects `accounts`, `activity`, `activityT` to the rest of the system?**
  _3843 weakly-connected nodes found - possible missing edges._
- **Should `fake_backend.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.01217750257997936 - nodes in this community are weakly interconnected._
- **Why does `jobs` connect `android` to `release.yml`, `web`, `windows`?**
  _High betweenness centrality (0.014) - this node is a cross-community bridge._
- **Should `contracts.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.018518518518518517 - nodes in this community are weakly interconnected._
- **Why does `on` connect `required` to `release.yml`?**
  _High betweenness centrality (0.012) - this node is a cross-community bridge._
- **Should `admin.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.02040816326530612 - nodes in this community are weakly interconnected._