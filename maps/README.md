# خرائط المشروع (Graphify)

خرائط مولّدة بأداة Graphify (`graphifyy` 0.9.130، وقبلها الـfork `mohammed0509152608-dot/graphify` 0.9.103).
الهدف: أي جلسة جديدة بتسأل الخريطة بدل ما تقرأ كل الملفات، فبتوفّر توكن.

## الخرائط
| الخريطة | المجلد | الحالة |
|---|---|---|
| دار ذهب (التطبيق العادي، gold-shop-app) | `maps/dar-dahab/` | ✅ متجدّدة 2026-12-17 (من `main` commit `2846585`، نسخة الويب 1.3.23): 5733 عنصر، 8632 رابط |
| قاعدة البيانات (gold-hub) | `maps/platform/` | ✅ متجدّدة 2026-12-17 (من `main` commit `7934e7c`، 0.0.19): 1913 عنصر، 2535 رابط |
| تطبيق الناس (gold-market، المرحلة ١ بلا سيرفر) | `maps/public-app/` | ✅ متجدّدة 2026-12-21 (من فرع `claude/project-thread-d35khk` commit `1b03d7d`، فوق 0.0.4): 629 عنصر، 784 رابط. لسا مو بـ `maps/all/` لأنو ما إلو سيرفر؛ بينضاف لما ينربط |
| الكل ككل، مربوطة ببعض | `maps/all/` | ✅ متجدّدة 2026-12-17: الخريطتين + طبقة السيرفر (120 شي عالسيرفر)، 7780 عنصر، 11609 رابط؛ `CONNECTIONS.md` فيه 42 شي |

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
# الأداة: uv tool install graphifyy==0.9.130
# النسختين لازم يكونو بـ /tmp/gm لأن serverlayer.py بيقرا منها
DOCS=$PWD/gold-platform-docs   # مسار نسخة هالريبو
mkdir -p /tmp/gm
git -C gold-shop-app archive HEAD --prefix=gold-shop-app/ | tar -x -C /tmp/gm
git -C gold-hub archive HEAD --prefix=gold-hub/ | tar -x -C /tmp/gm
cd /tmp/gm/gold-shop-app
GRAPHIFY_BACKEND=none graphify extract . --code-only   # كود بس، محلي، بلا ذكاء اصطناعي ولا توكن
GRAPHIFY_BACKEND=none graphify cluster-only .
# انسخي graphify-out/graph.json و GRAPH_REPORT.md و graph.html لـ maps/dar-dahab/ وحدّثي سطر الحالة فوق
# نفس الشي لـ gold-hub ← maps/platform/
# الخريطة المجمّعة:
cd /tmp/gm && graphify merge-graphs gold-shop-app/graphify-out/graph.json gold-hub/graphify-out/graph.json --out /tmp/gm/merged.json
python3 $DOCS/maps/tools/serverlayer.py      # بتضيف طبقة السيرفر (المسارات جوّا السكربت على /tmp/gm)
mkdir -p /tmp/gm/all/graphify-out && cp /tmp/gm/all.json /tmp/gm/all/graphify-out/graph.json
cd /tmp/gm/all && GRAPHIFY_BACKEND=none graphify cluster-only .
python3 $DOCS/maps/tools/connections.py /tmp/gm/all.json $DOCS/maps/all/CONNECTIONS.md   # الجدول المقروء
# انسخي graph.json و GRAPH_REPORT.md و graph.html من /tmp/gm/all/graphify-out/ لـ maps/all/
```

## ملاحظات
- الخريطة ما بتتحدّث لحالها: بعد أي تعديل مهم بالكود لازم تتجدّد.
- المجموعات (communities) بلا أسامي (Community N) لأن التوليد بلا ذكاء اصطناعي.
- الخرائط بتنحفظ بس بهالريبو الخاص، أبداً مو بالموقع العام.
