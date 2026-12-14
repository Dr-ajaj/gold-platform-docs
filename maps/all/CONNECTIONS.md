# الخريطة المجمّعة: كيف القاعدة ودار دهب مربوطين

هالملف مولّد تلقائي مع `maps/all/graph.json`. كل سطر شي على السيرفر (جدول، دالة، أو وظيفة) بينستعمل من **القاعدة** وبيوصل لـ**دار دهب**، مع الملفات يلي بتستعملو بكل طرف ووين انعرّف.

| الشي | نوعو | على أي سيرفر | ملفات القاعدة | ملفات دار دهب | وين انعرّف |
|---|---|---|---|---|---|
| `fetch-prices` | وظيفة | الاتنين | `supabase/migrations/20261208220142_price_lab_cron.sql` | `.github/workflows/deploy-functions.yml`<br>`lib/data/supabase/supabase_backend.dart`<br>`supabase/functions/fetch-prices/lab_gold_hub_cron.sql`<br>`supabase/migrations/20261209000000_v140_server_prices.sql` | دار دهب: `supabase/functions/fetch-prices/index.ts` |
| `developers` | جدول | الاتنين | `lib/src/tool_screens_3.dart` | — | القاعدة: `supabase/migrations/20261205185947_v001_hub_base.sql`<br>دار دهب: `supabase/migrations/20261130200000_admin_license.sql` |
| `shops` | جدول | الاتنين | `lib/src/home_screen.dart`<br>`lib/src/tool_screens_3.dart` | — | القاعدة: `supabase/migrations/20261205185947_v001_hub_base.sql`<br>دار دهب: `supabase/migrations/20261130000001_schema.sql` |
| `admin_activity` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261130200000_admin_license.sql` |
| `admin_app_config` | دالة | سيرفر المحل | `lib/src/tool_screens_3.dart` | — | دار دهب: `supabase/migrations/20261202000000_v100_invites_min_build.sql` |
| `admin_devices` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261210200000_v142_support_devices.sql` |
| `admin_members` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261130200000_admin_license.sql` |
| `admin_pending_users` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261201000100_v121_pending_signups.sql` |
| `admin_presence` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261202500000_v131_presence.sql` |
| `admin_price_health` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261209000000_v140_server_prices.sql` |
| `admin_set_block` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261130200000_admin_license.sql` |
| `admin_set_device_block` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261210200000_v142_support_devices.sql` |
| `admin_set_license` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261130200000_admin_license.sql` |
| `admin_set_lock_grace` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261202200000_v129_lock_grace.sql` |
| `admin_set_owner_message` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261201000000_v121_admin_pause_message.sql` |
| `admin_set_pause` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261201000000_v121_admin_pause_message.sql` |
| `admin_set_theme` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261202300000_v130_seasonal_theme.sql` |
| `admin_shops` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261130200000_admin_license.sql` |
| `admin_support_inbox` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261210200000_v142_support_devices.sql` |
| `admin_support_reply` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261210200000_v142_support_devices.sql` |
| `storage_status` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/supabase_backend.dart` | دار دهب: `supabase/migrations/20261210000000_v141_storage.sql` |
| `auth_events` | جدول | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261130200000_admin_license.sql` |
