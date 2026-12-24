# Graph Report - gold-market  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 762 nodes · 983 edges · 42 communities (33 shown, 9 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 2 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- store.dart
- models.dart
- lock_store.dart
- shine_logo.dart
- app_lock.dart
- widgets.dart
- theme.dart
- home_screen.dart
- web_lock_web.dart
- lock_ui.dart
- pubspec.yaml
- account_screen.dart
- first_run_screen.dart
- steps
- derive_android_key.py
- reviews_screen.dart
- english_test.dart
- AppDelegate
- main.dart
- State
- tools_screen.dart
- StatelessWidget
- top_bar.dart
- search_screen.dart
- l10n.dart
- manifest.json
- bookings_screen.dart
- item_screen.dart
- shop_screen.dart
- analysis_options.yaml
- models.dart
- store.dart
- widgets.dart
- package:material_ui/material_ui.dart
- MainActivity.kt

## God Nodes (most connected - your core abstractions)
1. `Drbg` - 8 edges
2. `dependencies` - 7 edges
3. `steps` - 6 edges
4. `with` - 6 edges
5. `AppDelegate` - 5 edges
6. `derive()` - 5 edges
7. `prime()` - 5 edges
8. `LockStore` - 5 edges
9. `is_probable_prime()` - 4 edges
10. `main()` - 4 edges

## Surprising Connections (you probably didn't know these)
- `WebLockStore` --implements--> `LockStore`  [EXTRACTED]
  lib/src/lock/web_lock_web.dart → lib/src/lock/lock_store.dart
- `WebLockStore` --inherits--> `InMemoryLockStore`  [EXTRACTED]
  lib/src/lock/web_lock_io.dart → lib/src/lock/lock_store.dart
- `WebPasskeyBiometric` --implements--> `BiometricAuth`  [EXTRACTED]
  lib/src/lock/web_lock_io.dart → lib/src/lock/app_lock.dart
- `WebPasskeyBiometric` --implements--> `BiometricAuth`  [EXTRACTED]
  lib/src/lock/web_lock_web.dart → lib/src/lock/app_lock.dart

## Import Cycles
- None detected.

## Communities (42 total, 9 thin omitted)

### Community 0 - "store.dart"
Cohesion: 0.03
Nodes (64): activeBookingFor, addReview, avgGram, b, book, bookings, budget, c (+56 more)

### Community 1 - "models.dart"
Cohesion: 0.05
Nodes (34): acceptsBooking, active, AppUser, area, bookingHours, BookingStatus, BookingStatusX, Category (+26 more)

### Community 2 - "lock_store.dart"
Cohesion: 0.05
Nodes (33): any, biometric, _cfg, copyWith, _defaultFile, face, FileLockStore, finger (+25 more)

### Community 3 - "shine_logo.dart"
Cohesion: 0.06
Nodes (29): _apex, at, bare, _blur, build, _c, child, createState (+21 more)

### Community 4 - "app_lock.dart"
Cohesion: 0.06
Nodes (27): AppLockController, _auth, authenticate, _available, _bio, BiometricKind, _busy, checkPin (+19 more)

### Community 5 - "widgets.dart"
Cohesion: 0.06
Nodes (28): action, bg, border, build, child, _color, _fg, go (+20 more)

### Community 6 - "theme.dart"
Cohesion: 0.06
Nodes (27): base, bg, brand, buildTheme, C, card, card2, copyWith (+19 more)

### Community 7 - "home_screen.dart"
Cohesion: 0.07
Nodes (24): asset, at, build, child, createState, _gap, getPreferredSize, _heading (+16 more)

### Community 8 - "web_lock_web.dart"
Cohesion: 0.09
Nodes (22): BiometricAuth, LocalAuthBiometric, authenticate, available, WebPasskeyBiometric, _auth, authenticate, available (+14 more)

### Community 9 - "lock_ui.dart"
Cohesion: 0.08
Nodes (24): appLock, _bio, biometricLabel, _buf, build, _c, child, controller (+16 more)

### Community 10 - "pubspec.yaml"
Cohesion: 0.07
Nodes (26): dependencies, cupertino_icons, flutter, local_auth, material_ui, path_provider, qr_flutter, description (+18 more)

### Community 11 - "account_screen.dart"
Cohesion: 0.08
Nodes (20): AccountScreen, build, code, createState, _delete, dispose, _edit, _go (+12 more)

### Community 12 - "first_run_screen.dart"
Cohesion: 0.09
Nodes (17): action, _Backdrop, _beige, build, child, _Field, FirstRunScreen, _ink (+9 more)

### Community 13 - "steps"
Cohesion: 0.09
Nodes (21): runs-on, steps, CL, jobs, build, name, on, push (+13 more)

### Community 14 - "derive_android_key.py"
Cohesion: 0.15
Nodes (5): derive(), Drbg, is_probable_prime(), main(), prime()

### Community 15 - "reviews_screen.dart"
Cohesion: 0.10
Nodes (19): Booking, booking, build, comment, createState, dispose, onTap, r (+11 more)

### Community 16 - "english_test.dart"
Cohesion: 0.10
Nodes (3): main, st, main

### Community 17 - "AppDelegate"
Cohesion: 0.12
Nodes (6): Flutter, AppDelegate, SceneDelegate, RunnerTests, Testing, UIKit

### Community 18 - "main.dart"
Cohesion: 0.11
Nodes (4): AurelianApp, build, main, Shell

### Community 19 - "State"
Cohesion: 0.15
Nodes (16): LoginScreen, _LoginScreenState, BookingsScreen, _BookingsScreenState, FavoritesScreen, _FavoritesScreenState, LockGate, _LockGateState (+8 more)

### Community 20 - "tools_screen.dart"
Cohesion: 0.12
Nodes (18): build, createState, dispose, from, gram, karat, _karats, KaratScreen (+10 more)

### Community 21 - "StatelessWidget"
Cohesion: 0.11
Nodes (17): _FreshPiece, _Occasions, _Photo, _Rates, SecurityScreen, CardBox, DemoBanner, GoldButton (+9 more)

### Community 22 - "top_bar.dart"
Cohesion: 0.13
Nodes (10): bookings, build, city, HeaderActions, HeaderBrand, HeaderCity, kWide, size (+2 more)

### Community 23 - "search_screen.dart"
Cohesion: 0.15
Nodes (12): build, cat, category, createState, dispose, initState, karat, q (+4 more)

### Community 24 - "l10n.dart"
Cohesion: 0.18
Nodes (8): pickLocation, rangeLabel, _ranges, build, city, createState, sort, verifiedOnly

### Community 25 - "manifest.json"
Cohesion: 0.18
Nodes (10): background_color, description, display, icons, name, orientation, prefer_related_applications, short_name (+2 more)

### Community 26 - "bookings_screen.dart"
Cohesion: 0.20
Nodes (6): _active, build, createState, dispose, initState, _t

### Community 27 - "item_screen.dart"
Cohesion: 0.25
Nodes (5): _book, build, item, ItemScreen, Item

### Community 28 - "shop_screen.dart"
Cohesion: 0.25
Nodes (6): Shop, build, cat, createState, _report, shop

### Community 29 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 30 - "models.dart"
Cohesion: 0.33
Nodes (4): demoItems, demoShops, _g, kOunceUsd

### Community 31 - "store.dart"
Cohesion: 0.33
Nodes (3): en, s, tr

### Community 32 - "widgets.dart"
Cohesion: 0.40
Nodes (3): build, createState, shops

## Knowledge Gaps
- **385 isolated node(s):** `activeBookingFor`, `addReview`, `avgGram`, `b`, `book` (+380 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 539 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **9 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LockStore` connect `lock_store.dart` to `app_lock.dart`?**
  _High betweenness centrality (0.009) - this node is a cross-community bridge._
- **What connects `activeBookingFor`, `addReview`, `avgGram` to the rest of the system?**
  _385 weakly-connected nodes found - possible missing edges._
- **Should `store.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.02857142857142857 - nodes in this community are weakly interconnected._
- **Why does `LockConfig` connect `app_lock.dart` to `lock_store.dart`?**
  _High betweenness centrality (0.005) - this node is a cross-community bridge._
- **Should `models.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.04541062801932367 - nodes in this community are weakly interconnected._
- **Should `lock_store.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.04983388704318937 - nodes in this community are weakly interconnected._
- **Should `shine_logo.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.05873015873015873 - nodes in this community are weakly interconnected._