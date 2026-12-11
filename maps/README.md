# خرائط المشروع (Graphify)

خرائط مولّدة بأداة Graphify (نسخة الـfork: `mohammed0509152608-dot/graphify`، الإصدار 0.9.103).
الهدف: أي جلسة جديدة بتسأل الخريطة بدل ما تقرأ كل الملفات، فبتوفّر توكن.

## الخرائط
| الخريطة | المجلد | الحالة |
|---|---|---|
| دار ذهب (التطبيق العادي، gold-shop-app) | `maps/dar-dahab/` | ✅ جاهزة (من commit `d7ff9a5`، 2026-12-04، نسخة 1.3.9+23) |
| قاعدة البيانات / المنظومة | `maps/platform/` | ✅ من gold-hub main `6865760` (2026-12-11، 0.0.6): 1106 عنصر، 1440 رابط |
| الكل ككل | `maps/all/` | ⏳ دمج الخرائط (`graphify merge-graphs`) لما يصير في أكتر من خريطة |

## بكل مجلد
- `GRAPH_REPORT.md`: الملخص (أهم العناصر والمجموعات). اقرئيه أول شي.
- `graph.json`: الخريطة الكاملة، بتنسأل بالأوامر تحت.

## كيف تنسأل
```bash
uv tool install graphifyy   # أو: pip install <fork> + pip install tree-sitter-sql (مشان ملفات SQL)
graphify query "كيف بينحسب سعر البيعة" --graph maps/dar-dahab/graph.json
graphify explain "Sale" --graph maps/dar-dahab/graph.json
graphify path "SaleForm" "supabase_backend.dart" --graph maps/dar-dahab/graph.json
```

## كيف تتجدّد (قراءة فقط، ما بتلمس ريبو دار ذهب)
```bash
git -C gold-shop-app archive HEAD --prefix=gold-shop-app/ | tar -x -C /tmp
cd /tmp/gold-shop-app
GRAPHIFY_BACKEND=none graphify extract . --code-only   # كود بس، محلي، بلا ذكاء اصطناعي ولا توكن
GRAPHIFY_BACKEND=none graphify cluster-only .
# انسخي graphify-out/graph.json و GRAPH_REPORT.md لـ maps/dar-dahab/ وحدّثي سطر الحالة فوق
```

## ملاحظات
- الخريطة ما بتتحدّث لحالها: بعد أي تعديل مهم بالكود لازم تتجدّد.
- المجموعات (communities) بلا أسامي (Community N) لأن التوليد بلا ذكاء اصطناعي.
- الخرائط بتنحفظ بس بهالريبو الخاص، أبداً مو بالموقع العام.
