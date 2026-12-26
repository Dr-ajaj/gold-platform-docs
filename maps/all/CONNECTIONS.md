# الخريطة المجمّعة: كيف القاعدة ودار دهب مربوطين

هالملف مولّد تلقائي مع `maps/all/graph.json` (بـ `maps/tools/connections.py`). كل سطر شي على السيرفر (جدول، دالة، أو وظيفة) بينستعمل من **القاعدة** وبيوصل لـ**دار دهب**، مع الملفات يلي بتستعملو بكل طرف ووين انعرّف.

| الشي | نوعو | على أي سيرفر | ملفات القاعدة | ملفات دار دهب | وين انعرّف |
|---|---|---|---|---|---|
| `fetch-prices` | وظيفة | الاتنين | `supabase/migrations/20261208220142_price_lab_cron.sql` | `.github/workflows/deploy-functions.yml`<br>`lib/data/supabase/supabase_backend.dart`<br>`supabase/functions/fetch-prices/lab_gold_hub_cron.sql`<br>`supabase/migrations/20261209000000_v140_server_prices.sql` | القاعدة: `supabase/functions/fetch-prices/index.ts`<br>دار دهب: `supabase/functions/fetch-prices/index.ts` |
| `developers` | جدول | الاتنين | `lib/src/tool_screens_3.dart` | — | القاعدة: `supabase/migrations/20261205185947_v001_hub_base.sql`<br>دار دهب: `supabase/migrations/20261130200000_admin_license.sql` |
| `shops` | جدول | الاتنين | `lib/src/home_screen.dart`<br>`lib/src/push_screen.dart`<br>`lib/src/shop/extra_tabs.dart`<br>`lib/src/shop_link.dart`<br>`lib/src/shop_screen.dart`<br>`lib/src/tool_screens_3.dart` | — | القاعدة: `supabase/migrations/20261205185947_v001_hub_base.sql`<br>دار دهب: `supabase/migrations/20261130000001_schema.sql` |
| `admin_connect_hub_push` | دالة | الاتنين | `lib/src/shop_link.dart` | — | القاعدة: `docs/shop_side_admin_connect_hub_push.sql`<br>دار دهب: `supabase/migrations/20261216000000_v147_shop_tools.sql` |
| `admin_activity` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261130200000_admin_license.sql` |
| `admin_activity_clear` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261228000000_v159_developer_log_delete.sql` |
| `admin_activity_delete` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261228000000_v159_developer_log_delete.sql` |
| `admin_app_config` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261202000000_v100_invites_min_build.sql` |
| `admin_approve_user` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261201000100_v121_pending_signups.sql` |
| `admin_confirm_email` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261130200100_admin_owner_confirm.sql` |
| `admin_decide_device` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261226000000_v157_device_approval.sql` |
| `admin_devices` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261210200000_v142_support_devices.sql` |
| `admin_features` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261214000000_v145_feature_switches.sql` |
| `admin_members` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261130200000_admin_license.sql` |
| `admin_pending_users` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261201000100_v121_pending_signups.sql` |
| `admin_presence` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261202500000_v131_presence.sql` |
| `admin_price_health` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261209000000_v140_server_prices.sql` |
| `admin_push_tokens` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261212000000_v143_push.sql` |
| `admin_reject_user` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261201000100_v121_pending_signups.sql` |
| `admin_remove_member` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261130200000_admin_license.sql` |
| `admin_save_member` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261130200000_admin_license.sql` |
| `admin_screen_theme` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261223000000_v154_screen_theme.sql` |
| `admin_set_block` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261130200000_admin_license.sql` |
| `admin_set_device_block` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261210200000_v142_support_devices.sql` |
| `admin_set_device_rules` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261226000000_v157_device_approval.sql` |
| `admin_set_feature` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261214000000_v145_feature_switches.sql` |
| `admin_set_feature_released` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261214000000_v145_feature_switches.sql` |
| `admin_set_license` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261130200000_admin_license.sql` |
| `admin_set_lock_grace` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261202200000_v129_lock_grace.sql` |
| `admin_set_min_build` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261202000000_v100_invites_min_build.sql` |
| `admin_set_owner_message` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261201000000_v121_admin_pause_message.sql` |
| `admin_set_password` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261202700000_v133_admin_set_password.sql` |
| `admin_set_pause` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261201000000_v121_admin_pause_message.sql` |
| `admin_set_plan` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261214000000_v145_feature_switches.sql` |
| `admin_set_shop_whats_new` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261216000000_v147_shop_tools.sql` |
| `admin_set_staff_limit` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261217000000_v148_plan_switches.sql` |
| `admin_set_theme` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261202300000_v130_seasonal_theme.sql` |
| `admin_set_whats_new_show` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261216000000_v147_shop_tools.sql` |
| `admin_shop_devices` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261226000000_v157_device_approval.sql` |
| `admin_shops` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261130200000_admin_license.sql` |
| `admin_staff_limit` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261217000000_v148_plan_switches.sql` |
| `admin_support_inbox` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261210200000_v142_support_devices.sql` |
| `admin_support_reply` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261210200000_v142_support_devices.sql` |
| `admin_unconfirmed_users` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261130200100_admin_owner_confirm.sql` |
| `admin_upsert_whats_new` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261216000000_v147_shop_tools.sql` |
| `admin_whats_new` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261216000000_v147_shop_tools.sql` |
| `screen_prices` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20261217120000_v149_screen_prices.sql`<br>دار دهب: `supabase/migrations/20261223000000_v154_screen_theme.sql` |
| `server_version` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20270106000000_v168_server_version.sql`<br>دار دهب: `supabase/migrations/20270107000000_v169_sync_changes.sql`<br>دار دهب: `supabase/migrations/20270108000000_v170_sign_out_devices.sql`<br>دار دهب: `supabase/migrations/20270109000000_v171_restore.sql`<br>دار دهب: `supabase/migrations/20270111000000_v173_restore_deleted.sql`<br>دار دهب: `supabase/migrations/20270112000000_v174_device_sign_in_log.sql`<br>دار دهب: `supabase/migrations/20270113000000_v175_browser_block.sql`<br>دار دهب: `supabase/migrations/20270114000000_v176_known_devices.sql`<br>دار دهب: `supabase/migrations/20270115000000_v177_hub_clean_export.sql` |
| `shop_export` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20270115000000_v177_hub_clean_export.sql` |
| `storage_clean` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | — | دار دهب: `supabase/migrations/20270115000000_v177_hub_clean_export.sql` |
| `storage_status` | دالة | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/supabase_backend.dart` | دار دهب: `supabase/migrations/20261210000000_v141_storage.sql` |
| `auth_events` | جدول | سيرفر المحل | `lib/src/shop_link.dart` | `lib/data/supabase/admin_backend.dart` | دار دهب: `supabase/migrations/20261130200000_admin_license.sql` |
