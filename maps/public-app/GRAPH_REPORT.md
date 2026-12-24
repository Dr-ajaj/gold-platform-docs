# Graph Report - gold-market  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 692 nodes · 876 edges · 42 communities (31 shown, 11 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 2 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- store.dart
- models.dart
- lock_store.dart
- shine_logo.dart
- widgets.dart
- app_lock.dart
- theme.dart
- lock_ui.dart
- home_screen.dart
- pubspec.yaml
- account_screen.dart
- steps
- derive_android_key.py
- reviews_screen.dart
- tools_screen.dart
- AppDelegate
- main.dart
- StatelessWidget
- State
- web_lock_web.dart
- top_bar.dart
- search_screen.dart
- manifest.json
- bookings_screen.dart
- store.dart
- web_lock_io.dart
- item_screen.dart
- shop_screen.dart
- package:material_ui/material_ui.dart
- widgets.dart
- booking_review_test.dart
- analysis_options.yaml
- MainActivity.kt
- AppLockController
- _LockGateState
- LockConfig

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

## Communities (42 total, 11 thin omitted)

### Community 0 - "store.dart"
Cohesion: 0.03
Nodes (56): activeBookingFor, addReview, avgGram, b, book, bookings, budget, c (+48 more)

### Community 1 - "models.dart"
Cohesion: 0.05
Nodes (29): acceptsBooking, active, AppUser, bookingHours, BookingStatus, BookingStatusX, Category, CategoryX (+21 more)

### Community 2 - "lock_store.dart"
Cohesion: 0.05
Nodes (30): any, biometric, _cfg, copyWith, _defaultFile, face, FileLockStore, finger (+22 more)

### Community 3 - "shine_logo.dart"
Cohesion: 0.06
Nodes (29): _apex, at, bare, _blur, build, _c, child, createState (+21 more)

### Community 4 - "widgets.dart"
Cohesion: 0.06
Nodes (28): action, bg, border, build, child, _color, _fg, go (+20 more)

### Community 5 - "app_lock.dart"
Cohesion: 0.06
Nodes (24): _auth, authenticate, _available, _bio, BiometricKind, _busy, checkPin, _config (+16 more)

### Community 6 - "theme.dart"
Cohesion: 0.06
Nodes (27): base, bg, brand, buildTheme, C, card, card2, copyWith (+19 more)

### Community 7 - "lock_ui.dart"
Cohesion: 0.07
Nodes (24): appLock, _bio, biometricLabel, _buf, build, _c, child, controller (+16 more)

### Community 8 - "home_screen.dart"
Cohesion: 0.07
Nodes (21): asset, at, build, child, createState, _gap, getPreferredSize, _heading (+13 more)

### Community 9 - "pubspec.yaml"
Cohesion: 0.07
Nodes (26): dependencies, cupertino_icons, flutter, local_auth, material_ui, path_provider, qr_flutter, description (+18 more)

### Community 10 - "account_screen.dart"
Cohesion: 0.08
Nodes (20): AccountScreen, build, code, createState, _delete, dispose, _edit, _go (+12 more)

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
Nodes (5): AurelianApp, build, main, Shell, _tabs

### Community 17 - "StatelessWidget"
Cohesion: 0.11
Nodes (18): _FreshPiece, _Mosaic, _Occasions, _Photo, _Rates, SecurityScreen, CardBox, DemoBanner (+10 more)

### Community 18 - "State"
Cohesion: 0.16
Nodes (16): LoginScreen, _LoginScreenState, BookingsScreen, _BookingsScreenState, FavoritesScreen, _FavoritesScreenState, HomeScreen, _HomeScreenState (+8 more)

### Community 19 - "web_lock_web.dart"
Cohesion: 0.16
Nodes (12): _auth, authenticate, available, _g, _get, _kind, loadConfig, loadPinHash (+4 more)

### Community 20 - "top_bar.dart"
Cohesion: 0.13
Nodes (10): bookings, build, city, HeaderActions, HeaderBrand, HeaderCity, kWide, size (+2 more)

### Community 21 - "search_screen.dart"
Cohesion: 0.15
Nodes (12): build, cat, category, createState, dispose, initState, karat, q (+4 more)

### Community 22 - "manifest.json"
Cohesion: 0.18
Nodes (10): background_color, description, display, icons, name, orientation, prefer_related_applications, short_name (+2 more)

### Community 23 - "bookings_screen.dart"
Cohesion: 0.20
Nodes (6): _active, build, createState, dispose, initState, _t

### Community 24 - "store.dart"
Cohesion: 0.22
Nodes (6): build, createState, shops, pickLocation, rangeLabel, _ranges

### Community 25 - "web_lock_io.dart"
Cohesion: 0.22
Nodes (6): BiometricAuth, LocalAuthBiometric, authenticate, available, WebPasskeyBiometric, WebPasskeyBiometric

### Community 26 - "item_screen.dart"
Cohesion: 0.25
Nodes (5): _book, build, item, ItemScreen, Item

### Community 27 - "shop_screen.dart"
Cohesion: 0.25
Nodes (6): Shop, build, cat, createState, _report, shop

### Community 28 - "package:material_ui/material_ui.dart"
Cohesion: 0.29
Nodes (4): demoItems, demoShops, _g, kOunceUsd

### Community 29 - "widgets.dart"
Cohesion: 0.29
Nodes (5): build, city, createState, sort, verifiedOnly

### Community 31 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

## Knowledge Gaps
- **351 isolated node(s):** `activeBookingFor`, `addReview`, `avgGram`, `b`, `book` (+346 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 493 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **11 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `AppLockController` connect `AppLockController` to `app_lock.dart`, `lock_ui.dart`?**
  _High betweenness centrality (0.015) - this node is a cross-community bridge._
- **What connects `activeBookingFor`, `addReview`, `avgGram` to the rest of the system?**
  _351 weakly-connected nodes found - possible missing edges._
- **Should `store.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.03278688524590164 - nodes in this community are weakly interconnected._
- **Why does `LockStore` connect `lock_store.dart` to `app_lock.dart`?**
  _High betweenness centrality (0.008) - this node is a cross-community bridge._
- **Should `models.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.05121951219512195 - nodes in this community are weakly interconnected._
- **Why does `Item` connect `item_screen.dart` to `home_screen.dart`, `models.dart`, `widgets.dart`?**
  _High betweenness centrality (0.008) - this node is a cross-community bridge._
- **Should `lock_store.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.05398110661268556 - nodes in this community are weakly interconnected._