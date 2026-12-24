# Graph Report - gold-market  (2026-12-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 884 nodes · 1180 edges · 50 communities (40 shown, 10 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 2 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- store.dart
- main.dart
- models.dart
- lock_store.dart
- widgets.dart
- shine_logo.dart
- theme.dart
- app_lock.dart
- home_screen.dart
- lock_ui.dart
- glass_nav.dart
- pubspec.yaml
- account_screen.dart
- theme_curtain.dart
- steps
- derive_android_key.py
- reviews_screen.dart
- first_run_screen.dart
- AppDelegate
- tools_screen.dart
- State
- StatelessWidget
- top_bar.dart
- theme.dart
- web_lock_web.dart
- search_screen.dart
- item_screen.dart
- chat_screen.dart
- store.dart
- lamahat_screen.dart
- bookings_screen.dart
- manifest.json
- package:material_ui/material_ui.dart
- web_lock_io.dart
- shop_screen.dart
- analysis_options.yaml
- CustomPainter
- prefs_web.dart
- l10n.dart
- _GlassNavState
- MainActivity.kt
- AppLockController
- _LockGateState

## God Nodes (most connected - your core abstractions)
1. `Drbg` - 8 edges
2. `dependencies` - 7 edges
3. `steps` - 6 edges
4. `with` - 6 edges
5. `AppDelegate` - 5 edges
6. `derive()` - 5 edges
7. `prime()` - 5 edges
8. `Item` - 5 edges
9. `LockStore` - 5 edges
10. `Shop` - 5 edges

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

## Communities (50 total, 10 thin omitted)

### Community 0 - "store.dart"
Cohesion: 0.02
Nodes (76): acceptTerms, activeBookingFor, addReview, avgGram, b, blockedShops, book, bookings (+68 more)

### Community 1 - "main.dart"
Cohesion: 0.05
Nodes (9): AurelianApp, build, main, _nav, Shell, main, st, main (+1 more)

### Community 2 - "models.dart"
Cohesion: 0.04
Nodes (36): acceptsBooking, active, AppUser, area, bookingHours, BookingStatus, BookingStatusX, Category (+28 more)

### Community 3 - "lock_store.dart"
Cohesion: 0.05
Nodes (34): any, biometric, _cfg, copyWith, _defaultFile, face, FileLockStore, finger (+26 more)

### Community 4 - "widgets.dart"
Cohesion: 0.06
Nodes (28): action, bg, border, build, child, _color, _fg, go (+20 more)

### Community 5 - "shine_logo.dart"
Cohesion: 0.06
Nodes (28): _apex, at, bare, _blur, build, _c, child, createState (+20 more)

### Community 6 - "theme.dart"
Cohesion: 0.06
Nodes (29): base, bg, brand, buildTheme, C, card, card2, copyWith (+21 more)

### Community 7 - "app_lock.dart"
Cohesion: 0.06
Nodes (24): _auth, authenticate, _available, _bio, BiometricKind, _busy, checkPin, _config (+16 more)

### Community 8 - "home_screen.dart"
Cohesion: 0.07
Nodes (25): asset, at, build, child, createState, _gap, getPreferredSize, _heading (+17 more)

### Community 9 - "lock_ui.dart"
Cohesion: 0.08
Nodes (24): appLock, _bio, biometricLabel, _buf, build, _c, child, controller (+16 more)

### Community 10 - "glass_nav.dart"
Cohesion: 0.07
Nodes (23): a, badge, build, c, child, color, createState, didUpdateWidget (+15 more)

### Community 11 - "pubspec.yaml"
Cohesion: 0.07
Nodes (26): dependencies, cupertino_icons, flutter, local_auth, material_ui, path_provider, qr_flutter, description (+18 more)

### Community 12 - "account_screen.dart"
Cohesion: 0.08
Nodes (21): AccountScreen, build, code, createState, _delete, dispose, _edit, _go (+13 more)

### Community 13 - "theme_curtain.dart"
Cohesion: 0.09
Nodes (15): build, _c, child, createState, dispose, image, initState, _key (+7 more)

### Community 14 - "steps"
Cohesion: 0.09
Nodes (21): runs-on, steps, CL, jobs, build, name, on, push (+13 more)

### Community 15 - "derive_android_key.py"
Cohesion: 0.15
Nodes (5): derive(), Drbg, is_probable_prime(), main(), prime()

### Community 16 - "reviews_screen.dart"
Cohesion: 0.10
Nodes (19): Booking, booking, build, comment, createState, dispose, onTap, r (+11 more)

### Community 17 - "first_run_screen.dart"
Cohesion: 0.10
Nodes (17): action, _Backdrop, _beige, build, child, _Field, FirstRunScreen, _ink (+9 more)

### Community 18 - "AppDelegate"
Cohesion: 0.12
Nodes (6): Flutter, AppDelegate, SceneDelegate, RunnerTests, Testing, UIKit

### Community 19 - "tools_screen.dart"
Cohesion: 0.12
Nodes (18): build, createState, dispose, from, gram, karat, _karats, KaratScreen (+10 more)

### Community 20 - "State"
Cohesion: 0.16
Nodes (16): LoginScreen, _LoginScreenState, BookingsScreen, _BookingsScreenState, ChatScreen, _ChatScreenState, LamahatScreen, _LamahatScreenState (+8 more)

### Community 21 - "StatelessWidget"
Cohesion: 0.12
Nodes (16): _FreshPiece, _Occasions, _Photo, SecurityScreen, CardBox, DemoBanner, GoldButton, ItemCard (+8 more)

### Community 22 - "top_bar.dart"
Cohesion: 0.12
Nodes (10): bookings, build, city, HeaderActions, HeaderBrand, HeaderCity, kWide, size (+2 more)

### Community 23 - "theme.dart"
Cohesion: 0.16
Nodes (10): build, createState, FavoritesScreen, _FavoritesScreenState, shops, build, city, createState (+2 more)

### Community 24 - "web_lock_web.dart"
Cohesion: 0.18
Nodes (12): _auth, authenticate, available, _g, _get, _kind, loadConfig, loadPinHash (+4 more)

### Community 25 - "search_screen.dart"
Cohesion: 0.15
Nodes (12): build, cat, category, createState, dispose, initState, karat, q (+4 more)

### Community 26 - "item_screen.dart"
Cohesion: 0.15
Nodes (10): bookItem, build, item, ItemScreen, nav, price, s, showMyBookings (+2 more)

### Community 27 - "chat_screen.dart"
Cohesion: 0.15
Nodes (10): build, ChatsScreen, createState, dispose, item, _piece, _send, shop (+2 more)

### Community 28 - "store.dart"
Cohesion: 0.17
Nodes (9): en, s, tr, BlockedScreen, build, ensureTerms, ok, row (+1 more)

### Community 29 - "lamahat_screen.dart"
Cohesion: 0.17
Nodes (8): build, createState, _feed, _muted, _page, _panel, _paused, _round

### Community 30 - "bookings_screen.dart"
Cohesion: 0.18
Nodes (7): _active, build, createState, dispose, initState, openBookings, _t

### Community 31 - "manifest.json"
Cohesion: 0.18
Nodes (10): background_color, description, display, icons, name, orientation, prefer_related_applications, short_name (+2 more)

### Community 32 - "package:material_ui/material_ui.dart"
Cohesion: 0.20
Nodes (5): demoItems, demoShops, _g, kOunceUsd, main

### Community 33 - "web_lock_io.dart"
Cohesion: 0.22
Nodes (6): BiometricAuth, LocalAuthBiometric, authenticate, available, WebPasskeyBiometric, WebPasskeyBiometric

### Community 34 - "shop_screen.dart"
Cohesion: 0.25
Nodes (6): Shop, build, cat, createState, _report, shop

### Community 35 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

### Community 36 - "CustomPainter"
Cohesion: 0.33
Nodes (5): _Edge, _IconP, _Shadow, _Glint, _Curtain

### Community 37 - "prefs_web.dart"
Cohesion: 0.33
Nodes (4): _get, readPrefs, _set, writePrefs

### Community 38 - "l10n.dart"
Cohesion: 0.40
Nodes (3): pickLocation, rangeLabel, _ranges

### Community 39 - "_GlassNavState"
Cohesion: 0.40
Nodes (4): GlassNav, _GlassNavState, ThemeCurtain, _ThemeCurtainState

## Knowledge Gaps
- **468 isolated node(s):** `acceptTerms`, `activeBookingFor`, `addReview`, `avgGram`, `b` (+463 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 624 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **10 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LockStore` connect `lock_store.dart` to `app_lock.dart`?**
  _High betweenness centrality (0.007) - this node is a cross-community bridge._
- **What connects `acceptTerms`, `activeBookingFor`, `addReview` to the rest of the system?**
  _468 weakly-connected nodes found - possible missing edges._
- **Should `store.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.024096385542168676 - nodes in this community are weakly interconnected._
- **Why does `Item` connect `chat_screen.dart` to `home_screen.dart`, `item_screen.dart`, `models.dart`, `widgets.dart`?**
  _High betweenness centrality (0.005) - this node is a cross-community bridge._
- **Should `main.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.0467687074829932 - nodes in this community are weakly interconnected._
- **Should `models.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.04343971631205674 - nodes in this community are weakly interconnected._
- **Should `lock_store.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.047474747474747475 - nodes in this community are weakly interconnected._