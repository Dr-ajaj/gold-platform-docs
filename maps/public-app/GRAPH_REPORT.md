# Graph Report - gold-market  (2026-12-19)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 347 nodes · 437 edges · 19 communities (14 shown, 5 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- widgets.dart
- shop_screen.dart
- models.dart
- store.dart
- tools_screen.dart
- pubspec.yaml
- account_screen.dart
- theme.dart
- AppDelegate
- main.dart
- search_screen.dart
- bookings_screen.dart
- manifest.json
- analysis_options.yaml
- MainActivity.kt

## God Nodes (most connected - your core abstractions)
1. `AppDelegate` - 5 edges
2. `dependencies` - 5 edges
3. `Category` - 4 edges
4. `Item` - 3 edges
5. `Shop` - 3 edges
6. `ShopScreen` - 3 edges
7. `_ShopScreenState` - 3 edges
8. `ShopsScreen` - 3 edges
9. `_ShopsScreenState` - 3 edges
10. `SearchScreen` - 3 edges

## Surprising Connections (you probably didn't know these)
- `GoldMarketApp` --inherits--> `StatelessWidget`  [EXTRACTED]
  lib/main.dart →   _Bridges community 0 → community 9_
- `HomeScreen` --inherits--> `StatelessWidget`  [EXTRACTED]
  lib/src/home_screen.dart →   _Bridges community 0 → community 1_
- `ShopScreen` --inherits--> `StatefulWidget`  [EXTRACTED]
  lib/src/shop_screen.dart →   _Bridges community 1 → community 4_
- `SearchScreen` --inherits--> `StatefulWidget`  [EXTRACTED]
  lib/src/search_screen.dart →   _Bridges community 10 → community 4_
- `BookingsScreen` --inherits--> `StatefulWidget`  [EXTRACTED]
  lib/src/bookings_screen.dart →   _Bridges community 11 → community 4_

## Import Cycles
- None detected.

## Communities (19 total, 5 thin omitted)

### Community 0 - "widgets.dart"
Cohesion: 0.05
Nodes (39): AccountScreen, action, border, build, CardBox, child, color, DemoBanner (+31 more)

### Community 1 - "shop_screen.dart"
Cohesion: 0.06
Nodes (32): demoItems, demoShops, _g, kCurrency, kOunceUsd, build, createState, shops (+24 more)

### Community 2 - "models.dart"
Cohesion: 0.06
Nodes (25): acceptsBooking, active, Booking, bookingHours, BookingStatus, BookingStatusX, Category, CategoryX (+17 more)

### Community 3 - "store.dart"
Cohesion: 0.06
Nodes (30): AppUser, activeBookingFor, avgGram, b, book, bookings, cancel, deleteAccount (+22 more)

### Community 4 - "tools_screen.dart"
Cohesion: 0.10
Nodes (22): LoginScreen, _LoginScreenState, FavoritesScreen, _FavoritesScreenState, build, createState, dispose, from (+14 more)

### Community 5 - "pubspec.yaml"
Cohesion: 0.08
Nodes (23): dependencies, cupertino_icons, flutter, material_ui, qr_flutter, description, dev_dependencies, flutter_lints (+15 more)

### Community 6 - "account_screen.dart"
Cohesion: 0.10
Nodes (18): build, code, createState, _delete, dispose, _edit, _go, kind (+10 more)

### Community 7 - "theme.dart"
Cohesion: 0.10
Nodes (19): base, bg, buildTheme, C, card, card2, copyWith, danger (+11 more)

### Community 8 - "AppDelegate"
Cohesion: 0.12
Nodes (6): Flutter, AppDelegate, SceneDelegate, RunnerTests, Testing, UIKit

### Community 9 - "main.dart"
Cohesion: 0.12
Nodes (5): build, GoldMarketApp, main, Shell, _tabs

### Community 10 - "search_screen.dart"
Cohesion: 0.15
Nodes (12): build, cat, category, createState, dispose, initState, karat, q (+4 more)

### Community 11 - "bookings_screen.dart"
Cohesion: 0.18
Nodes (8): _active, BookingsScreen, _BookingsScreenState, build, createState, dispose, initState, _t

### Community 12 - "manifest.json"
Cohesion: 0.18
Nodes (10): background_color, description, display, icons, name, orientation, prefer_related_applications, short_name (+2 more)

### Community 13 - "analysis_options.yaml"
Cohesion: 0.33
Nodes (5): analyzer, exclude, include, linter, rules

## Knowledge Gaps
- **165 isolated node(s):** `action`, `border`, `build`, `child`, `color` (+160 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 245 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Shop` connect `shop_screen.dart` to `widgets.dart`, `models.dart`?**
  _High betweenness centrality (0.011) - this node is a cross-community bridge._
- **What connects `action`, `border`, `build` to the rest of the system?**
  _165 weakly-connected nodes found - possible missing edges._
- **Should `widgets.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.050170068027210885 - nodes in this community are weakly interconnected._
- **Why does `Item` connect `shop_screen.dart` to `widgets.dart`, `models.dart`?**
  _High betweenness centrality (0.011) - this node is a cross-community bridge._
- **Should `shop_screen.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.05851063829787234 - nodes in this community are weakly interconnected._
- **Why does `AppUser` connect `store.dart` to `models.dart`?**
  _High betweenness centrality (0.011) - this node is a cross-community bridge._
- **Should `models.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.05547652916073969 - nodes in this community are weakly interconnected._