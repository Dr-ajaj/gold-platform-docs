# Graph Report - gold-shop-app  (2026-12-14)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 5004 nodes · 7461 edges · 229 communities (203 shown, 26 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 20 edges (avg confidence: 0.8)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- fake_backend.dart
- admin.dart
- contracts.dart
- supabase_backend.dart
- ui.dart
- records.dart
- session.dart
- kit.dart
- fake_admin.dart
- sale_form_logic.dart
- data/providers.dart
- package:gold_shop_app/data/data.dart
- pdf_report.dart
- day_picker_dialog.dart
- GeneratedPluginRegistrant.swift
- free_explainer.dart
- write_lock.dart
- license_gate.dart
- StatelessWidget
- export_rows.dart
- update_service.dart
- ConsumerWidget
- exchange_view.dart
- sale_form.dart
- employees_page.dart
- doc_image.dart
- privacy_lists_test.dart
- sales_providers.dart
- index.ts
- dart:io
- List
- sale.dart
- admin_screen.dart
- prices_card.dart
- package:flutter_riverpod/flutter_riverpod.dart
- ConsumerState
- customer_detail_screen.dart
- backup_files.dart
- format.dart
- admin_backend.dart
- login_screen.dart
- preview_test.dart
- invoice_image.dart
- app_updater.dart
- invoice_image_test.dart
- models/prices.dart
- common.dart
- live_prices_service.dart
- debt_forms.dart
- expenses_page.dart
- package:gold_shop_app/core/providers.dart
- purchases_view.dart
- app_lock.dart
- numbers.dart
- deploy-functions.yml
- updater_test.dart
- package:material_ui/material_ui.dart
- header_chips.dart
- updater_providers.dart
- settings_screen.dart
- backup_data.dart
- numbersMaskedProvider
- sync_queue.dart
- access_flow_test.dart
- xlsx_report.dart
- snow_overlay.dart
- exchange_logic.dart
- Win32Window
- settings.dart
- steps
- admin_presence.dart
- cash_close_page.dart
- telegram_fx.dart
- pill_button.dart
- account_sheets.dart
- calc.dart
- shopConfigProvider
- words.dart
- gold_logo.dart
- customer_records.dart
- report_stats.dart
- sales_screen.dart
- customer_picker.dart
- core/config/shop_config.dart
- privacy_mode_test.dart
- payments.dart
- storage.dart
- cash_logic.dart
- purchases.dart
- free_version.dart
- export_service.dart
- update_sheet.dart
- State
- update_manifests.py
- FlutterWindow
- export_card.dart
- free_version_page.dart
- win32_window.cpp
- number_mask.dart
- password_field.dart
- required
- export_models.dart
- prices_page.dart
- admin_password.dart
- lock_store.dart
- package:gold_core/gold_core.dart
- src/prices.dart
- dependencies
- main.dart
- lock_gate.dart
- storage_page.dart
- seasonal_theme.dart
- reports_screen.dart
- derive_android_key.py
- file_delivery.dart
- seasonal_theme_store.dart
- admin_events.dart
- activity_page.dart
- stock_page.dart
- env
- liberation_ribbon.dart
- snow_cap.dart
- support_chat_page.dart
- month_chart.dart
- force_update_gate.dart
- sp_today.dart
- free_logic.dart
- _SettingsScreenState
- write_lock_ui_test.dart
- customer_form.dart
- required
- static const
- core/theme/app_theme.dart
- customer_picker_test.dart
- settings_providers.dart
- security_page.dart
- tab_transitions.dart
- utils.cpp
- adaptive.dart
- return
- dev_access_lock_test.dart
- manifest.json
- android
- VoidCallback
- storage_banner.dart
- Widget
- String
- sha256.dart
- double get
- pages.yml
- release.yml
- with
- pricesServiceProvider
- support_chat.dart
- admin_providers.dart
- parse_num.dart
- sp_today_fx.dart
- flutter_launcher_icons
- check_live_auth.dart
- bool get
- steps
- @immutable
- generated_plugin_registrant.cc
- release_required
- slide_transitions.dart
- env
- steps
- purchases_providers.dart
- gold_core/pubspec.yaml
- _save
- home_export_slot.dart
- UpdateManifests
- steps
- core/config/env.dart
- make_app_icon.py
- day_picker_test.dart
- CustomPainter
- release-ios.yml
- test_release_policy.py
- windows
- ios
- with
- UpdateFlow
- settings_logic_test.dart
- dev_dependencies
- flutter
- WindowClassRegistrar
- dart:async
- publish_ios
- outputs
- outputs
- customersRepoProvider
- pubspec.yaml
- analysis_options.yaml
- next_min_build
- pdf_xlsx_test.dart
- js_num.dart
- tags
- push
- AuthService
- UpdateDownloader
- UpdatePlatformOps
- ActivityRepository
- AdminRepository
- FreeVersionService
- InvitesRepository
- LicenseService
- SupportAccessService
- StorageService
- SupportChatService
- CustomersRepository
- SalesRepository
- Role
- _RefreshButtonState
- _DashedBorder
- flutter
- flutter_localizations
- gold_core
- run.sh

## God Nodes (most connected - your core abstractions)
1. `todayProvider` - 35 edges
2. `shopConfigProvider` - 30 edges
3. `Win32Window` - 27 edges
4. `clockProvider` - 26 edges
5. `_SettingsScreenState` - 24 edges
6. `dependencies` - 23 edges
7. `pricesStateProvider` - 23 edges
8. `numbersMaskedProvider` - 22 edges
9. `build` - 20 edges
10. `currentRoleProvider` - 20 edges

## Surprising Connections (you probably didn't know these)
- `_Clock` --implements--> `AppClock`  [EXTRACTED]
  test/data/write_lock_test.dart → lib/data/models/common.dart
- `_Clock` --implements--> `AppClock`  [EXTRACTED]
  test/data/dev_access_lock_test.dart → lib/data/models/common.dart
- `main` --references--> `shopConfigProvider`  [EXTRACTED]
  test/features/storage/storage_test.dart → lib/core/providers.dart
- `pump` --references--> `shopConfigProvider`  [EXTRACTED]
  test/features/storage/storage_test.dart → lib/core/providers.dart
- `_Recorder` --implements--> `FileDelivery`  [EXTRACTED]
  test/features/export/invoice_image_test.dart → lib/features/export/file_delivery.dart

## Import Cycles
- None detected.

## Communities (229 total, 26 thin omitted)

### Community 0 - "fake_backend.dart"
Cohesion: 0.01
Nodes (138): CashClosesRepository, MembersRepository, PriceSnapshotsRepository, PurchasesRepository, accounts, activity, activityT, add (+130 more)

### Community 1 - "admin.dart"
Cohesion: 0.02
Nodes (93): AccessStatus, active, activeTheme, addedByEmail, appVersion, at, AuthEventFilter, AuthOutcome (+85 more)

### Community 2 - "contracts.dart"
Cohesion: 0.02
Nodes (83): add, addDebt, addDebtPayment, adminMinPasswordLength, approve, approveUser, authEvents, canAddSales (+75 more)

### Community 3 - "supabase_backend.dart"
Cohesion: 0.02
Nodes (79): appBuild, approve, appVersion, auth, b, changeEmail, changePassword, checkHub (+71 more)

### Community 4 - "ui.dart"
Cohesion: 0.02
Nodes (74): align, amount, askConfirm, b, below, bold, BtnKind, build (+66 more)

### Community 5 - "records.dart"
Cohesion: 0.03
Nodes (69): accessUntil, action, active, ActivityAction, activitySummary, addedBy, amount, amountUsd (+61 more)

### Community 6 - "session.dart"
Cohesion: 0.03
Nodes (65): accessExpiredAr, allSynced, AppUser, AuthErrorKind, AuthStatus, blockedMessageAr, canAddCustomers, canAddSales (+57 more)

### Community 7 - "kit.dart"
Cohesion: 0.03
Nodes (58): actions, autofocus, backLabel, block, bold, BtnKind, BtnSize, build (+50 more)

### Community 8 - "fake_admin.dart"
Cohesion: 0.03
Nodes (56): activeTheme, addedBy, approve, approveUser, authEvents, b, codes, confirmEmail (+48 more)

### Community 9 - "sale_form_logic.dart"
Cohesion: 0.03
Nodes (55): amountText, calc, cid, copyWith, currency, customerId, date, e (+47 more)

### Community 10 - "data/providers.dart"
Cohesion: 0.04
Nodes (47): ExpensesRepository, PricesService, SettingsRepository, StockRepository, SyncService, _FakeExpenses, FakePricesService, _FakeSettings (+39 more)

### Community 11 - "package:gold_shop_app/data/data.dart"
Cohesion: 0.05
Nodes (33): activityPeople, filterActivity, main, make, sp, tg, _container, main (+25 more)

### Community 12 - "pdf_report.dart"
Cohesion: 0.04
Nodes (41): _Align, buildSalesPdf, bytes, _cardH, _colors, doc, endsWith, finishPage (+33 more)

### Community 13 - "day_picker_dialog.dart"
Cohesion: 0.04
Nodes (44): _autovalidate, build, _calendarKey, _calendarLandscapeSize, _calendarPortraitSize, color, _counts, createState (+36 more)

### Community 14 - "GeneratedPluginRegistrant.swift"
Cohesion: 0.05
Nodes (20): app_links, Cocoa, Flutter, FlutterMacOS, Foundation, AppDelegate, SceneDelegate, RunnerTests (+12 more)

### Community 15 - "free_explainer.dart"
Cohesion: 0.04
Nodes (45): _apps, _AppScreen, at, badge, _bar, _c, caption, child (+37 more)

### Community 16 - "write_lock.dart"
Cohesion: 0.04
Nodes (40): activeGraceUntil, _change, clock, clockMessageAr, clockSkew, code, currentBuild, devAccess (+32 more)

### Community 17 - "license_gate.dart"
Cohesion: 0.06
Nodes (41): GoldShopApp, _GoldShopAppState, initState, LicenseCheck, LicenseInfo, licenseServiceProvider, licenseStateProvider, writeLockProvider (+33 more)

### Community 18 - "StatelessWidget"
Cohesion: 0.04
Nodes (44): BottomNav, Extension on SmallText, AppInput, Badge2, CardTitle, ErrText, Field, GCard (+36 more)

### Community 19 - "export_rows.dart"
Cohesion: 0.05
Nodes (43): base, buildComparison, buildLedger, buildPurchases, bw, c, cells, changeUsd (+35 more)

### Community 20 - "update_service.dart"
Cohesion: 0.05
Nodes (43): build, buildOf, check, client, comingSoon, currentVersion, downloadPageUrl, downloadUrl (+35 more)

### Community 21 - "ConsumerWidget"
Cohesion: 0.08
Nodes (37): pricesStateProvider, initState, build, _fillPrice, liraModeProvider, monthSalesProvider, openSaleCardProvider, saleFormProvider (+29 more)

### Community 22 - "exchange_view.dart"
Cohesion: 0.05
Nodes (38): purchasesRepoProvider, salesRepoProvider, _save, _autoPrice, _busy, _calc, _changed, createState (+30 more)

### Community 23 - "sale_form.dart"
Cohesion: 0.05
Nodes (40): PayLineDraft, SaleFormPreview, _addLine, amount, _amountFocus, _amounts, _bump, _busy (+32 more)

### Community 24 - "employees_page.dart"
Cohesion: 0.06
Nodes (40): JoinRequest, developerEmailsProvider, invitesRepoProvider, membersRepoProvider, _redeem, accessUntilLabel, AccessUntilPicker, _ApproveJoinSheet (+32 more)

### Community 25 - "doc_image.dart"
Cohesion: 0.05
Nodes (37): align, bd, bg, _C, card, cardTop, dark, decodeLogo (+29 more)

### Community 26 - "privacy_lists_test.dart"
Cohesion: 0.05
Nodes (32): BiometricAuth, LocalAuthBiometric, _NoBiometric, _NoBiometric, _asDeveloper, authenticate, available, _demoNames (+24 more)

### Community 27 - "sales_providers.dart"
Cohesion: 0.07
Nodes (39): _refreshToday, TodayNotifier, todayProvider, _pick, ReportMonth, allSalesProvider, build, close (+31 more)

### Community 28 - "index.ts"
Cohesion: 0.09
Nodes (30): CORS, cronSecret(), fetchFx(), get(), jumped(), memo, near(), page() (+22 more)

### Community 29 - "dart:io"
Cohesion: 0.06
Nodes (25): code, expectLater, f, main, pump, _pump, pumpWidget, shop (+17 more)

### Community 30 - "List"
Cohesion: 0.06
Nodes (22): build, _icon, index, onTap, tabs, index, onTap, tabs (+14 more)

### Community 31 - "sale.dart"
Cohesion: 0.05
Nodes (34): calc_, copyWith, counts, create, createdAt, createdBy, createdByEmail, customerId (+26 more)

### Community 32 - "admin_screen.dart"
Cohesion: 0.06
Nodes (31): LicenseType, clockProvider, refresh, adminRun, AdminScreen, _AdminScreenState, build, _busy (+23 more)

### Community 33 - "prices_card.dart"
Cohesion: 0.06
Nodes (33): b, _busy, chevron, conv, _cream, createState, didUpdateWidget, dispose (+25 more)

### Community 34 - "package:flutter_riverpod/flutter_riverpod.dart"
Cohesion: 0.06
Nodes (24): build, createState, didChangeAppLifecycleState, dispose, _midnight, _recheck, router, _scheduleMidnight (+16 more)

### Community 35 - "ConsumerState"
Cohesion: 0.07
Nodes (32): AdminMember, PendingUser, ShopLicense, adminRepoProvider, _act, _addMember, _AddMemberSheet, _AddMemberSheetState (+24 more)

### Community 36 - "customer_detail_screen.dart"
Cohesion: 0.06
Nodes (18): activeIcon, allTabs, AppTab, branch, label, settingsBranch, shell, tabsFor (+10 more)

### Community 37 - "backup_files.dart"
Cohesion: 0.06
Nodes (32): a, add, backupStamp, BackupZip, base, blank, body, book (+24 more)

### Community 38 - "format.dart"
Cohesion: 0.06
Nodes (35): b, body, d, digits, exp, _expand, f2, f4 (+27 more)

### Community 39 - "admin_backend.dart"
Cohesion: 0.06
Nodes (31): LicenseState, approveUser, authEvents, clock, confirmEmail, current, db, _hub (+23 more)

### Community 40 - "login_screen.dart"
Cohesion: 0.07
Nodes (31): authServiceProvider, authStateProvider, dataBackendProvider, _logout, build, _busy, _code, createState (+23 more)

### Community 41 - "preview_test.dart"
Cohesion: 0.06
Nodes (33): authenticate, available, base, canInstallPackages, _desktop, download, downloadDir, exitApp (+25 more)

### Community 42 - "invoice_image.dart"
Cohesion: 0.06
Nodes (28): _brandLine, buildInvoiceSpec, buildStatementSpec, cid, debts, deliver, delivery, fx (+20 more)

### Community 43 - "app_updater.dart"
Cohesion: 0.06
Nodes (29): canInstallPackages, _channel, clean, download, downloadDir, DownloadProgress, exitApp, file (+21 more)

### Community 44 - "invoice_image_test.dart"
Cohesion: 0.06
Nodes (20): bold, ExportAssets, FontAssets, load, logo, medium, naskh, regular (+12 more)

### Community 45 - "models/prices.dart"
Cohesion: 0.06
Nodes (30): convSide, copyWith, fallbackNotice, formatChanged, formatChangedMessage, fromJson, fromKey, fromRow (+22 more)

### Community 46 - "common.dart"
Cohesion: 0.07
Nodes (31): AppClock, AppClockX, b, code, contains, DateRange, day, dtOrNull (+23 more)

### Community 47 - "live_prices_service.dart"
Cohesion: 0.06
Nodes (30): PricesState, c, clearManual, clock, dispose, Fetch, _fetchFx, fromResponse (+22 more)

### Community 48 - "debt_forms.dart"
Cohesion: 0.06
Nodes (28): a, _amount, _amounts, build, _busy, createState, customer, _date (+20 more)

### Community 49 - "expenses_page.dart"
Cohesion: 0.08
Nodes (29): build, LiraAmount, Expense, expensesRepoProvider, shopSettingsProvider, _autoPrice, _add, _amount (+21 more)

### Community 50 - "package:gold_shop_app/core/providers.dart"
Cohesion: 0.08
Nodes (16): main, pump, pumpAndSettle, pumpWidget, shop, main, now, pump (+8 more)

### Community 51 - "purchases_view.dart"
Cohesion: 0.09
Nodes (28): buyMonthProvider, purchaseFormProvider, _auto, build, c, _CompareSummary, createState, ctx (+20 more)

### Community 52 - "app_lock.dart"
Cohesion: 0.06
Nodes (24): _auth, authenticate, _available, _bio, BiometricKind, _busy, checkPin, _config (+16 more)

### Community 53 - "numbers.dart"
Cohesion: 0.07
Nodes (25): align, child, children, color, gap, grams, label, mode (+17 more)

### Community 54 - "deploy-functions.yml"
Cohesion: 0.07
Nodes (29): concurrency, cancel-in-progress, group, env, runs-on, steps, timeout-minutes, ALL_SECRETS (+21 more)

### Community 55 - "updater_test.dart"
Cohesion: 0.07
Nodes (25): _apk, authenticate, available, bytes, c, calls, canInstall, canInstallPackages (+17 more)

### Community 56 - "package:material_ui/material_ui.dart"
Cohesion: 0.08
Nodes (13): build, note, PlaceholderView, title, labelHeight, main, mixes, monthTop (+5 more)

### Community 57 - "header_chips.dart"
Cohesion: 0.09
Nodes (25): activeSeasonalThemeProvider, AccountChip, _AccountSheet, _AccountSheetState, build, _busy, child, createState (+17 more)

### Community 58 - "updater_providers.dart"
Cohesion: 0.07
Nodes (25): UpdatePlatform, AppUpdater, build, forcedUpdateBlocks, formatMb, install, _installing, _isCurrent (+17 more)

### Community 59 - "settings_screen.dart"
Cohesion: 0.07
Nodes (17): badge, chevron, createState, _EyeToggle, _Group, _GroupTile, icon, id (+9 more)

### Community 60 - "backup_data.dart"
Cohesion: 0.07
Nodes (28): BackupData, BackupTable, balances, byDate, closes, collectBackup, columns, cust (+20 more)

### Community 61 - "numbersMaskedProvider"
Cohesion: 0.12
Nodes (25): AppShell, build, build, currentRoleProvider, numbersMaskedProvider, build, CustomerDetailScreen, build (+17 more)

### Community 62 - "sync_queue.dart"
Cohesion: 0.08
Nodes (26): attempts, data, dir, enqueue, error, _f, FileStore, flush (+18 more)

### Community 63 - "access_flow_test.dart"
Cohesion: 0.08
Nodes (20): DataException, AuthException, UpdateDownloadException, main, authenticate, available, line, m (+12 more)

### Community 64 - "xlsx_report.dart"
Cohesion: 0.07
Nodes (24): all, blank, book, buildLedgerXlsx, _cell, cm, d2, _fill (+16 more)

### Community 65 - "snow_overlay.dart"
Cohesion: 0.07
Nodes (23): build, child, createState, didChangeAppLifecycleState, dispose, enabled, _Flake, flakeCount (+15 more)

### Community 66 - "exchange_logic.dart"
Cohesion: 0.07
Nodes (24): buildExchange, d, difference, direct, ex, excess, excessGrams, excessPerGram (+16 more)

### Community 67 - "Win32Window"
Cohesion: 0.09
Nodes (14): Win32Window::Destroy(), Win32Window::GetClientArea(), Scale(), Win32Window, child_content_, Point, x, y (+6 more)

### Community 68 - "settings.dart"
Cohesion: 0.08
Nodes (22): autoRefresh, convSide, copyWith, expenseCategories, extra, fromKey, fromKv, key (+14 more)

### Community 69 - "steps"
Cohesion: 0.08
Nodes (24): runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, jobs, check (+16 more)

### Community 70 - "admin_presence.dart"
Cohesion: 0.09
Nodes (22): PresenceEntry, ago, b, build, createState, d, didChangeAppLifecycleState, dispose (+14 more)

### Community 71 - "cash_close_page.dart"
Cohesion: 0.11
Nodes (21): cashClosesRepoProvider, CashBucket, bucket, _BucketRow, _BucketRowState, build, CashClosePage, _CashClosePageState (+13 more)

### Community 72 - "telegram_fx.dart"
Cohesion: 0.09
Nodes (21): FxRate, buy, FxFormatError, FxMissing, FxOk, FxParse, fxPostTitle, hashCode (+13 more)

### Community 73 - "pill_button.dart"
Cohesion: 0.08
Nodes (23): build, busy, createState, didChangeDependencies, didUpdateWidget, dispose, expand, fontSize (+15 more)

### Community 74 - "account_sheets.dart"
Cohesion: 0.09
Nodes (23): AccountCard, _authErr, build, _busy, controller, createState, ctx, dispose (+15 more)

### Community 75 - "calc.dart"
Cohesion: 0.08
Nodes (22): base, calc_, count, f, fee, feeGrams, finite, grossGrams (+14 more)

### Community 76 - "shopConfigProvider"
Cohesion: 0.11
Nodes (18): build, DesktopSidePanel, shopConfigProvider, build, AboutPage, _AboutPageState, _check, _checking (+10 more)

### Community 77 - "words.dart"
Cohesion: 0.09
Nodes (20): _below1000, c, dayNameAr, daysAr, gi, h, _hunds, i (+12 more)

### Community 78 - "gold_logo.dart"
Cohesion: 0.09
Nodes (22): _angle, animate, aspect, _bandProgress, _bandShader, _bandVisible, _baseShader, _c (+14 more)

### Community 79 - "customer_records.dart"
Cohesion: 0.09
Nodes (22): again, build, _busy, confirmDeleteCustomer, createState, _date, dispose, _error (+14 more)

### Community 80 - "report_stats.dart"
Cohesion: 0.09
Nodes (22): byI, byK, compare, d, expenses, grossProfit, ItemRank, items (+14 more)

### Community 81 - "sales_screen.dart"
Cohesion: 0.09
Nodes (13): _BarDelegate, _buyFormKey, createState, _desktop, dispose, maxExtent, minExtent, _saleFormKey (+5 more)

### Community 82 - "customer_picker.dart"
Cohesion: 0.10
Nodes (18): accent, _AddNew, _Chosen, createState, digits, dispose, id, matchCustomers (+10 more)

### Community 83 - "core/config/shop_config.dart"
Cohesion: 0.09
Nodes (16): colors, copyWith, customerNo, fromJson, googleEnabled, hasBackend, hasHub, _hex (+8 more)

### Community 84 - "privacy_mode_test.dart"
Cohesion: 0.09
Nodes (18): _asDeveloper, authenticate, available, _count, _devMember, _leaks, main, _num (+10 more)

### Community 85 - "payments.dart"
Cohesion: 0.09
Nodes (20): amount, b, code, Currency, fromCode, fromJson, fromKey, isChange (+12 more)

### Community 86 - "storage.dart"
Cohesion: 0.09
Nodes (20): critPct, dataBytes, dbBytes, fromJson, level, limitBytes, logsBytes, oldestLogAt (+12 more)

### Community 87 - "cash_logic.dart"
Cohesion: 0.09
Nodes (21): alwaysShown, bucketKeyOf, cashBuckets, cashDiff, closeDifferences, currency, diffText, exp (+13 more)

### Community 88 - "purchases.dart"
Cohesion: 0.09
Nodes (21): avg, boughtV, boughtW, date, diff, extra, m, MonthCompare (+13 more)

### Community 89 - "free_version.dart"
Cohesion: 0.10
Nodes (10): MainActivity, _ch, expiry, _hasProfile, isIos, kRenewShortcutName, platformFreeVersion, renew (+2 more)

### Community 90 - "export_service.dart"
Cohesion: 0.10
Nodes (13): c, cu, customers, e, emit, expenses, message, ok (+5 more)

### Community 91 - "update_sheet.dart"
Cohesion: 0.13
Nodes (18): appUpdaterProvider, knownUpdateProvider, updateBadgeProvider, autoInstall, build, child, createState, didChangeAppLifecycleState (+10 more)

### Community 92 - "State"
Cohesion: 0.16
Nodes (18): SlidingBranchContainer, _SlidingBranchContainerState, HoverBuilder, _HoverBuilderState, SnowField, _SnowFieldState, PasswordField, _PasswordFieldState (+10 more)

### Community 93 - "update_manifests.py"
Cohesion: 0.15
Nodes (7): _as_bool(), file_required(), parse_override(), find(), load(), pubspec_build(), save()

### Community 94 - "FlutterWindow"
Cohesion: 0.11
Nodes (6): FlutterWindow::OnDestroy(), FlutterWindow, flutter_controller_, FlutterWindow::FlutterWindow(), project_, Win32Window::OnDestroy()

### Community 95 - "export_card.dart"
Cohesion: 0.11
Nodes (16): ExportKind, ExportOutcome, build, _busy, createState, didUpdateWidget, ExportCard, _ExportCardState (+8 more)

### Community 96 - "free_version_page.dart"
Cohesion: 0.11
Nodes (16): _bar, c, createState, dispose, _done, _error, FreeVersionPage, _FreeVersionPageState (+8 more)

### Community 97 - "win32_window.cpp"
Cohesion: 0.18
Nodes (6): FlutterWindow::OnCreate(), Win32Window::GetHandle(), Win32Window::OnCreate(), Win32Window::Show(), EnableFullDpiSupportIfAvailable(), EnableNonClientDpiScaling

### Community 98 - "number_mask.dart"
Cohesion: 0.11
Nodes (18): child, createState, dispose, HiddenDataCard, hiddenDataText, listsHidden, m, margin (+10 more)

### Community 99 - "password_field.dart"
Cohesion: 0.10
Nodes (14): autofillHints, build, controller, createState, decoration, fieldKey, focusNode, hideLabel (+6 more)

### Community 100 - "required"
Cohesion: 0.10
Nodes (20): default, description, type, android_preview, required, shop, on, push (+12 more)

### Community 101 - "export_models.dart"
Cohesion: 0.10
Nodes (18): Sale, c, compareSales, customerNameOf, customerNames, defaultRate, empty, expenses (+10 more)

### Community 102 - "prices_page.dart"
Cohesion: 0.11
Nodes (19): PricesSourcePref, _c, createState, _ctl, dispose, _error, freshness, fx (+11 more)

### Community 103 - "admin_password.dart"
Cohesion: 0.10
Nodes (18): AdminAccountMenu, build, _busy, _confirm, confirmed, createState, dispose, email (+10 more)

### Community 104 - "lock_store.dart"
Cohesion: 0.11
Nodes (18): any, biometric, _cfg, copyWith, _defaultFile, face, FileLockStore, finger (+10 more)

### Community 105 - "package:gold_core/gold_core.dart"
Cohesion: 0.11
Nodes (15): d, hmOf, monthLabel, p, parseYmd, _two, ymdOf, ymOf (+7 more)

### Community 106 - "src/prices.dart"
Cohesion: 0.10
Nodes (19): buy, byKarat, fromJson, GoldPrices, hashCode, KaratPrice, karats, operator (+11 more)

### Community 107 - "dependencies"
Cohesion: 0.10
Nodes (20): dependencies, cupertino_icons, drift, drift_flutter, excel, flutter_riverpod, go_router, intl (+12 more)

### Community 108 - "main.dart"
Cohesion: 0.11
Nodes (6): build, ConfigErrorApp, info, main, overrides, shop

### Community 109 - "lock_gate.dart"
Cohesion: 0.11
Nodes (16): _bio, _c, child, controller, _Cover, createState, didChangeAppLifecycleState, dispose (+8 more)

### Community 110 - "storage_page.dart"
Cohesion: 0.12
Nodes (14): storageServiceProvider, _backup, _busy, createState, _keepDays, _keepLabel, _offerBackup, _prune (+6 more)

### Community 111 - "seasonal_theme.dart"
Cohesion: 0.11
Nodes (16): ShopTokensX, buildShopTheme, copyWith, id, lerp, nameAr, palette, parse (+8 more)

### Community 112 - "reports_screen.dart"
Cohesion: 0.13
Nodes (11): exportDataProvider, _Body, build, _Card, child, cur, data, desktop (+3 more)

### Community 113 - "derive_android_key.py"
Cohesion: 0.18
Nodes (5): derive(), Drbg, is_probable_prime(), main(), prime()

### Community 114 - "file_delivery.dart"
Cohesion: 0.12
Nodes (15): runExport, base, cancelled, deliver, DeliveryResult, FileDelivery, fileDeliveryProvider, _isDesktop (+7 more)

### Community 115 - "seasonal_theme_store.dart"
Cohesion: 0.11
Nodes (17): active, current, enabled, hashCode, _hub, _key, load, operator (+9 more)

### Community 116 - "admin_events.dart"
Cohesion: 0.12
Nodes (14): AuthEvent, AuthEventsSection, _AuthEventsSectionState, build, createState, _days, dispose, e (+6 more)

### Community 117 - "activity_page.dart"
Cohesion: 0.12
Nodes (14): ActivityEntry, _actions, ActivityPage, _ActivityPageState, build, _chips, createState, entry (+6 more)

### Community 118 - "stock_page.dart"
Cohesion: 0.12
Nodes (15): canEdit, _commit, createState, _ctl, dispose, _draft, _fmt, _focus (+7 more)

### Community 119 - "env"
Cohesion: 0.17
Nodes (18): env, env, ANDROID_KEY_ALIAS, ANDROID_KEY_PASSWORD, ANDROID_KEY_SEED, ANDROID_KEYSTORE_BASE64, ANDROID_KEYSTORE_PASSWORD, BUILD (+10 more)

### Community 120 - "liberation_ribbon.dart"
Cohesion: 0.11
Nodes (15): build, _center, child, _edge, LiberationRibbon, _n, _normal, _p0 (+7 more)

### Community 121 - "snow_cap.dart"
Cohesion: 0.11
Nodes (15): build, buildPath, child, fillColor, _forSize, h, paint, _path (+7 more)

### Community 122 - "support_chat_page.dart"
Cohesion: 0.13
Nodes (15): supportChatProvider, _Bubble, build, _busy, createState, dispose, _error, initState (+7 more)

### Community 123 - "month_chart.dart"
Cohesion: 0.11
Nodes (17): build, c, chartValue, geometry, masked, MonthChart, monthRow, negBottom (+9 more)

### Community 124 - "force_update_gate.dart"
Cohesion: 0.12
Nodes (14): UpdateInfo, forcedUpdateProvider, KnownUpdate, build, _checking, child, createState, didChangeAppLifecycleState (+6 more)

### Community 125 - "sp_today.dart"
Cohesion: 0.13
Nodes (16): byKarat, _card, _comment, detail, fetch, GoldFormatError, GoldOk, GoldPageParser (+8 more)

### Community 126 - "free_logic.dart"
Cohesion: 0.12
Nodes (14): d, days, expired, fraction, FreeLeft, freePeriod, label, low (+6 more)

### Community 127 - "_SettingsScreenState"
Cohesion: 0.18
Nodes (16): FreeBadge, freeVersionServiceProvider, supportAccessServiceProvider, supportNumbersVisibleProvider, build, UpdatePage, build, _run (+8 more)

### Community 128 - "write_lock_ui_test.dart"
Cohesion: 0.12
Nodes (15): authenticate, available, b, graceTests, l, load, main, _manifest (+7 more)

### Community 129 - "customer_form.dart"
Cohesion: 0.13
Nodes (13): Customer, build, createState, customer, _CustomerForm, _CustomerFormState, dispose, _error (+5 more)

### Community 130 - "required"
Cohesion: 0.12
Nodes (16): default, description, type, android_preview, required, shop, on, workflow_dispatch (+8 more)

### Community 131 - "static const"
Cohesion: 0.12
Nodes (12): admin, customers, login, main, reports, Routes, settings, splash (+4 more)

### Community 132 - "core/theme/app_theme.dart"
Cohesion: 0.12
Nodes (13): AppFonts, base, body, buildTheme, c, copyWith, heading, lerp (+5 more)

### Community 133 - "customer_picker_test.dart"
Cohesion: 0.12
Nodes (12): _addFromPicker, _app, c, _container, _customers, enterText, main, _pickerText (+4 more)

### Community 134 - "settings_providers.dart"
Cohesion: 0.13
Nodes (12): AuthRefresh, AppLockController, UpdateChecker, allPurchasesProvider, allSalesProvider, biometricProvider, c, freeExpiryProvider (+4 more)

### Community 135 - "security_page.dart"
Cohesion: 0.15
Nodes (11): _askNewPin, build, createState, _done, _err, _first, _msg, _NewPinSheet (+3 more)

### Community 136 - "tab_transitions.dart"
Cohesion: 0.14
Nodes (10): _anim, build, children, createState, currentIndex, didUpdateWidget, dispose, _enterSide (+2 more)

### Community 137 - "utils.cpp"
Cohesion: 0.18
Nodes (4): wWinMain(), CreateAndAttachConsole(), GetCommandLineArguments(), Utf8FromUtf16()

### Community 138 - "adaptive.dart"
Cohesion: 0.14
Nodes (11): barrierDismissible, build, createState, cursor, desktopBreakpoint, desktopDialogWidth, desktopPageWidth, _hover (+3 more)

### Community 139 - "return"
Cohesion: 0.14
Nodes (12): d, digits, filterCustomers, invoiceText, null, open, owed, q (+4 more)

### Community 140 - "dev_access_lock_test.dart"
Cohesion: 0.14
Nodes (11): advance, c, _Clock, l, load, main, now, s (+3 more)

### Community 141 - "manifest.json"
Cohesion: 0.14
Nodes (13): background_color, dir, display, icons, id, lang, name, orientation (+5 more)

### Community 142 - "android"
Cohesion: 0.15
Nodes (13): if, needs, runs-on, timeout-minutes, jobs, android, prepare, web (+5 more)

### Community 143 - "VoidCallback"
Cohesion: 0.15
Nodes (11): biometricLabel, _buf, build, createState, didUpdateWidget, dispose, errorTick, onBiometric (+3 more)

### Community 144 - "storage_banner.dart"
Cohesion: 0.18
Nodes (11): build, child, createState, didChangeAppLifecycleState, dispose, initState, StorageBanner, _StorageBannerState (+3 more)

### Community 146 - "Widget"
Cohesion: 0.21
Nodes (7): build, createState, DesktopFormDialogHost, _DesktopFormDialogHostState, _open, provider, _show

### Community 148 - "sha256.dart"
Cohesion: 0.17
Nodes (10): bitLen, data, h, _k, map, msg, padded, _rotr (+2 more)

### Community 149 - "double get"
Cohesion: 0.17
Nodes (10): _cg, current, karat, opening, out, pin, purchased, sold (+2 more)

### Community 150 - "pages.yml"
Cohesion: 0.17
Nodes (11): concurrency, cancel-in-progress, group, name, on, push, workflow_dispatch, permissions (+3 more)

### Community 151 - "release.yml"
Cohesion: 0.17
Nodes (11): concurrency, cancel-in-progress, group, publish, name, permissions, contents, if (+3 more)

### Community 152 - "with"
Cohesion: 0.17
Nodes (12): with, cache, channel, distribution, if-no-files-found, java-version, merge-multiple, name (+4 more)

### Community 153 - "pricesServiceProvider"
Cohesion: 0.20
Nodes (12): pricesServiceProvider, settingsRepoProvider, exportOptionsOf, _PriceEditForm, _PriceEditFormState, _refresh, _save, build (+4 more)

### Community 154 - "support_chat.dart"
Cohesion: 0.17
Nodes (10): at, body, fromDeveloper, fromJson, id, readAt, send, supportMaxLength (+2 more)

### Community 155 - "admin_providers.dart"
Cohesion: 0.23
Nodes (11): AdminMembersSection, build, adminDate, adminDateTime, adminMembersProvider, adminPendingProvider, adminUnconfirmedProvider, chk (+3 more)

### Community 156 - "parse_num.dart"
Cohesion: 0.17
Nodes (11): _arDigits, b, _faDigits, normDigits, parse, parseNum, s, _sep (+3 more)

### Community 157 - "sp_today_fx.dart"
Cohesion: 0.17
Nodes (8): _card, _faq, _noise, _num, page, parse, SpTodayFxParser, _tags

### Community 158 - "flutter_launcher_icons"
Cohesion: 0.17
Nodes (12): flutter_launcher_icons, adaptive_icon_background, adaptive_icon_foreground, adaptive_icon_foreground_inset, android, image_path, ios, remove_alpha_ios (+4 more)

### Community 159 - "check_live_auth.dart"
Cohesion: 0.17
Nodes (11): b1, c, email, key, main, r, res, s1 (+3 more)

### Community 160 - "bool get"
Cohesion: 0.18
Nodes (7): _hub, _key, load, store, SupportAccessStore, _visible, watch

### Community 161 - "steps"
Cohesion: 0.31
Nodes (11): steps, SITE_TOKEN, steps, steps, env, id, name, run (+3 more)

### Community 162 - "@immutable"
Cohesion: 0.22
Nodes (8): ShopColors, ShopConfig, ShopTokens, SeasonalDecor, StorageStatus, ExportData, ExportOptions, LockConfig

### Community 165 - "slide_transitions.dart"
Cohesion: 0.20
Nodes (6): kSlideCurve, kSlideDuration, kSlideParallax, slidePageTransitionsTheme, StartSideSlidePageTransitionsBuilder, transitionDuration

### Community 166 - "env"
Cohesion: 0.24
Nodes (10): env, BUILD, REQUIRED, SHOP, SUPABASE_ANON_KEY, SUPABASE_URL, TAG, VERSION (+2 more)

### Community 167 - "steps"
Cohesion: 0.27
Nodes (10): SITE_TOKEN, steps, steps, steps, env, id, if, name (+2 more)

### Community 168 - "purchases_providers.dart"
Cohesion: 0.22
Nodes (9): Purchase, allPurchasesProvider, build, BuyMonthNotifier, close, editing, open, PurchaseFormNotifier (+1 more)

### Community 169 - "gold_core/pubspec.yaml"
Cohesion: 0.20
Nodes (9): description, dev_dependencies, lints, test, environment, sdk, name, publish_to (+1 more)

### Community 170 - "_save"
Cohesion: 0.31
Nodes (7): stockRepoProvider, _autoPrice, _lastFee, _save, build, StockPage, stockOpeningProvider

### Community 171 - "home_export_slot.dart"
Cohesion: 0.25
Nodes (6): build, createState, _HomeExport, homeExportSlotBuilder, _HomeExportState, _open

### Community 173 - "steps"
Cohesion: 0.22
Nodes (9): runs-on, steps, SITE_TOKEN, jobs, deploy, env, name, run (+1 more)

### Community 174 - "core/config/env.dart"
Cohesion: 0.22
Nodes (8): appBuild, demo, Env, n, resolveAppBuild, shop, supabaseAnonKey, supabaseUrl

### Community 175 - "make_app_icon.py"
Cohesion: 0.28
Nodes (3): compose(), emblem(), write_ico()

### Community 176 - "day_picker_test.dart"
Cohesion: 0.25
Nodes (4): _host, main, _rings, _shop

### Community 177 - "CustomPainter"
Cohesion: 0.25
Nodes (7): _RibbonPainter, SnowCapPainter, SnowPainter, _StarPainter, _GPainter, MonthChartPainter, SalesRingPainter

### Community 178 - "release-ios.yml"
Cohesion: 0.29
Nodes (6): gitauth(), publish_site.sh script, concurrency, cancel-in-progress, group, name

### Community 180 - "windows"
Cohesion: 0.25
Nodes (8): run, windows, shell, defaults, if, needs, runs-on, timeout-minutes

### Community 181 - "ios"
Cohesion: 0.25
Nodes (8): if, needs, runs-on, timeout-minutes, jobs, ios, prepare, runs-on

### Community 182 - "with"
Cohesion: 0.25
Nodes (8): with, cache, channel, if-no-files-found, name, path, ref, retention-days

### Community 184 - "UpdateFlow"
Cohesion: 0.25
Nodes (8): UpdateDownloading, UpdateFailed, UpdateFlow, UpdateFlowInfo, UpdateIdle, UpdateInstalling, UpdateNeedsPermission, UpdateReady

### Community 186 - "dev_dependencies"
Cohesion: 0.25
Nodes (8): dev_dependencies, build_runner, drift_dev, flutter_launcher_icons, flutter_lints, flutter_test, test, sdk

### Community 187 - "flutter"
Cohesion: 0.25
Nodes (8): flutter, assets, fonts, uses-material-design, asset, family, fonts, weight

### Community 188 - "WindowClassRegistrar"
Cohesion: 0.25
Nodes (3): WindowClassRegistrar, class_registered_, instance_

### Community 189 - "dart:async"
Cohesion: 0.29
Nodes (4): ChangeHub, _changes, dispose, notify

### Community 190 - "publish_ios"
Cohesion: 0.29
Nodes (7): publish_ios, permissions, contents, if, needs, permissions, runs-on

### Community 191 - "outputs"
Cohesion: 0.29
Nodes (7): build, go, required, shop, tag, version, outputs

### Community 192 - "outputs"
Cohesion: 0.29
Nodes (7): build, go, required, shop, tag, version, outputs

### Community 193 - "customersRepoProvider"
Cohesion: 0.29
Nodes (7): customersRepoProvider, _save, _DebtForm, _DebtFormState, _DebtPaymentForm, _DebtPaymentFormState, _save

### Community 194 - "pubspec.yaml"
Cohesion: 0.29
Nodes (6): description, environment, sdk, name, publish_to, version

### Community 195 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 196 - "next_min_build"
Cohesion: 0.40
Nodes (3): _int(), next_min_build(), NextMinBuild

### Community 199 - "js_num.dart"
Cohesion: 0.40
Nodes (4): f, jsFloorInt, jsIsFinite, jsRound

### Community 200 - "tags"
Cohesion: 0.50
Nodes (3): skip, tags, screenshots

### Community 201 - "push"
Cohesion: 0.50
Nodes (4): push, branches, paths, tags

### Community 202 - "AuthService"
Cohesion: 0.50
Nodes (4): AuthPermissions, AuthService, FakeAuthService, SupabaseAuthService

### Community 203 - "UpdateDownloader"
Cohesion: 0.50
Nodes (4): HttpUpdateDownloader, UpdateDownloader, _FakeDownloader, _HeldDownloader

### Community 204 - "UpdatePlatformOps"
Cohesion: 0.50
Nodes (4): RealUpdatePlatformOps, UpdatePlatformOps, _FakeOps, _ShotOps

### Community 205 - "ActivityRepository"
Cohesion: 0.67
Nodes (3): ActivityRepository, _FakeActivity, _RemoteActivity

### Community 206 - "AdminRepository"
Cohesion: 0.67
Nodes (3): AdminRepository, FakeAdminRepository, SupabaseAdminRepository

### Community 207 - "FreeVersionService"
Cohesion: 0.67
Nodes (3): FreeVersionService, FakeFreeVersionService, ProvisionFreeVersionService

### Community 208 - "InvitesRepository"
Cohesion: 0.67
Nodes (3): InvitesRepository, FakeInvitesRepository, SupabaseInvitesRepository

### Community 209 - "LicenseService"
Cohesion: 0.67
Nodes (3): LicenseService, FakeLicenseService, SupabaseLicenseService

### Community 210 - "SupportAccessService"
Cohesion: 0.67
Nodes (3): SupportAccessService, FakeSupportAccess, SupabaseSupportAccess

### Community 211 - "StorageService"
Cohesion: 0.67
Nodes (3): FakeStorageService, StorageService, SupabaseStorageService

### Community 212 - "SupportChatService"
Cohesion: 0.67
Nodes (3): FakeSupportChat, SupabaseSupportChat, SupportChatService

## Knowledge Gaps
- **3050 isolated node(s):** `accounts`, `activity`, `activityT`, `add`, `addDebt` (+3045 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 3648 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **26 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LiraMode` connect `settings.dart` to `prices_card.dart`, `ui.dart`, `export_models.dart`, `prices_page.dart`, `format.dart`, `numbers.dart`, `sales_providers.dart`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **What connects `accounts`, `activity`, `activityT` to the rest of the system?**
  _3050 weakly-connected nodes found - possible missing edges._
- **Should `fake_backend.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.014696813977389518 - nodes in this community are weakly interconnected._
- **Why does `jobs` connect `ios` to `release-ios.yml`, `publish_ios`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Should `admin.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.021052631578947368 - nodes in this community are weakly interconnected._
- **Why does `on` connect `required` to `push`, `release-ios.yml`?**
  _High betweenness centrality (0.022) - this node is a cross-community bridge._
- **Should `contracts.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.021505376344086023 - nodes in this community are weakly interconnected._