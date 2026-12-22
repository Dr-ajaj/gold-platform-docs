# Graph Report - gold-shop-app  (2026-12-22)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 6376 nodes · 9764 edges · 261 communities (235 shown, 26 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 20 edges (avg confidence: 0.8)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- fake_backend.dart
- contracts.dart
- supabase_backend.dart
- admin.dart
- ui.dart
- sale_form.dart
- tools.dart
- package:flutter_riverpod/flutter_riverpod.dart
- sale_form_logic.dart
- records.dart
- session.dart
- purchases_view.dart
- kit.dart
- workshops_view.dart
- fake_admin.dart
- updater_test.dart
- dart:convert
- data/providers.dart
- currentRoleProvider
- updater_providers.dart
- seasonal_theme_test.dart
- ConsumerWidget
- pdf_report.dart
- fetch-prices-index.ts
- GeneratedPluginRegistrant.swift
- day_picker_dialog.dart
- package:gold_shop_app/data/data.dart
- export_rows.dart
- employees_page.dart
- invoice_image.dart
- StatelessWidget
- free_explainer.dart
- ConsumerState
- write_lock.dart
- update_service.dart
- doc_image.dart
- display_currency.dart
- preview_test.dart
- exchange_view.dart
- feature_store.dart
- Win32Window
- debt_forms.dart
- fake_tools.dart
- settings.dart
- live_prices_service.dart
- orders_view.dart
- prices_card.dart
- shopConfigProvider
- sale.dart
- admin_screen.dart
- settings_providers.dart
- return
- backup_files.dart
- admin_backend.dart
- numbersMaskedProvider
- sales_providers.dart
- format.dart
- steps
- common.dart
- drafts_preview_test.dart
- package:flutter/services.dart
- models/prices.dart
- app_updater.dart
- expenses_page.dart
- prices_page.dart
- login_screen.dart
- package:material_ui/material_ui.dart
- license_gate.dart
- settings_screen.dart
- numbers.dart
- deploy-functions.yml
- snow_overlay.dart
- sale_drafts.dart
- app_lock.dart
- backup_data.dart
- admin_members.dart
- sync_queue.dart
- piece_name_field.dart
- whats_new_sheet.dart
- words.dart
- sale_card.dart
- xlsx_report.dart
- payments.dart
- header_chips.dart
- exchange_logic.dart
- package:gold_shop_app/core/widgets/display_currency.dart
- locked_tool.dart
- storage.dart
- cash_logic.dart
- zakat_logic.dart
- sp_today.dart
- customer_detail_screen.dart
- steps
- calc.dart
- State
- customer_records.dart
- admin_presence.dart
- cash_close_page.dart
- telegram_fx.dart
- home_header.dart
- pill_button.dart
- report_stats.dart
- account_sheets.dart
- write_lock_ui_test.dart
- customer_picker.dart
- core/config/shop_config.dart
- showcase.dart
- VoidCallback
- whats_new_store.dart
- piece_form.dart
- sales_screen.dart
- dependencies
- index.ts
- lock_gate.dart
- month_chart.dart
- purchases.dart
- gold_logo.dart
- admin_password.dart
- lock_store.dart
- src/prices.dart
- main.dart
- DateTime
- reports_screen.dart
- export_service.dart
- free_logic.dart
- number_mask.dart
- password_field.dart
- with
- desktop_panel.dart
- privacy_mode_test.dart
- parsers.ts
- FlutterWindow
- stock_page.dart
- workshop_screen.dart
- required
- storage_page.dart
- seasonal_theme.dart
- adaptive.dart
- derive_android_key.py
- seasonal_theme_store.dart
- plan_switches_test.dart
- privacy_lists_test.dart
- admin_events.dart
- String
- app.dart
- liberation_ribbon.dart
- snow_cap.dart
- export_models.dart
- saudi_pay_preview_test.dart
- zakat_preview_test.dart
- export_card.dart
- file_delivery.dart
- free_version_page.dart
- android
- piece_art.dart
- workshop_rates_preview_test.dart
- web_lock_web.dart
- shell.dart
- activity_page.dart
- env
- required
- static const
- core/theme/app_theme.dart
- web_token_web.dart
- piece.dart
- tab_transitions.dart
- free_version.dart
- test_release_policy.py
- utils.cpp
- support_chat_page.dart
- manifest.json
- customer_form.dart
- pin_pad.dart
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
- generated_plugin_registrant.cc
- bool get
- zatca_qr.dart
- write_lock_test.dart
- MainActivity.kt
- release_required
- slide_transitions.dart
- env
- steps
- core/config/env.dart
- pricesServiceProvider
- dates.dart
- gold_core/pubspec.yaml
- dev_access_lock_test.dart
- .MessageHandler
- home_export_slot.dart
- CustomPainter
- UpdateManifests
- steps
- make_app_icon.py
- dart:math
- release-ios.yml
- windows
- ios
- with
- piece_logic.dart
- UpdateFlow
- dev_dependencies
- flutter
- release.yml
- publish_ios
- outputs
- outputs
- settings_logic_test.dart
- pubspec.yaml
- analysis_options.yaml
- List
- web
- core/widgets/placeholder_view.dart
- web_token_io.dart
- js_num.dart
- tags
- push
- UpdateDownloader
- UpdatePlatformOps
- steps
- Point
- ActivityRepository
- AdminRepository
- InvitesRepository
- LicenseService
- SupportAccessService
- SyncService
- PushService
- SupportChatService
- Role
- _SiteWarnBannerState
- flutter
- flutter_localizations
- gold_core
- run.sh

## God Nodes (most connected - your core abstractions)
1. `todayProvider` - 40 edges
2. `shopConfigProvider` - 32 edges
3. `clockProvider` - 31 edges
4. `currentRoleProvider` - 30 edges
5. `numbersMaskedProvider` - 30 edges
6. `_SettingsScreenState` - 29 edges
7. `pricesStateProvider` - 28 edges
8. `Win32Window` - 27 edges
9. `dependencies` - 26 edges
10. `build` - 23 edges

## Surprising Connections (you probably didn't know these)
- `main` --references--> `shopConfigProvider`  [EXTRACTED]
  test/features/storage/storage_test.dart → lib/core/providers.dart
- `pump` --references--> `shopConfigProvider`  [EXTRACTED]
  test/features/storage/storage_test.dart → lib/core/providers.dart
- `_MovableClock` --implements--> `AppClock`  [EXTRACTED]
  test/data/today_rollover_test.dart → lib/data/models/common.dart
- `_Recorder` --implements--> `FileDelivery`  [EXTRACTED]
  test/features/export/invoice_image_test.dart → lib/features/export/file_delivery.dart
- `_NoBiometric` --implements--> `BiometricAuth`  [EXTRACTED]
  test/features/access/access_flow_test.dart → lib/features/settings/data/app_lock.dart

## Import Cycles
- None detected.

## Communities (261 total, 26 thin omitted)

### Community 0 - "fake_backend.dart"
Cohesion: 0.01
Nodes (169): CashClosesRepository, CustomersRepository, ExpensesRepository, MembersRepository, PurchasesRepository, SalesRepository, StockRepository, accounts (+161 more)

### Community 1 - "contracts.dart"
Cohesion: 0.02
Nodes (100): add, addDebt, addDebtPayment, addMove, adminMinPasswordLength, approve, approveUser, authEvents (+92 more)

### Community 2 - "supabase_backend.dart"
Cohesion: 0.02
Nodes (85): appBuild, approve, appVersion, auth, _autoAskPush, b, changeEmail, changePassword (+77 more)

### Community 3 - "admin.dart"
Cohesion: 0.02
Nodes (96): AccessStatus, active, activeTheme, added, addedByEmail, appVersion, at, AuthEventFilter (+88 more)

### Community 4 - "ui.dart"
Cohesion: 0.02
Nodes (81): align, amount, askConfirm, b, below, bold, BtnKind, build (+73 more)

### Community 5 - "sale_form.dart"
Cohesion: 0.02
Nodes (76): _addLine, _addPiece, amount, _amountFocus, _amounts, _autoDrafts, _autoPaid, _autoSave (+68 more)

### Community 6 - "tools.dart"
Cohesion: 0.02
Nodes (79): above, amount, b, base, below, _blank, _c, code (+71 more)

### Community 7 - "package:flutter_riverpod/flutter_riverpod.dart"
Cohesion: 0.03
Nodes (56): _container, main, _MovableClock, now, _shop, t, _addFromPicker, _app (+48 more)

### Community 8 - "sale_form_logic.dart"
Cohesion: 0.03
Nodes (68): amountText, BasketPiece, calc, change, cid, copyWith, currency, customerId (+60 more)

### Community 9 - "records.dart"
Cohesion: 0.03
Nodes (69): accessUntil, action, active, ActivityAction, activitySummary, addedBy, amount, amountUsd (+61 more)

### Community 10 - "session.dart"
Cohesion: 0.03
Nodes (67): accessExpiredAr, allSynced, AppUser, AuthErrorKind, AuthState, AuthStatus, blockedMessageAr, canAddCustomers (+59 more)

### Community 11 - "purchases_view.dart"
Cohesion: 0.04
Nodes (62): Purchase, ScrapDiscount, ScrapPurchase, purchasesRepoProvider, scrapRepoProvider, _save, allPurchasesProvider, allScrapProvider (+54 more)

### Community 12 - "kit.dart"
Cohesion: 0.03
Nodes (59): actions, autofocus, backLabel, block, bold, BtnKind, BtnSize, build (+51 more)

### Community 13 - "workshops_view.dart"
Cohesion: 0.03
Nodes (60): MoveKind, WageBasis, WageUnit, Workshop, WorkshopBalance, WorkshopMove, _amount, bal (+52 more)

### Community 14 - "fake_admin.dart"
Cohesion: 0.03
Nodes (58): activeTheme, addedBy, approve, approveUser, authEvents, b, codes, confirmAccount (+50 more)

### Community 15 - "updater_test.dart"
Cohesion: 0.04
Nodes (46): DataException, AuthException, UpdateDownloadException, main, authenticate, available, line, m (+38 more)

### Community 16 - "dart:convert"
Cohesion: 0.05
Nodes (33): main, pump, pumpAndSettle, pumpWidget, shop, main, pump, pumpWidget (+25 more)

### Community 17 - "data/providers.dart"
Cohesion: 0.04
Nodes (54): activity, activityRepoProvider, admin, auth, build, cashCloses, clock, clockProvider (+46 more)

### Community 18 - "currentRoleProvider"
Cohesion: 0.07
Nodes (51): AppShell, build, availablePiecesProvider, currentRoleProvider, currentUserProvider, developerEmailsProvider, featureOpenProvider, piecesRepoProvider (+43 more)

### Community 19 - "updater_providers.dart"
Cohesion: 0.05
Nodes (47): UpdatePlatform, UpdateInfo, AppUpdater, appUpdaterProvider, build, formatMb, grace, install (+39 more)

### Community 20 - "seasonal_theme_test.dart"
Cohesion: 0.04
Nodes (41): BiometricAuth, LocalAuthBiometric, _NoBiometric, _NoBiometric, _NoBiometric, _NoBiometric, _NoBiometric, authenticate (+33 more)

### Community 21 - "ConsumerWidget"
Cohesion: 0.07
Nodes (46): salesRepoProvider, _save, _Selected, _Suggestion, PieceCard, piecePriceProvider, draftsEnabledProvider, saleDraftsProvider (+38 more)

### Community 22 - "pdf_report.dart"
Cohesion: 0.04
Nodes (41): _Align, buildSalesPdf, bytes, _cardH, _colors, doc, endsWith, finishPage (+33 more)

### Community 23 - "fetch-prices-index.ts"
Cohesion: 0.06
Nodes (45): CORS, cronSecret(), fetchFx(), Fx, FX_CARD, FX_FAQ, FX_POST_TITLE, FxParse (+37 more)

### Community 24 - "GeneratedPluginRegistrant.swift"
Cohesion: 0.05
Nodes (22): app_links, Cocoa, file_selector_macos, Flutter, FlutterMacOS, Foundation, AppDelegate, SceneDelegate (+14 more)

### Community 25 - "day_picker_dialog.dart"
Cohesion: 0.04
Nodes (44): _autovalidate, build, _calendarKey, _calendarLandscapeSize, _calendarPortraitSize, color, _counts, createState (+36 more)

### Community 26 - "package:gold_shop_app/data/data.dart"
Cohesion: 0.05
Nodes (25): on, seasonalRefreshEvery, watch, activityPeople, filterActivity, main, main, main (+17 more)

### Community 27 - "export_rows.dart"
Cohesion: 0.04
Nodes (47): base, buildComparison, buildLedger, buildPurchases, bw, c, cells, changeUsd (+39 more)

### Community 28 - "employees_page.dart"
Cohesion: 0.05
Nodes (45): JoinRequest, UnconfirmedStaff, invitesRepoProvider, membersRepoProvider, _redeem, accessUntilLabel, AccessUntilPicker, account (+37 more)

### Community 29 - "invoice_image.dart"
Cohesion: 0.04
Nodes (40): _brandLine, buildBasketInvoiceSpec, buildInvoiceSpec, buildStatementSpec, cid, debts, deliver, delivery (+32 more)

### Community 30 - "StatelessWidget"
Cohesion: 0.04
Nodes (45): _PieceRow, _SettleBox, Extension on SmallText, AppInput, Badge2, CardTitle, ErrText, Field (+37 more)

### Community 31 - "free_explainer.dart"
Cohesion: 0.04
Nodes (44): _apps, _AppScreen, at, badge, _bar, build, _c, caption (+36 more)

### Community 32 - "ConsumerState"
Cohesion: 0.06
Nodes (32): build, createState, DesktopFormDialogHost, _DesktopFormDialogHostState, _open, provider, _show, AdminScreen (+24 more)

### Community 33 - "write_lock.dart"
Cohesion: 0.05
Nodes (40): activeGraceUntil, _change, clock, clockMessageAr, clockSkew, code, currentBuild, devAccess (+32 more)

### Community 34 - "update_service.dart"
Cohesion: 0.05
Nodes (43): build, buildOf, check, client, comingSoon, currentVersion, downloadPageUrl, downloadUrl (+35 more)

### Community 35 - "doc_image.dart"
Cohesion: 0.05
Nodes (39): align, bd, bg, _C, card, cardTop, dark, decodeLogo (+31 more)

### Community 36 - "display_currency.dart"
Cohesion: 0.05
Nodes (35): amt, c, cashLine, child, createState, cur, DispCur, DisplayCurrencyScope (+27 more)

### Community 37 - "preview_test.dart"
Cohesion: 0.05
Nodes (36): main, _mb, pump, authenticate, available, base, canInstallPackages, _desktop (+28 more)

### Community 38 - "exchange_view.dart"
Cohesion: 0.06
Nodes (40): build, displayCurrencyProvider, pricesStateProvider, initState, _autoPrice, build, _busy, _calc (+32 more)

### Community 39 - "feature_store.dart"
Cohesion: 0.05
Nodes (38): apply, autoPrices, customOrders, defaultOpen, effective, Features, FeatureStore, _fetchedAt (+30 more)

### Community 40 - "Win32Window"
Cohesion: 0.07
Nodes (18): FlutterWindow::OnCreate(), Win32Window::Destroy(), Win32Window::GetClientArea(), Win32Window::OnCreate(), Win32Window::Show(), EnableNonClientDpiScaling, Scale(), Win32Window (+10 more)

### Community 41 - "debt_forms.dart"
Cohesion: 0.05
Nodes (37): customersRepoProvider, _save, a, _amount, _amounts, build, _busy, createState (+29 more)

### Community 42 - "fake_tools.dart"
Cohesion: 0.05
Nodes (36): OrdersRepository, PiecesRepository, ScrapRepository, WorkshopRepository, FakeBackend, available, b, delete (+28 more)

### Community 43 - "settings.dart"
Cohesion: 0.06
Nodes (34): autoRefresh, code, convSide, copyWith, currencyRate, defaultRate, DisplayCurrencyX, expenseCategories (+26 more)

### Community 44 - "live_prices_service.dart"
Cohesion: 0.05
Nodes (37): PriceSnapshotsRepository, PricesService, SettingsRepository, FakePricesService, _FakeSettings, _FakeSnapshots, PricesState, c (+29 more)

### Community 45 - "orders_view.dart"
Cohesion: 0.06
Nodes (35): OrderKind, ShopOrder, ordersRepoProvider, _advance, _busy, createState, _delete, _deposit (+27 more)

### Community 46 - "prices_card.dart"
Cohesion: 0.05
Nodes (34): b, _busy, chevron, _cream, createState, didUpdateWidget, dispose, _err (+26 more)

### Community 47 - "shopConfigProvider"
Cohesion: 0.08
Nodes (31): shopConfigProvider, AboutPage, _AboutPageState, build, _check, _checking, _CheckResult, createState (+23 more)

### Community 48 - "sale.dart"
Cohesion: 0.05
Nodes (34): calc_, copyWith, counts, create, createdAt, createdBy, createdByEmail, customerId (+26 more)

### Community 49 - "admin_screen.dart"
Cohesion: 0.06
Nodes (32): LicenseType, adminRepoProvider, seasonalThemeStoreProvider, _save, adminRun, _busy, createState, dispose (+24 more)

### Community 50 - "settings_providers.dart"
Cohesion: 0.06
Nodes (27): WhatsNewItem, UpdateChecker, _askNewPin, build, createState, _done, _err, _first (+19 more)

### Community 51 - "return"
Cohesion: 0.06
Nodes (31): d, digits, filterCustomers, invoiceText, null, open, owed, q (+23 more)

### Community 52 - "backup_files.dart"
Cohesion: 0.06
Nodes (32): a, add, backupStamp, BackupZip, base, blank, body, book (+24 more)

### Community 53 - "admin_backend.dart"
Cohesion: 0.06
Nodes (32): LicenseState, approveUser, authEvents, clock, confirmEmail, current, db, _hub (+24 more)

### Community 54 - "numbersMaskedProvider"
Cohesion: 0.08
Nodes (31): StatementLine, numbersMaskedProvider, workshopRepoProvider, build, CustomerPickerField, customersProvider, _DraftRow, build (+23 more)

### Community 55 - "sales_providers.dart"
Cohesion: 0.07
Nodes (34): todayProvider, BuyMonthNotifier, ReportMonth, allSalesProvider, build, clear, close, create (+26 more)

### Community 56 - "format.dart"
Cohesion: 0.06
Nodes (35): b, body, d, digits, exp, _expand, f2, f4 (+27 more)

### Community 57 - "steps"
Cohesion: 0.08
Nodes (34): job, pool, steps, job, pool, steps, job, pool (+26 more)

### Community 58 - "common.dart"
Cohesion: 0.06
Nodes (34): AppClock, AppClockX, b, code, contains, DateRange, day, dtOrNull (+26 more)

### Community 59 - "drafts_preview_test.dart"
Cohesion: 0.06
Nodes (30): f, families, icons, _loadFonts, main, out, plex, pump (+22 more)

### Community 60 - "package:flutter/services.dart"
Cohesion: 0.07
Nodes (18): ch, main, bytes, d, deliver, _DiskBundle, l, load (+10 more)

### Community 61 - "models/prices.dart"
Cohesion: 0.06
Nodes (30): convSide, copyWith, fallbackNotice, formatChanged, formatChangedMessage, fromJson, fromKey, fromRow (+22 more)

### Community 62 - "app_updater.dart"
Cohesion: 0.06
Nodes (29): canInstallPackages, _channel, clean, download, downloadDir, DownloadProgress, exitApp, file (+21 more)

### Community 63 - "expenses_page.dart"
Cohesion: 0.07
Nodes (31): build, LiraAmount, Expense, expensesRepoProvider, shopSettingsProvider, SelKaratNotifier, _autoPrice, _add (+23 more)

### Community 64 - "prices_page.dart"
Cohesion: 0.07
Nodes (31): DisplayCurrency, PricesSourcePref, _c, createState, _ctl, current, d, dispose (+23 more)

### Community 65 - "login_screen.dart"
Cohesion: 0.07
Nodes (28): authServiceProvider, authStateProvider, build, _busy, _code, createState, dispose, _email (+20 more)

### Community 66 - "package:material_ui/material_ui.dart"
Cohesion: 0.07
Nodes (17): atLogin, authRedirect, build, buildRouter, dispose, refresh, settingsNav, SplashScreen (+9 more)

### Community 67 - "license_gate.dart"
Cohesion: 0.08
Nodes (30): initState, LicenseCheck, LicenseInfo, licenseServiceProvider, licenseStateProvider, writeLockProvider, writeLockReasonProvider, build (+22 more)

### Community 68 - "settings_screen.dart"
Cohesion: 0.06
Nodes (19): badge, chevron, createState, _EyeToggle, _Group, _GroupTile, icon, id (+11 more)

### Community 69 - "numbers.dart"
Cohesion: 0.07
Nodes (25): align, child, children, color, gap, grams, label, mode (+17 more)

### Community 70 - "deploy-functions.yml"
Cohesion: 0.07
Nodes (29): concurrency, cancel-in-progress, group, env, runs-on, steps, timeout-minutes, ALL_SECRETS (+21 more)

### Community 71 - "snow_overlay.dart"
Cohesion: 0.07
Nodes (25): build, child, createState, didChangeAppLifecycleState, dispose, enabled, _Flake, flakeCount (+17 more)

### Community 72 - "sale_drafts.dart"
Cohesion: 0.07
Nodes (25): alive, customerId, date, dateAuto, eurText, feeText, feeUsd, hasContent (+17 more)

### Community 73 - "app_lock.dart"
Cohesion: 0.07
Nodes (24): _auth, authenticate, _available, _bio, BiometricKind, _busy, checkPin, _config (+16 more)

### Community 74 - "backup_data.dart"
Cohesion: 0.07
Nodes (28): BackupData, BackupTable, balances, byDate, closes, collectBackup, columns, cust (+20 more)

### Community 75 - "admin_members.dart"
Cohesion: 0.08
Nodes (26): AdminMember, PendingUser, ShopLicense, _act, _addMember, _AddMemberSheet, _AddMemberSheetState, _approve (+18 more)

### Community 76 - "sync_queue.dart"
Cohesion: 0.08
Nodes (26): attempts, data, dir, enqueue, error, _f, FileStore, flush (+18 more)

### Community 77 - "piece_name_field.dart"
Cohesion: 0.08
Nodes (22): _addNew, _category, controller, createState, dispose, onClear, onPick, onTap (+14 more)

### Community 78 - "whats_new_sheet.dart"
Cohesion: 0.08
Nodes (21): whatsNewProvider, build, createState, _ctl, dispose, _ended, _exists, _failed (+13 more)

### Community 79 - "words.dart"
Cohesion: 0.07
Nodes (25): _below1000, c, dayNameAr, daysAr, gi, h, _hunds, i (+17 more)

### Community 80 - "sale_card.dart"
Cohesion: 0.09
Nodes (22): build, CustomerDetailScreen, customerDebtsProvider, customerProvider, customerPurchasesProvider, customerSalesProvider, mainSegmentProvider, build (+14 more)

### Community 81 - "xlsx_report.dart"
Cohesion: 0.07
Nodes (24): all, blank, book, buildLedgerXlsx, _cell, cm, d2, _fill (+16 more)

### Community 82 - "payments.dart"
Cohesion: 0.07
Nodes (25): amount, approx, b, code, fromCode, fromJson, fromKey, isChange (+17 more)

### Community 83 - "header_chips.dart"
Cohesion: 0.09
Nodes (23): AccountChip, _AccountSheet, _AccountSheetState, build, _busy, child, createState, expand (+15 more)

### Community 84 - "exchange_logic.dart"
Cohesion: 0.07
Nodes (24): buildExchange, d, difference, direct, ex, excess, excessGrams, excessPerGram (+16 more)

### Community 85 - "package:gold_shop_app/core/widgets/display_currency.dart"
Cohesion: 0.08
Nodes (21): alerts, build, _num, priceAlertHits, priceAlertHitsProvider, PriceAlertStrip, priceHitText, ps (+13 more)

### Community 86 - "locked_tool.dart"
Cohesion: 0.08
Nodes (23): about, build, child, createState, _down, icon, LockBadge, locked (+15 more)

### Community 87 - "storage.dart"
Cohesion: 0.08
Nodes (24): FakeStorageService, critPct, dataBytes, dbBytes, fromJson, level, limitBytes, logsBytes (+16 more)

### Community 88 - "cash_logic.dart"
Cohesion: 0.08
Nodes (25): _allBuckets, alwaysShown, bucketKeyOf, cashBuckets, cashDiff, closeDifferences, currency, diffText (+17 more)

### Community 89 - "zakat_logic.dart"
Cohesion: 0.08
Nodes (25): approx, code, computeZakat, due, missingForNisab, name, nisab, p (+17 more)

### Community 90 - "sp_today.dart"
Cohesion: 0.08
Nodes (21): byKarat, _card, _comment, detail, fetch, _card, _faq, _noise (+13 more)

### Community 91 - "customer_detail_screen.dart"
Cohesion: 0.09
Nodes (10): Debt, customerId, debt, onEdit, onInvoice, sale, _SaleTile, _share (+2 more)

### Community 92 - "steps"
Cohesion: 0.08
Nodes (24): runs-on, steps, timeout-minutes, concurrency, cancel-in-progress, group, jobs, check (+16 more)

### Community 93 - "calc.dart"
Cohesion: 0.08
Nodes (22): base, calc_, count, f, fee, feeGrams, finite, grossGrams (+14 more)

### Community 94 - "State"
Cohesion: 0.13
Nodes (22): SlidingBranchContainer, _SlidingBranchContainerState, GoldLogo, _GoldLogoState, PasswordField, _PasswordFieldState, RoundIconButton, _RoundIconButtonState (+14 more)

### Community 95 - "customer_records.dart"
Cohesion: 0.08
Nodes (24): Sale, again, build, _busy, confirmDeleteCustomer, createState, _date, dispose (+16 more)

### Community 96 - "admin_presence.dart"
Cohesion: 0.09
Nodes (22): PresenceEntry, ago, b, build, createState, d, didChangeAppLifecycleState, dispose (+14 more)

### Community 97 - "cash_close_page.dart"
Cohesion: 0.11
Nodes (21): cashClosesRepoProvider, CashBucket, bucket, _BucketRow, _BucketRowState, build, CashClosePage, _CashClosePageState (+13 more)

### Community 98 - "telegram_fx.dart"
Cohesion: 0.09
Nodes (21): FxRate, buy, FxFormatError, FxMissing, FxOk, FxParse, fxPostTitle, hashCode (+13 more)

### Community 99 - "home_header.dart"
Cohesion: 0.09
Nodes (14): activeSeasonalThemeProvider, SaleDraft, monthNetProvider, _delete, draft, locked, onDelete, onOpened (+6 more)

### Community 100 - "pill_button.dart"
Cohesion: 0.08
Nodes (23): build, busy, createState, didChangeDependencies, didUpdateWidget, dispose, expand, fontSize (+15 more)

### Community 101 - "report_stats.dart"
Cohesion: 0.08
Nodes (23): byI, byK, compare, d, expenses, grossProfit, ItemRank, items (+15 more)

### Community 102 - "account_sheets.dart"
Cohesion: 0.09
Nodes (23): AccountCard, _authErr, build, _busy, controller, createState, ctx, dispose (+15 more)

### Community 103 - "write_lock_ui_test.dart"
Cohesion: 0.09
Nodes (18): main, t0, main, authenticate, available, b, graceTests, l (+10 more)

### Community 104 - "customer_picker.dart"
Cohesion: 0.10
Nodes (20): accent, _AddNew, _Chosen, createState, digits, dispose, id, matchCustomers (+12 more)

### Community 105 - "core/config/shop_config.dart"
Cohesion: 0.09
Nodes (17): colors, copyWith, customerNo, fromJson, googleEnabled, hasBackend, hasHub, _hex (+9 more)

### Community 106 - "showcase.dart"
Cohesion: 0.09
Nodes (14): active, email, isShowcase, matches, password, _seedDay, Showcase, start (+6 more)

### Community 107 - "VoidCallback"
Cohesion: 0.09
Nodes (16): build, CloseX, onPressed, withCloseX, build, CategoryChips, onChanged, onTap (+8 more)

### Community 108 - "whats_new_store.dart"
Cohesion: 0.09
Nodes (21): apply, build, _hub, items, _key, load, markSeen, _save (+13 more)

### Community 109 - "piece_form.dart"
Cohesion: 0.10
Nodes (21): build, _busy, _cameraAvailableProvider, _category, createState, dispose, _err, _karat (+13 more)

### Community 110 - "sales_screen.dart"
Cohesion: 0.09
Nodes (13): _BarDelegate, _buyFormKey, createState, _desktop, dispose, maxExtent, minExtent, _saleFormKey (+5 more)

### Community 111 - "dependencies"
Cohesion: 0.09
Nodes (23): dependencies, cupertino_icons, drift, drift_flutter, excel, flutter_riverpod, go_router, http (+15 more)

### Community 112 - "index.ts"
Cohesion: 0.16
Nodes (20): CORS, cronSecret(), fetchFx(), get(), jumped(), memo, near(), page() (+12 more)

### Community 113 - "lock_gate.dart"
Cohesion: 0.10
Nodes (18): AuthRefresh, AppLockController, _bio, _c, child, controller, _Cover, createState (+10 more)

### Community 114 - "month_chart.dart"
Cohesion: 0.09
Nodes (19): build, c, chartValue, geometry, masked, MonthChart, monthRow, negBottom (+11 more)

### Community 115 - "purchases.dart"
Cohesion: 0.09
Nodes (20): avg, boughtV, boughtW, date, diff, extra, m, MonthSale (+12 more)

### Community 116 - "gold_logo.dart"
Cohesion: 0.09
Nodes (21): _angle, animate, aspect, _bandProgress, _bandShader, _bandVisible, _baseShader, build (+13 more)

### Community 117 - "admin_password.dart"
Cohesion: 0.10
Nodes (20): AdminAccountMenu, build, _busy, _confirm, confirmed, createState, dispose, email (+12 more)

### Community 118 - "lock_store.dart"
Cohesion: 0.10
Nodes (20): any, biometric, _cfg, copyWith, _defaultFile, face, FileLockStore, finger (+12 more)

### Community 119 - "src/prices.dart"
Cohesion: 0.09
Nodes (21): buy, byKarat, fromJson, GoldPrices, hashCode, KaratPrice, karats, operator (+13 more)

### Community 120 - "main.dart"
Cohesion: 0.10
Nodes (7): build, ConfigErrorApp, info, main, overrides, shop, ShowcaseHost

### Community 121 - "DateTime"
Cohesion: 0.14
Nodes (7): _as_bool(), file_required(), parse_override(), find(), load(), pubspec_build(), save()

### Community 122 - "reports_screen.dart"
Cohesion: 0.11
Nodes (13): exportDataProvider, runExport, fileDeliveryProvider, _Body, build, _Card, child, cur (+5 more)

### Community 123 - "export_service.dart"
Cohesion: 0.10
Nodes (13): c, cu, customers, e, emit, expenses, message, ok (+5 more)

### Community 124 - "free_logic.dart"
Cohesion: 0.10
Nodes (16): enable, permission, d, days, expired, fraction, FreeLeft, freePeriod (+8 more)

### Community 125 - "number_mask.dart"
Cohesion: 0.10
Nodes (19): build, child, createState, dispose, HiddenDataCard, hiddenDataText, listsHidden, m (+11 more)

### Community 126 - "password_field.dart"
Cohesion: 0.10
Nodes (14): autofillHints, build, controller, createState, decoration, fieldKey, focusNode, hideLabel (+6 more)

### Community 127 - "with"
Cohesion: 0.17
Nodes (21): steps, GH_TOKEN, SITE_TOKEN, T, steps, steps, env, id (+13 more)

### Community 128 - "desktop_panel.dart"
Cohesion: 0.11
Nodes (14): BottomNav, build, _icon, index, locked, onTap, tabs, build (+6 more)

### Community 129 - "privacy_mode_test.dart"
Cohesion: 0.10
Nodes (18): _asDeveloper, authenticate, available, _count, _devMember, _leaks, main, _num (+10 more)

### Community 130 - "parsers.ts"
Cohesion: 0.11
Nodes (20): Fx, FX_CARD, FX_FAQ, FxParse, Gold, KaratPrice, KARATS, normDigits() (+12 more)

### Community 131 - "FlutterWindow"
Cohesion: 0.11
Nodes (6): FlutterWindow::OnDestroy(), FlutterWindow, flutter_controller_, FlutterWindow::FlutterWindow(), project_, Win32Window::OnDestroy()

### Community 132 - "stock_page.dart"
Cohesion: 0.11
Nodes (18): canEdit, _commit, confirmSave, createState, _ctl, dispose, _draft, _fmt (+10 more)

### Community 133 - "workshop_screen.dart"
Cohesion: 0.11
Nodes (16): build, createState, _examples, last, _locked, _lockedTap, _MoveLook, name (+8 more)

### Community 134 - "required"
Cohesion: 0.10
Nodes (20): default, description, type, android_preview, required, shop, on, push (+12 more)

### Community 135 - "storage_page.dart"
Cohesion: 0.12
Nodes (14): storageServiceProvider, _backup, _busy, createState, _keepDays, _keepLabel, _offerBackup, _prune (+6 more)

### Community 136 - "seasonal_theme.dart"
Cohesion: 0.11
Nodes (16): ShopTokensX, buildShopTheme, copyWith, id, lerp, nameAr, palette, parse (+8 more)

### Community 137 - "adaptive.dart"
Cohesion: 0.11
Nodes (15): barrierDismissible, build, closeButton, closeInset, createState, cursor, desktopBreakpoint, desktopDialogWidth (+7 more)

### Community 138 - "derive_android_key.py"
Cohesion: 0.18
Nodes (5): derive(), Drbg, is_probable_prime(), main(), prime()

### Community 139 - "seasonal_theme_store.dart"
Cohesion: 0.11
Nodes (17): active, current, enabled, hashCode, _hub, _key, load, operator (+9 more)

### Community 140 - "plan_switches_test.dart"
Cohesion: 0.11
Nodes (14): main, make, sp, tg, _allKeys, b, _basic, _basicShop (+6 more)

### Community 141 - "privacy_lists_test.dart"
Cohesion: 0.11
Nodes (17): _asDeveloper, authenticate, available, _demoNames, _devMember, _hidden, main, _nameLeaks (+9 more)

### Community 142 - "admin_events.dart"
Cohesion: 0.12
Nodes (14): AuthEvent, AuthEventsSection, _AuthEventsSectionState, build, createState, _days, dispose, e (+6 more)

### Community 143 - "String"
Cohesion: 0.14
Nodes (6): Extension on String, after, all, fetchAllRows, pageSize, OpenSaleCardNotifier

### Community 144 - "app.dart"
Cohesion: 0.12
Nodes (12): build, createState, didChangeAppLifecycleState, dispose, GoldShopApp, _GoldShopAppState, _midnight, _recheck (+4 more)

### Community 145 - "liberation_ribbon.dart"
Cohesion: 0.11
Nodes (15): build, _center, child, _edge, LiberationRibbon, _n, _normal, _p0 (+7 more)

### Community 146 - "snow_cap.dart"
Cohesion: 0.11
Nodes (15): build, buildPath, child, fillColor, _forSize, h, paint, _path (+7 more)

### Community 147 - "export_models.dart"
Cohesion: 0.11
Nodes (17): c, compareSales, customerNameOf, customerNames, defaultRate, empty, expenses, itemLabel (+9 more)

### Community 148 - "saudi_pay_preview_test.dart"
Cohesion: 0.11
Nodes (17): PayLineRow, f, families, icons, input, _loadFonts, main, openForm (+9 more)

### Community 149 - "zakat_preview_test.dart"
Cohesion: 0.11
Nodes (16): authenticate, available, f, families, icons, _loadFonts, main, out (+8 more)

### Community 150 - "export_card.dart"
Cohesion: 0.12
Nodes (15): ExportKind, ExportOutcome, build, _busy, createState, didUpdateWidget, ExportCard, _ExportCardState (+7 more)

### Community 151 - "file_delivery.dart"
Cohesion: 0.13
Nodes (13): base, cancelled, deliver, DeliveryResult, FileDelivery, _isDesktop, message, path (+5 more)

### Community 152 - "free_version_page.dart"
Cohesion: 0.12
Nodes (14): _bar, c, createState, dispose, _done, _error, FreeVersionPage, _FreeVersionPageState (+6 more)

### Community 153 - "android"
Cohesion: 0.12
Nodes (17): if, needs, permissions, runs-on, timeout-minutes, jobs, android, prepare (+9 more)

### Community 154 - "piece_art.dart"
Cohesion: 0.12
Nodes (16): PieceCategory, _band, _bead, _beads, build, category, _dark, _fill (+8 more)

### Community 155 - "workshop_rates_preview_test.dart"
Cohesion: 0.12
Nodes (16): authenticate, available, f, families, icons, _loadFonts, main, out (+8 more)

### Community 156 - "web_lock_web.dart"
Cohesion: 0.13
Nodes (12): authenticate, available, WebPasskeyBiometric, authenticate, available, _g, loadConfig, loadPinHash (+4 more)

### Community 157 - "shell.dart"
Cohesion: 0.12
Nodes (10): activeIcon, allTabs, AppTab, branch, label, settingsBranch, settingsNav, shell (+2 more)

### Community 158 - "activity_page.dart"
Cohesion: 0.13
Nodes (13): ActivityEntry, _actions, ActivityPage, _ActivityPageState, build, _chips, createState, entry (+5 more)

### Community 159 - "env"
Cohesion: 0.20
Nodes (16): env, ANDROID_KEY_ALIAS, ANDROID_KEY_PASSWORD, ANDROID_KEY_SEED, ANDROID_KEYSTORE_BASE64, ANDROID_KEYSTORE_PASSWORD, BUILD, REQUIRED (+8 more)

### Community 160 - "required"
Cohesion: 0.12
Nodes (16): default, description, type, android_preview, required, shop, on, workflow_dispatch (+8 more)

### Community 161 - "static const"
Cohesion: 0.12
Nodes (13): admin, customers, login, main, reports, Routes, settings, splash (+5 more)

### Community 162 - "core/theme/app_theme.dart"
Cohesion: 0.12
Nodes (13): AppFonts, base, body, buildTheme, c, copyWith, heading, lerp (+5 more)

### Community 163 - "web_token_web.dart"
Cohesion: 0.16
Nodes (12): _autoAsk, _permission, _supported, _token, webPushAutoAsk, webPushPermission, webPushSupported, webPushToken (+4 more)

### Community 164 - "piece.dart"
Cohesion: 0.13
Nodes (14): category, copyWith, createdAt, id, karat, labelAr, makingUsd, name (+6 more)

### Community 165 - "tab_transitions.dart"
Cohesion: 0.14
Nodes (10): _anim, build, children, createState, currentIndex, didUpdateWidget, dispose, _enterSide (+2 more)

### Community 166 - "free_version.dart"
Cohesion: 0.14
Nodes (12): FreeVersionService, FakeFreeVersionService, _ch, expiry, _hasProfile, isIos, kRenewShortcutName, platformFreeVersion (+4 more)

### Community 167 - "test_release_policy.py"
Cohesion: 0.15
Nodes (4): _int(), next_min_build(), NextMinBuild, OverrideParsing

### Community 168 - "utils.cpp"
Cohesion: 0.18
Nodes (4): wWinMain(), CreateAndAttachConsole(), GetCommandLineArguments(), Utf8FromUtf16()

### Community 169 - "support_chat_page.dart"
Cohesion: 0.15
Nodes (12): _Bubble, build, _busy, createState, dispose, _error, initState, m (+4 more)

### Community 171 - "manifest.json"
Cohesion: 0.14
Nodes (13): background_color, dir, display, icons, id, lang, name, orientation (+5 more)

### Community 172 - "customer_form.dart"
Cohesion: 0.15
Nodes (11): Customer, build, createState, customer, dispose, _error, initialName, _name (+3 more)

### Community 173 - "pin_pad.dart"
Cohesion: 0.15
Nodes (11): biometricLabel, _buf, build, createState, didUpdateWidget, dispose, errorTick, onBiometric (+3 more)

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
Nodes (9): ZakatCurrency, createState, _ctls, _cur, dispose, _nisab, _side, _since (+1 more)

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

### Community 188 - "bool get"
Cohesion: 0.18
Nodes (7): _hub, _key, load, store, SupportAccessStore, _visible, watch

### Community 189 - "zatca_qr.dart"
Cohesion: 0.18
Nodes (10): encode, name, out, saudiVat, showcase, tlv, vatNumber, vatOf (+2 more)

### Community 190 - "write_lock_test.dart"
Cohesion: 0.18
Nodes (10): advance, c, l, load, main, _newer, now, s (+2 more)

### Community 193 - "slide_transitions.dart"
Cohesion: 0.20
Nodes (6): kSlideCurve, kSlideDuration, kSlideParallax, slidePageTransitionsTheme, StartSideSlidePageTransitionsBuilder, transitionDuration

### Community 194 - "env"
Cohesion: 0.24
Nodes (10): env, BUILD, REQUIRED, SHOP, SUPABASE_ANON_KEY, SUPABASE_URL, TAG, VERSION (+2 more)

### Community 195 - "steps"
Cohesion: 0.27
Nodes (10): SITE_TOKEN, steps, steps, steps, env, id, if, name (+2 more)

### Community 196 - "core/config/env.dart"
Cohesion: 0.20
Nodes (9): appBuild, demo, Env, n, resolveAppBuild, shop, supabaseAnonKey, supabaseUrl (+1 more)

### Community 197 - "pricesServiceProvider"
Cohesion: 0.20
Nodes (10): pricesServiceProvider, exportOptionsOf, _PriceEditForm, _PriceEditFormState, _refresh, _RefreshButton, _RefreshButtonState, _save (+2 more)

### Community 198 - "dates.dart"
Cohesion: 0.20
Nodes (9): d, hmOf, monthLabel, p, parseYmd, _two, ymdOf, ymOf (+1 more)

### Community 199 - "gold_core/pubspec.yaml"
Cohesion: 0.20
Nodes (9): description, dev_dependencies, lints, test, environment, sdk, name, publish_to (+1 more)

### Community 200 - "dev_access_lock_test.dart"
Cohesion: 0.20
Nodes (9): advance, c, l, load, main, now, s, t (+1 more)

### Community 202 - "home_export_slot.dart"
Cohesion: 0.25
Nodes (6): build, createState, _HomeExport, homeExportSlotBuilder, _HomeExportState, _open

### Community 203 - "CustomPainter"
Cohesion: 0.22
Nodes (8): _RibbonPainter, SnowCapPainter, SnowPainter, _StarPainter, _GPainter, _PieceArtPainter, MonthChartPainter, SalesRingPainter

### Community 205 - "steps"
Cohesion: 0.22
Nodes (9): runs-on, steps, SITE_TOKEN, jobs, deploy, env, name, run (+1 more)

### Community 206 - "make_app_icon.py"
Cohesion: 0.28
Nodes (3): compose(), emblem(), write_ico()

### Community 207 - "dart:math"
Cohesion: 0.25
Nodes (4): _host, main, _rings, _shop

### Community 208 - "release-ios.yml"
Cohesion: 0.29
Nodes (6): gitauth(), publish_site.sh script, concurrency, cancel-in-progress, group, name

### Community 209 - "windows"
Cohesion: 0.25
Nodes (8): run, windows, shell, defaults, if, needs, runs-on, timeout-minutes

### Community 210 - "ios"
Cohesion: 0.25
Nodes (8): if, needs, runs-on, timeout-minutes, jobs, ios, prepare, runs-on

### Community 211 - "with"
Cohesion: 0.25
Nodes (8): with, cache, channel, if-no-files-found, name, path, ref, retention-days

### Community 213 - "piece_logic.dart"
Cohesion: 0.25
Nodes (6): gram, hit, matchPieces, normalizeAr, pieceTotalUsd, words

### Community 214 - "UpdateFlow"
Cohesion: 0.25
Nodes (8): UpdateDownloading, UpdateFailed, UpdateFlow, UpdateFlowInfo, UpdateIdle, UpdateInstalling, UpdateNeedsPermission, UpdateReady

### Community 215 - "dev_dependencies"
Cohesion: 0.25
Nodes (8): dev_dependencies, build_runner, drift_dev, flutter_launcher_icons, flutter_lints, flutter_test, test, sdk

### Community 216 - "flutter"
Cohesion: 0.25
Nodes (8): flutter, assets, fonts, uses-material-design, asset, family, fonts, weight

### Community 217 - "release.yml"
Cohesion: 0.29
Nodes (6): concurrency, cancel-in-progress, group, env, name, permissions

### Community 218 - "publish_ios"
Cohesion: 0.29
Nodes (7): publish_ios, permissions, contents, if, needs, permissions, runs-on

### Community 219 - "outputs"
Cohesion: 0.29
Nodes (7): build, go, required, shop, tag, version, outputs

### Community 220 - "outputs"
Cohesion: 0.29
Nodes (7): build, go, required, shop, tag, version, outputs

### Community 222 - "pubspec.yaml"
Cohesion: 0.29
Nodes (6): description, environment, sdk, name, publish_to, version

### Community 223 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 224 - "List"
Cohesion: 0.33
Nodes (5): dataBackendProvider, _submit, build, SaleDraftsNotifier, LastBasketNotifier

### Community 226 - "web"
Cohesion: 0.40
Nodes (5): web, if, needs, runs-on, timeout-minutes

### Community 227 - "core/widgets/placeholder_view.dart"
Cohesion: 0.40
Nodes (4): build, note, PlaceholderView, title

### Community 228 - "web_token_io.dart"
Cohesion: 0.40
Nodes (4): webPushAutoAsk, webPushPermission, webPushSupported, webPushToken

### Community 229 - "js_num.dart"
Cohesion: 0.40
Nodes (4): f, jsFloorInt, jsIsFinite, jsRound

### Community 230 - "tags"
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

### Community 237 - "ActivityRepository"
Cohesion: 0.67
Nodes (3): ActivityRepository, _FakeActivity, _RemoteActivity

### Community 238 - "AdminRepository"
Cohesion: 0.67
Nodes (3): AdminRepository, FakeAdminRepository, SupabaseAdminRepository

### Community 239 - "InvitesRepository"
Cohesion: 0.67
Nodes (3): InvitesRepository, FakeInvitesRepository, SupabaseInvitesRepository

### Community 240 - "LicenseService"
Cohesion: 0.67
Nodes (3): LicenseService, FakeLicenseService, SupabaseLicenseService

### Community 241 - "SupportAccessService"
Cohesion: 0.67
Nodes (3): SupportAccessService, FakeSupportAccess, SupabaseSupportAccess

### Community 242 - "SyncService"
Cohesion: 0.67
Nodes (3): SyncService, FakeSyncService, SyncEngine

### Community 243 - "PushService"
Cohesion: 0.67
Nodes (3): FakePush, PushService, SupabasePush

### Community 244 - "SupportChatService"
Cohesion: 0.67
Nodes (3): FakeSupportChat, SupabaseSupportChat, SupportChatService

## Knowledge Gaps
- **3965 isolated node(s):** `accounts`, `activity`, `activityT`, `add`, `addDebt` (+3960 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 4663 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **26 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `jobs` connect `android` to `release.yml`, `web`, `windows`?**
  _High betweenness centrality (0.018) - this node is a cross-community bridge._
- **What connects `accounts`, `activity`, `activityT` to the rest of the system?**
  _3965 weakly-connected nodes found - possible missing edges._
- **Should `fake_backend.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.01203118698749832 - nodes in this community are weakly interconnected._
- **Why does `jobs` connect `ios` to `release-ios.yml`, `publish_ios`?**
  _High betweenness centrality (0.015) - this node is a cross-community bridge._
- **Should `contracts.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.018018018018018018 - nodes in this community are weakly interconnected._
- **Why does `windows` connect `windows` to `android`, `with`, `env`?**
  _High betweenness centrality (0.011) - this node is a cross-community bridge._
- **Should `supabase_backend.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.020146520146520148 - nodes in this community are weakly interconnected._