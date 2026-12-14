# خرائط المشروع (Graphify)

خرائط مولّدة بأداة Graphify (`graphifyy` 0.9.130، وقبلها الـfork `mohammed0509152608-dot/graphify` 0.9.103).
الهدف: أي جلسة جديدة بتسأل الخريطة بدل ما تقرأ كل الملفات، فبتوفّر توكن.

## الخرائط
| الخريطة | المجلد | الحالة |
|---|---|---|
| دار ذهب (التطبيق العادي، gold-shop-app) | `maps/dar-dahab/` | ✅ جاهزة (من commit `cd00066`، 2026-12-14) |
| قاعدة البيانات (gold-hub) | `maps/platform/` | ✅ جاهزة (من commit `28f295b`، 2026-12-14) |
| الكل ككل، مربوطة ببعض | `maps/all/` | ✅ جاهزة (2026-12-14): الخريطتين + طبقة السيرفر |

## بكل مجلد
- `GRAPH_REPORT.md`: الملخص (أهم العناصر والمجموعات). اقرئيه أول شي.
- `graph.json`: الخريطة الكاملة، بتنسأل بالأوامر تحت.
- `graph.html`: نفس الخريطة بس للفرجة (بتنفتح بالمتصفح من نسخة محلية).

## كيف الخريطة المجمّعة مربوطة
- كل شي على السيرفر (جدول، دالة، وظيفة) صار عقدة لحالو، مربوطة بالملفات يلي **بتستعملو** (`uses_server`) والملفات يلي **بتعرّفو** (`defines_server`) بالتطبيقين.
- فوقهن عقدتين للسيرفرين (سيرفر المحل وسيرفر القاعدة) وعقدتين للتطبيقين.
- `maps/all/CONNECTIONS.md`: جدول مقروء لكل شي القاعدة بتستعملو وبيوصل لدار دهب.

## كيف تنسأل
```bash
uv tool install graphifyy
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
# انسخي graphify-out/graph.json و GRAPH_REPORT.md و graph.html لـ maps/dar-dahab/ وحدّثي سطر الحالة فوق
# نفس الشي لـ gold-hub ← maps/platform/
# الخريطة المجمّعة:
graphify merge-graphs gold-shop-app/graphify-out/graph.json gold-hub/graphify-out/graph.json --out /tmp/gm/merged.json
python3 maps/tools/serverlayer.py      # بتضيف طبقة السيرفر (المسارات جوّا السكربت على /tmp/gm)
mkdir -p /tmp/gm/all/graphify-out && cp /tmp/gm/all.json /tmp/gm/all/graphify-out/graph.json
cd /tmp/gm/all && GRAPHIFY_BACKEND=none graphify cluster-only .
```

## ملاحظات
- الخريطة ما بتتحدّث لحالها: بعد أي تعديل مهم بالكود لازم تتجدّد.
- المجموعات (communities) بلا أسامي (Community N) لأن التوليد بلا ذكاء اصطناعي.
- الخرائط بتنحفظ بس بهالريبو الخاص، أبداً مو بالموقع العام.
