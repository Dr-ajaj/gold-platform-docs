# Graph Report - gold-market  (2026-12-21)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 629 nodes · 784 edges · 39 communities (30 shown, 9 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 2 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- store.dart
- models.dart
- widgets.dart
- shine_logo.dart
- app_lock.dart
- lock_store.dart
- pubspec.yaml
- theme.dart
- lock_ui.dart
- account_screen.dart
- web_lock_web.dart
- steps
- derive_android_key.py
- reviews_screen.dart
- tools_screen.dart
- AppDelegate
- main.dart
- StatelessWidget
- search_screen.dart
- State
- sha256.dart
- manifest.json
- bookings_screen.dart
- shop_screen.dart
- item_screen.dart
- home_screen.dart
- package:material_ui/material_ui.dart
- booking_review_test.dart
- analysis_options.yaml
- models.dart
- store.dart
- MainActivity.kt
- _LockGateState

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
- `WebPasskeyBiometric` --implements--> `BiometricAuth`  [EXTRACTED]
  lib/src/lock/web_lock_io.dart → lib/src/lock/app_lock.dart
- `WebPasskeyBiometric` --implements--> `BiometricAuth`  [EXTRACTED]
  lib/src/lock/web_lock_web.dart → lib/src/lock/app_lock.dart
- `WebLockStore` --inherits--> `InMemoryLockStore`  [EXTRACTED]
  lib/src/lock/web_lock_io.dart → lib/src/lock/lock_store.dart

## Import Cycles
- None detected.

## Communities (39 total, 9 thin omitted)

### Community 0 - "store.dart"
Cohesion: 0.04
Nodes (49): activeBookingFor, addReview, avgGram, b, book, bookings, c, cancel (+41 more)

### Community 1 - "models.dart"
Cohesion: 0.05
Nodes (28): acceptsBooking, active, AppUser, bookingHours, BookingStatus, BookingStatusX, Category, CategoryX (+20 more)

### Community 2 - "widgets.dart"
Cohesion: 0.05
Nodes (28): action, bg, border, build, child, _color, _fg, go (+20 more)

### Community 3 - "shine_logo.dart"
Cohesion: 0.06
Nodes (25): _blur, build, _c, child, createState, _cx, delay, dispose (+17 more)

### Community 4 - "app_lock.dart"
Cohesion: 0.06
Nodes (26): AppLockController, _auth, authenticate, _available, _bio, BiometricKind, _busy, checkPin (+18 more)

### Community 5 - "lock_store.dart"
Cohesion: 0.08
Nodes (21): any, biometric, _cfg, copyWith, _defaultFile, face, FileLockStore, finger (+13 more)

### Community 6 - "pubspec.yaml"
Cohesion: 0.07
Nodes (26): dependencies, cupertino_icons, flutter, local_auth, material_ui, path_provider, qr_flutter, description (+18 more)

### Community 7 - "theme.dart"
Cohesion: 0.08
Nodes (22): base, bg, buildTheme, C, card, card2, copyWith, danger (+14 more)

### Community 8 - "lock_ui.dart"
Cohesion: 0.08
Nodes (22): appLock, _bio, biometricLabel, _buf, build, _c, child, controller (+14 more)

### Community 9 - "account_screen.dart"
Cohesion: 0.09
Nodes (21): build, code, createState, _delete, dispose, _edit, _go, kind (+13 more)

### Community 10 - "web_lock_web.dart"
Cohesion: 0.10
Nodes (18): BiometricAuth, LocalAuthBiometric, authenticate, available, WebPasskeyBiometric, _auth, authenticate, available (+10 more)

### Community 11 - "steps"
Cohesion: 0.09
Nodes (21): runs-on, steps, CL, jobs, build, name, on, push (+13 more)

### Community 12 - "derive_android_key.py"
Cohesion: 0.15
Nodes (5): derive(), Drbg, is_probable_prime(), main(), prime()

### Community 13 - "reviews_screen.dart"
Cohesion: 0.11
Nodes (18): Booking, booking, build, comment, createState, dispose, onTap, r (+10 more)

### Community 14 - "tools_screen.dart"
Cohesion: 0.12
Nodes (18): build, createState, dispose, from, gram, karat, _karats, KaratScreen (+10 more)

### Community 15 - "AppDelegate"
Cohesion: 0.12
Nodes (6): Flutter, AppDelegate, SceneDelegate, RunnerTests, Testing, UIKit

### Community 16 - "main.dart"
Cohesion: 0.11
Nodes (5): build, GoldMarketApp, main, Shell, _tabs

### Community 17 - "StatelessWidget"
Cohesion: 0.13
Nodes (14): AccountScreen, SecurityScreen, CardBox, DemoBanner, GoldButton, ItemCard, ItemGrid, KV (+6 more)

### Community 18 - "search_screen.dart"
Cohesion: 0.15
Nodes (12): build, cat, category, createState, dispose, initState, karat, q (+4 more)

### Community 19 - "State"
Cohesion: 0.20
Nodes (12): BookingsScreen, _BookingsScreenState, FavoritesScreen, _FavoritesScreenState, LockScreen, _LockScreenState, _NewPinSheet, _NewPinSheetState (+4 more)

### Community 20 - "sha256.dart"
Cohesion: 0.15
Nodes (10): bitLen, data, h, _k, map, msg, padded, _rotr (+2 more)

### Community 21 - "manifest.json"
Cohesion: 0.18
Nodes (10): background_color, description, display, icons, name, orientation, prefer_related_applications, short_name (+2 more)

### Community 22 - "bookings_screen.dart"
Cohesion: 0.20
Nodes (6): _active, build, createState, dispose, initState, _t

### Community 23 - "shop_screen.dart"
Cohesion: 0.22
Nodes (8): Shop, build, cat, createState, _report, shop, ShopScreen, _ShopScreenState

### Community 24 - "item_screen.dart"
Cohesion: 0.22
Nodes (5): _book, build, item, ItemScreen, Item

### Community 25 - "home_screen.dart"
Cohesion: 0.22
Nodes (4): build, HomeScreen, onAllShops, _price

### Community 26 - "package:material_ui/material_ui.dart"
Cohesion: 0.29
Nodes (5): build, city, createState, sort, verifiedOnly

### Community 28 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 29 - "models.dart"
Cohesion: 0.33
Nodes (4): demoItems, demoShops, _g, kOunceUsd

### Community 30 - "store.dart"
Cohesion: 0.33
Nodes (3): build, createState, shops

## Knowledge Gaps
- **309 isolated node(s):** `activeBookingFor`, `addReview`, `avgGram`, `b`, `book` (+304 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 447 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **9 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `AppLockController` connect `app_lock.dart` to `lock_ui.dart`?**
  _High betweenness centrality (0.023) - this node is a cross-community bridge._
- **What connects `activeBookingFor`, `addReview`, `avgGram` to the rest of the system?**
  _309 weakly-connected nodes found - possible missing edges._
- **Should `store.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.038461538461538464 - nodes in this community are weakly interconnected._
- **Why does `LockStore` connect `lock_store.dart` to `app_lock.dart`?**
  _High betweenness centrality (0.011) - this node is a cross-community bridge._
- **Should `models.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.052564102564102565 - nodes in this community are weakly interconnected._
- **Why does `LockConfig` connect `lock_store.dart` to `app_lock.dart`?**
  _High betweenness centrality (0.008) - this node is a cross-community bridge._
- **Should `widgets.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.05405405405405406 - nodes in this community are weakly interconnected._