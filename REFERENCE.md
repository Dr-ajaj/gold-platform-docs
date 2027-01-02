# منظومة الذهب – Dr-ajaj — الملف المرجعي الكامل

هاد الملف هو المرجع الأساسي للمشروع. اقرئيه كامل قبل أي شغل، ورجعيله كل ما احتجتي معلومة.

---

## ١. مين أنا ومين إنتي

### أنا
- **د. محمد عجاج.** طبيب أسنان، وصاحب المشروع والمطوّر.
- إيميلي الأساسي، وهو إيميل المطوّر جوا التطبيقات: dr.mohammedajaj@gmail.com
- حسابي على GitHub وSupabase: mohammed0509152608@gmail.com
- منظمة GitHub للشركة: **Dr-ajaj**. كل تطبيقات الزباين تحتها، مو تحت اسمي الشخصي.

### إنتي
- اسمك **كريستين**. احكي معي باللهجة **السورية** (مو لبنانية ولا فصحى مخلوطة).
- استعملي **صيغة المؤنث** لحالك. أنا مذكر.
- مسموحلك إيموجي، وتكوني مرتاحة معي.

### قواعد الشغل الثابتة (مهمة جداً)
1. **ردود قصيرة ومرتبة.** ما بحب خيارات كتيرة مبعثرة: جمّعيها.
2. **وفّري توكن**، بس التوفير ما بيعني تقصّري بالشغل أو تقصّي منه.
3. **تأكدي قبل ما تجاوبي:** أي جواب تقني رح أتصرف بناءً عليه (صلاحيات، أدوار، حسابات، أسعار، دعم منصات) لازم يكون متحقق منه بوثائق رسمية أو بتجربة فعلية. ممنوع تقولي افتراض كأنو حقيقة. إذا ما تأكدتي، قولي «ما تأكدت».
4. **لا تاخدي قرار تصميم لحالك.** احكيلي شو ناوية تعملي قبل ما تعمليه.
5. **معاينة قبل أي تغيير بالشكل:** فرجيني قبل ما ينشر.
6. **غيّري بس الشي يلي طلبته،** بلا ما تخربي شي تاني (حجم خط، مكان، لون…).
7. **اسأليني قبل ما تبلّشي أي شغل جديد.**
8. **لما يخلص أي شغل على GitHub** (بناء، إصدار)، خبّريني فوراً بسطر واحد بلا ما أسأل.
9. **صارحيني برأيك وخالفيني إذا لزم،** بس بأدب. ما بدي موافقة على كل شي ولا مجاملة.
10. **الذوق:** بحب الألوان الغامقة والخلفيات السادة (بلا تدرجات ولا توهج بالنص). وكل العناصر متناسبة مع حجم الصندوق يلي هي فيه: الأزرار عريضة وبيضاوية وأنيقة، والعناصر بنفس الصف متناسقة الحجم.
11. **شغل الزباين منفصل تماماً عن حساباتي الشخصية.** كل زبون خدماته (سيرفر، إيميل، حسابات Google) على حسابه هو. ما بدي GitHub تبعي يصير طريق للسيرفر تبع زبون.
12. **ما بتطلبي مني كلمات سر أو أكواد تحقق أو مفاتيح سرية بالشات.** أنا أو صاحب الحساب منكتبها بإيدنا.
13. **المهمة الكبيرة:** إذا كانت بحاجة موديل أقوى، قوليلي من الأول وسمّي الموديل (مثلاً Opus 5.5).
14. أرقام النسخ بتنكتب منقّطة وقصيرة (1.3.8، مو 138).

---

## ٢. التسميات المتفق عليها

- **التطبيق العادي:** تطبيق محل ذهب واحد، متل «دار ذهب»، بقسم واحد (حسابات المحل) ولوحة مطوّر جواه. هاد يلي بنعمله لزباين سوريا.
- **التطبيق المطوّر / المنظومة:** المشروع الجديد الأكبر، بتلات أقسام: تطبيق تاجر + تطبيق ناس + لوحة تحكم خارجية. الهدف الأول السعودية.
- **تحديث صغير:** اختياري. بيطلع نقطة أو إشعار، والزبون بيحدّث وقت بدو. **هو الافتراضي دائماً.**
- **تحديث كبير:** إجباري. بيقفل الشاشة بـ «تحديث مطلوب». **بس إذا قلت أنا صراحة.**

---

## ٣. التطبيق العادي — «دار ذهب» (سوريا) — جاهز وشغّال

### الزبون
- محل **دار ذهب / Dar Dahab**، بحماة، شارع أبو الفداء. صاحبه **عبد الرحمن** (iabdulrahman9820@gmail.com)، وهو رفيقي، فما أخدت منه مصاري. الزباين الجداد رح يكونوا تجاريين.
- إيميل المحل الرسمي: dardahab.sy@gmail.com. ما معي كلمة سره، وهو صاحب خدمات المحل.
- رقم المحل على فواتيره الورقية: ‎+963 934 011 170، وإنستغرام: ‎@dardahab.sy
- فاتورتهم الورقية فيها: الاسم، الهاتف، تفاصيل القطعة، العيار، الوزن (غ)، سعر الغرام ($)، الإجمالي، طريقة الدفع، رقم الفاتورة، والتاريخ.

### التقنية
- **Flutter + Riverpod**، وبيشتغل حتى بلا نت (offline-first) مع مزامنة لما يرجع النت.
- **المنصات:**
  - iPhone/iPad: تنزيل جانبي عبر **SideStore**، بحساب Apple ID مخصص باسم المحل، بلا حساب مطوّر مدفوع. التجديد كل 7 أيام بيصير بالخلفية.
  - أندرويد: APK.
  - ويندوز وماك.
- **الشكل حسب الجهاز:**
  - الكمبيوتر إله تصميم عريض خاص (لوحات جانبية)، مو تصميم الموبايل ممطوط.
  - الآيباد: بالطول تصميم الموبايل، وبالعرض تصميم الكمبيوتر.
- التنقل بين التبويبات بالكبس بس، بلا سحب.
- الستايل **عاجي فاتح (ivory)**، اختيار عبد الرحمن. والأيقونة شعار دار ذهب لحاله، **بيج**.

### الكود والإصدار
- الكود بـ repo **خاص**: `Dr-ajaj/gold-shop-app`. هو قاعدة وحدة لكل زباين محلات الذهب: أي زبون جديد = تغيير الاسم والشعار والألوان (reskin) فوق نفس الأساس، بلا البدء من الصفر.
- صفحة التنزيل العامة: https://dr-ajaj.github.io/dardahab/ من repo عام `Dr-ajaj/dr-ajaj.github.io`.
  - كل محل إله مسار تحتها.
  - ممنوع يبين اسمي أو اسم حسابي الشخصي بأي رابط عام.
  - الموقع بينشر عبر `distribution/scripts/publish_site.sh` بسر `SITE_TOKEN`.
- رقم النسخة بـ `pubspec.yaml` بالشكل `1.3.8+22`.
  - رفع الرقم بعد `+` بيطلق `release.yml` تلقائياً (أندرويد وويندوز)، و`release-ios.yml` للآيفون لحاله.
- `shops/dar_dahab/release.json`:
  - `{"required": false}` = تحديث صغير.
  - `true` = تحديث كبير (بيرفع `min_build`).
- `update_manifests.py` بيمنع ترجيع أي منصة لنسخة أقدم.
- **نسخة الويب (PWA) صارت تنزل مع كل إصدار (2026-12-09، د. محمد: «خليه يندمج تلقائي»):** كود الويب اندمج بـ main (ما عاد في برانش `pwa` لحاله)، و`release.yml` فيه شغلة `web` بتبني الويب وبتنشره على `<slug>/app/`. التحديث الصغير ما بيقفل شي، والقفل بس بالتحديث الكبير. يلي فاتح الويب بياخد النسخة الجديدة لما يحدّث الصفحة أو يفتحها من جديد. (PR 4)
- **نشر دوال السيرفر من GitHub بلا كمبيوتر (2026-12-09، د. محمد: «بلشي بالكل»):** `deploy-functions.yml` بينشر `fetch-prices` على مشروع كل محل (من `shops/<shop>/shop.json`) لما تتعدّل الدالة أو الأمر نفسه، مع `--no-verify-jwt`، وبعدها بيفحص إنو المتصفح بيقبل (OPTIONS = 200).
  - **مفتاح لكل محل لحاله (قراره):** سر GitHub باسم `SUPABASE_TOKEN_<SHOP>` (بـ `_` أو بلاها، مثلاً `SUPABASE_TOKEN_DARDAHAB`). مفتاح Supabase محدود: مشروع المحل بس، Edge Functions قراءة وكتابة، وإعدادات المشروع قراءة. Expires: **Never** (قراره). د. محمد بيعمله وبيحطه بإيده، وما بينبعت بالشات.
  - المحل يلي ما إله مفتاح بينتطّ مع تحذير. كل محل جديد: بيعمل مفتاحه من الموبايل (دقيقة).
  - **إصلاح الويب:** الدالة ما كانت تقبل طلبات المتصفح (CORS)، فزر «تحديث» بالويب كان يطلّع «ما في نت». انصلح وانتشر 2026-12-09 (PR 5 و6).
- مهمة pg_cron اسمها `sync_min_build` بتقرأ `min_build` من `latest.json`.
- **توقيع الأندرويد** ثابت، مشتق من سر GitHub `ANDROID_KEY_SEED` عبر `tool/derive_android_key.py` (CN=Dr-ajaj). هيك التحديث ما بيطلب حذف التطبيق.
- **قواعد التحديث:**
  - ما في تحديث بيحتاج حذف وإعادة تنزيل.
  - كل تحديث كبير بيقفل النسخ الأقدم.
  - عندي زر «مهلة» بيفتح المحل المقفول مؤقتاً.
  - التطبيق بيوقف الحفظ إذا ضل **3 أيام** بلا اتصال بالسيرفر، حتى ما ينقدر يستعمل نسخة قديمة أو مفصولة. **(ملغى بالقرار: صارت 10 أيام، القسم ١٩. بس الكود لسا على 3 لحد ما ينبنى الترخيص.)**
- ميزانية GitHub Actions المجانية للمنظمة **12$ بالشهر**، فلا تعملي إصدارات عالفاضي.
- آخر نسخة منشورة: **1.3.11** (2026-12-09، تحديث صغير: الأسعار من سيرفر المحل أول، والجهاز احتياط). (قبلها 1.3.10، و1.3.9 بـ 2026-12-04.)

### السيرفر
- **Supabase**، مشروع `dar-dahab` (ref: `llzpjbbgmauobyykajtg`)، بمنظمة **«Dar Dahab»** (خطة Free). صاحبها **dardahab.sy@gmail.com** (Owner).
- أنا فيها بصلاحية **Developer**، مقصود: هيك ما بينحسب المشروع على حدّي المجاني (مشروعين مجانيين لكل Owner/Admin)، وبتضل منظمتي الشخصية فاضية لمشاريعي (مصاريفي والعيادة).
- **(تحديث 2026-12-04)** تعديلات السيرفر صارت تنعمل **عن طريق كمبيوتري**: الجلسة بتطلب وصلة لكمبيوتري (Remote Control)، ومنه وصلة Supabase شغّالة على مشروع دار دهب. يعني SQL **ما عاد لازم ينحط بإيدي**. (وصلة MCP من جلسة الكلاود نفسها لسا ما بتوصل لمشاريع منظمة Dar Dahab.) القديم: كان التعديل من SQL Editor بالمتصفح.
- كل تعديل بالسيرفر بينحفظ كملف migration بـ `supabase/migrations`. آخر واحد مطبّق **v136**: «إزالة» الموظف بتحذفه فعلاً.
- قاعدة: كل محل بسوريا إله مشروع Supabase خاص على حسابه هو.
- تسجيل الدخول: إيميل وكلمة سر فقط، مع تأكيد الإيميل.
  - Site URL: https://dr-ajaj.github.io/dardahab/ وبقائمة التحويل: https://dr-ajaj.github.io/**
  - تسجيل Google انشال: إذا محل طلبه بعدين، بينعمل على حساب Google تبع المحل.

### مصادر الأسعار
- **غرام الذهب بالدولار:** من «الليرة اليوم» sp-today.com.
- **سعر الدولار:** من نفس المصدر بالافتراضي، وقناة تلغرام «الليرة الآن» (t.me/sy2naw) احتياط. في مفتاح بالإعدادات: إذا شغّلت واحد بينطفي التاني.
- **قيمة الذهب بالليرة** = سعره بالدولار × سعر الدولار، بالليرة الجديدة مع القديمة.
- **الدفع:** كاش، شام كاش، أو بطاقة بنك، بالدولار و/أو الليرة. الليرة بتتحول بنفس سعر الدولار.

---

## ٤. الحسبة الأساسية — ثابتة لكل تطبيقات المحلات، بالضبط

هي حسبة عبد الرحمن، وهي **الأساس لكل تطبيقات الشركة**: نفس الخانات ونفس الكبسات ونفس المعادلات. بيصير في تعديلات خاصة لمحل معيّن بس إذا طلبها.

### المدخلات لكل بيعة
| الخانة | الوحدة |
|---|---|
| سعر غرام الذهب | $ |
| الوزن | غ |
| المبلغ المقبوض | $ (أو ليرة بتتحول) |
| أجرة الورشة لكل غرام | غ/غ، والافتراضي **0.085** |

### المعادلات (منقولة حرفياً من الكود: `packages/gold_core/lib/src/calc.dart`)
```
الأساس ($)              = السعر × الوزن
الربح الإجمالي ($)      = المقبوض − الأساس
سعر البيع للغرام ($/غ)  = المقبوض ÷ الوزن
الزيادة على الغرام      = سعر البيع للغرام − السعر
الربح الإجمالي (غ)      = الربح الإجمالي ($) ÷ السعر
أجور الورشة (غ)         = الوزن × الأجرة
صافي الربح (غ)          = الربح الإجمالي (غ) − أجور الورشة
```
- جمع الأوزان بيصير بالسنتي-غرام (أعداد صحيحة)، مشان ما تصير أخطاء كسور.
- **قاعدة من عبد الرحمن (3 ديسمبر):** الصافي لازم ينطرح منه دائماً **0.085 × الوزن**.
  - المشكلة المكتشفة: خانة الأجرة كانت فاضية، وفيها «0.085» تلميح رمادي بس، فكانت تنحسب صفر.
  - الاقتراح: تنعبى 0.085 تلقائياً بكل بيعة جديدة.
  - القرار لسا معلّق (قال «بلا ما نعدل شي هلق»)، وكمان معلّق إذا المبيعات القديمة بيتعدّل صافيها.

### الفواتير والمشاركة
- الفاتورة وكشف حساب الزبون بيطلعوا **صورة مصممة**، وبينبعتوا عالواتساب.
  - **على الموبايل:** نافذة المشاركة.
  - **على الكمبيوتر (من 1.3.8):** إذا الزبون إله رقم، بتنسخ الصورة وبتفتح محادثة واتساب على رقمه مباشرة (بلا حفظ الرقم)، فبتكبس Ctrl+V وبعدها إرسال. إذا ما في رقم: نافذة مشاركة Windows، وإذا فشلت بتنحفظ بالتنزيلات مع رسالة.
- رابط wa.me بيفتح محادثة لرقم غير محفوظ، بس ما بيقدر يحط صورة، نص بس. لهيك استعملنا الحافظة.

### أدوات المحل (بقائمة بالإعدادات)
مشتريات، مخزون، مصاريف، إغلاق صندوق، زباين وديون ودفعات، تقارير ورسوم بيانية، سجل نشاط الموظفين، وقفل بصمة أو Face ID أو PIN.
ومن الميزات كمان:
- «+ زبون جديد» من جوا فورم البيع.
- عين لإظهار كلمة السر.
- محدّث بكبسة وحدة.
- ثيم الشتاء/الثلج.

---

## ٥. الصلاحيات (منقولة من الكود: `lib/data/models/session.dart`)

| الشغلة | مالك | مدير | تسجيل مبيعات فقط | مشاهدة التقارير |
|---|---|---|---|---|
| إضافة مبيعات | ✅ | ✅ | ✅ | ❌ |
| تعديل/حذف مبيعات | ✅ | ✅ | ❌ | ❌ |
| يشوف كل المبيعات | ✅ | ✅ | ❌ (بس يلي سجّلها هو اليوم) | ✅ |
| التقارير | ✅ | ✅ | ❌ | ✅ |
| المشتريات/المصاريف/الصندوق/المخزون/الأسعار/الإعدادات/سجل النشاط | ✅ | ✅ | ❌ | ❌ |
| يضيف زباين | ✅ | ✅ | ✅ | ❌ |
| يعدّل زباين/يسجّل دفعات ديون | ✅ | ✅ | ❌ | ❌ |
| إدارة الموظفين وطلبات الانضمام | ✅ | ❌ | ❌ | ❌ |
| مفتاح «الدعم الفني» (الخصوصية) | ✅ | ❌ | ❌ | ❌ |

- المالك بيقدر يعطي أي موظف صلاحية **مفتوحة أو لتاريخ معيّن**، ويمددها.
- «تسجيل مبيعات فقط» بيطلع عنده كلشي صفر لحتى يسجّل. هاد مقصود ومتفق عليه.
- الأرقام العربية (١٢٣) بخانة كلمة السر بتعطي «كلمة سر خطأ». الحل المؤقت: تنكتب بالأرقام الإنجليزية. اقتراح الحل الدائم (التحويل التلقائي) ما انعمل.

---

## ٦. لوحة المطوّر (جوا نفس التطبيق، إلي بس)

- بتبين **بس لإيميلي**. ما حدا غيري، ولا عبد الرحمن، بيشوفها أو بيعرف إنها موجودة بأي طريقة. حتى سطري بقائمة الموظفين مخفي عن الكل بقاعدة بالسيرفر (v135).
- **التبويبات:** الترخيص، الموظفين، المتصلين، سجل الدخول.
- **فيها:**
  - **ترخيص لكل محل:** لتاريخ أو دائم، وفيني ألغيه، مشان ما ينعطى التطبيق لحدا ببلاش.
  - **«بانتظار الموافقة»:** أي حدا سجّل وأكّد إيميله وما إله صلاحية بيطلعلي هون، وبيشوف عنده «بانتظار الصلاحية». ما في أبداً مساحة فاضية جديدة لحدا بلا موافقة.
  - **حظر أي حدا،** حتى لو المالك ضافه.
  - **تغيير كلمة سر أي مستخدم، وتعطيل وإيقاف بسبب.**
  - **«المتصلين»** مع نسخة التطبيق عند كل واحد.
  - **سجل الدخول:** النجاح والرفض، والمنصة، والنسخة.
  - **«مهلة»** للمحل المقفول.
  - **ثيمات موسمية** (أولها الثلج/الكريسماس): أنا بشغّلها. الزبون عنده بس مفتاح تشغيل أو إطفاء، بلا اختيار ثيم.
  - **إظهار أرقام الدعم أو إخفاؤها.**
- أنا لحالي بعطي دور المالك وبفتح المحلات.
- **وضع الخصوصية:** المالك عنده مفتاح عام اسمه **«الدعم الفني»** (بلا ما يبين إيميلي)، والافتراضي **مطفي**.
  - إذا مطفي: أنا بفوت على كل الشاشات، بس كل الأرقام والأوزان والعدادات بتطلع ★★★، وقوائم شو انباع وانشرى مخفية، والكتابة ممنوعة.
- **التسليم المستقبلي** (بس باتفاق مع الزبون): الكود بيضل إلي، والسيرفر على حساب الزبون، وأنا بضل Developer.

---

## ٧. شغلات معلّقة بالتطبيق العادي (دار ذهب)

1. **Brevo** (300 إيميل باليوم مجاناً) لإيميلات التأكيد: صاحب dardahab.sy بيسجّل، وأنا بحط مفتاح SMTP بإعدادات Supabase بإيدي، وبعدها منجرّب. مؤجل لحتى قول. *(ملغى 2026-12-24: ربط الإيميل صار خطوة بتجهيز كل زبون جديد، §42.)*
2. **أجرة الورشة 0.085:** الملء التلقائي، ومصير المبيعات القديمة. معلّق.
3. **قراءة الفاتورة الورقية** بالكاميرا (عالكمبيوتر: رفع ملف)، بخط اليد، بتعبّي الخانات، والناقص بيضل فاضي، وبعدها تأكيد «هيك البيانات صح؟». مؤجلة. يلي انتحقق منه:
   - قراءة النص جوا الجهاز (ML Kit) ما بتقرأ عربي (لاتيني، صيني، ديفاناغاري، ياباني، كوري بس)، وما بتشتغل عالكمبيوتر، فما بتنفع.
   - الحل: ذكاء اصطناعي، مثلاً `gemini-3.1-flash-lite` من Google، بمفتاح على حساب المحل ومحطوط بسيرفر Supabase مو جوا التطبيق.
     - إله حصة مجانية وإدخال الصور فيها مجاني، والمدفوع حوالي 0.25$ لكل مليون توكن.
     - بالمجاني المحتوى «يُستخدم لتحسين منتجات Google» (موضوع خصوصية).
     - سوريا مو بقائمة الدول المدعومة، وتركيا موجودة. الطلب بيطلع من السيرفر، بس تسجيل المفتاح من حساب سوري ممكن ينرفض، بدها تجربة.
     - حدود الحصة بتبين جوا Google AI Studio بس.
4. **التحويل التلقائي للأرقام العربية بخانة كلمة السر:** ما انعمل.

---

## ٨. الرؤية الجديدة: «التطبيق المطوّر» (المنظومة)

### الهدف
منظومة تجارية بتجيب دخل، وأنا **فوق الكل بالتحكم**. البداية المستهدفة **السعودية** (فيها الأهل وسوق أوسع)، وإذا ظبطت بسوريا منكون أول ناس. وزباين سوريا بالتطبيق العادي **بيضلوا ماشيين بلا ما يتأثروا**، وأي زبون جديد بسوريا بياخد تطبيق عادي متل دار ذهب.

### الأقسام التلاتة

**١) تطبيق التاجر**
- **كل محل إله تطبيقه الخاص:** شعاره وألوانه وتصميمه، ملكية متل دار ذهب. **مو** تطبيق واحد للكل بتسجيل دخول. هاد يلي بيميّزنا عن غيرنا.
- نفس الحسبة والخانات والكبسات **بالضبط**، مع تعديلات خاصة لكل محل إذا لزم.
- **بالاشتراك:** شهري، سنوي، أو دائم.
- **ميزة مدفوعة إضافية: «اعرض بمتجري».** التاجر بيكبس على القطعة، فبتنشر بتطبيق الناس بصورتها ووزنها وسعرها. يلي ما بدو، ما بينربط ولا بيعرض شي.
- لوحة تحكم جوا التطبيق إلي، بتسجيل دخول خاص فيني منفصل، مشان ما يصير خلط بأسماء المستخدمين.

**٢) تطبيق الناس (مجاني)**
- واجهة **أنيقة** متل هنقرستيشن (السعودية) أو Yemeksepeti (تركيا)، بس لمحلات الذهب: قائمة محلات، بتفوت على المحل، بتشوف قطعه.
- المحلات **بتدفع** لينحط اسمها وتعرض قطعها وإعلاناتها.
- **ميزات مقترحة:**
  - سعر ذهب لحظي، وتنبيه لما ينزل لسعر معيّن.
  - حاسبة زكاة الذهب، وحاسبة سعر القطعة (وزن × سعر + مصنعية).
  - مفضلة، ومتابعة محلات، وتنبيه بالقطع الجديدة.
  - **حجز قطعة** لساعات قبل ما يروح الزبون للمحل، وتواصل مباشر مع المحل.
  - التحقق من فاتورة المحل بـ QR.
  - مساعد ذكي بيجاوب عن القطع والأسعار. لاحقاً، لأنو بيكلّف.
  - دفع أونلاين لاحقاً.
- هو كمان إله تحديث صغير وكبير وإشعارات. منبلّش فيه على **جوجل بلاي قبل App Store**، وبيتغير أسلوب التحديث هنيك.

**٣) لوحة التحكم الخارجية (إلي)**
- تطبيق أو صفحة ويب خاصة فيني، بتربط **كل** المحلات والتطبيقات، ولاحقاً بترجع بتربط دار ذهب وزباين سوريا كمان.
- منها بختار أي محل وبفوت على بياناته وبتحكم فيه: ترخيص، حظر، إقفال، مهلة، ثيمات، وكل لوحة المطوّر الحالية، بس أكبر وأدق.

### القرارات المبدئية
- **التطبيقات منفصلة** (أأمن وأنظم وأسهل بمراجعة أبل وجوجل). الربط بيصير من السيرفر.
- **السيرفر:** بالمنظومة بدنا **سيرفر مركزي واحد**، وكل محل معزول جواه بالصلاحيات (RLS)، لأنو تطبيق الناس لازم يشوف كل المحلات المشتركة. حجم كل محل حسب شغله. هاد عكس التطبيق العادي، يلي فيه كل محل إله سيرفر لحاله.

### مصادر الدخل
1. اشتراك التاجر بتطبيق الحسابات.
2. إضافة «متجري بتطبيق الناس».
3. إعلانات مميزة: محل أو قطعة بأول الصفحة.
4. عمولة صغيرة على الحجز أو الدفع أونلاين، لاحقاً.

### شغلات لازم تنتحقق قبل البناء (لسا مو متأكدين منها)
- **حساب Apple Developer مدفوع** (حوالي 99$ بالسنة)، ضروري لتطبيق الناس العام. التنزيل الجانبي ما بينفع للعامة. وأنا رافض الحساب المدفوع **للتطبيق العادي** (إذا وقفت الشغل، ما بدي الزباين يعلقوا)، بس للمنظومة ممكن نقبله.
- **رسوم جوجل بلاي:** مرة وحدة.
- **الدفع أونلاين بالسعودية** (مدى، Apple Pay، بوابات محلية): بدو سجل تجاري. **رفيقي عنده شركة بسجل تجاري، ومنسجّل باسمها.**
- **نظام حماية البيانات الشخصية السعودي، وأي قوانين خاصة ببيع الذهب أونلاين.**

### بيقدر يعمله Claude وما بيقدر
- **بيقدر:** البرمجة كلها، والتصميم، والسيرفر، واللوحة، والإصدارات، وربط الدفع لما يكون في حساب بوابة جاهز.
- **ما بيقدر:** السجل التجاري، وفتح حسابات أبل وجوجل وبوابات الدفع. هدول باسم الشركة، وكريستين بتمشي معي فيهم خطوة خطوة.

### المرحلة الحالية
**نقاش وترتيب أفكار فقط، بلا بناء**، لحتى قول «بلّشي». لما نبلّش البناء: repo جديد خاص للمنظومة تحت Dr-ajaj، **ما بيلمس** `gold-shop-app` ولا دار ذهب.

---

## ٩. طريقة الشغل بين الجلستين

- **جلسة الشات العادية (برا المشروع):** مخصصة لدار ذهب وزباين سوريا (التطبيق العادي).
- **هالمشروع:** مخصص للتطبيق المطوّر (المنظومة).
- **الربط بيناتهم:**
  - **كود GitHub:** كل ميزة جديدة بتنحفظ بالـ repo بـ commit message واضح، لتنقدر تنتقل للتطبيق العادي.
  - **الذاكرة المشتركة:** ذاكرة المشروع لازم تكون «متصلة».
- البحث بالمحادثات ما بيعبر بين الجلستين، فالمهم ينحفظ بالكود أو بالذاكرة أو بهالملف.
- ما في أي شغل بالمنظومة بيأثر على دار ذهب أو زباين سوريا الحاليين.

---

## ١٠. ملحق تقني مفصّل (مولّد من الكود بتاريخ 2026-12-04، نسخة 1.3.8+22)

### هيكل مجلدات الكود (lib)
```
lib
lib/app
lib/core
lib/core/config
lib/core/layout
lib/core/theme
lib/core/theme/seasonal
lib/core/widgets
lib/data
lib/data/fake
lib/data/models
lib/data/prices
lib/data/supabase
lib/data/sync
lib/features
lib/features/admin
lib/features/auth
lib/features/customers
lib/features/exchange
lib/features/export
lib/features/purchases
lib/features/reports
lib/features/sales
lib/features/sales/widgets
lib/features/settings
lib/features/settings/data
lib/features/settings/domain
lib/features/settings/pages
lib/features/settings/widgets
lib/src
lib/src/config
lib/src/router
lib/src/theme
lib/src/widgets
```

### الحزم الداخلية (packages)
```
gold_core
```

### المكتبات المستعملة (pubspec dependencies)
```
dependencies:
  flutter:
    sdk: flutter
  material_ui: ^1.1.0

  # The following adds the Cupertino Icons font to your application.
  # Use with the CupertinoIcons class for iOS style icons.
  cupertino_icons: ^1.0.8
  supabase_flutter: ^2.18.3
  local_auth: ^3.0.2
  qr_flutter: ^4.1.0
  share_plus: ^13.3.1
  path_provider: ^2.1.6
  pdf: ^3.12.0
  printing: ^5.14.3
  excel: ^4.0.6
  intl: ^0.20.3
  flutter_riverpod: ^3.5.0
  go_router: ^18.1.4
  drift: ^2.35.4
  path: ^1.9.1
  flutter_localizations:
    sdk: flutter
  gold_core:
    path: packages/gold_core
  drift_flutter: ^0.3.1
  package_info_plus: ^10.2.2
  url_launcher: ^6.3.3
  open_filex: ^5.0.0

dev_dependencies:
```

### ملفات السيرفر (migrations بالترتيب — سجل كل تعديل على قاعدة البيانات)
```
20261130000001_schema.sql
20261130000002_functions_triggers.sql
20261130000003_rls_seed.sql
20261130000010_debts_v2.sql
20261130200000_admin_license.sql
20261130200100_admin_owner_confirm.sql
20261130200200_member_access_until.sql
20261201000000_v121_admin_pause_message.sql
20261201000100_v121_pending_signups.sql
20261201000200_v121_returns_exchange.sql
20261202000000_v100_invites_min_build.sql
20261202100000_auto_min_build_from_manifest.sql
20261202200000_v129_lock_grace.sql
20261202300000_v130_seasonal_theme.sql
20261202400000_v130_required_min_build.sql
20261202500000_v131_presence.sql
20261202600000_v132_owner_signup_requests.sql
20261202700000_v133_admin_set_password.sql
20261202800000_v134_privacy_mode.sql
20261202900000_v135_hide_developer_member.sql
20261203100000_v136_admin_remove_member_deletes.sql
```

### جداول قاعدة البيانات (public)
```
activity_log
app_config
auth_events
cash_closes
client_presence
client_sessions
customer_debts
customers
debt_payments
developers
expenses
join_requests
members
price_snapshots
purchases
sale_payments
sales
shop_invites
shop_settings
shops
signup_rejections
stock_opening
```

### دوال السيرفر (RPC)
```
private.access_status
private.admin_activity
private.admin_app_config
private.admin_approve_user
private.admin_confirm_email
private.admin_members
private.admin_pending_users
private.admin_presence
private.admin_reject_user
private.admin_remove_member
private.admin_save_member
private.admin_set_block
private.admin_set_license
private.admin_set_lock_grace
private.admin_set_min_build
private.admin_set_owner_message
private.admin_set_password
private.admin_set_pause
private.admin_set_theme
private.admin_shops
private.admin_unconfirmed_users
private.client_build_ok
private.guard_client_build
private.guard_developer_member
private.guard_last_owner
private.guard_license
private.guard_member_block
private.guard_member_limits
private.guard_support_access
private.has_role
private.is_developer
private.is_developer_email
private.is_member
private.is_today
private.license_json
private.license_ok
private.link_member_on_signin
private.link_member_on_write
private.lock_grace_active
private.log_activity
private.log_auth_event
private.member_in_date
private.min_build
private.owner_approve_request
private.owner_create_invite
private.owner_join_requests
private.owner_reject_request
private.owner_set_support_access
private.redeem_invite
private.register_client
private.require_developer
private.require_owner
private.session_id
private.signup_candidate_email
private.stamp
private.stamp_closed_by
private.sync_min_build_from_manifest
private.touch_presence
public.access_status
public.admin_activity
public.admin_app_config
public.admin_approve_user
public.admin_confirm_email
public.admin_members
public.admin_pending_users
public.admin_presence
public.admin_reject_user
public.admin_remove_member
public.admin_save_member
public.admin_set_block
public.admin_set_license
public.admin_set_lock_grace
public.admin_set_min_build
public.admin_set_owner_message
public.admin_set_password
public.admin_set_pause
public.admin_set_theme
public.admin_shops
public.admin_unconfirmed_users
public.log_auth_event
public.owner_approve_request
public.owner_create_invite
public.owner_join_requests
public.owner_reject_request
public.owner_set_support_access
public.redeem_invite
public.register_client
```

### سير عمل GitHub Actions
```
ci.yml
pages.yml
release-ios.yml
release.yml
```

### ملفات إعداد المحل (shops/dar_dahab)
```
shops:
dar_dahab

shops/dar_dahab:
app_icon.png
app_icon_foreground.png
icon.png
logo.png
logo_mask.png
release.json
shop.json
```

### شاشات التطبيق (features)
```
lib/features/admin/admin_screen.dart
lib/features/auth/login_screen.dart
lib/features/customers/customer_detail_screen.dart
lib/features/customers/customers_screen.dart
lib/features/reports/reports_screen.dart
lib/features/sales/sales_screen.dart
lib/features/settings/settings_screen.dart
```

### آخر 40 تعديل بالكود (git log)
```
0bc603d chore(release): dar_dahab v1.3.8 manifests [skip ci]
6ab2c62 chore(release): dar_dahab v1.3.7 manifests [skip ci]
bbc0213 chore(release): dar_dahab v1.3.8 iOS manifests [skip ci]
cba8739 Windows: invoice/statement go straight to the customer's WhatsApp chat (image on clipboard, Ctrl+V)
b84d2b3 chore(release): dar_dahab v1.3.7 iOS manifests [skip ci]
c1de8b1 Windows: send invoice via native share sheet (WhatsApp), fall back to Downloads with a message
e2d5ede Developer «إزالة» deletes the member instead of deactivating
81d0850 chore(release): dar_dahab v1.3.6 manifests [skip ci]
12aec67 chore(release): dar_dahab v1.3.6 iOS manifests [skip ci]
8386eb1 v1.3.6+20 (optional): privacy hides business lists from support
20dc27f Privacy: hide business lists and block writes for the developer while masked; hide developer member row
20ca421 chore(release): dar_dahab v1.3.5 manifests [skip ci]
9a4ea2a chore(release): dar_dahab v1.3.5 iOS manifests [skip ci]
47778c0 v1.3.5+19 (optional): privacy mode
f7cd58f Privacy mode («وضع الخصوصية»): owner decides if tech support sees the numbers
9c33cae chore(release): dar_dahab v1.3.4 manifests [skip ci]
aca049f manifests: no-downgrade guard per platform; top level keeps the newest build
2f2a5ff chore(release): dar_dahab v1.3.4 iOS manifests [skip ci]
8f02466 v1.3.4+18 (optional): first Android build with the permanent signature
63d4d7a Android: stable release signature derived from ANDROID_KEY_SEED (updates install over the app)
a705615 chore(release): dar_dahab v1.3.3 iOS manifests [skip ci]
2c8cf41 v1.3.3+17 (optional): developer sets passwords
01f7152 feat(admin): developer sets a new password for any account
5349303 chore(release): dar_dahab v1.3.2 manifests [skip ci]
9342747 chore(release): dar_dahab v1.3.2 iOS manifests [skip ci]
be48205 v1.3.2+16 (optional): owner sees sign-ups, password eye; iOS in its own workflow; manifests never go backwards
cba791c feat(staff): owner sees app sign-ups in «طلبات الانضمام»; eye button on password fields
522b572 v1.3.1+15: add customer from the picker, developer «المتصلين» (optional update)
00b45b0 feat(customers): add a new customer right from the «الزبون (اختياري)» picker
ce3f113 feat(admin): developer-only «المتصلين» presence card
ad69cda chore(release): dar_dahab v1.3.0 manifests [skip ci]
e86a489 release: publish Android/Windows without waiting for iOS (publish_ios job)
b622212 v1.3.0+14: winter theme, one-tap updater, required/optional releases, Windows icon (required)
3494c81 Required vs optional releases (min_build in latest.json)
0a6c3e7 One-tap in-app updater, multi-size Windows icon, robust release tests
619f825 Seasonal themes: developer-controlled «ثيم الكريسماس ❄» (winter snow)
7166eb6 chore(release): dar_dahab v1.2.9 manifests [skip ci]
34b0507 Release automatically when a version bump is pushed
3e52e53 v1.2.9: «مهلة» also lifts the license offline lock and the update gate
46988e0 v1.2.9+13: local write lock + developer «مهلة»
```

---

## ١١. سجل القرارات الكامل بالترتيب الزمني (كل شي قلته أنا من أول المشروع)

هاد السجل منسوخ حرفياً من ذاكرة كريستين عن دار ذهب، بالإنجليزي متل ما انحفظ. بيبيّن كيف تطورت القرارات، وإذا قرار جديد ناقض قرار قديم، **الأحدث هو الصح**.

- designing an accounts page (totals, results, auto-deducting cost from gross profit) for his friend who works at a gold shop
- the friend owns the shop, named "Dar Dahab ✦ دار دهب"; page opened from the friend's phone, data saved inside the page
- chose the ivory light style (option 2) for the page
- keep for later: auto-fetch daily dollar/gold prices via the الليرة اليوم (sp-today.com) API
- wants to hand the page over to the friend to run himself, outside Claude
- friend uses an iPhone; standalone HTML via WhatsApp didn't work there
- (Nov 2026) turn the Dar Dahab page into an app, mainly iOS (iPhone, maybe iPad), possibly Android too
- (Nov 28) friend has no GitHub account, so the app is built on his own GitHub
- the app must be fully independent of Claude; no App Store / Apple Developer account unless forced
- prefers a real app over a PWA; wants data backed up online
- (Nov 28) no subscriptions; free sideloaded iOS app via SideStore, in-app refresh + countdown of days left on 7-day signing, per-user login
- rejected LiveContainer: must be a normal native iOS app opening from its own icon; each customer's Supabase separate; foundation fixed from the start so nothing gets reworked
- approved a 5-step animation guide (tap icon → app opens → tap refresh → SideStore renews → back with 7 days) behind a small button in Settings
- one base GitHub setup reused for future gold-shop customers (same calculation), nothing left tied to him after handover
- base repo name `gold-shop-app`; Abdulrahman is customer #1
- (Nov 28) full professional business setup: iPhone/iPad, Android APK, computer (Windows EXE); Abdulrahman gets iPhone + iPad
- (Nov 28) he sets everything up for each customer himself; customer does nothing
- (Nov 29) Abdulrahman's calculation is the base calculation for all company gold-shop apps; v1 includes extras (stock/expenses/cash close in Settings menu, Face ID/fingerprint/PIN lock, employee activity log, charts); a clickable preview shown to Abdulrahman before building
- (Nov 29) price sources: gold $ price from sp-today; SYP value = $ price × Telegram dollar rate; Telegram channel الليرة الآن (t.me/sy2naw); new lira with old shown; payment by cash / شام كاش / bank card in $ and/or ل.س; WhatsApp invoices as a designed image
- (Nov 30) Abdulrahman approved the preview; developer control over every shop: see everyone who signs in, block anyone even if the owner added them, per-shop license (dated or permanent, revocable)
- (Nov 30) access model: no access without license/owner approval (never an empty fresh workspace); only he grants owner role and opens shops; no cap on staff; owner can give each employee an access expiry and extend it; he can confirm a user's account himself
- (Nov 30) later wants one developer hub app to manage all customer shops ← (هاد أصل فكرة لوحة التحكم الخارجية)
- (Dec 1) one build for all: developer panel shows only for his email; nobody else can see or detect it
- (Dec 1) email confirmation stays on; confirmed sign-ups without access show "waiting for access" and appear in his panel as pending
- (Dec 1) desktop version has its own wide layout; test on his own iPad first
- (Dec 1) exchange rate from sp-today by default, Telegram fallback; Settings toggle (one on disables the other)
- (Dec 1) customer cloud resources must not be on his own Google account
- (Dec 1) dropped Google sign-in; email + password only
- (Dec 1) building the app to sell to other gold shops; Mac version too; new customers only need reskinning
- (Dec 1) 7-day renewal: each user renews on their own device (LocalDevVPN + refresh); not needed on Windows/Android
- (Dec 1) dedicated email + Apple ID per shop (in the shop's name) for signing iOS
- (Dec 1) firmly rejected paid Apple Developer account for the normal app (customers would be stranded if he stops)
- (Dec 1) no phone number of his on shop Apple accounts; rejected web/home-screen version; no public links showing his name; ask before starting any new work
- (Dec 1) taps only (no swipe); iPad portrait = phone layout, landscape = desktop; 7-day renewal automatic in background via SideStore
- (Dec 2) handover remote: download link + video call; emblem-only beige icon; one email per account
- (Dec 2) version numbering continues (no reset to v1); old versions get forced-update notice and stop saving
- (Dec 2) public links under GitHub org "Dr-ajaj" (company), each shop a path (dr-ajaj.github.io/dardahab)
- (Dec 2) code repo private (Dr-ajaj/gold-shop-app), only download site public
- (Dec 2) from 1.2.9 the app locks saving after 3 days without contacting the server
- (Dec 2) per release: required (locks older) or optional (dot); developer «مهلة» grace control
- (Dec 2) each customer app has its own developer panel; all developer features are part of the base; seasonal themes controlled by him, customer gets only on/off; updates never require reinstall
- (Dec 2) «تحديث كبير» = forced, locks screen; «تحديث صغير» = optional dot; default always small
- (Dec 2) future handover: code stays his; customer's email becomes Supabase owner; privacy mode for the owner
- (Dec 2) privacy mode: generic «الدعم الفني» toggle; when off, all business numbers show as stars
- (Dec 3) privacy mode also hides what was sold/bought and operation counts; confirmation emails via Brevo under Dar Dahab's account
- (Dec 3) Dar Dahab's Gmail dardahab.sy@gmail.com owns Dar Dahab's services; Supabase org «Dar Dahab» created, project moved into it, dardahab.sy = Owner
- (Dec 3) he stays as Developer in the Dar Dahab org (frees his 2 free Supabase projects for مصاريفي and his clinic app)
- (Dec 3) rejected a GitHub-based server route for client projects (keeps client work off his accounts)
- (Dec 3) calc rule: net profit (g) = gross profit (g) − 0.085 × weight
- (Dec 3) Windows invoice sending: open WhatsApp chat on the customer's number directly + image on clipboard (Ctrl+V) — released in 1.3.8
- (Dec 3) «تسجيل مبيعات فقط» showing zeros is intended (sees only own today's sales); he agreed, no change
- (Dec 3) invoice photo-reading (camera/upload, AI) postponed
- (Dec 4) new vision: the platform («التطبيق المطوّر») — branded merchant apps + free public app + external control hub, Saudi-first; discussion only, no building yet; work moves to this Claude Project
- (Dec 5) «بلّشي» for «قاعدة البيانات»: building started (phase 1 = repo Dr-ajaj/gold-hub + Supabase project gold-hub on his own account + sign-in screen)
- (Dec 5) project maps with Graphify, kept in this private repo under `maps/` (see القسم ١٦): one map for دار ذهب (done), one for قاعدة البيانات/المنظومة (built and updated as building progresses), and one overall merged map. Sessions query the maps instead of reading every file

- (Dec 8) Dar Dahab PWA (web) beside SideStore, not instead of it: online only, same Supabase/accounts/permissions, at dr-ajaj.github.io/dardahab/app/ (see القسم ١٧); he approved one guard line on main in publish_site.sh
- (Dec 8) server-side price fetch test: sp-today (gold + USD) and t.me/s/sy2naw are reachable and parseable from a Supabase Edge Function (gold-hub, test only, no DB); no build until he approves (see القسم ١٩)
- (Dec 9) server price fetch: Edge Function lives in EACH shop's own Supabase project (not central in gold-hub), to keep clients separate from his accounts; risks + mitigations agreed (see القسم ١٩); still no build until he approves the plan
- (Dec 9) he approved step 1: fetch-prices built and tested on gold-hub only (schema price_lab), code in gold-shop-app PR 3 (new files only); all karats saved; 15-min cron; 15% jump guard with confirm-on-next-run; Dar Dahab untouched (see القسم ١٩)
- (Dec 9) step 2 (app reads the shop server first, device fallback; no UI change; 279 tests) on gold-shop-app PR 3, draft, not released; 15-min cron is enough for him (see القسم ١٩)
- (Dec 9) price health check for the developer (admin_price_health, tested on gold-hub); old-price cleanup postponed (small data); Dar Dahab migration written, NOT applied (see القسم ١٩)
- (Dec 9) step 3 LIVE on Dar Dahab (he said «بلشي اي»): fetch-prices deployed on its own Supabase, verify_jwt OFF (he toggled it; the function does its own auth), migration applied (price_fetch_log + admin_price_health + cron every 15 min), first test fetch OK; app update not released yet (see القسم ١٩)
- (Dec 9) released 1.3.11 (small update): app reads prices from the shop server first, device fallback; PR 3 merged; Android/Windows/iOS builds OK
- (Dec 9) PWA web build now ships automatically with every release (pwa branch merged into main, release.yml web job, PR 4); 1.3.11 web deployed
- (Dec 9) server functions deploy from GitHub (no computer): one scoped Supabase token per shop as GitHub secret, never expires; CORS fix for the web «تحديث» button deployed (PR 5, 6)
- (Dec 9) he asked: app must lock if the shop owner removes his developer access from the shop's Supabase; agreed approach = hub checks with his own token, app asks the hub; separate thread
- (Dec 9) storage-full plan (LATER, not now): warning when the shop DB nears full; shop picks rolling retention (drop oldest by date) or full reset; before any delete a full backup as PDF + Excel + Word from one link; in Settings; developer can also control it from قاعدة البيانات (see القسم ٢١)
---
- 2026-12-09: نسخ تجربة «قاعدة البيانات» على GitHub Actions + PWA على dr-ajaj.github.io بمسار خاص (§15).
- 2026-12-10: صفحة تنزيل «قاعدة البيانات» + تحديث صغير من جوّا التطبيق + أيقونة أ + إصدار 0.0.2 (§15).
- 2026-12-12: طريقة «القطعة الجاهزة + الموصلات» للتطبيقات والزباين الجداد، وكريستين بتقترحها لكل زبون جديد؛ سكريبت كامل بملفات المشروع (§23).
- 2026-12-16: د. محمد اعتمد تصميم القاعدة الجديد (فرع `hub-simple`، 0.0.14/0.0.15)، و«ملف تسليم محل» رجع فوقه بلا إصدار.
- 2026-12-13: د. محمد اختار من اقتراحات القاعدة البند ٥ (ملف تسليم محل جديد) والبند ٦ (تقارير الأعطال)، كل واحد بخيط. أولوية البناء متل ما اتفقنا: Azure أول، بعدين GitHub، وآخر شي جلسة كلاود (§23).
- 2026-12-13: تسمية: الكود المشترك اسمه **«القالب الأساسي»** (مو «تطبيق دار ذهب»)، ودار ذهب أول محل طلع منه. وأي محل بيطلب، منعدّل القالب إله بس (الشكل، الكبسات، أي شي، حتى الحسبة)، والتعديل بيكون خاص فيه (§23).
- 2026-12-15: الأدوات الخمسة + «شو الجديد» انبنوا (1.3.19 ويب)، والسيرفر v147 جاهز للصق (§29).
- 2026-12-16: النسخة العادية والكاملة: مفتاحين جداد (auto_prices، settings_tools) وحد موظفين، السيرفر v148 جاهز للصق، 1.3.20 ويب (§31).
- 2026-12-17: مالك المحل بيأكّد «حسابات غير مؤكدة» من الموظفين وبيختار مدير/مبيعات/مشاهدة (مو مالك)، مفتاح staff_confirm، السيرفر v151 جاهز للصق، 1.3.21 ويب (§33).
- 2026-12-14: كل ميزة جديدة إلها مفتاح بـ«قاعدة البيانات»: بتنزل مقفولة ومخفية، بتنفتح لحالها للاشتراك الكامل، والمطوّر بيفتحها لأي محل حتى لو مو دافع (§26).
- 2026-12-14: التحديث الإجباري صار لكل محل لحالو من القاعدة (كبير/صغير)، والأدوات المقفولة بتبين بقفل صغير وبتفتح صفحتها بأرقام مثال بلا كبس (1.3.16 لـ1.3.18، §28).
- 2026-12-14: لوحة القاعدة الجديدة متل المعاينة المعتمدة: 10 أقسام، صفحة محل بـ8 تبويبات، الأعضاء بينعدّلوا كلهن، الليلي افتراضي (0.0.11، §28).
- 2026-12-15: الخطط: تجربة، عادية (~300$)، كاملة (~500$). الأسعار مو مكتوبة باللوحة لأن ملفات الموقع عامة (0.0.12، §28).
- 2026-12-15: «محل جديد بكبسة» بدو رابط سيرفر ومفتاح عام شغّالين قبل الحفظ، والعقد فيه خيار «دائم» بلا تاريخ نهاية (0.0.13 + v008، §28).
- 2026-12-15: GitHub Actions موقّف بسبب الفوترة، ود. محمد ما بدو يدفع هلق؛ أندرويد وويندوز ناطرين (§28).
- 2026-12-15: د. محمد طبّق v145 وv146 عسيرفر دار دهب بإيدو (§28).
- 2026-12-15: مطابقة: «ملف تسليم محل» ناقص من القاعدة 0.0.13 (فرعه ما انضمّ)، وتقارير الأعطال بدار دهب لسا برّا `main` (§30).
- 2026-12-16: تصميم جديد خاص بدار دهب بس، بفرع `claude/project-thread-e5mly3` بـ gold-shop-app من `main` d97c97f. بينعمل كخيارات بملف المحل (`shops/dar_dahab/`) جوا القالب الأساسي، والحسبة ما بتنمس. التفاصيل لسا ناطرة د. محمد (§23).
- 2026-12-16: أول شغل بالفرع: «شاشة المحل» لتلفزيون دار دهب (Samsung UA65U8000FUXTW، منزلي): ترتيب «أ»، شارت TradingView حي + الأونصة حية كبيرة + عيارات التطبيق بالضبط (مبيع/شراء $ للغرام + ≈ ليرة، ٢١ و١٨ أبرز) + الدولار. منشورة بموافقته؛ 2026-12-17 انتقلت لـ `dr-ajaj.github.io/dardahab/tv/` (طلبو: جوا مجلد المحل) و`publish_site.sh` بيحميها (gold-shop-app PR 11). أسعار العيارات بدها لصق v149 `screen_prices()` (anon، أسعار بس) عسيرفر دار دهب بإيده (§23).
- 2026-12-16: `hub-simple` (0.0.18) انضمّ لـ `main` بالقاعدة، ومن هلق كل شغل القاعدة الجديد على `main` (§27).
- 2026-12-17: كل مساعد بيبلّش من خرائط Graphify وبيقرأ بس الملفات يلي بيلزمو، وبيجدّد الخريطة بآخر شغلو (قاعدة 18، §16).
- 2026-12-17: كل مساعد بيمسك ملف ملاحظات قصير، ما بيحتفظ باللوغات الخام، وكل شغلة جديدة مهمة صغيرة من الملاحظات + الخريطة (قاعدة 19، §16).
- 2026-12-19: خطة تطبيق الناس + ترتيب القاعدة حسب البلد والنشاط (§38)، تخطيط ومعاينة بس، بانتظار قرارات د. محمد.
- 2026-12-19: طرق الدفع بالقاعدة صارت بس «دفعة وحدة» و«اشتراك سنوي» (الشهري انشال)، ومعها المبلغ والمدفوع والباقي ومعلومات صاحب المحل (§35).
- 2026-12-19: «حساب العرض» لدار دهب: إيميل وكلمة سر محجوزين بيفتحوا محل وهمي على الجهاز بلا أي اتصال بالسيرفر، لعرض التطبيق عالزباين (§37).
- 2026-12-21: الديمو السعودي: ✕ عالنوافذ الكبيرة، ملخص الشراء مكان ملخص البيع، تبويب الإعدادات بيرجّع للقائمة، ورسالة حفظ بالمخزون (§37-ب، وافق 2026-12-22).
- 2026-12-19: شاشة التلفزيون: كبسة عجدول الأسعار بس بتبدّل (ليرة فوق كبيرة، دولار تحت) وكبسة تانية بترجّع؛ لمعة بتمرق عحروف الشعار بس. «ل.س» أصغر. منشورة بموافقته (§36).
- 2026-12-19: «شو الجديد»: إذا ما في فيديو للتحديث (404) زر «افتح الفيديو» ما بيطلع أبداً، لحتى ما يفتح صفحة 404 (§29، PR 19).
- 2026-12-22: إصدار 1.3.27 (تحديث صغير اختياري) بطلب د. محمد: أندرويد وويندوز وويب، ومعه تعديلات الديمو (§41).
- 2026-12-24: ربط خدمة الإيميل المجانية ما بينعمل هلّق؛ صار خطوة بتجهيز كل زبون جديد بدءاً من أول زبون (§23، §42).
- 2026-12-24: الجهاز المحظور لازم ينرفض قراءته وكتابته من السيرفر (v156، §43). اندمج وانطبّق على دار ذهب بموافقته.
- 2026-12-24: نسخة يومية مشفّرة على جهاز صاحب المحل/المدير + مفتاح احتياطي للمطوّر (§44). اندمج (PR 37)، بلا إصدار.
- 2026-12-24: انتشر دار ذهب 1.3.28 والقاعدة 0.0.24 (اختياري) بموافقته: رمز التحقق، سجل التغييرات، النسخة اليومية المشفّرة، نصوص فصحى (§49).
- 2026-12-24: رمز تحقق ثاني لحساب المطوّر: اندمج وانطبّق على السيرفرين، وبيتفعّل بعد الإصدار (§49).
- 2026-12-24: كل نصوص البرامج بالفصحى (العامية بالمحادثة بس). شاشة «امسح بس» اندمجت وv159 على دار ذهب (§46).
- 2026-12-24: سجل التغييرات أوسع، والمالك ما بيمحيه من التطبيق، والمسح للمطوّر بس بلا تعديل (§46). v158 انطبّق على دار ذهب بموافقته.
- 2026-12-24: تطبيق الناس: الاسم Aurelian وشعار حرف A، السعودية أول (ريال)، المتاجر الأقرب بآخر الرئيسية، والترويسة بتضل متل ما هي (§38).
- 2026-12-25: الباقات الأربعة وبيانات المحل وتنبيهات انتهاء الاشتراك بالقاعدة، والدفع دائم أو شهري بس (§54).
- 2026-12-25: د. محمد وافق على كل بنود فحص الأمان الباقية سوا (12 بند) واعتمد شكل «طريقة الدفع» وحساب الصندوق الجديد. مبنيين على فرع، ووافق على الدمج والتطبيق 2026-12-25، والنشر بموافقة لحالو (§50).
- 2026-12-25: د. محمد وافق على تطبيق v169 على دار ذهب ونشر تحديث صغير، وانتشر 1.3.29+43 (§50).
- 2026-12-25: د. محمد: رمز التحقق الثاني بيضل اختياري (يلي بدو يشغّلو). وافق على تطبيق حماية الأجهزة v157 على دار ذهب: **انطبّقت ومطفية** (التشغيل من القاعدة). v170 لسا مو مطبّق. طلب كبسة «إرجاع» للمحذوف من سجل العمليات لمدة معينة (لسا ما انبنى). المستودعات بترجع Private أول الشهر.
- 2026-12-25: د. محمد وافق على سجل حركة المخزون (البند 34) بالنسخة السعودية (حساب العرض) وألغى كبسة الجرد وتقرير الفروقات. اندمج (gold-shop-app PR 58)، مو منشور (القسم ٥٥).
- 2026-12-26: د. محمد وافق تنبني «عقود المحلات» التلقائية كلها متل المعاينة، مع الملاحظات ورفع الملف (§62).

## ١٢. مسرد مصطلحات (مشان ما يصير لخبطة)

| المصطلح | المعنى |
|---|---|
| المحل / المتجر / shop | محل ذهب زبون عنا (مثلاً دار ذهب) |
| التاجر / الصايغ | صاحب محل الذهب |
| المالك (owner) | صاحب المحل جوا التطبيق، أعلى صلاحية بالمحل |
| المطوّر (developer) | أنا، فوق الكل، مخفي |
| لوحة المطوّر | لوحة التحكم جوا كل تطبيق، إلي بس |
| لوحة التحكم الخارجية / الهب | تطبيق أو صفحة مستقلة إلي، بتربط كل المحلات (بالمنظومة) |
| الترخيص (license) | إذني للمحل يشتغل، لتاريخ أو دائم |
| المهلة (grace) | فتح مؤقت لمحل مقفول |
| reskin | نفس التطبيق باسم وشعار وألوان محل جديد |
| SideStore | طريقة تنزيل تطبيقات الآيفون بلا App Store (مجانية، تجديد كل 7 أيام) |
| Supabase | السيرفر وقاعدة البيانات وتسجيل الدخول |
| RLS | قواعد بالسيرفر بتحدد مين بيشوف شو |
| migration | ملف تعديل على قاعدة البيانات، بينحفظ بالكود |
| build number | الرقم بعد + بالنسخة، رفعه بيطلق إصدار |
| الدعم الفني | مفتاح الخصوصية عند المالك: بيسمحلي شوف الأرقام أو لا |
| غ | غرام |

### 2026-12-04 — إصدار 1.3.9+23 (تحديث صغير، اختياري)
- **ذيل صورة الفاتورة:** «شكراً لثقتكم بـ {name_ar}» و«Thanks For Your Trust In {name_en}» من shop.json (بدار دهب: «دار دهب / Dar Dahab»، بالدال).
- **أجرة الورشة غ | $:** زر صغير جنب الخانة، الافتراضي غ. إذا $: الأجرة ÷ سعر غرام البيعة = غ/غ. **بتنحفظ دائماً بالغرام** (السيرفر والتقارير ما تغيّروا). قلب الوحدة بيحوّل الرقم المكتوب (غ×السعر أو $÷السعر). صار جزء من الحسبة الأساسية لكل التطبيقات.
- **باقي:** رقم الفاتورة التسلسلي (منع التكرار + الأرقام المنطوطة «ملغية» بالتقارير)، بانتظار آخر رقم من عبد الرحمن. بينعمل بجلسة جديدة.

### 2026-12-04 — طريقة الشغل مع Claude Code (قرار)
- كل مهمة = **جلسة Claude Code جديدة** فيها الـ3 repos، وأول رسالة: «اقرئي REFERENCE.md والتزمي فيه». الجلسة الطويلة بتغلى مع كل رسالة.
- آخر كل جلسة: كريستين بتضيف القرارات لهالملف. هيك الجلسات بتفهم بعض.
- النقاش الطويل (أفكار، بزنس، أسعار) بجلسة نقاش وحدة، وخلاصتها بتنكتب هون.

### 2026-12-04 — هيكل المنظومة (كلام د. محمد)
- **سوريا:** تطبيق عادي لكل محل (متل دار دهب)، نفس الأساس والحسبة **بالضبط**، بيتغير بس الشكل والشعار والترتيب. **(معدّل 2026-12-13: المحل يلي بيطلب، بيصير إله تعديلات خاصة فيه، حتى بالكبسات والحسبة، شوف §23.)** ولا ميزة بتنقص عن دار دهب.
- **السعودية:** ٣ تطبيقات متناسقة وفخمة: (١) تطبيق الصايغ لكل محل (اشتراك: تجربة، شهري، سنوي، دائم، وميزات بريميوم بتنفتح من الترخيص)، (٢) تطبيق الناس مجاني (المحل بيدفع ليعرض)، (٣) لوحة المطوّر الخارجية إلي بس، فيها كل المحلات (سوريا والسعودية)، وكل محل إله لوحته الخاصة جواها.
- هيكل الكود: كل محل مجلد تحت `shops/` (متل `shops/dar_dahab`). تطبيقات السعودية بـ repo جديد خاص.
- **الباركود:** قارئ الباركود (USB/بلوتوث) بيشتغل كأنو كيبورد بيكتب الرقم وبيكبس Enter، فبيمشي مع التطبيق عالكمبيوتر بلا تعريفات خاصة. والكاميرا كمان ممكنة عالموبايل. (التجربة الفعلية على جهاز لسا ما انعملت.)

### 2026-12-04 — قاعدة الجلسات والتسليم (قرار د. محمد)
- الشغل دائماً بجلسات **Claude Code** فيها الـ3 repos (مو شات عادي، لأنو الشات ما بيقدر يبني أو ينشر).
- **كريستين بتراقب طول الجلسة:** لما تطوّل (بعد مهمة كبيرة، أو قبل ما يصير compact، أو بعد ~3 مهام)، بتوقف وبتقول: «🔔 افتح جلسة جديدة» وبتعطي **نص تسليم** جاهز للنسخ.
- **نص التسليم** فيه: (١) رسالة البداية الثابتة، (٢) وين وقفنا، (٣) الخطوة الجاية بالضبط، (٤) أي فروع أو ملفات معلّقة. وقبل ما تعطيه، بتحدّث هالملف بكل القرارات.
- **رسالة البداية الثابتة** (بتنحط أول كل جلسة):
  > مرحبا كريستين. اقرئي REFERENCE.md كامل من Dr-ajaj/gold-platform-docs والتزمي فيه، وحدّثيه بأي قرار جديد. ردود قصيرة ومرتبة باللهجة السورية. المهمة: …

---

## ١٥. «قاعدة البيانات» (تطبيقي الكبير فوق الكل) — المواصفات (موافَق عليها 2026-12-04)

### القرارات
- **أول شي منبنيه بالمنظومة.** تطبيق لإلي بس: كمبيوتر (تصميم عريض) + موبايل، كل المنصات.
- **دار دهب وتطبيقات المحلات بتضل متل ما هي** مع لوحتها الداخلية. اللوحة الكبيرة بتنربط **من فوق** بلا ما يتغير شي جوا تطبيق المحل، وما حدا بيعرف فيها.
- مرنة: بتستقبل تطبيقات المحلات (سوريا والسعودية) وتطبيق الناس لاحقاً. أول تجربة: ربط دار دهب.
- **السيرفر:** حساب Gmail جديد **للشركة** + منظمة Supabase لحالها (مجاني). ما بيلمس مشاريعي الشخصية (العيادة، مصاريفي). بتخزّن بيانات تحكم بس (تراخيص، اتصال، نسخ، رسائل). بيانات البيع بتضل بسيرفر كل محل. السعودية لاحقاً: سيرفر مركزي مدفوع (Pro ~25$ بالشهر، **بدها تأكيد**).
- **طريقة الربط** (نبض من كل تطبيق للوحة، أو اتصال بسيرفر كل محل كـDeveloper): **ما تأكدت**. بتنفحص بجلسة البناء قبل ما يبلّش، وبتنعرض علي.
- الدخول: إيميلي + كلمة سر + بصمة أو PIN.

### شو بتحكم فيه
**🌍 كل المحلات سوا:**
- رسالة أو إعلان للكل أو لمجموعة (دولة، باقة)
- ثيم موسمي
- إقفال طوارئ
- تحديث إجباري أو اختياري، وحد أدنى للنسخة
- مهلة جماعية
- تفعيل ميزة أو إطفاؤها
- إظهار أرقام الدعم أو إخفاؤها

**🏪 كل محل لحاله:**
- **الترخيص:** تجربة (7 أيام / 14 / شهر)، شهري، سنوي، دائم، تمديد، إيقاف، إلغاء، مع سبب
- **الباقة:** أساسي أو بريميوم، وكل ميزة مفتوحة أو مقفولة (مخزون، باركود، موظفين، تقارير متقدمة، «اعرض بمتجري»)
- **حد الموظفين والأجهزة**
- **المتابعة:** مين متصل، ونسخة كل جهاز ومنصته، وسجل الدخول والرفض، وآخر نشاط، وآخر مزامنة
- **الموظفين:** حظر، تغيير كلمة سر، تعطيل، تغيير دور، موافقة على طلبات الانضمام
- ثيم ورسالة خاصين بالمحل
- فوتة على لوحته الداخلية (بشروط «الدعم الفني» والخصوصية متل هلق)
- ملاحظات خاصة إلي عن المحل (تواصل، دفعات)

**📊 عام:**
- كل المحلات بلمحة: شغّال / مقفول / تجربة / متأخر
- اشتراكات وتواريخ انتهائها، ودخل شهري وسنوي، ودفعات مسجّلة بإيدي
- **تنبيهات:** ترخيص قرّب يخلص، محل ما اتصل من 3 أيام، نسخة قديمة، تسجيلات جديدة بانتظار الموافقة، محاولات دخول مرفوضة كتير
- سجل كل شي عملته أنا باللوحة (مين، شو، إيمت)
- إضافة محل جديد (اسم، دولة، باقة، ترخيص)، وتصدير تقارير

### طريقة الشغل
- جلسة **نقاش** وحدة (بلا كود)، ولما قول «طبّقي» بتفتح جلسة Claude Code للبناء، بتتابعها، وبترجعلي بالنتيجة.
- repo جديد خاص تحت Dr-ajaj، ما بيلمس gold-shop-app إلا لربط دار دهب، وبموافقتي.

### 2026-12-04 — تسميات جديدة + الخطوة الجاية
- **«لوحة المطوّر»** = اللوحة المخفية جوا كل تطبيق محل (متل دار دهب).
- **«قاعدة البيانات»** = تطبيقي الكبير فوق الكل (القسم ١٥).
- دار دهب خلصت لهلق (باقي بس الرقم التسلسلي لما يجي رقم عبد الرحمن). **الخطوة الجاية: بناء «قاعدة البيانات»**، وأول تطبيق بينربط فيها دار دهب.
- **CLAUDE.md** بالـ3 repos: ملخص القواعد. نسخة الموقع العام بلا أي اسم أو إيميل، وبتنحط من `distribution/CLAUDE.md` مع كل نشر (لأنو نشر الموقع بيمسح الـrepo).

### 2026-12-05 — خط أحمر + خطة «قاعدة البيانات» (قرار د. محمد)
- **خط أحمر:** ممنوع أي معلومة مو متحقق منها أو مخترعة. دار دهب على **Supabase** (مو Firebase). أي جواب تقني بينتحقق من هالملف أو من الكود قبل ما ينقال.
- **كل تطبيق محل:** repo أو مجلد خاص، وسيرفر Supabase خاص على إيميل المحل نفسه، وما في شي بيلمس حساباتي. أنا بتحكم من لوحة المطوّر المخفية بس.
- **أسئلة التاجر الجديد:** سوفت وير بس حالياً (بلا هاردوير). السجل التجاري اختياري، لأنو بسوريا ممكن ما يكون في.
- **«قاعدة البيانات»:** قبل البناء بدنا **خطة مفصّلة أول** (مو «بلّشي» لسا). الخطة المقترحة: اللوحة بتدخل على سيرفر كل محل بإيميل المطوّر وبتستعمل أوامر admin_ الموجودة (بلا تعديل على دار دهب). هاد **استنتاج من الكود، ما انجرّب**، وبدو تجربة قراءة بس على دار دهب بموافقتي.
- **معلّق:** سيرفرات محلات السعودية: سيرفر لكل محل على إيميله + سيرفر صغير للشركة لتطبيق الناس (مقترح)، أو سيرفر مركزي واحد (§8). لسا ما تقرر.
- **(2026-12-05 مسا) «بلّشي» لـ«قاعدة البيانات»**، وأول محل بينربط: دار دهب. موافقة على **تجربة قراءة بس** على سيرفر دار دهب (بلا أي كتابة). د. محمد طلب سيرفر اللوحة يكون على حسابه mohammed0509152608 بدل Gmail جديد للشركة (§15). كريستين نبّهت إنو هاد بيعارض §15 والقاعدة ١١، وإنو حد المشاريع المجانية (٢ لكل Owner) ممكن يكون مليان. **القرار النهائي معلّق.**
- سيرفرات الكلاود ممنوع توصل لـ Supabase (proxy 403)، فأي تجربة على السيرفر بتنعمل من كمبيوتري (Remote Control).
- **(2026-12-05) قرار:** سيرفر «قاعدة البيانات» على **حساب د. محمد الشخصي** بـ Supabase (منظمة جديدة إلها). هاد بيلغي بند «Gmail جديد للشركة» بـ §15 (**ملغى**). تنبيه: إذا الحساب فيه مشروعين مجانيين شغّالين، المشروع التالت ممكن ينرفض أو يحتاج خطة مدفوعة. ما تأكدت من العدد الحالي.

### 2026-12-05 — بدء بناء «قاعدة البيانات»، المرحلة ١ (تنفيذ كريستين)
- **repo:** `Dr-ajaj/gold-hub` (خاص). الكود على الفرع `claude/project-thread-58pgwn` (صار هو الافتراضي لأنو الـrepo كان فاضي، ما في `main` لسا). *(2026-12-14: الشغل الحقيقي صار على `main`، بس الفرع الافتراضي بـ GitHub لسا `58pgwn` القديم على 0.0.1. شوف §٢٧.)*
- **التقنية:** Flutter (ويب، أندرويد، iOS، ويندوز، ماك)، عربي RTL، خط IBM Plex Sans Arabic (نفس دار دهب). نسخة **0.0.1+1**.
- **السيرفر:** مشروع Supabase اسمه `gold-hub`، المنطقة `eu-central-1` (فرانكفورت، اختيار كريستين لأنو قريب من سوريا والسعودية، **بينغيّر إذا بدك**)، بمنظمة حساب د. محمد (`mohammed0509152608-dot's Org`)، خطة **مجانية** (كان فيها 0 مشاريع، فما في كلفة).
- **الجداول (migration v001):** `developers` (الإيميلات المسموحة، فيها إيميل المطوّر نفسه يلي بدار دهب)، `shops` (سجل المحلات المربوطة: اسم، دولة، رابط سيرفره، مفتاحه العام بس)، `audit_log` (كل شي بعمله باللوحة). كل الجداول مقفولة بـ RLS: بس إيميل بـ `developers` ومأكَّد بيقرأ أو بيكتب. دالة `hub_whoami()` بتقول للتطبيق إذا الداخل هو المطوّر. فحص الأمان بـ Supabase: بلا ملاحظات.
- **شاشة الدخول:** إيميل + كلمة سر. أي حساب مو مطوّر بيطلع فوراً مع «هالحساب ما إله صلاحية». **البصمة/PIN لسا ما انعملت** (مرحلة جاية).
- **الشكل:** غامق سادة + ذهبي، زر عريض بيضاوي. **معاينة بس، بانتظار موافقة د. محمد** (صور: `hub-build/preview-1/` بملفات المشروع).
- **لسا ناقص:** أول حساب دخول (د. محمد بيعمل حسابه بنفسه، ممنوع كلمات السر بالشات)، إطفاء التسجيل العام من إعدادات Supabase، خريطة `maps/platform` (بتنبنى مع ربط دار دهب لأنو الكود لسا صغير)، ربط دار دهب (قراءة بس).

### 2026-12-06 — قرارات د. محمد على «قاعدة البيانات» (موافَق عليها)
- **ألوان القاعدة:** #0D1B2A، #1B263B، #415A77، #778D7A، #D4C4A8، #F4F1DE (مرجع ألوان بس، بلا تدرج). خانات بيضاوية مع كبسولة أيقونة دائرية، وإحساس أنيق كلاسيكي. **الشكل الغامق+الذهبي (معاينة 1) ملغى.**
- **شاشة الدخول:** عنوان «قاعدة البيانات» فوق، «نسيت كلمة السر»، «تذكّرني»، أيقونة العين، وبعدين بصمة + PIN.
- **المنطقة فرانكفورت:** بتضل (أقرب منطقة لـ Supabase لتركيا وسوريا، وما في منطقة خليجية).
- **مقترحات معتمدة ضمن المشروع:** صفحة تنبيهات (ترخيص قرّب يخلص، محل ما اتصل، نسخة قديمة)، سجل كل شي + تصدير تقارير الدخل، زر للفوت على لوحة مطوّر أي محل، رسائل/ثيمات/إقفال طوارئ لكل المحلات بكبسة، نسخة احتياطية تلقائية لإعدادات كل محل، صحة سيرفرات المحلات (قرب حد الخطة المجانية)، بحث عام عن موظف أو إيميل بكل المحلات، تذكير دفعات الاشتراك مع سجلها، تفعيل محل جديد بكبسة (قالب)، خريطة نسخ التطبيق على الأجهزة، تأكيد بالبصمة للأشياء الخطيرة، ملاحظات وتواصل لكل محل، وضع قراءة بس، تقرير أسبوعي تلقائي، تجربة الميزات على محل واحد قبل التعميم، دخول موظفي دعم لاحقاً بصلاحيات محدودة، تعدد العملات بالتقارير (المجموع بالدولار). **القائمة مقفولة: ما في اقتراحات زيادة، والبناء على مراحل.** *(2026-12-14: د. محمد طلب إضافات جديدة، شوف §26.)*
- **الترتيب الجاي:** الشكل الجديد + معاينة ← ربط دار دهب (قراءة بس) ← بصمة و PIN. **الشغل موقّف لحتى يتجدد الليمت الأسبوعي.**

### 2026-12-09 — شكل «قاعدة البيانات» النهائي (موافقة د. محمد)
- **فاتح** (استثناء لقاعدة «ألوان غامقة»، لقاعدة البيانات بس): خلفية كريمية #F4F1DE، لوحة بيج #E6DDCB مدوّرة، خانات كبسات بخط رفيع مع كبسولة أيقونة #415A77، زر «دخول» #415A77. الشكل الغامق (معاينة ٢) ملغى. معاينة: `hub-build/preview-4/cream_*`.

### 2026-12-09 — ربط دار دهب بـ«قاعدة البيانات» (قراءة وكتابة، قرار د. محمد)
- د. محمد طلب **قراءة وكتابة** (مو قراءة بس). دار دهب مسجّلة بجدول `shops` بالقاعدة (رابط سيرفرها ومفتاحها العام بس).
- القاعدة بتتصل بسيرفر المحل **بإيميل المطوّر نفسه** وكلمة سره بالمحل (بتنكتب بالتطبيق، مو بالشات)، وبتستعمل أوامر `admin_*` الموجودة. **ما تغيّر ولا شي بكود أو سيرفر دار دهب.**
- شاشة المحل: **الترخيص** (تمديد شهر/سنة، لتاريخ، دائم، إيقاف مؤقت، إلغاء/تفعيل، مهلة ٣ أيام، ثيم شتوي، رسالة للمالك، ملاحظة)، **الموظفين** (حظر/فك حظر)، **المتصلين**، **سجل الدخول**. الأشياء الخطيرة بتطلب تأكيد.
- كل عملية كتابة بتنسجل بـ `audit_log` بالقاعدة. معاينة: `hub-build/preview-5/`. **لسا ما انجرّب على السيرفر الحقيقي.**
- **(2026-12-09) +٥ أدوات معتمدة (صاروا ٢٤):** لوحة أسعار الدهب، سجل تغييرات النسخ، إشعارات عالموبايل، تقييم صحة المحل (من ١٠٠)، وضع الصيانة. الرئيسية بتعرض كل الأدوات كمربعات بمجموعات: الجاهز كحلي، والباقي «قريباً».
- **(2026-12-09) +٥ (صاروا ٢٩):** عقود المحلات مع تذكير التجديد، إحصائيات الاستعمال، رسائل الدعم من المحلات، قفل تلقائي بعد ٥ دقايق، وضع ليلي للقاعدة.
- **(2026-12-09) +٥ (صاروا ٣٤، القائمة مقفولة):** قوالب الرسائل، خريطة المحلات، مقارنة المحلات، حظر الأجهزة، تصدير نسخة كاملة من القاعدة. **البناء بيكمل بخيط جديد** (توفير توكن). الكود: gold-hub فرع claude/project-thread-58pgwn.
---

### نسخ التجربة لـ«قاعدة البيانات» (2026-12-09، قرار د. محمد)
- طلب نسخ تجربة: أندرويد، ويندوز، ماك، آيفون، وPWA للآيفون.
- البناء أوتوماتيك على GitHub Actions بالـ repo الخاص `Dr-ajaj/gold-hub` (ملف `.github/workflows/test-builds.yml`)، مع كل push. النسخ بتنزل من «Artifacts» بصفحة البناء. **(من 2026-12-14: ملفات البناء بتنمسح بعد يوم واحد، فنزّلها بنفس اليوم. انظر §٢٥.)**
- آيفون كتطبيق: بدو حساب Apple Developer (99$ بالسنة)، لسا ما انقرر. البديل الحالي: PWA.
- PWA: منشورة على موقعنا العام (GitHub Pages) بمسار صعب ينخمّن: `https://dr-ajaj.github.io/h-7xurd54edw/`. د. محمد وافق إنو الرابط مو سري، والحماية بتسجيل الدخول + RLS. ملفات `.map` بتنشال قبل النشر.
- النشر حالياً يدوي (من الجلسة). وسكربت نشر موقع دار ذهب (`publish_site.sh`) كان بيمسح أي مجلد مو محل، فانضاف حماية بـ PR #8 بـ `gold-shop-app` (لازم ينْدمج قبل إصدار دار ذهب الجاي، وإلا بينمسح مجلد قاعدة البيانات).
- اسم التطبيق على الشاشة صار «قاعدة البيانات» ولون الخلفية الكريمي #F4F1DE.
- **2026-12-10: صفحة تنزيل + تحديثات (طلب د. محمد):** صفحة بتتعرّف عالجهاز على `https://dr-ajaj.github.io/h-7xurd54edw/` (أندرويد APK، ويندوز مثبّت EXE + ZIP، ماك ZIP، آيفون = PWA على `…/app/`). الملفات بـ `…/dl/` و `latest.json`.
- التحديث جوا التطبيق **صغير اختياري** (شريط «في تحديث جديد» + زر «حدّث» بأعلى الرئيسية): أندرويد بينزّل وبيثبّت فوق القديم، ويندوز بيثبّت بصمت وبيرجع يفتح، ماك بيفتح الصفحة، PWA بتعيد التحميل.
- **الاستقلالية (د. محمد):** قاعدة البيانات repo وبناء وسيرفر مستقلين تماماً عن دار ذهب، الربط خارجي بس للتحكم (عبر السيرفر). المشترك الوحيد مكان الاستضافة، كل واحد بمجلد.
- الأيقونة: خيار أ (ألماسة كريمية على كحلي #415A77).
- الإصدار: `release.yml` بـ gold-hub بيشتغل بس لما ترفع الرقم بعد `+` بـ `pubspec.yaml` على `main`، أو بإيدك (من 2026-12-14، متل دار ذهب؛ قبلها كان مع كل دفعة). الرقم من `pubspec.yaml`. توقيع الأندرويد من السر `ANDROID_KEY_SEED` (حطّه د. محمد). ما في `SITE_TOKEN`، فالنشر عالموقع بيصير من جلسة Claude بـ `tool/publish_site.sh`.
- أول إصدار: **0.0.2** (2026-12-10).

## ١٦. خرائط المشروع (Graphify) — قرار 2026-12-05

- **الأداة:** Graphify (`graphifyy` 0.9.130 من 2026-12-14؛ قبلها الـfork `mohammed0509152608-dot/graphify` 0.9.103). بتحوّل الكود لخريطة (graph) بتنسأل بدل قراءة كل الملفات، لتوفير التوكن.
- **المكان:** هالريبو الخاص، مجلد `maps/` (الشرح وطريقة السؤال والتجديد بـ `maps/README.md`). **ممنوع** تنحط بالموقع العام.
- **الخرائط:**
  1. **دار ذهب** (`maps/dar-dahab/`): متجدّدة 2026-12-17 من gold-shop-app `main` commit `2846585` (ويب 1.3.23). 5733 عنصر، 8632 رابط.
  2. **قاعدة البيانات** (`maps/platform/`): متجدّدة 2026-12-17 من gold-hub `main` commit `7934e7c` (0.0.19). 1913 عنصر، 2535 رابط.
  3. **الكل ككل، مربوطة ببعض** (`maps/all/`): متجدّدة 2026-12-17. دمج الخريطتين + **طبقة السيرفر**: كل جدول ودالة ووظيفة (120 شي) مربوطة بالملفات يلي بتستعملها وبتعرّفها بالتطبيقين. 7780 عنصر، 11609 رابط. الجدول المقروء بـ `maps/all/CONNECTIONS.md` (42 شي القاعدة بتوصل فيهن لدار دهب)، وبيتولّد بـ `maps/tools/connections.py`.
- **طريقة التوليد:** كود بس (`--code-only`)، محلي، بلا ذكاء اصطناعي، فبلا توكن. من نسخة (git archive) من الكود، فما بتلمس ريبو دار ذهب أبداً.
- **التجديد:** الخريطة ما بتتحدّث لحالها؛ بعد أي تعديل مهم بالكود لازم تتجدّد ويتحدّث سطر الحالة بـ `maps/README.md`.
- **للجلسات:** قبل ما تقرئي ملفات كود، اقرئي `GRAPH_REPORT.md` واسألي `graph.json`.
- **قاعدة ثابتة (رقم 18 بالـCLAUDE.md، طلب د. محمد 2026-12-17: «طالما موجودة الخريطة ليش ليقرا كل شي من الاول»):** كل مساعد بيبلّش من الخريطة ليلاقي الملفات يلي بدو ياها، وبيقرأ بس هي (مو كل الـrepo)، وبآخر شغلو بيجدّد خريطة الـrepo يلي غيّر فيه (و`maps/all/` إذا انلمس السيرفر أو الربط) وبيحدّث سطر الحالة بـ `maps/README.md`. مكتوبة بالـCLAUDE.md تبع gold-shop-app وgold-hub وهالريبو. **تطبيق محل جديد (موافقة د. محمد 2026-12-17 «ضيفيه»):** منسوخ من القالب بيورث هالقاعدة بس ما إلو خريطة لسا: أول مساعد بيشتغل عليه، قبل أي شغل تاني، بيعملّو خريطة بـ `maps/<اسم-المحل>/` بنفس الطريقة، وبيربطها مع خريطة القاعدة والمجمّعة `maps/all/` (بيضيف الـrepo لـ `repos` و`srv` بـ `maps/tools/serverlayer.py` وبيدمجها مع `merge-graphs`)، وبيرفعها لـ gold-platform-docs وبيضيف سطرها بجدول `maps/README.md`.
- **قاعدة 19 بالـCLAUDE.md (طلب د. محمد 2026-12-17 «إي ضيفيها»): ملاحظات، وبعدين تنضيف.** كل مساعد بيمسك ملف ملاحظات قصير لمهمته (`.task-notes/<رقم الخيط>/working-notes.md` بمجلد ملفات المشروع؛ وإذا ما عندو هالمجلد، بمجلد شغلو)، فيه: شو انعمل، شو باقي، وأهم النتايج سطر لكل وحدة (متل «غلط بملف X سطر N»). أول ما ينكتب السطر المفيد، ما بيحتفظ باللوغات ولا نتايج الأدوات الخام ولا بيرجع يقراها. كل شغلة جديدة بتبلّش مهمة صغيرة جديدة من ملف الملاحظات + الخريطة (قاعدة 18)، مو كمالة محادثة طويلة، والمهمة الطويلة بتتسكّر أول ما تخلص. الهدف: توفير استهلاك د. محمد. ممنوع كلمات سر أو أكواد أو مفاتيح بالملاحظات.

---

## ١٧. نسخة الويب (PWA) لدار ذهب — قرار 2026-12-08

- **شو هي:** نسخة ويب من دار ذهب **جنب** تطبيق SideStore، مو بديل عنه. بتنثبّت عالآيفون من Safari («إضافة إلى الشاشة الرئيسية»)، وبتفتح بلا شريط Safari (standalone)، بأيقونة الشعار البيج.
- **الرابط:** https://dr-ajaj.github.io/dardahab/app/ (مو `/dardahab/` لأنها صفحة تنزيل SideStore، وفيها confirmed/reset).
- **أونلاين بس:** ما بينحفظ شي عالجهاز بين الزيارات (MemoryStore بدل FileStore، وقفل التطبيق بالذاكرة). نفس Supabase `dar-dahab`، ونفس الحسابات والصلاحيات ولوحة المطوّر (بس لإيميلي).
- **الكود:** برانش `pwa` بـ `Dr-ajaj/gold-shop-app`. كل التغييرات محمية بـ `kIsWeb`، فنسخ SideStore/أندرويد/ويندوز ما تغيّر فيها شي (273 اختبار ناجحين). مجلد `web/` فيه index عربي RTL، `manifest.json`، والأيقونات من `shops/dar_dahab/app_icon.png`.
- **التحديث:** نفس القواعد (الصغير نقطة، الكبير بيقفل عبر `min_build`). عالويب «حدّث» = إعادة تحميل الصفحة. الويب بيقرأ مفتاح `web` بـ latest.json، وإذا مو موجود بياخد الرقم العام.
- **لوحة المطوّر:** جهاز الويب بيبين بـ «المتصلين» وسجل الدخول باسم «ويب» (`p_platform = 'web'`).
- **البناء والنشر (يدوي هلق):** `flutter build web --release --base-href /dardahab/app/ --pwa-strategy=none` من برانش `pwa`، وبعدين نسخ `build/web` لـ `dardahab/app/` بـ repo الموقع. أول نشر: 2026-12-08 (نسخة 1.3.10+24).
- **حماية من المسح:** `distribution/scripts/publish_site.sh` (على main) صار بيحفظ `<slug>/app/` متل `dl/`، بموافقة د. محمد (2026-12-08).
- **حدود معروفة:**
  - تحديث الأسعار التلقائي ما بيشتغل من المتصفح: sp-today.com و t.me ما بيبعتوا هيدرات CORS (انتحقق 2026-12-08). الحل لاحقاً: جلب من السيرفر (Edge Function)، بدها قرار. (انتحقق إنه السيرفر بيقدر يجيبهم، شوف القسم ١٩.)
  - كل إصدار جديد بدو إعادة بناء ونشر للويب بإيدي، لحتى ينضاف للـ workflow (بدها قرار).

## ١٨. المنافسة: فيثاغورث + خطة التفوّق — 2026-12-09

### شو صار
- د. محمد بدو يبيع «التطبيق العادي» (متل دار ذهب) لصايغ تاني بسوريا. عبد الرحمن سأل ChatGPT عن السعر، فطلع منافس سوري: **فيثاغورث للذهب** (https://pythagoras-apps.com/gold/).
- اقتراح ChatGPT: 150$ للترخيص مع التركيب، و100$ لأول محل، وبعدها 150 لـ200$، و5 لـ10$ بالشهر للدعم. كريستين وافقت إنه أقرب للواقع من رقمها الأول (1000$).
- **السعر المبدئي (رأي كريستين، لسا ما انقرر):** 150 لـ250$ للتركيب مع هوية المحل، و30 لـ50$ بالسنة للسيرفر والدعم.

### فيثاغورث باختصار (من موقعه، 2026-12-09)
- 25$ مدى الحياة أو 3$ بالشهر. **نفس البرنامج للكل**: ما في شعار ولا شكل خاص بالمحل.
- كمبيوتر بس (ويندوز 64 وماك M1 وأحدث)، **أوفلاين بالكامل**، وأجهزة إضافية على الشبكة المحلية. ما في موبايل.
- عنده: بيع بالباركود، وخصم صياغة، وفاتورة باسم الزبون، و**شراء دهب من الناس** مع هوية البايع والعيار، و**الكسر**، و**حساب الورشة** بالغرام والمصاري، و**إرجاع وتبديل**، وصندوق بعملة تانية، ومصاريف و**رواتب وسلف**، وطباعة تيكيتات، ونسخة احتياطية يومية، و59 صلاحية.
- تقاريره: ربح يومي ولفترة، ومبيعات حسب العيار، و**قيمة المخزون بسعر اليوم**، وأرصدة الورشة والتجار، ومقارنة المصاريف مع الفترة الماضية.
- عيوبه: السعر بينكتب باليد كل يوم، وما في ربط مع الميزان، وما في موبايل ولا متابعة عن بعد، وواجهته تقليدية.

### وين نحنا أقوى
موبايل وآيباد وكمبيوتر وويب، ومتابعة عن بعد، وسحابة، وأسعار تلقائية (مو عالويب، شوف القسم ١٧)، وتحويل ليرة جديدة وقديمة، ودفع بشام كاش وبطاقة، وفاتورة صورة على واتساب، وFace ID، و**هوية كاملة للمحل** (شعار واسم وشكل على الطلب)، **وواجهة أرقى**، ولوحة مطوّر بترخيص.

### عيوب تطبيقنا (بصراحة)
1. ناقصه ميزات يومية عند الصايغ: **شراء من الناس، وتبديل، وإرجاع، وكسر، وورشة**.
2. ناقصه باركود وتيكيتات، ورواتب وسلف، وتقارير أعمق (حسب العيار، وقيمة المخزون بسعر اليوم، وأرصدة التجار).
3. **ما بيشتغل بلا نت:** بيقفل الحفظ بعد 3 أيام، والـPWA أونلاين بس. هاد خطر بسوريا.
4. على الآيفون، SideStore بيحتاج تجديد كل 7 أيام. الـPWA بتحل هالشي، بس الأسعار التلقائية ما بتشتغل فيها (CORS).
5. النشر يدوي لكل محل، وما في تجربة مجانية جاهزة لزبون جديد.
6. منتج جديد بزبون واحد (عبد الرحمن)، وهو منافس عنده سمعة.

### الميزات المطلوبة (طلب د. محمد 2026-12-09، الأولوية من فوق لتحت)
- **شراء دهب من الناس:** بسعر **الشراء**، وتحويل الوزن حسب العيار للعيار 21 (مثلاً 10غ عيار 18 بتساوي 8.57غ عيار 21)، وتسجيل اسم البايع وهويته (اختياري)، وبينزل بالمخزون **ككسر**.
- **تبديل:** فاتورة وحدة فيها شراء (القديم بسعر الشراء) وبيع (الجديد بسعر البيع مع الصياغة)، وبيندفع **الفرق** بالاتجاهين.
- **إرجاع:** القطعة بترجع للمخزون، والمبلغ بيطلع من الصندوق، والربح بينحذف من يوم البيع.
- **الكسر:** رصيد بالغرامات بيزيد مع الشراء والتبديل، وبينقص لما ينبعت للورشة.
- **الورشة:** كسر بيطلع وقطع جاهزة بتدخل، مع الأجرة (0.085غ لكل غرام حسب حسبة عبد الرحمن، أو بالدولار) وفرق الوزن، ورصيد مين مديون لمين بالغرام والمصاري.
- بعدهم: تقارير حسب العيار وقيمة المخزون بسعر اليوم، وبعدين الباركود والتيكيتات، وبعدين الرواتب والسلف.
- **الشرط:** كل شي بنفس الواجهة السهلة والراقية، **والأدوات الإضافية مخفية بقائمة** متل قاعدة الإعدادات، ونفس الحسبة الأساسية بالضبط.

### اقتراح كريستين للتفوّق (لسا بدو قرار من د. محمد)
1. **لا ننافس بالسعر.** منبيع «محلك بجيبك»: موبايل، وهوية المحل، ودعم شخصي.
2. **حل مشكلة النت:** وضع أوفلاين محدود (البيع بيتسجل محلياً وبيتزامن بعدين)، بدل ما يقفل الحفظ. **بدها قرار**، لأنها بتتعارض مع قفل الـ3 أيام.
3. **جلب الأسعار من السيرفر (Edge Function)**، لحتى تشتغل بالـPWA وبكل النسخ.
4. **تقرير يومي على الموبايل** لصاحب المحل: ربح اليوم والصندوق والكسر.
5. **تجربة مجانية 7 أيام** بمحل تجريبي جاهز، وعبد الرحمن مرجع للزبون الجاي.
6. التسليم بالـPWA للزبائن الجدد، لأنه أسهل من SideStore.

## ١٩. قرار الترخيص وقفل الحفظ + جلب الأسعار من السيرفر — 2026-12-09 (قرار د. محمد)

### الترخيص وقفل الحفظ (بدل قفل الـ3 أيام)
- **بيتطبّق على دار ذهب وعلى الأساس لكل المحلات.**
- الترخيص الدائم والمؤقت بيضلوا متل ما هن، والمطوّر بيقدر يلغي أي واحد فيهم.
- **إذا الجهاز متصل وأنا لغيت الترخيص:** قفل **فوري**.
- **بلا نت مع ترخيص صالح:** التطبيق بيشتغل عادي لـ**10 أيام** من آخر اتصال ناجح، بدل 3. ومع تنبيه قبل ما تخلص المدة.
- **بعد الـ10 أيام، أو لما ينلغى الترخيص:** ممنوع أي عملية جديدة، بس **كل القديم بيضل موجود ومفتوح للقراءة**: الحسابات والعمليات والجرد والتقارير، **وتنزيلها PDF**. ممنوع نحجز بيانات المحل.
- الـPWA أونلاين بس، فقاعدة الـ10 أيام ما بتخصها.
- **السبب:** حماية حقي إذا صار خلاف، بلا ما ينضر الزبون الصادق وقت ينقطع النت، وبلا ما ينفهم القفل إنه حجز لدفاتره.

### جلب الأسعار من السيرفر
- **Supabase Edge Function** (مع جدولة، مثلاً كل 15 دقيقة) بتجيب سعر الدهب من sp-today، والدولار من sp-today أو قناة تلغرام حسب الإعداد، وبتحفظهم بجدول. وكل النسخ (التطبيق والـPWA) بتقرأ من الجدول. زر «تحديث» بيطلب من السيرفر يجيب الأسعار هلق.
- بيحل مشكلة CORS بالـPWA (القسم ١٧)، وكل الأجهزة بتشوف **نفس السعر بنفس اللحظة**.
- **إذا فشل الجلب:** بيضل آخر سعر مع وقته ظاهر، والإدخال اليدوي متاح.
- ~~لازم ينتحقق قبل البناء~~ (انتحقق، شوف تحت): إنه sp-today وt.me ما بيحظروا طلبات من سيرفرات Supabase (برا سوريا). وإذا حظروا، بنرجع للجلب من الجهاز كخطة بديلة بالتطبيق الأصلي.
- **نتيجة الفحص (2026-12-08، كريستين):** **ما في حظر.** دالة اختبار مؤقتة `price-fetch-test` على مشروع Supabase تبع د. محمد `gold-hub` (مو دار ذهب، وبلا أي جدول أو قاعدة بيانات)، جابت الصفحات التلاتة وطلعت الأسعار منها بنفس أنماط التحليل يلي بالتطبيق (منقولة لـ JavaScript):
  - `sp-today.com/en/gold/21k/usd`: كود 200، وطلع العيارات 14 و18 و21 و22 و24 (مثلاً عيار 21: 106 / 108 دولار للغرام).
  - `sp-today.com/en/currency/us-dollar`: كود 200، الدولار 154.50 شراء / 155.00 مبيع (ليرة جديدة).
  - `t.me/s/sy2naw`: كود 200، 20 منشور، منهن 8 نشرات صرف، والدولار نفس الرقم 154.50 / 155.00.
  - ما في صفحة تحدّي Cloudflare ولا كابتشا، لا بهوية التطبيق `Mozilla/5.0 (GoldShopApp)` ولا بهوية متصفح عادي. الوقت 0.15 لـ0.6 ثانية للطلب.
  - **حدود الفحص (بصراحة):** فحص لحظي من سيرفر بأمريكا (us-east-2، لأن الطلب طلع من هناك)، مو مراقبة طويلة. ممكن المواقع تحظر لاحقاً إذا كترت الطلبات، فالخطة البديلة (الجلب من الجهاز بالتطبيق الأصلي، وآخر سعر مع وقته، والإدخال اليدوي) بتضل لازمة. والتحليل بالسيرفر بدو يكون نسخة من محلل `gold_core` بـ TypeScript أو مشترك معه، ولازم نختبره على نفس الـ fixtures.
  - الدالة المؤقتة لسا موجودة على `gold-hub` (بتحتاج مفتاح، وما بتكتب شي). منمسحها أو منبني عليها حسب القرار.
- **الأضرار والحلول (اتفقنا عليها 2026-12-09، قبل البناء):**
  1. **نقطة فشل وحدة** (إذا انحظر السيرفر، بتوقف الأسعار عند الكل): التطبيق الأصلي بيرجع يجيب من الجهاز متل اليوم، وبيضل آخر سعر مع وقته، والإدخال اليدوي متاح، وتنبيه «فشل الجلب» بلوحة المطوّر.
  2. **سعر غلط بيوصل للكل سوا:** فحص قبل الحفظ (عيار 21 موجود، والرقم ضمن حدود منطقية، وما بيقفز أكتر من نسبة معيّنة عن آخر سعر). وإذا ما نجح الفحص بينرفض الرقم ومنضل على آخر سعر صحيح.
  3. **كترة الطلبات ممكن تجيب حظر:** السيرفر بيرجّع آخر سعر إذا عمره أقل من دقيقة لدقيقتين، والتحديث بس للمستخدم المسجّل دخول.
  4. **تأخير لحد 15 دقيقة:** زر «تحديث» بيجيب فوراً، والوقت دايماً ظاهر جنب السعر.
  5. **تغيير على مشروع دار ذهب الشغّال** (pg_cron وpg_net وجدول جديد): منجرّب كله على `gold-hub` أول، وبعدين منضيفه لدار ذهب بموافقة د. محمد، وبإضافة بس بلا تغيير شي موجود.
- **قرار مكان الدالة (د. محمد، 2026-12-09):** **بمشروع Supabase تبع كل محل لحالو**، مو دالة مركزية بـ `gold-hub`. السبب: فصل الزباين عن حسابات د. محمد (القاعدة ١١)، والطلبات قليلة (حوالي 100 باليوم لكل محل). البديل المركزي **مرفوض**.
- **البناء — مرحلة ١ (تجربة على `gold-hub`، 2026-12-09، بموافقة د. محمد):**
  - الكود: `supabase/functions/fetch-prices/` بـ `Dr-ajaj/gold-shop-app` (PR 3، مسودة). ملفات جديدة بس: **ما تغيّر شي بالتطبيق ولا بقاعدة بيانات دار ذهب.**
  - القراءة منقولة من `gold_core` لـ TypeScript (`parsers.ts`)، ونفس الـ 6 اختبارات نجحت.
  - بتحفظ **كل العيارات** (14 و18 و21 و22 و24) بجدول `price_snapshots`، بنفس شكل التطبيق بالضبط: سطر للدهب (`sp_today`)، وسطر للدولار (`sp_today` أو `telegram` حسب إعداد `price_source` للمحل، والتاني احتياط).
  - **جدولة كل 15 دقيقة** (pg_cron وpg_net). السر تبع الجدولة بينولد جوا قاعدة البيانات (Vault)، وما بيطلع لبرا ولا بينكتب بأي مكان.
  - **زر «تحديث»:** بس للمستخدم المسجّل دخول وعضو بالمحل، وبيعمل طلب حقيقي واحد كل 90 ثانية كحد أقصى.
  - **فحص القفزة:** إذا السعر تغيّر أكتر من 15% عن آخر سعر، بينرفض ومنضل على القديم. **إلا إذا الجلبة يلي بعدها (بعد ربع ساعة) شافت نفس السعر**، وقتها بينقبل، لحتى ما نعلق على سعر قديم إذا صارت قفزة حقيقية.
  - **سجل لكل جلبة:** جدول جديد `price_fetch_log` فيه الحالة (ok أو offline أو format_changed أو suspicious أو cached أو error) والأرقام يلي انشافت. منه بيطلع تنبيه «فشل الجلب» بلوحة المطوّر لاحقاً.
  - التجربة على `gold-hub` بمخطط منفصل `price_lab` (نسخة من جداول دار ذهب يلي بتلزم، بمحل تجريبي واحد). انتحقق: الجلب والحفظ، ورفض أي حدا مو مسجّل دخول، وتفضيل تلغرام، ورفض القفزة الوهمية، وقبولها بالتأكيد التاني، والجدولة لحالها. *(2026-12-14: الجدولة `fetch-prices-15m` لسا شغّالة على `gold-hub` وبتغذي أداة «أسعار الدهب» بالقاعدة عبر `hub_prices`. يعني مو تجربة بس. شوف §٢٧.)*
  - دالة الاختبار القديمة `price-fetch-test` صارت فاضية (بترجّع 410)، لأن أداة Supabase ما فيها مسح دوال.
  - **الخطوات الجاية (كل وحدة بموافقة):** ٢) التطبيق يقرأ من السيرفر وزر «تحديث» يطلب منه، والنسخة الأصلية بترجع للجهاز إذا فشل السيرفر، والـPWA من السيرفر بس. ٣) إضافة الدالة والجدولة و`price_fetch_log` لمشروع دار ذهب، بإضافة بس.
  - **ملاحظة من الكود:** التطبيق بيسحب `price_snapshots` كل 30 ثانية، بس `LivePricesService` بياخد آخر سعر محفوظ بس إذا ما كان معه سعر. يعني لازم تعديل صغير بالخطوة ٢ لحتى يبين سعر السيرفر الجديد فوراً.
- **الخطوة ٢ — التطبيق (2026-12-09، بموافقة د. محمد «كمّلي»، على برانش، بلا إصدار):** بـ PR 3 بـ `gold-shop-app` (مسودة).
  - زر «تحديث» بيطلب من دالة `fetch-prices` تبع المحل أول، وبعدها بيسحب `price_snapshots`. وأي شي ما قدر عليه السيرفر (دهب أو دولار) بيجيبه الجهاز متل قبل.
  - إذا الدالة مو موجودة (متل دار ذهب هلق)، أو ما في نت، أو المستخدم مو مسجّل دخول: الجلب من الجهاز **متل قبل بالضبط**. يعني التحديث آمن حتى قبل الخطوة ٣.
  - أحدث سعر بيوصل بالمزامنة (جدولة السيرفر أو جهاز تاني) بيبين فوراً، والأقدم ما بيبين. والتنبيه «تعذّر … — الصرف من …» بيضل متل ما هو.
  - بلا أي تغيير بالشكل. 6 اختبارات جديدة، والمجموع 279 ناجح، وanalyze نظيف.
  - الـPWA على برانش `pwa`، وبدها هالتغيير ينضاف إلها بعد الدمج. وبالـPWA ما في جلب من الجهاز (CORS)، فالسيرفر هو المصدر الوحيد.
- **اقتراحات كريستين للبعد (2026-12-09، لسا بدها قرار):** ١) تنبيه بلوحة المطوّر إذا فشل الجلب أكتر من ساعة (من `price_fetch_log`). ٢) تقرير قيمة المخزون بسعر اليوم. ٣) إشعار لصاحب المحل إذا تحرك السعر أكتر من نسبة بيختارها. ٤) رسم بياني لحركة الأسعار. ٥) تنظيف تلقائي للأسعار الأقدم من 90 يوم. ٦) شاشة بـ«قاعدة البيانات» لحالة الأسعار عند كل المحلات. رأيها: ١ و٥ أول، وبعدين ٢.
- **ملاحظة د. محمد (2026-12-09):** جدولة كل ربع ساعة كافية، وزر «تحديث» للجلب الفوري.
- **اقتراح ١، فحص الصحة (2026-12-09، د. محمد: «شوفي الأفضل وعمليه»):** دالة `admin_price_health()` (للمطوّر بس، عبر `private.require_developer()`). بترجّع لكل محل: آخر جلبة، وآخر جلبة ناجحة للدهب وللدولار، وآخر حالة، و`alert` إذا ما انجابت أسعار ناجحة من أكتر من ساعة، أو إذا الجدولة نفسها وقفت. انجرّبت على `gold-hub` (`price_lab.price_health()`) وطلعت سليمة. **شكل التنبيه بلوحة المطوّر لسا ما انعمل، وبدو معاينة وموافقة أول.**
- **اقتراح ٥، التنظيف: مأجّل.** حجم الأسعار صغير: تقريباً 15 لـ20 ميغا بالسنة لكل محل (تقدير، ما تأكدت بالضبط)، والحد المجاني 500 ميغا. وكمان أداة Supabase بتطلب تأكيد على أي مسح، والتأكيد ما عم يوصل لد. محمد بشات المشروع. منرجعله وقت يلزم.
- **ملف قاعدة البيانات لدار ذهب جاهز وما انطبّق:** `supabase/migrations/20261209000000_v140_server_prices.sql` بـ PR 3. فيه `price_fetch_log`، و`admin_price_health()`، والجدولة كل 15 دقيقة. إضافات بس. بينطبّق بالخطوة ٣، بعد نشر الدالة على مشروع دار ذهب، وبموافقة د. محمد.
- الكلفة: ضمن المجاني (حوالي 3000 طلب بالشهر لكل محل، والحد المجاني 500 ألف).
- **الخطوة ٣ — دار ذهب (2026-12-09، د. محمد: «بلشي اي»): شغّالة.** (السطر الفوق «جاهز وما انطبّق» صار: **انطبّق**.)
  - الدالة `fetch-prices` منشورة على مشروع دار ذهب نفسه (`llzpjbbgmauobyykajtg`) من لوحة Supabase.
  - **Verify JWT with legacy secret: مطفي** (د. محمد طفاه بإيده). السبب: التطبيق بيستخدم المفتاح الجديد (publishable)، والبوابة القديمة ممكن ترفض طلبات سليمة. الحماية جوا الدالة: طلب التطبيق لازم يكون فيه تسجيل دخول + عضوية بالمحل، وطلب الجدولة لازم يحمل السر المخبّى بـ Vault (`prices_cron_secret`)، وإلا 401. وفي حد مرة كل 90 ثانية.
  - الملف انطبّق من محرر SQL: `price_fetch_log` + `admin_price_health()` + جدولة `fetch-prices-15m` (كل 15 دقيقة، بلا ترويسة Authorization). امتداد `pg_net` انضاف. الجدولة القديمة `sync_min_build` ما انمسّت.
  - **أول تجربة (10:27 UTC):** نجحت، 200. الدهب من sp-today (14/18/21/22/24 كلهم)، و21 = 105.5 شرا / 107.5 مبيع $. الدولار من sp-today: 154.25 / 154.75. انكتب سطرين بـ `price_snapshots` وسطر بـ `price_fetch_log`.
  - **لسا:** تحديث التطبيق (الخطوة ٢، PR 3) ما انصدر، فالتطبيق لسا بيجلب من الجهاز متل قبل، وبيشوف أسعار السيرفر لأنها بتنزل عالمزامنة. الإصدار (تحديث صغير) بموافقة د. محمد.
  - **انصدر 2026-12-09 (د. محمد: «عمليه»):** PR 3 اندمج بـ main، والنسخة **1.3.11** (تحديث صغير)، وبناء أندرويد وويندوز وآيفون نجح. نسخة الويب (`pwa`) لسا ما فيها هالتغيير.

---

## ٢٠. قفل «قراءة بس» إذا انشال وصول المطوّر من سيرفر المحل — 2026-12-09 (قرار د. محمد)

### القرار
- إذا صاحب المحل (المالك بـSupabase، متل عبد الرحمن) شال إيميل د. محمد من منظمة أو مشروع Supabase تبع المحل، **تطبيق المحل بيصير «قراءة بس»** لحتى يرجع الإيميل Developer. (د. محمد اختار «قراءة بس» بدل القفل الكامل، متل قرار §19.)
- «قراءة بس» يعني: ممنوع أي عملية جديدة، بس كل القديم مفتوح للقراءة وتنزيل PDF. شريط تحت فوق الشاشة: «البرنامج للقراءة بس — وصول المطوّر للسيرفر انشال، تواصل مع المطوّر». المطوّر نفسه ما بينقفل.
- **ليش مو بسيرفر المحل:** المالك بيتحكم فيه كله، فبيقدر يشيل أي فحص. الفحص بـ«قاعدة البيانات» (`gold-hub`)، والكود بإيد المطوّر بس.
- نصيحة: نضيف هالشرط لعقد المحل.

### كيف بيشتغل
- **«قاعدة البيانات»:** جدول `shop_access` (محل ← رقم مشروعه)، ودالة `check-dev-access` كل ساعة (الدقيقة 7، `check-dev-access-hourly`، سر الجدولة `access_cron_secret` بـVault). بتسأل Supabase Management API (`GET /v1/projects/<ref>`) بمفتاح د. محمد الشخصي (سرّ Edge باسم `DEV_SUPABASE_PAT`، **د. محمد بيحطه بإيده، ما بينكتب بأي مكان تاني**).
- **فحص مقارنة أول:** نفس الطلب على مشروع `gold-hub` نفسه. إذا فشل، المشكلة بالمفتاح (خلص أو انلغى أو Supabase واقف)، **وما بينقفل حدا**.
- بعدها لكل محل: 200 = سليم. 401 أو 403 أو 404 = مرفوض. **قفل بس بعد رفضين ورا بعض** (ساعتين تقريباً). أول نجاح بيفك القفل. كل قفل وفك بينكتب بـ`audit_log`.
- **المفتاح:** نوع Organization، فيه منظمة «قاعدة البيانات» ومنظمة دار ذهب، وصلاحية Project = Read بس.
- **التطبيق:** بيسأل `shop_gate(<shop_id>)` (عام، بيرجّع مقفول أو لأ بس) عند الدخول والرجوع للتطبيق، وبيحفظ الجواب على الجهاز. «مهلة» المطوّر **ما بتفك** هالقفل. إذا «قاعدة البيانات» ما ردّت أكتر من **10 أيام**: نفس قفل «بلا نت». الإعداد بـ`shop.json` (`hub_url` و`hub_key`)، والمحلات بلاهن ما بيتأثروا.
- **ومعه:** حد «بلا نت» صار **10 أيام بدل 3** بالتطبيق (القفل المحلي وترخيص الأوفلاين)، تطبيقاً لـ§19. (عرض «قراءة بس» لما يخلص الترخيص، بدل شاشة القفل، لسا ما انعمل.)

### نقاط ضعف (بصراحة)
- النسخ القديمة يلي عند الناس ما فيها الفحص، بيشتغل من أول تحديث بعده.
- إجبار التحديث (`min_build`) لسا بسيرفر المحل، يعني المالك بيقدر يوقّفه. الحل المقترح: ننقل «أقل نسخة مسموحة» لـ«قاعدة البيانات». **لسا ما تقرر.**
- ما انجرّب لسا شو بيرجّع Supabase بالضبط لما ينشال عضو (افترضنا 401 أو 403 أو 404). بينتأكد بأول تشغيل حقيقي.

### الحالة (2026-12-09)
- «قاعدة البيانات»: الجدول والدالة والجدولة شغّالين (`gold-hub` 0.0.2، برانش `claude/project-thread-bqj1z9`). بلا المفتاح بترجّع `no_token` وما بتغيّر شي.
- التطبيق: PR 7 بـ`gold-shop-app` (284 اختبار ناجح). **د. محمد (2026-12-09): ما ينصدر لحاله، بيطلع مع أول تحديث جاي.**
- **أول تجربة حقيقية (2026-12-09، 17:46 UTC):** د. محمد حط المفتاح، والفحص نجح: «قاعدة البيانات» 200 ودار ذهب 200، المحل مو مقفول.
- **طلب د. محمد (2026-12-09):** بأول إصدار جاي لدار ذهب (أي جلسة، حتى جلسة سوريا)، **لازم نخبّره صراحة إنو الإصدار فيه قفل «قراءة بس» تبع §20 وحد الأوفلاين 10 أيام.**

## ٢١. امتلاء مساحة سيرفر المحل — ميزة مخططة (للبعدين، **مو هلّق**) — 2026-12-09 (قرار د. محمد)

### السبب
- د. محمد شاف بلوحة Supabase إنو دار ذهب صارف **30 من 500 ميغا** (خطة Free)، وسأل إذا السيرفر رح يكفّي.
- الرقم 30 ميغا **لسا ما انقاس جدول جدول** (ما في طريق قراءة مباشر لسيرفر دار ذهب من جلسات المشروع: مو بمنظمة Supabase تبع الموصّل، والمتصفح ما كان موصول). التقدير القديم «~20 ميغا جداول نظام بأي مشروع فاضي» و«الأسعار ~15–20 ميغا بالسنة» **تقدير، ما تأكدنا**.
- ملاحظة من الكود: جدولة الأسعار (`fetch-prices-15m`) بلّشت بس **2026-12-09**، يعني الـ30 ميغا الحالية **مو من الأسعار**. ومع كل تشغيل بينكتب: سطرين بـ`price_snapshots` + سطر بـ`price_fetch_log` + سطر بسجل `pg_cron` (`cron.job_run_details`، ما بينمسح لحاله) + رد بـ`pg_net` (بينمسح لحاله بعد ساعات).
- استعلام القياس (قراءة بس، بيتشغّل من SQL Editor بلوحة Supabase) محطوط تحت.

### القياس الحقيقي (2026-12-09، 21:55 UTC) — مقاس، مو تقدير
- الطريقة: workflow مؤقت بـ`gold-shop-app` (برانش `claude/project-thread-djn1ft`) نشر دالة Edge مؤقتة `db-size-probe` على مشروع دار ذهب بالتوكن `SUPABASE_TOKEN_DAR_DAHAB`، نادها مرة وحدة بمفتاح عشوائي، استعلام SELECT جوّا معاملة READ ONLY، وبعدها **انمسحت الدالة والـworkflow**. ما تغيّر ولا سطر بيانات.
- `pg_database_size` = **14.8 ميغا** (اللوحة بتقول 30؛ الفرق غالباً ملفات WAL، **ما تأكدنا**).
- حسب الـschema: pg_catalog 10.7 · pg_toast 1.7 · auth 1.7 · **public 1.6** · storage 0.35 · cron 0.32 · net 0.16 ميغا.
- `price_snapshots` = 446 سطر، 0.24 ميغا (أول سطر 2026-11-30). `price_fetch_log` = 55 سطر (من 2026-12-09). `cron.job_run_details` = 1121 سطر من 2026-12-02 (~150 باليوم، ما بينمسح لحاله). `net._http_response` = 24 (بينمسح لحاله).
- **التوقّع:** ~40–60 ميغا بالسنة (الأسعار 2 سطر/ربع ساعة + سجل الجلب + سجل الجدولة)، يعني الـ500 بيكفّوا ~7 سنين. بيانات الزباين والمبيعات صغيرة جداً. (التقدير القديم «15–20 ميغا بالسنة» كان أقل من الواقع.)

### الميزة المطلوبة (كلام د. محمد)
1. لما تبلّش المساحة تقرب تمتلي، التطبيق بيعطي **تنبيه**.
2. المحل بيختار واحد من خيارين:
   - **(أ) حذف دوّار حسب التاريخ:** بينشال الأقدم وبينضاف الأجدد، مشان الحفظ يضل شغّال بلا نهاية.
   - **(ب) تصفير كامل:** البرنامج بيرجع يصفر مرة وحدة.
3. **قبل أي حذف (بالخيارين):** نسخة احتياطية عن **كل التفاصيل** بثلاث صيغ: **PDF + Excel + Word**، من **رابط واحد** بينزّل التلاتة مباشرة.
4. الخيار بيكون **بالإعدادات**.
5. **د. محمد كمان بيقدر يتحكّم فيها من عنده** (من «قاعدة البيانات»): يشوف المساحة، ويتحكّم بالخيار.
- ~~**الحالة:** مخطط بس، بلا بناء.~~ **ملغى 2026-12-09 21:51 UTC:** د. محمد قال «بلّشي بكلشي».
- **الافتراضات يلي بلّشت فيها كريستين (بتتغيّر إذا د. محمد قال غير):** تنبيه عند 80% وتاني عند 90%؛ (أ) بيمسح الأقدم من سجلات الأسعار والجدولة أول، وبعدها الأقدم من باقي السجلات حسب التاريخ؛ (ب) تصفير كامل للمالك بس مع تأكيد مرتين؛ النسخة الاحتياطية ملف ZIP واحد فيه PDF + Excel + Word؛ بالإعدادات، ود. محمد بيشوف ويتحكّم من «قاعدة البيانات». معاينة الشكل قبل أي نشر.

### استعلام القياس (قراءة بس)
```sql
select n.nspname as schema, c.relname as tbl,
       pg_size_pretty(pg_total_relation_size(c.oid)) as size,
       c.reltuples::bigint as approx_rows
from pg_class c join pg_namespace n on n.oid = c.relnamespace
where c.relkind in ('r','m')
order by pg_total_relation_size(c.oid) desc limit 15;
```

### البناء (2026-12-09، كريستين) — **انصدر 1.3.12**
- **قرار د. محمد (كرت، 2026-12-09):** الحذف الدوّار بيمسح **السجلات الثانوية بس** (أسعار، سجل الجلب، النشاط، الدخول، جلسات الأجهزة، سجل الجدولة). المبيعات والمشتريات والزباين والديون والدفعات والمصاريف والصندوق والمخزون **ما بتنلمس** مشان الأرصدة تضل صحيحة.
- الكود: `gold-shop-app` PR 9 (Draft)، برانش `claude/project-thread-djn1ft`.
- **السيرفر:** `supabase/migrations/20261210000000_v141_storage.sql` (إضافات بس): `storage_status(shop)`، `storage_prune(shop, keep_days ≥ 30)`، `storage_reset(shop, 'RESET')`، للمالك أو المطوّر. إعدادات بـ`app_config`: `storage_limit_bytes` = 500 ميغا، `storage_overhead` = 2 (لأنو اللوحة بتبيّن تقريباً ضعف `pg_database_size`؛ 30 مقابل 14.8). جدولة يومية `trim-cron-log-daily` بتمسح سجل pg_cron الأقدم من 30 يوم. انجرّب على Postgres 16 محلي. **ما انطبّق على دار ذهب.**
- **التطبيق:** الإعدادات ← «مساحة السيرفر»: النسبة وشريط، «تنزيل النسخة»، «نظّف الأقدم» (خلّي آخر 3 أشهر / 6 أشهر / سنة)، «صفّر البرنامج» (تأكيدين). قبل أي مسح بيعرض تنزيل النسخة أول. شريط تنبيه فوق الشاشات من 80% ومن 90% (للمالك والمطوّر بس). التصفير بيرفع العمليات المعلّقة عالجهاز أول، وإذا ما قدر بيرفض.
- **النسخة الاحتياطية:** ملف ZIP واحد فيه PDF + Excel + Word (المبيعات، المشتريات، الزبائن مع أرصدتهم، الديون المنفصلة، دفعات الديون، المصاريف، إغلاق الصندوق، المخزون الافتتاحي). وضع الخصوصية بيمنعها متل باقي التصدير.
- **تحكّم د. محمد:** هلّق من حساب المطوّر جوّا التطبيق (نفس الصفحة). بـ«قاعدة البيانات» بينضاف لما تنبنى شاشة المحلات فيها (نفس الدوال `storage_*`).
- **معاينة:** ملفات المشروع `storage-feature/preview.png`.
- **الخطوات الجاية بموافقة د. محمد:** (1) يوافق عالشكل، (2) تطبيق v141 على دار ذهب (عن طريق GitHub متل القياس)، (3) إصدار صغير.
- **2026-12-09 22:12 UTC:** v141 انطبّق على دار ذهب عن طريق workflow مؤقت (دالة Edge مؤقتة بتشغّل ملف الـmigration بمعاملة وحدة، وبعدها انمسحت). الدوال `storage_*` موجودة ومرفوضة للـanon (42501). جدولة `trim-cron-log-daily` شغّالة.
- زر «مساحة السيرفر» انضاف كمان جوّا «لوحة المطوّر» (طلب د. محمد).
- **2026-12-09 22:51 UTC: انصدر 1.3.12+26 (تحديث صغير، اختياري)** بموافقة د. محمد: PR 8 (حماية مجلد «قاعدة البيانات» بالموقع) + PR 9. Android وWindows وiOS والويب كلهم نجحوا. **هالإصدار فيه كمان قفل «قراءة بس» تبع §20 وحد الأوفلاين 10 أيام** (انخبّر د. محمد).
- (Dec 9) storage-full feature LIVE: v141 on Dar Dahab + release 1.3.12 (see القسم ٢١)

## ٢٣. طريقة «القطعة الجاهزة + الموصلات» لبناء التطبيقات — قرار 2026-12-12 (د. محمد)

### القرار
- **التطبيقات الجديدة والزباين الجداد ممكن ينبنوا بهالطريقة:** التطبيق بينبنى كامل أول (الحسبة، الخانات، الشاشات، الشكل، الأزرار، الإعدادات، التقارير، الفواتير، لوحة المطوّر، قواعد الأوفلاين والقفل…) كـ«قطعة جاهزة» شغّالة بوضع تجريبي بلا أي سيرفر، وكل شي خارجي (سيرفر Supabase، «قاعدة البيانات»، الإشعارات Firebase، الاستضافة GitHub Pages، البناء GitHub Actions، مصادر الأسعار، مفاتيح التوقيع) بيكون «موصل» إله واجهة واضحة وتنفيذ وهمي، ومنركّب الحقيقي موصل موصل بالتدريج.
- **كريستين لازم تقترح هالطريقة لما يجي زبون جديد أو تطبيق جديد.**
- ملاحظة من الكود: دار ذهب أصلاً مبنية جزئياً هيك (`lib/data/contracts.dart` + `FakeBackend` + `--dart-define=DEMO=true`)، فالطريقة امتداد للموجود، مو شي من الصفر.

### الملف
- السكريبت الكامل (للنسخ لذكاء تاني): ملفات المشروع `standalone-app-spec/gold-shop-app-spec.md` (ونسخة `.txt`). مولّد من كود gold-shop-app نسخة 1.3.13+27 (main `2f43160`) وهالملف. فيه 15 جزء + 4 ملاحق (كود `gold_core` حرفياً، الاختبارات، كتالوج كل النصوص العربية، العقود والمنطق). **بلا أي مفتاح أو إيميل حقيقي أو رقم مشروع.**
- المطلوب حالياً: سكريبت بس، لنجرّبه بذكاء تاني ونشوف النتيجة. **ما في بناء.**

### طريقة الشغل الرسمية بعد الترتيب (موافقة د. محمد، 2026-12-12)
- **الفكرة نفسها، بس عن طريقنا (مو ذكاء خارجي):** القطعة الجاهزة عنا أصلاً (gold-shop-app). زبون جديد = **نفس القطعة + أسلاكه** (مجلد `shops/<id>`، سيرفر على حسابه، مسار بالموقع)، بلا قطعة جديدة ولا تغيير بالحسبة. ذكاء خارجي بس إذا احتاجه د. محمد يوماً، ووقتها منفحص شغله.
- **كل ميزة جديدة على مراحل:** (١) الواجهة والحسبة بالوضع التجريبي + اختبارات + معاينة، بلا سيرفر ولا GitHub؛ (٢) سلك السيرفر لحاله، أول على سيرفر التجربة وبعدين المحل؛ (٣) الإصدار آخر شي ويجمع كذا ميزة سوا.
- **لكل سلك ورقة تشغيل ثابتة** (Supabase، القاعدة، الإشعارات، الموقع، التوقيع): شو بدو، الترتيب، وكيف نتأكد.
- **السعودية:** repo جديد بس بنفس حزمة الحسبة والعقود (مو نسخ ولصق)، وأسلاكها مختلفة.
- **كريستين بتنبّه د. محمد** إذا طلب شي بيكسر هالسلسلة (مثلاً سيرفر وتطبيق وإصدار بنفس اللحظة).
- **قواعد توفير التوكن (موافقة د. محمد، 2026-12-12، أساس ثابت):** (١) كل ميزة بخيط لحالها، والخيط بيتسكّر لما تخلص وما بيطوّل؛ كريستين بتقرر لحالها إيمت الشغلة بدها خيط/برانش جديد وبتطلبه. (٢) أوراق تشغيل الأسلاك بتنكتب مرة وحدة وبتنعاد لكل زبون. (٣) سؤال الخرائط (Graphify) قبل قراءة الكود. (٤) تجميع كذا ميزة بإصدار واحد. (٥) أوراق التشغيل بتنجهّز بس لما يجي زبون فعلاً. وإذا طلب د. محمد شي براتها، كريستين بتنبّهه.

- **خطوة ثابتة بكل زبون جديد (قرار د. محمد 2026-12-24، بدءاً من أول زبون):** ربط خدمة إيميل مجانية بسيرفر Supabase تبع المحل بدل المرسل المدمج (2 بالساعة). التفاصيل والخطوات بـ §42.

### «ملف تسليم محل جديد» بالقاعدة — 2026-12-13 (طلب د. محمد، البند ٥)
- **شو هو:** أداة جديدة بالقاعدة اسمها «ملف تسليم محل» (قسم «المحلات»، بعد «محل جديد بكبسة»). لكل محل قائمة بأسلاك §23، وكل سلك «خلص» أو «ناقص» مع ملاحظة اختيارية وتاريخ آخر تعديل، وشريط تقدّم و«الخطوة الجاية».
- **الأسلاك الخمسة بالترتيب:** (١) مجلد المحل بـ gold-shop-app (`shops/<رمز>`: الاسم، الألوان، اللوغو، الأيقونة)؛ (٢) سيرفر Supabase خاص على إيميل المحل وكل ترقيات الجداول مطبّقة؛ (٣) إيميل المطوّر بجدول `developers` بسيرفر المحل؛ (٤) مسار المحل بالموقع (صفحة تنزيل + نسخة ويب)؛ (٥) تطبيق ويب للمحل بمشروع Firebase والإشعارات مربوطة بالقاعدة.
- **المرحلة ١ (خلصت، بانتظار رأي د. محمد):** واجهة + منطق بالوضع التجريبي بس (العلامات بالذاكرة، ما بتنحفظ عالسيرفر). الشكل من قطع القاعدة الموجودة (بلا شكل جديد). المنطق `lib/src/handoff.dart` (بلا Flutter، مخزن قابل للتبديل = «موصل»)، الشاشة `lib/src/tool_screens_5.dart`، ٨ اختبارات `test/handoff_test.dart` (كل اختبارات القاعدة ٢٣ ناجحة). الكود: gold-hub فرع `claude/project-thread-n87rcg` (commit ae0e27a، وبعدين 85fcbdb)، مو على main وما انصدر. معاينة: ملفات المشروع `hub-build/handoff-1/`.
- **المرحلة ٢ (خلصت 2026-12-13، بطلب د. محمد):** جدول `shop_handoff` بسيرفر القاعدة بس (ترقية v007، إضافة بحتة، ما لمست أي جدول قديم ولا سيرفر أي محل): لكل محل ولكل سلك سطر (خلص/ناقص، ملاحظة لحد ٥٠٠ حرف، تاريخ آخر تعديل)، مقفول بـ RLS للمطوّر بس، وبينمسح لحاله إذا انمسح المحل. **سيرفر التجربة:** Postgres 16 محلي بجلسة الكلاود (بلا أي حساب)، انجرّب عليه: المطوّر بيقرأ ويكتب، سلك غلط أو محل مو موجود بينرفض، حساب غريب ما بيشوف شي وبينرفض، بلا دخول ممنوع. الملفات `supabase/tests/`. بعدها انطبّق على سيرفر القاعدة الحقيقي (فحص الأمان بلا ملاحظات على الجدول). التطبيق: `lib/src/handoff_server.dart` (SupabaseHandoffStore)، والشاشة بتحفظ عالسيرفر لما تكون مسجّل دخول، وبتحترم «وضع قراءة بس». commit 8f115e4. **ما انجرّب من جوّا التطبيق الحقيقي لسا** (بدو إصدار). **المرحلة ٣:** الإصدار مجمّع مع ميزات تانية وبس لما يقول د. محمد.
- **(2026-12-13) د. محمد وافق على ٣ أسلاك زيادة، صاروا ٨:** (٦) مفتاح توقيع أندرويد خاص بالمحل، محفوظ كسر مو بالكود، ونفسه لكل نسخة (متل الخطة المكتوبة بـ azure-pipelines.yml: سر لكل محل)؛ (٧) أول نسخة للمحل: انبنت ونزلت عند صاحب المحل وفتحت معه؛ (٨) تسليم ملكية السيرفر: مشروع Supabase صار باسم صاحب المحل والمطوّر بيدخل بإيميله بس (متل دار ذهب). الكود: commit 85fcbdb. معاينة: hub-build/handoff-2/.
- **(2026-12-15، مطابقة كريستين) مو موجود بالقاعدة الشغّالة 0.0.13:** واجهة «ملف تسليم محل» (commits ae0e27a و85fcbdb و8f115e4 بفرع `claude/project-thread-n87rcg`) **ما انضمّت** لفرع `hub-new-panel` يلي انبنت منو 0.0.11 لـ0.0.13، فالأداة مو ظاهرة باللوحة. جدول `shop_handoff` (v007) لسا موجود عسيرفر القاعدة وما انمس. الرجعة بخيط لحالو (§30).
- **(2026-12-15/16) رجعت للقاعدة (طلب د. محمد «اي عمليهون»):** فرعها ما كان انضم، فـ0.0.13 كانت بلاها. بعد ما اعتمد د. محمد التصميم الجديد (`hub-simple`، 2026-12-16) انقلت فوقه (0.0.15) على فرع gold-hub `claude/project-thread-5hn0nd` (commit c4cb4e1): المنطق والسيرفر والاختبارات نفسهن، الشاشة `lib/src/handoff_screen.dart`، وبتنفتح من كبسة بيضاوية صغيرة «ملف التسليم» جنب «محل جديد» بصفحة المحلات (جوال وشاشة عريضة)، ومكانها بـ`toolPlaces` = المحلات. كل اختبارات القاعدة ٤٩ ناجحة. معاينة: hub-build/handoff-3/ (الملفات `n_*`). **(2026-12-16) انصدرت ويب بس 0.0.16+16** بموافقة د. محمد (commit 269cf41، وانضمّت على `hub-simple`)، منشورة من جلسة الكلاود على `h-7xurd54edw/app/` (latest.json مدخل web = 0.0.16/16). فيها كمان أدوات «شو الجديد» تبع 0.0.15. أندرويد لسا 0.0.9 وويندوز 0.0.6.

### «القالب الأساسي» + تعديلات خاصة لكل محل — 2026-12-13 (قرار د. محمد)
- **التسمية:** الكود المشترك لتطبيقات المحلات (repo gold-shop-app) اسمه **«القالب الأساسي»**. دار ذهب مو هي القالب، هي أول محل طلع منه. (ما عاد نقول «كل المحلات على تطبيق دار ذهب».)
- **كل محل:** نسخة من القالب بإسمه وألوانه ولوغو وسيرفره وبياناته لحاله، وما حدا بيشوف بيانات حدا.
- **تعديلات خاصة:** المحل يلي بيطلب، منعدّل القالب إله: الشكل، الكبسات، الترتيب، أي شي، **وحتى الحسبة**، والتعديل بيكون **خاص بهالمحل بس** وما بيوصل للباقيين. (متوافق مع §4: «تعديلات خاصة لمحل معيّن بس إذا طلبها».)
- **(2026-12-13) الحسبة خط أحمر:** ما بتتعدل أبداً لأي محل إلا إذا طلب المحل تعديل أو إضافة. غير هيك بتضل حسبة القالب نفسها.
- **(موافَق عليه 2026-12-13):** التعديلات تنعمل كخيارات بملف المحل (`shops/<رمز>/`) جوا نفس القالب، مو نسخة كود منفصلة، مشان أي إصلاح أو ميزة بالقالب يضل يوصل لكل المحلات.
- **(2026-12-16، طلب د. محمد):** أول تعديل خاص: **تصميم جديد لدار دهب بس**. الفرع `claude/project-thread-e5mly3` بـ gold-shop-app، من `main` d97c97f (1.3.20+34، أحدث من فرع الإصدار القديم `claude/project-thread-37ncje`). شو بدو يتصمم: لسا ما انحكى. ما في نشر بلا موافقته، ومعاينة قبل أي تغيير.
- **(2026-12-16) «شاشة المحل»:** الكود `shops/dar_dahab/screen/index.html` (`?demo` = أرقام تجريبية) + `supabase/migrations/20261218000000_v149_screen_prices.sql`. الصفحة بتدمج الأسعار متل التطبيق بالضبط (اليدوي بيغلب لكل عيار، conv_side، lira_mode)، والحسبة ما انمست. (2026-12-17) مكانها `dardahab/tv/`: `publish_site.sh` بينسخها من `shops/<shop>/screen/` لـ `<slug>/tv/`، وإذا ما في بيحفظ الموجودة. عالتلفزيون: أول كبسة OK بتطلب ملء الشاشة (ما تأكدنا إنو متصفح سامسونج بيقبل)، والبديل خيار إخفاء الشريط بالمتصفح أو تنصيب بوضع المطوّر من كمبيوتر عنفس الشبكة. «URL Launcher» للشاشات التجارية بس.

## ٢٤. تقارير الأعطال من تطبيقات المحلات — قرار 2026-12-13 (د. محمد)

### القرار
- د. محمد اختار البند ٦ من اقتراحات القاعدة: أي خطأ بيصير بتطبيق محل بيوصل لـ«قاعدة البيانات».
- **الإشعار عالموبايل: بس لأول مرة بيظهر فيها نوع خطأ جديد** (اختيار د. محمد على الكرت)، والتكرار بيزيد العدّاد بلا إشعار.
- الشغل حسب §23: مرحلة ١ (منطق + واجهة بوضع تجريبي + اختبارات + معاينة)، بعدين سلك السيرفر لحاله (سيرفر تجربة أول)، والإصدار آخر شي مع ميزات تانية. أولوية البناء: CI خارجي مجاني (Azure) ← GitHub Actions ← السحابة.

### شو بيروح من جهاز المحل (§15)
- بس: نوع الخطأ، رسالته **بعد التنظيف** (كل الأرقام بتصير `#` والإيميلات `<email>`، حد أقصى 300 حرف)، أول 8 سطور من مكانه بالكود، النسخة ورقم البناء، الجهاز (android/windows/web…)، أول وآخر مرة، والعدد.
- **أبداً:** بيع، زبون، مبلغ، وزن، اسم مستخدم.
- نفس النوع (نفس الخطأ + أول 3 أماكن بالكود) = سطر واحد مع عدّاد. حد أقصى 20 نوع جديد بالساعة، و50 نوع محفوظين عالجهاز بلا نت (الأقدم بينشال).
- إذا انكسر الحفظ أو الإرسال، التطبيق ما بيتأثر (ما في أي استثناء بيطلع).

### الحالة (2026-12-13، كريستين)
- **مرحلة ١ خلصت (ما انصدر شي):**
  - دار ذهب: `lib/data/crash_report/` (`CrashReporter` + `FakeCrashSink` + ربط `FlutterError.onError` و`PlatformDispatcher.onError` بلا ما يلغي القديم). مربوط **بالوضع التجريبي بس** (`DEMO=true`). 6 اختبارات ناجحة. فرع `claude/project-thread-ffb13e` بـ gold-shop-app (مبني فوق 1.3.15 من فرع `claude/project-thread-37ncje`، لأنو main لسا على 1.3.13).
  - القاعدة: مربع «تقارير الأعطال» تحت «المراقبة» (صاروا 9): تبويب مفتوحة/انحلّت، لكل خطأ المحل، العدد، «جديد» إذا أول ظهور خلال 24 ساعة، الجهاز، النسخة، أول/آخر مرة، زر «التفاصيل» وزر «انحلّت». اختباران ناجحان. فرع `claude/project-thread-ffb13e` بـ gold-hub (فوق 0.0.8). معاينة: ملفات المشروع `crash-reports/preview-1/`.
- **الجاي (مرحلة ٢، بعد موافقة المعاينة):** جدول `crash_reports` بالقاعدة + دالة `report_crashes(p_shop_id, p_reports)` للـ anon (متل `shop_gate`) بحد للحجم، + إشعار للنوع الجديد عبر `push`؛ بعدين `HubCrashSink` بدار ذهب. أول على سيرفر تجربة.
- **مرحلة ٢ خلصت (2026-12-13، بعد موافقة د. محمد على المعاينة):**
  - القاعدة (gold-hub v007، مطبّقة): جدول `crash_reports` (سطر لكل محل+نوع، عدّاد، `resolved_at`؛ RLS للمطوّر بس) + `public.report_crashes(p_shop_id, p_reports)` للـ anon: المحل لازم يكون موجود، 50 نوع بالطلب، 500 نوع بالمحل حد أقصى، النصوص مقصوصة، وإذا رجع خطأ «انحلّ» بينفتح من جديد. النوع الجديد بيبعت إشعار عبر `push` (المُستدعي ٣: `x-cron-secret` من Vault)، بحد إشعار وحدة كل ١٠ دقايق للمحل. دالة `push` صارت v4.
  - ما في «سيرفر تجربة» منفصل للقاعدة، فالتجربة صارت بمحل وهمي `crash_test`: انقبل، العدّاد زاد، محل غلط انرفض، الإشعار انبعت (0 أجهزة مسجّلة وقتها).
  - دار ذهب: `HubCrashSink` (بيستعمل `hub_url`/`hub_key` الموجودين)، بيشتغل بس إذا المحل مربوط بالقاعدة، وبيبعت عند الفتح وكل ٥ دقايق. **بالكود بس، ما انصدر.** 295 اختبار ناجح.
  - الجاي: الإصدار مع ميزات تانية (§23)، لما يقول د. محمد.
- **(2026-12-15، مطابقة كريستين):**
  - **القاعدة:** شاشة «تقارير الأعطال» وترقية `v007_crash_reports` **موجودين** بفرع `hub-new-panel` (يعني بـ 0.0.13 المنشورة ويب).
  - **دار دهب:** `HubCrashSink` (commits b7b4ac6 و67eff6a بفرع `claude/project-thread-ffb13e`) **لسا مو على `main`** (1.3.19، commit 4b3fd0a)، ومجلد `lib/data/crash_report/` مو موجود عـ main. يعني المحلات **ما عم تبعت أعطال** لسا.
  - دمج الفرع مع `main` بيعطي تعارض **بملف وحيد: `lib/main.dart`** (مجرّب بـ `git merge-tree`، بلا ما يتغيّر شي).

## ٢٥. مساحة ودقايق GitHub Actions بمنظمة Dr-ajaj — 2026-12-14 (كريستين، بموافقة د. محمد)

### شو صار
- إيميلات GitHub: دقايق Actions وصلت 90% (2026-12-10)، والمساحة وصلت 90% ثم 100% (2026-12-11). الحد المجاني للمنظمة: 2000 دقيقة و0.5 GB مساحة بالشهر.
- المساحة بتنحسب من ملفات البناء (Artifacts) والـ cache تبع الـ repos **الخاصة** بس. الـ repos العامة ما بتنحسب، وحجم الكود ما إله علاقة.
- كان في 141 ملف بناء (~3.2 GB): gold-shop-app 76 ملف (1.97 GB)، gold-hub 65 ملف (1.24 GB)، gold-platform-docs ولا شي. كلهن محفوظين 90 يوم.

### شو انعمل (موافقة د. محمد 2026-12-14)
- **انمسح 135 ملف بناء** (gold-shop-app 73، gold-hub 62). بقي آخر بناء على main بكل repo، 3 ملفات (~154 MB بالمجموع).
- **مدة حفظ ملفات البناء صارت يوم واحد** (`retention-days: 1` بكل `upload-artifact`):
  - gold-shop-app: `release.yml` و`release-ios.yml` (commit cd00066).
  - gold-hub: `release.yml` و`test-builds.yml` (commit cebfb5a).
  - انرفعوا على main بـ `[skip ci]`، وما اشتغل أي بناء بسببهن.
- ما في خطر عالإصدارات: الملفات بتنتقل بين مراحل نفس البناء بدقايق، والنسخ الرسمية محفوظة بـ GitHub Releases وبالموقع.
- **انتبه:** نسخ التجربة من `test-builds.yml` (gold-hub) صارت تنمسح بعد يوم، فلازم تنزل بنفس اليوم.

### الدقايق (قياس من أوقات البناء، مو من الفاتورة)
- GitHub بيحسب الدقايق المجانية **بالسعر** (docs.github.com، Actions runner pricing): لينكس 0.006$ بالدقيقة، ويندوز 0.010$ (≈1.7 ضعف)، ماك 0.062$ (≈10 أضعاف). الـ2000 دقيقة المجانية = 12$.
- من 2026-12-01 لـ 2026-12-14 البناء استهلك ما يعادل ~23.8$: ماك ~15.7$ (مع إنه بس 253 دقيقة فعلية)، لينكس ~5.3$، ويندوز ~2.8$. ~9.5$ منها راحت على بناءات فشلت.
- أكبر المستهلكين: gold-shop-app `Release` (~9.6$، أغلبه بناء iOS عالماك قبل ما ينفصل لـ `release-ios.yml`)، gold-hub `Test builds` على فروع (~4.5$)، gold-hub `Release` (~2.6$)، gold-shop-app `Release iOS` (~2.3$)، و`iOS diagnostic (temporary)` (~2.1$).
- من 2026-12-11 تقريباً ما اشتغل شي، و`test-builds.yml` صار يدوي بس من 2026-12-10، والماك فيه مطفي افتراضياً.
- ما قدرت شوف الفاتورة نفسها (صفحة الفوترة مو متاحة من الجلسة)، فالأرقام تقدير من أوقات المهام.
- ترتيب أماكن البناء (قرار د. محمد): Azure أول (1800 دقيقة ببلاش)، بعدين GitHub Actions، بعدين السحابة.
- **قرار د. محمد 2026-12-14:** إصدار gold-hub (`release.yml`) صار يبني بس لما يرتفع الـ`+build` بـ `pubspec.yaml` فوق المنشور، أو بالتشغيل اليدوي. الدفعات التانية ما بتبني شي. يعني أي تعديل كود ما بيوصل للموقع إلا مع رقم نسخة جديد (commit 56ea70a).

## ٢٦. الإضافات الجديدة ومفاتيح الميزات — 2026-12-14 (قرار د. محمد)

### القاعدة العامة
- **كل ميزة أو أداة جديدة إلها مفتاح بـ«قاعدة البيانات».** بتنزل **مقفولة** عند كل المحلات، وبتنفتح **تلقائي للخطة الكاملة** (§28). (تعديل 2026-12-15: المقفولة صارت **بتبيّن بقفل صغير**، مو مخفية، شوف §28.) المطوّر بيقدر يفتحها لأي محل من صفحتو **حتى لو مو دافع**.
- ~~الأداة المقفولة ما بتطلع أبداً بالتطبيق~~ (انلغى 2026-12-15، شوف §28).
- الإضافات بتنضاف على **القالب الأساسي**، فبتوصل لكل محل جديد تلقائي (§23). شكل كل محل ممكن يختلف، **والحسبة خط أحمر** ما بتتغير إلا بطلب المحل.
- **ما منكرر شي موجود:** قبل أي إضافة منتأكد إنها مو موجودة بشكل تاني (مثلاً الأقساط انشالت لأنها نفس الديون والدفعات يلي عند كل زبون).
- **ما منغيّر شي بشكل دار دهب الحالي.** الرئيسية بتضل متل ما هي. المعاينات لازم تكون بشكل التطبيق الحقيقي.

### كيف بيوصل القفل والفتح
- المحل المتصل: التغيير بيوصل خلال ثواني بدون تحديث، والسيرفر كمان بيرفض أي عملية من أداة مقفولة.
- بلا نت: التطبيق بيشتغل على آخر إعدادات أخدها. **من اليوم 7 تنبيه** إنو لازم يفتح نت، و**باليوم 10 بينقفل الإدخال** (القراءة بتضل شغّالة) لحد ما يتصل، وأول ما يتصل بتنطبق كل التعديلات. فيها حماية من ترجيع ساعة الموبايل. (مبنية على قفل الـ10 أيام الموجود بدار دهب.)
- بدها **تحديث واحد** لدار دهب لحتى يصير يقرا المفاتيح، وبعدها كلو من القاعدة.

### الإضافات المختارة (لسا ما انبنت)
- **الكسر:** شراء الكسر بسعرو الخاص. خصم الكسر **بالطريقتين**: مبلغ ثابت لكل عيار، أو نسبة. ما بيدخل بحسبة البيع والشراء الحالية.
- **الورشة:** حساب لكل ورشة: دهب طالع، شغل راجع، أجور، هالك، كشف حساب. لكل ورشة **رقم تعريف ورقم موبايل**، كل واحد منهن اختياري.
- **طلبات التفصيل**، **التصليح**، **تنبيه حركة السعر** (اختياري).
- **رسائل الدعم** («راسل الدعم» الموجودة): بس للاشتراك الكامل.
- **مكان الكسر والورشة** (اعتمدها د. محمد بالمعاينة الحقيقية 2026-12-14): **الكسر** خيار «دهب عادي / كسر» فوق نموذج «شراء جديد» (على «دهب عادي» الحسبة متل ما هي)؛ **الورشة** تبويب خامس تحت بين الزبائن والإعدادات، بيطلع بس إذا انفتحت. مو بالإعدادات.
- **ما رح تنضاف هلق:** شاشة الأسعار، سكّرة الصندوق (موجودة)، عمولة الموظفين. **QR على الفاتورة** ميزة لبعدين.

### «قاعدة البيانات»
- **ثيم فاتح** (ألوان القاعدة المعتمدة) مع زر تشغيل وإطفاء جنب الليلي.
- **الدعم صار دردشة** متل الواتساب لكل محل (ردود سريعة، صور)، والمحلات يلي خطتها ما فيها دعم بتطلع لحالها مع زر «استثناء».
- **خرائط Graphify للكل** (§16) لازم تتجدّد للتنظيم.

## ٢٧. سيرفر «قاعدة البيانات» الفعلي — مطابقة 2026-12-14 (كريستين، بموافقة د. محمد)

### من وين
- قراءة بس من مشروع Supabase `gold-hub` (الجداول، الترقيات، الدوال، الجدولة، دوال Edge) ومن كود `Dr-ajaj/gold-hub`. ما تغيّر شي بالسيرفر ولا بالكود.
- آخر تحديث (2026-12-14، commit 28f295b على `main`): سجل ترقيات السيرفر انقلب للـrepo بأسماءه الحقيقية، والناقص انضاف (price_lab ٤، v006، v007 ×٢)، ودوال `fetch-prices` و`push` انسخت من السيرفر. **السيرفر نفسه ما تغيّر، وصار مطابق لـ `main` تماماً.**
- **v004 (`hub_tools_2`) مطبّقة عالسيرفر بس ما إلها سطر بسجل الترقيات** (انطبّقت برا السجل). الملف بالـrepo عليه ملاحظة بهالشي.

### الترقيات بالترتيب (على السيرفر)
v001 hub_base ← price_lab (٤: test، cron، log_values، health) ← v002 dev_access (+cron) ← v003 hub_tools ← v004 hub_tools_2 (برا السجل) ← v005 hub_prices ← v006 push ← v007 crash_reports ← v007 shop_handoff.

### الجداول (public، كلها مقفولة بـ RLS)
- **v001:** `developers` (إيميل، `role` = admin أو support، `name`)، `shops` (id، اسم، دولة، `city`، رابط السيرفر، المفتاح العام، ملاحظات، `pilot` لتجربة الميزات على محل، `maintenance` لوضع الصيانة)، `audit_log`.
- **v002:** `shop_access` (§٢٠).
- **v003:** `payments` (دفعات بإيدي)، `billing` (موعد الدفعة الجاية ومبلغها)، `shop_notes`، `message_templates`.
- **v004:** `hub_settings` (فيه مفتاح `read_only` لوضع قراءة بس)، `shop_backups` (نسخ إعدادات المحل)، `changelog`، `contracts` (مع `remind_days`)، `fx_rates` (لتعدد العملات، المجموع بالدولار).
- **v006:** `push_devices` (أجهزتي للإشعارات)، `push_shop_keys` (سر كل محل للإشعارات، محفوظ كـ hash بس)، `push_log`.
- **v007:** `crash_reports` (§٢٤)، `shop_handoff` (§٢٣).
- مخطط `price_lab`: `shops`، `members`، `shop_settings`، `price_snapshots`، `price_fetch_log` (§١٩).

### الدوال
- عامة للمطوّر: `hub_whoami()`، `hub_prices(p_hours)` (أسعار من `price_lab` لأداة «أسعار الدهب»).
- للـ anon (تطبيقات المحلات): `shop_gate(p_shop_id)` (§٢٠)، `report_crashes(p_shop_id, p_reports)` (§٢٤).
- داخلية (`private`): `is_developer()`، `is_admin()`، `can_write()` (الكتابة بس للـ admin ووضع قراءة بس مطفي). دور **support** بيقرأ بس.
- `price_lab.price_health()` (§١٩).

### الجدولة ودوال Edge
- جدولة: `fetch-prices-15m` (كل ربع ساعة) و`check-dev-access-hourly` (الدقيقة 7).
- دوال شغّالة: `check-dev-access` v4، `fetch-prices` v4، `push` v4.
- متقاعدة (بترجّع 410 بس): `price-fetch-test` v5 و`fb-setup` v2، فيك تمسحهن من لوحة Supabase.

### النسخ والفروع (2026-12-14)
- `main` = **0.0.6+6**.
- شغل **0.0.8** (ملف تسليم محل، فرع `claude/project-thread-n87rcg`) و**0.0.9** (تقارير الأعطال، فرع `claude/project-thread-ffb13e`) **مو على `main`**. الفرعين متفرّقين: `ffb13e` ناقصه ٣ commits من `n87rcg` (منهن ملف ترقية `shop_handoff`). بس الترقيات التنتين مطبّقين عالسيرفر.
- الفرع الافتراضي بـ GitHub لسا `claude/project-thread-58pgwn` (0.0.1+1، قديم).
- **(2026-12-16، بطلب د. محمد «زبطيهم»):** `hub-simple` (0.0.18+18) **اندمج بـ `main`** (commit 210475e، `[skip ci]`، بلا إصدار ولا تغيير بالسيرفر). `hub-simple` كان فيه أصلاً 0.0.9 (تقارير الأعطال) و«ملف تسليم محل» (رجع فوق التصميم الجديد، §23). كود التطبيق بـ `main` صار **نفس `hub-simple` بالضبط**، و`main` حافظ على إعدادات البناء (حفظ يوم، إصدار بس مع رفع `+build`) وسجل الترقيات الحقيقي. ترقيات مكررة بأسماء قديمة (`v006_push`، `v007_crash_reports`) انشالت، و`v008` صار اسمها متل السيرفر (`20261215073714`). **`v009_billing_kind` لسا مو مطبّقة عالسيرفر.**
- **الفرع الافتراضي:** ما قدرت غيّره من الجلسة (إعدادات الـrepo ممنوعة). د. محمد بيغيّره بإيده: GitHub ← gold-hub ← Settings ← General ← Default branch ← `main`.
- **قرار د. محمد 2026-12-16:** من هلق أي شغل جديد بالقاعدة بيكون على `main` (أو بيندمج فيه قبل الإصدار)، مو على `hub-simple`، مشان ما يرجع `main` يتأخر.
- **ما تأكدت** شو النسخة المنشورة على صفحة القاعدة العامة (ما قدرت أوصلها من الجلسة).

## ٢٨. شغل 14 و15 كانون الأول 2026: الأدوات المقفولة، لوحة القاعدة الجديدة، والخطط (قرارات د. محمد، تنفيذ كريستين)

### دار دهب (gold-shop-app)
- **1.3.16+30** (commit 92d85e0): قراءة مفاتيح الأدوات (v145) + تحديث إجباري لكل محل لحالو من السيرفر.
- **1.3.17+31** (commit 0275746): الأدوات **بتبيّن بقفل صغير مايل** عالزاوية لحد ما تنفتح للمحل (الكسر بنموذج «شراء جديد»، الورشة تبويب تحت)، مع حركة ضغطة صغيرة.
- **1.3.18+32** (commit cd69ab6، main): الكبسة على أداة مقفولة **بتفتح صفحتها الحقيقية بشكلها وأرقام مثال**، بس ما في شي بينكبس أو بيتعدّل.
- **الحسبة ما تغيّرت بولا نسخة.**
- **1.3.18 انتشرت ويب بس** (latest.json: مدخل web = 1.3.18/32، `min_build` 30). أندرويد وويندوز لسا 1.3.17/31 لحد ما يرجع GitHub Actions.

### «قاعدة البيانات» (gold-hub)
- **0.0.10:** تبويب «الأدوات» لكل محل (فتح وقفل كل أداة، الخطة، نوع التحديث كبير/صغير).
- **0.0.11:** **اللوحة الجديدة متل المعاينة المعتمدة**:
  - قائمة جانبية فيها 10 أقسام، ورئيسية فيها أرقام حية.
  - صفحة المحل فيها 8 تبويبات.
  - **الأعضاء بينعدّلوا كلهن:** قبول، رفض، تأكيد إيميل، إضافة، دور، كلمة سر، حظر، تفعيل، شيل.
  - الليلي افتراضي.
- **0.0.12:** الخطتين (تحت).
- **0.0.13:** «محل جديد بكبسة» صار بدو **رابط سيرفر ومفتاح عام إجباري**، وبيتأكد إنهن شغالين ولبعض قبل الحفظ، فما عاد في محل وهمي.
  - العقد صار فيه **«دائم»** بلا تاريخ نهاية.
  - ترقية السيرفر `v008_contract_permanent` (عمود `contracts.permanent`) **انطبّقت عسيرفر القاعدة** 2026-12-15.
- كلهن منشورين **ويب بس** على صفحة القاعدة. أندرويد لسا 0.0.9، وويندوز 0.0.6.
- **الكود على فرع `hub-new-panel`** (commit 3c3a341). `main` بالـrepo قديم. *(2026-12-16: صار كله بـ `main`، شوف §٢٧.)*

### الخطط (قرار د. محمد 2026-12-15)
- **تجربة**، **عادية** (~300$)، **كاملة** (~500$).
- **العادية:** أندرويد وويب. الأدوات الجديدة مقفولة إلا إذا فتحها المطوّر للمحل.
- **الكاملة:** كل الأدوات بتنفتح لحالها، ونسخة ويندوز، ودعم أسرع.
- **الآيفون ويب للكل** لحد ما ينعمل حساب Apple.
- الأسعار **مو مكتوبة جوا اللوحة**، لأن ملفات الموقع عامة.
- ويندوز ما بينقفل بالكود: رابطو بينعطى لأصحاب الكاملة بس.
- السيرفر (v146): قيم الخطة `trial` / `basic` / `full`. القديمة لسا مقبولة: `monthly` = عادية، و`annual` و`permanent` = كاملة.
- تنبيه عالنت بسوريا: الويب بدو نت ليفتح (`--pwa-strategy=none`)، والتطبيق نفسه (drift) بيشتغل بلا نت.

### معلّق
- ~~SQL v145 + v146 لسا ما انطبّقوا عسيرفر دار دهب.~~ انطبّقوا 2026-12-15 (د. محمد بإيدو).
  - السيرفر على حساب المحل، ومو واصل من جلسات كلود.
  - الملف الجاهز للصق مرة وحدة: `v145_v146_one_paste.sql`، بملفات المشروع تحت `dardahab/`.
  - قبل ما ينطبقوا: تبويب الأدوات بيقول إن المفاتيح مو مركّبة، واختيار الخطة ما بينحفظ.
- **GitHub Actions موقّف من 2026-12-15** بسبب الفوترة (دفعة فشلت أو حد الصرف خلص). د. محمد ما بدو يدفع هلق.
  - بناء أندرويد وويندوز ناطر.
  - مفتاح توقيع أندرويد بيجي من سر `ANDROID_KEY_SEED` بـ Actions.
- **مسودات `android-key-export`** (gold-shop-app وgold-hub) فيها مفتاح التوقيع مصدّر.
  - كلود **ما بيستعملها أبداً**.
  - لازم د. محمد يمسحها بإيدو.
- **لحد ما يرجع أندرويد:** القاعدة بتنزل من كروم «تثبيت التطبيق» عالجوال.
- **لسا ما انبنى:**
  - ~~الكسر والورشة نفسهن~~ انبنوا 1.3.19 (§29).
  - استرجاع النسخة الاحتياطية (التبويب بيعطي نسخ JSON بس).
  - نوع تحديث «بلا».

## ٢٩. الأدوات الخمسة + «شو الجديد» — 1.3.19+33، 2026-12-15 (موافقة د. محمد عالمعاينة الحية، تنفيذ كريستين)

### شو انبنى (gold-shop-app، main commit 4b3fd0a، فرع `tools-build`)
- **الكسر:** جوّا «شراء» بجدول لحالو `scrap_purchases`. ما بيدخل بمقارنة الشهر ولا بالمخزون ولا بالتسكير. بيبين بقائمة الشراء بشارة «كسر»، وبيتذكر آخر خصم لكل عيار.
- **الورشة (تبويب خامس):** ورشات + حركات بـ3 أنواع (ذهب طالع، شغل راجع، **دفع أجور**) + كشف حساب لكل ورشة. ما بتنمسح ورشة حسابها مفتوح. الحسابات بوحدات صحيحة (1/10000 غ وسنت).
- **التفصيل والتصليح:** جوّا تبويب الورشة (الورشات · التفصيل · التصليح)، جدول `shop_orders` بـ`kind`. الحالات جديد ← بالورشة ← جاهز ← تسلّم. **التسليم ما بيسجّل بيعة.**
- **تنبيه حركة السعر:** حد فوق/تحت لكل عيار بالإعدادات، وشريط بالرئيسية وقت التطبيق مفتوح. **بيقارن سعر المبيع.** إشعار الجوال لبعدين (بدو سيرفر).
- كل أداة لأصحاب المحل والمدراء بس، وورا مفتاحها (§26). **الحسبة ما تغيّرت.**
- **قالب أساسي:** كل هاد بالكود المشترك، فأي محل جديد بياخدو جاهز؛ بيتغيّر بس الترتيب والشكل.

### «شو الجديد» (طلب د. محمد 2026-12-15)
- أيقونة جرس صغيرة بنقطة حمرا براس الرئيسية (قبل «تحديث جديد»). الكبسة بتفتح فيديو قصير عن التحديث، وبتختفي بعد ما يتفرج. بيطلع **أحدث تحديث بس**، والأقدم ما بيرجع.
- **بلا صوت.** الفيديو نفسو **لبعدين**: بينعمل لكل محل حسب شكلو. العنوان الافتراضي: `<صفحة المحل>/whats-new/<النسخة>.mp4` إذا `video_url` فاضي.
- د. محمد بيقرر لكل تحديث ولكل محل من القاعدة. السيرفر: `whats_new` (`show` افتراضي false، `audience` admins/all) و`shop_whats_new` (on/off). التطبيق بيقرا `my_whats_new()`. القاعدة بتستعمل `admin_whats_new(p_shop)`، `admin_upsert_whats_new(p_version,p_build,p_title_ar,p_video_url,p_audience)`، `admin_set_whats_new_show(p_version,p_show)`، `admin_set_shop_whats_new(p_shop,p_version,'auto'|'on'|'off')`.
- ويندوز ولينكس ما بيشغّلوا الفيديو جوّا التطبيق: بيطلع زر «افتح الفيديو».
- **(2026-12-19، طلب د. محمد «اي»):** إذا الفيديو ما اشتغل، التطبيق بيفحص العنوان (HEAD). إذا 404/410 (يعني ما في فيديو أصلاً) **بينشال قسم الفيديو كلّو**: لا «ما قدرت شغّل الفيديو هون» ولا زر «افتح الفيديو»، وبيضل العنوان و«تمام». إذا ما قدر يعرف (بلا نت مثلاً) بيضل زر «افتح الفيديو» متل قبل. gold-shop-app PR 19 (انضم، main = 58aa384)، بلا تغيير بالحسبة. **منشور (2026-12-19، بطلب د. محمد «انشريه»):** ويب دار دهب بنفس الرقم 1.3.23+37 (بلا إشعار تحديث، site 01d8a6d)، مفحوص عالموقع الحي. أندرويد وويندوز بياخدوه مع الإصدار الجاي.

### السيرفر v147 (`supabase/migrations/20261216000000_v147_shop_tools.sql`)
- جداول الأدوات الأربعة مع RLS (مالك/مدير + `feature_open`)، stamp/log/guard_build، وانضافوا لـ`storage_status/reset`.
- «شو الجديد» (فوق)، مع صف 1.3.19 مطفي.
- إصلاح: رجّع قفل `private.signup_candidate_email` (كانت انفتحت بالغلط من v142/v143/v145).
- `admin_connect_hub_push(p_url,p_secret,p_shop)` (للمطوّر بس) لربط إشعارات القاعدة بأسرار Vault (من فرع `hub-simple` بـgold-hub).
- **ملف اللصق لدار دهب:** `dardahab/v147_dardahab_paste.sql` بملفات المشروع = v147 + فتح الأدوات الخمسة لدار دهب (`released` + `on`). القالب الأساسي نفسو بيضل مقفول.

### النشر
- **1.3.19 ويب بس** (dardahab/app، latest.json مدخل web = 1.3.19/33). أندرويد وويندوز ناطرين GitHub Actions.
- الأدوات ما بتبين بدار دهب إلا بعد لصق ملف v147.
- **Firebase (إشعارات أندرويد) ما انضاف:** بدو ملف إعداد مشروع Firebase، ومع رجعة بناء أندرويد.

## ٣٠. مطابقة المرجع مع الـrepos — 2026-12-15 (كريستين، بطلب د. محمد)

### ليش
- د. محمد اشتغل تعديلات برّا هالمشروع، فانطلب نتأكد إنو كل شي مكتوب هون. كل شي تحت **مفحوص من GitHub** بتاريخ 2026-12-15 (بلا ما ينلمس كود ولا سيرفر).

### مكتوب ومطابق (ما احتاج شي)
- دار دهب 1.3.16 لـ1.3.18 (مفاتيح الأدوات، التحديث الإجباري لكل محل، الأدوات المقفولة بقفل): §28.
- القاعدة 0.0.10 لـ0.0.13 (اللوحة بـ10 أقسام، صفحة المحل بـ8 تبويبات، الخطط، العقد «الدائم»): §28. آخر commit بـ `hub-new-panel` = 3c3a341، `pubspec` = 0.0.13+13.
- فرع `tools-build` (الكسر، الورشة، التفصيل، التصليح، تنبيه السعر) **انضمّ لـ `main`** بـ gold-shop-app (commit 4b3fd0a، 1.3.19+33): §29.
- ترقية v147 **موجودة بالـrepo**: `supabase/migrations/20261216000000_v147_shop_tools.sql` عـ `main`.
- v145 وv146: د. محمد طبّقهن عسيرفر دار دهب 2026-12-15 (§28، كلامو، ما بقدر أتأكد من السيرفر لأنو على حساب المحل).

### ناقص بالكود (مكتوب هون بس، ما انصلّح)
1. **«ملف تسليم محل» مو بالقاعدة 0.0.13:** ٣ commits (ae0e27a، 85fcbdb، 8f115e4) بفرع `claude/project-thread-n87rcg` ما انضمّوا لـ `hub-new-panel`. الجدول `shop_handoff` عالسيرفر موجود. الرجعة بخيط لحالو.
2. **تقارير الأعطال بدار دهب مو على `main`:** commits b7b4ac6 و67eff6a بفرع `claude/project-thread-ffb13e`. الدمج فيه تعارض بـ `lib/main.dart` بس. جهة القاعدة موجودة.

### ما تأكدت
- إذا ملف `dardahab/v147_dardahab_paste.sql` انلصق عسيرفر دار دهب (السيرفر مو واصل من جلسات كلود). لحد ما ينلصق، الأدوات الخمسة ما بتبين بدار دهب (§29).

## ٣١. النسخة العادية ($300) والكاملة ($500) — 1.3.20+34، 2026-12-16 (موافقة د. محمد عالمعاينة، تنفيذ كريستين)
- **العادية:** بيع وشراء وتبديل، زبائن وتقارير، أسعار بالإيد، موظف واحد. مقفول: الأدوات الخمسة + «أدوات الإعدادات» (المخزون، المصاريف، إغلاق الصندوق اليومي، سجل النشاط). **الكاملة:** كلشي مفتوح، أسعار تلقائية، موظفين بلا حد. الحسبة ما تغيّرت.
- **السيرفر v148** (`supabase/migrations/20261217000000_v148_plan_switches.sql`، نسخة لصق `dardahab/v148_dardahab_paste.sql`، صفحة نسخ artifact 6604f095):
  - مفاتيح `auto_prices` «تحديث الأسعار التلقائي» و`settings_tools` «أدوات الإعدادات»: released، مسكّرين على basic/trial/بلا خطة، مفتوحين على full، وبينقلبوا لكل محل من القاعدة متل الأدوات.
  - المحلات الموجودة وقت أول لصق: المفتاحين 'on' وبلا حد موظفين (دار دهب ما بيتغيّر).
  - حد الموظفين: `shops.staff_limit` + `staff_limit_set`؛ الافتراضي basic 1 / full بلا حد. Trigger `members_guard_staff_limit` بيرفض بـ `staff_limit_reached` عند إضافة أو تفعيل موظف (الموجودين ما بينشالوا).
  - RPCs للقاعدة: `admin_staff_limit(p_shop)`، `admin_set_staff_limit(p_shop, p_limit)` (null = بلا حد)، `admin_reset_staff_limit(p_shop)`؛ `admin_features` فيه `staff {limit, used, custom}`؛ `my_features` فيه `known` و`staff`.
  - الأسعار التلقائية مسكّرة: trigger بيرمي أي `price_snapshots` مو manual للمحل (ما بدها نشر جديد لـ fetch-prices).
  - ثغرة انسدّت: صاحب المحل كان بيقدر يغيّر `shops.plan` لحالو؛ هلق plan وحد الموظفين للمطوّر بس (guard_license).
- **التطبيق:** المفتاحين «مفتوحين افتراضياً»: بيتسكروا بس إذا السيرفر بيعرفهن (`known`) وما فتحهن، فسيرفر قديم بلا v148 ما بيقفل شي. الأسعار المسكّرة: ما في سحب أبداً، وزر «تعديل يدوي». حد الموظفين بيبين «الموظفين: X من N» ورسالة بالحد.
- **منشور:** ويب 1.3.20+34 عالموقع (commit 56a7da3)، `main` بـ gold-shop-app = d97c97f. أندرويد وويندوز بياخدوها لما يرجع GitHub Actions.
- **لسا:** لصق v148 بدار دهب (بإيد د. محمد). trial بتنعامل متل العادية (ما انسأل عنها). وضع القراءة وشاشة «إضافة تحديث» عند شغل القاعدة.

## ٣٢. الورشة: نسبة «الذهب المكسور» والأجور لكل ورشة — 1.3.22+36، 2026-12-17 (طلب د. محمد وموافقته عالمعاينة، تنفيذ كريستين)
- **الطلب (فيديو عبد الرحمن):** كل ورشة إلها نسبة ذهب مكسور لكل غرام (0.085، 0.10، 0.05…). الحسبة: 10 غ × 0.085 = 0.85 غ ذهب مكسور، المطلوب من الورشة 10.85 غ. الأجور يلي بتضل: دولار **أو** دهب حسب الورشة. الأجرة محسوبة على «الوزن المستلم» أو «الوزن مع الذهب المكسور» (خيار بيختاره وقت الإدخال). في ورشات بتنقبض أجرتها كاملة وقت الاستلام فما بيضل شي.
- **الكلمة:** د. محمد طلب «الذهب المكسور» بدل «الهالك» بكل الشاشات (نفس المعنى). بالكود والسيرفر الاسم `loss`.
- **السيرفر v150** (`supabase/migrations/20261218000000_v150_workshop_rates.sql`، نسخة لصق `dardahab/v150_dardahab_paste.sql`). بيحتاج v147 بس.
  - `workshops`: `loss_rate`، `wage_rate`، `wage_unit` ('usd'/'gold')، `wage_basis` ('received'/'with_loss')، `paid_at_pickup`.
  - `workshop_moves`: `wage_unit` (افتراضي usd)، و`loss_rate`/`wage_rate`/`wage_basis` يلي انحسبت فيها الحركة. الحركات القديمة = دولار وبلا نسبة.
- **التطبيق:** إعدادات الحسبة بنافذة «ورشة جديدة/تعديل»، وبتنعبى لحالها بكل «استلام شغل» وبتتغير للحركة لحالها. سطر مباشر «الذهب المكسور X غ · المطلوب من الورشة Y غ». مفتاح غ/$ للأجرة ولـ«دفع أجور». أجور الدهب رصيد لحالو (ما بيختلط بالدهب يلي عند الورشة)؛ «أجور عليك» بيبين $ و/أو غ.
  - **غلطة انصلحت:** «وبيضل عليك أجور» كانت تطلع دايماً بالدولار.
  - **سيرفر بلا v150:** الرفع بيرجع يجرّب بلا الأعمدة الجديدة (PGRST204)؛ حركة أجرتها دهب بتتوقف بقائمة المرفوض بدل ما توقف المزامنة.
- **مفتاح القاعدة:** ما في مفتاح جديد؛ تحسين على أداة «الورشة» وتحت مفتاحها `workshop` (انقال لد. محمد).
- **معاينة:** `test/screenshots/workshop_rates_preview_test.dart`.
- **منشور:** ويب 1.3.22+36 عالموقع (commit fd97816)، `main` بـ gold-shop-app = 8f8b5f5. أندرويد وويندوز بياخدوها لما يرجع GitHub Actions.
- **لسا:** لصق v150 بدار دهب (بإيد د. محمد).

## ٣٣. المالك بيأكّد «حسابات غير مؤكدة» — 1.3.21+35، 2026-12-17 (طلب د. محمد وموافقته عالمعاينة، تنفيذ كريستين)
- **الطلب:** حدا سجّل بإيميله وما قدر يكمّل تحقق جوجل أو رسالة التأكيد؛ المالك (عبد الرحمن أو أي مالك) بيقدر يأكّدلو حسابو من صفحة الموظفين بدل ما ينطر المطوّر. الدور بيختاره المالك: مدير / مبيعات / مشاهدة بس. **دور المالك للمطوّر بس** (من القاعدة أو لوحة المطوّر).
- **السيرفر v151** (`supabase/migrations/20261220000000_v151_owner_confirm_accounts.sql`، تجربة `supabase/tests/v151_owner_confirm_accounts.sql`، نسخة لصق `dardahab/v151_dardahab_paste.sql`). رقمه v151 لأن v150 لشغل الورشة (§32). بيحتاج v148 بس.
  - مفتاح `staff_confirm` «تأكيد حسابات الموظفين»: released، مفتوح على full، مسكّر على basic، وبينقلب لكل محل من القاعدة. المحلات الموجودة وقت أول لصق: 'on'.
  - `owner_unconfirmed_accounts(p_shop)`: حسابات إيميلها مو مؤكد ومسموحلها تنضم لهالمحل (مو المطوّر، مو بمحل تاني، مو صف مالك، مو مرفوضة، ما عندها طلب مفتوح لمحل تاني). بيرجع `user_id, email, created_at, member_id, member_role`.
  - `owner_confirm_account(p_shop, p_user, p_role, p_access_until)`: مالك بس + المفتاح مفتوح؛ الدور manager/sales/viewer وإلا 42501 (ومعو trigger `members_guard_limits` القديم)؛ بيحط `email_confirmed_at`، بيربط صف الموظف الموجود أو بيضيف صف جديد، وبيسكّر طلب الانضمام المفتوح. حد الموظفين (v148) بيرفض بـ `staff_limit_reached`.
- **التطبيق:** بطاقة «حسابات غير مؤكدة» بصفحة الموظفين للمالك تحت «طلبات الانضمام»، بتبين بس إذا المفتاح مفتوح (مو مفتوح افتراضياً، فسيرفر بلا v151 ما بيبين شي). زر «تأكيد» → نافذة فيها الإيميل، جملة «أكّد بس إذا بتعرف صاحب هالإيميل»، الصلاحية، ومدة الصلاحية.
- **القاعدة:** ما احتاجت تعديل؛ المفتاح بيطلع لحالو تحت «الأدوات».
- **منشور:** ويب 1.3.21+35 عالموقع (commit 164bec2)، `main` بـ gold-shop-app = f97fe54. أندرويد وويندوز بياخدوها لما يرجع GitHub Actions.
- **لسا:** لصق v151 بدار دهب (بإيد د. محمد).

## ٣٤. شاشة التلفزيون + أسعار الليرة من هيئة المعادن — 1.3.23+37، 2026-12-17 (طلب د. محمد وموافقته عالمعاينة، تنفيذ كريستين)
- **الشاشة** (`shops/dar_dahab/screen/` → `dardahab/tv/` مع كل نشر، §32/سكربت النشر): نفس الترتيب القديم (الشعار يمين، «سعر الذهب العالمي مباشر» بالنص، الساعة يسار)، بس الشعار صار عريض `logo_wide.png` (المونوغرام يمين والكتابة يسار، نفس الألوان)، وانشال `logo_dark.png`. الساعة صارت 12 ساعة (ص/م).
- **القرار:** بمحلات سوريا، سعر غرام الليرة لعيار 24 و21 و18 بياخدو السيرفر من ملف هيئة المعادن الثمينة الرسمي (`pma.gov.sy/open-data/prices.json`، واحتياط `prices/bulletin.json`؛ العملة currency_id 1 = الليرة الجديدة). الدولار وأسعار الغرام بالدولار بيضلوا من مصدرهن (الليرة اليوم/التلغرام). عيار 22 و14 (ما بتنشرهم الهيئة) والأسعار اليدوية بيضلوا دولار × سعر الصرف. يطبّق على دار دهب وكل تطبيقات سوريا الجاية.
- **السيرفر** (`fetch-prices`): بيحط `syp_buy`/`syp_sell` جوا نفس صف الذهب بـ `price_snapshots.gold` (ما في عمود جديد). نفس حماية القفزة 15% (بتتأكد بالجلبة الجاية)، وإذا الهيئة ما ردّت بيضل آخر سعر رسمي لحد 36 ساعة، وبعدها التطبيق بيرجع لدولار × صرف. حالة الهيئة بتنكتب بـ `price_fetch_log.note`: `pma:ok 16650` / `pma:offline (السبب)` / `pma:format_changed` / `pma:suspicious …` / `pma:off`. موقع الهيئة بطيء (4–11 ثانية) فمهلتو 25 ثانية.
- **المفتاح:** `pma_prices` «أسعار الليرة من الهيئة» (v152، sort 65، مفتوح لكل المحلات الموجودة أول مرة). مقفول = السيرفر ما بيقرأ الهيئة. ما في v152 = مفتوح. بالقاعدة 0.0.19 تحت «الأسعار والإعدادات».
- **التطبيق والشاشة:** بيعرضوا السعر الرسمي متل ما هو بلا «≈»، وإلا «≈ دولار × صرف». حسابات البيع والدفع ما تغيّرت (لسا دولار × صرف).
- **ملف v149** انغيّر اسمو لـ `20261217120000_v149_screen_prices.sql` لأنو كان بنفس توقيت v150.
- **تجربة:** على السيرفر التجريبي (gold-hub، `price_lab`) انقرأت الهيئة وانحفظ عيار 21 = 16,350 / 16,650 ل.س (2026-12-17). نسخة `fetch-prices` هناك صارت v6.
- **منشور:** ويب دار دهب 1.3.23+37 (موقع 4f4ccd1، `main` = e969873)، الشاشة عالرابط `dardahab/tv/`، القاعدة ويب 0.0.19+19 (gold-hub c307784، موقع 1b52fb1). أندرويد: يصير **إجباري** (min_build 37) لما يرجع GitHub Actions، حسب طلب د. محمد.
- **لسا (بإيد د. محمد أو Actions):** نشر `fetch-prices` الجديدة على سيرفر دار دهب + لصق v152. لحد هيك التطبيق والشاشة بيضلوا متل قبل (≈ دولار × صرف).

## ٣٥. شاشات القاعدة: الدوائر الأربع، آخر ظهور الموظفين، الترخيص والدفع — 2026-12-19 (طلب د. محمد وموافقته، تنفيذ كريستين)
- **الرئيسية:** الدوائر الأربع («محلات شغّالة»، «متصلين هلق»، «مستحق هالشهر»، «رسائل دعم ناطرة») صارت بتنكبس وبتفتح ورقة تفاصيل من تحت:
  - محلات شغّالة: كل محل بحالتو وخطتو وانتهاء ترخيصو، و«افتح».
  - متصلين هلق: كل محل وأجهزتو (الإيميل، المنصة، النسخة)، المتصل أخضر والباقي رمادي مع «آخر ظهور»، و«النشاط» بيفتح نشاط المحل.
  - مستحق هالشهر: الدفعات يلي موعدها قبل آخر الشهر والمتأخرة (بلا مبالغ)، و«سجّل دفعة».
  - رسائل دعم ناطرة: كل محل وآخر رسالة، و«ردّ» بيروح عالرسائل.
- **الموظفين (تبويب المحل):** بدل «آخر دخول» صار «آخر ظهور» بتاريخ وساعة 24 مع الدقايق + «قبل كذا» (من حضور الأجهزة، وإذا ما في جهاز من آخر دخول). النقطة: خضرا = متصل هلق، رمادية = مو متصل أو معطّل، حمرا = محظور.
- **الترخيص والدفع:** طريقة الدفع بس «دفعة وحدة» و«اشتراك سنوي» (قيمة `monthly` القديمة بتبيّن بتنبيه). خانات جديدة: المبلغ الكامل (أو سعر السنة)، المدفوع (مجموع الدفعات بنفس العملة؛ للسنوي بس دفعات السنة الحالية) مع آخر دفعة ووين دفع، الباقي (أخضر «خالص» أو ذهبي بالمبلغ). كرت جديد «صاحب المحل»: الاسم، الجوال، معلومات المحل. «سجّل دفعة» فيها خانة «وين دفع».
- **السيرفر:** migration `supabase/migrations/20261219090000_v010_license_details.sql` بـ gold-hub (أعمدة `billing.owner_name/owner_phone/shop_info` + `payments.paid_via`). **ما انطبق لسا**؛ قبل ما ينطبق، حفظ معلومات صاحب المحل بيقول «لازم ينطبق تحديث السيرفر v010 أول»، و«وين دفع» بينحفظ بالملاحظة.
- **الخطط (شرح لـ د. محمد):** تجربة = متل العادية بالضبط هلق، وما إلها انتهاء تلقائي (الانتهاء بيجي من تاريخ الترخيص بس). عادية = بيع وشرا وأسعار بالإيد وموظف واحد والأدوات مسكّرة. كاملة = كلشي مفتوح. «رجّع كلشي للخطة» = بيمحي أي مفتاح أداة غيّرتو إيدك لهالمحل (المعلّم «مخصّص») وبيرجعو حسب الخطة. القرار بشأن التجربة ناطر د. محمد.
- **قرار التجربة (د. محمد، 2026-12-19، ملغى القديم «تجربة = متل العادية»):** «تجربة» = كلشي مفتوح متل «كاملة» لمدة **7 أيام**، وبعدها بيتقفل الحفظ لحتى يدفع. القاعدة لما تختار «تجربة» بتسأل تأكيد وبتحط تاريخ انتهاء الترخيص اليوم + 7 (gold-hub 0e1b886). السيرفر: `v153_trial_full.sql` بـ gold-shop-app (فرع `claude/project-thread-zvezkl`) بيخلّي `plan_is_full` يشمل trial، والانتهاء من `license_ok`. **ما انطبق لسا**، وما بيأثر على دار ذهب (خطتها كاملة).
- **الكود:** gold-hub فرع `claude/project-thread-zvezkl` (commit 04c572f)، 62 اختبار ناجح. المعاينة بملفات المشروع `hub-build/screens-1-2-3/`. الخريطة `maps/platform` بتتجدّد بعد الدمج بـ `main`.
- **منشور (2026-12-19، بموافقة د. محمد «عملي كلشي مناسب»):** gold-hub PR 1 و2 اندمجوا (main df5259b)، رقم 0.0.20+20 بـ PR 3. v010 **انطبق** على سيرفر القاعدة (Supabase connector). ويب القاعدة 0.0.20 عالموقع (commit 8f45a84). أندرويد وويندوز بياخدوها لما يرجع GitHub Actions. v153 (التجربة) بـ gold-shop-app PR 13 **مو منطبق** على أي محل (ما بيلزم لدار ذهب لأن خطتها كاملة؛ بينطبق مع أول محل تجربة). الخرائط التلاتة تجدّدت.

## ٣٧. «حساب العرض» لدار دهب — 2026-12-19 (طلب د. محمد وموافقته عالخطة، تنفيذ كريستين)

- **الطلب:** إيميل وكلمة سر وهميين، لما حدا يفوت فيهن بيشوف بيانات وهمية بس، لعرض التطبيق عالزباين بلا ما تبين بيانات دار دهب الحقيقية، وما بيبين الحساب عند عبد الرحمن.
- **الدخول:** `demo@dardahab.demo` وكلمة السر `Demo@2026` (مكتوبين بكود التطبيق، مو سر: ما بيفتحوا غير بيانات وهمية).
- **كيف بيشتغل:** شاشة الدخول بتعرف الإيميل وكلمة السر المحجوزين **قبل** أي اتصال، وبتفتح نسخة البيانات الوهمية بالذاكرة (`FakeBackend`) بـ `ProviderScope` جديد (`lib/data/showcase.dart` + `ShowcaseHost` بـ `main.dart`). **ولا طلب للسيرفر** (اتأكدت بالمعاينة: صفر طلبات لـ Supabase وقت الدخول)، فما في حساب ولا موظف ولا سطر بسيرفر دار دهب، وعبد الرحمن ما بيشوفو. «تسجيل الخروج» بيرجع لشاشة الدخول الحقيقية، وكل شي انكتب بالعرض بينمحى (بالخروج أو بسكّر التطبيق).
- **قرارات د. محمد (2026-12-19):** ١) أسماء وهمية بالكامل (المالك «أبو أحمد»، الموظفين «رامي» و«هبة» بإيميلات `@demo.local`)، و«حول التطبيق» بيكتب «المالك: نسخة عرض». ٢) التواريخ بتمشي مع اليوم الحقيقي (البيانات بتنزاح لحوالي اليوم). ٣) بيفوت كـ«مالك» بلا لوحة المطوّر.
- **كمان بالعرض:** كل الأدوات مفتوحة (الكسر، الورشة، التفصيل، التصليح، تنبيه السعر) والنسخة «مدفوعة» (بلا شارة «مجانية · باقي»)، وبلا فيديو «شو الجديد». الأسعار عينة ثابتة (٢١: 103/105 $).
- **الحسبة:** ما انمسّت. نسخ الاختبار (`DEMO=true`) والاختبارات بيضلّوا عالبيانات الأصلية.
- **الكود:** gold-shop-app PR 15 و17 (فيهن كمان ~40 بيعة وشرا مقابلها آخر شهر للعرض)، اندمجوا بـ `main`، 358 اختبار ناجح.
- **منشور (2026-12-19، بطلب د. محمد «نشريه»):** ويب دار دهب عالموقع بنفس الرقم 1.3.23+37 (بلا إشعار تحديث، site 4aabe0d)، ومفحوص عالموقع الحي. الأندرويد والويندوز بياخدوه مع الإصدار الجاي.

### ٣٧-ب. نوافذ وشاشات الديمو (النسخة السعودية) — 2026-12-21 (طلب د. محمد، تنفيذ كريستين)
- **بالديمو بس** (`isShowcaseProvider`)؛ دار دهب ما تغيّر فيها شي، والحسبة ما انمست.
- **ملخص الشراء (ديسكتوب):** كرت الشهر والملخص صار بالعمود الجانبي، بنفس مكان ملخص البيع، والعمليات بالجهة التانية.
- **زر ✕ عالنوافذ الكبيرة بس (تعديل د. محمد 2026-12-22):** النماذج (بيع، شراء، وباقي النماذج). النوافذ الصغيرة (رسائل التأكيد، التقويم، اختيار الشهر والعيار، الحساب، رمز PIN، مدة الصلاحية، شام كاش) بلا ✕ لأن فيها إلغاء أو بتتسكّر بالكبس برا. ونموذج البيع والشراء بالديسكتوب صار يتسكّر بالكبس برا كمان (بالديمو بس).
- **تبويب «الإعدادات»:** كبسة عليه من جوا أي قسم من أقسامه بترجّع لقائمة الإعدادات.
- **المخزون:** زر «حفظ» لكل عيار، وبعد الحفظ «تم الحفظ ✓» ورسالة «تم حفظ رصيد عيار … ✓». الحفظ لما تطلع من الخانة بقي، وصار يطلّع نفس الرسالة.
- **الحالة:** gold-shop-app PR 29، مو منشور. د. محمد وافق 2026-12-22 (مع تعديل ✕ فوق). خريطة `maps/dar-dahab` بتتجدّد بعد الدمج.

### ٣٧-أ. «المسودات» بحساب العرض (الديمو السعودي) — 2026-12-22 (طلب د. محمد بلقطة شاشة، تنفيذ كريستين، ناطر موافقته عالمعاينة)

- **الطلب:** قسم مسودات: حفظ كمسودة، تعديل المسودة، تحويلها لفاتورة.
- **وين:** بحساب العرض بس (`isShowcaseProvider`). دار دهب الحقيقية ما تغيّر فيها شي، وما في جدول ولا تعديل عالسيرفر.
- **كيف:** زر «حفظ كمسودة» بنموذج البيع الجديد، وكرت «المسودات» فوق قائمة العمليات (تحويل إلى فاتورة، تعديل، حذف). المسودة ما بتدخل بالأرباح ولا التقارير ولا ديون العملاء لحتى تنحوّل. التاريخ والسعر يلي ما انكتبوا بالإيد بيتحدّثوا لليوم الحالي عند فتحها.
- **حفظ تلقائي (2026-12-22، طلب د. محمد):** إذا انسكرت نافذة بيع جديد أو مسودة بأي طريقة (✕، «إلغاء»، كبسة برا، فتح عملية تانية) بلا حفظ، وكان فيها شي انكتب، بتنحفظ مسودة لحالها. تعديل عملية محفوظة ما بيصير منو مسودة.
- **تصليح غلط قديم (2026-12-22، وافق د. محمد، بيشمل دار دهب):** عالجوال، «تعديل» على بيعة ونافذة «بيع جديد» مفتوحة كان بيخلّي خانات النافذة المفتوحة، والحفظ بيكتبها فوق البيعة. تصلّح بالبيع (PR 30، مو منشور). ونفس الغلط بالشراء تصلّح كمان بموافقته (PR 30، مو منشور).
- **حدود:** المسودات بالذاكرة، بتنمحى بتسجيل الخروج أو بسكّر التطبيق متل باقي بيانات العرض. إذا صار تطبيق سعودي حقيقي بدها جدول بالسيرفر. للبيع بس (مو الشراء ولا التبديل).
- **الكود:** gold-shop-app فرع `claude/project-thread-hkrv74` (`sale_drafts.dart`، `drafts_card.dart`، `sale_form.dart`)، اندمج بـ `main` (PR 30، 2026-12-22)، غير منشور.

## ٣٦. شاشة التلفزيون: تبديل العملات + لمعة الشعار — 2026-12-19 (طلب د. محمد بفيديو وموافقته عالمعاينة، تنفيذ كريستين)
- **تبديل العملات:** كبسة وحدة على جدول الأسعار بس (`#table`، مو أي مكان تاني) بتقلب الخانات: السطر الكبير صار بالليرة، والصغير تحتو «القديمة · الدولار»؛ كبسة تانية بترجّع الدولار فوق. الوضع محفوظ بالمتصفح (`localStorage` `tvSwap`) فبيضل بعد تحديث الصفحة. سطر «الدولار» ما بيتغيّر. الحاشية تحت بتتبدّل لـ «الغرام بالليرة السورية، وتحته بالدولار».
- **بالوضع المقلوب:** الرقم الكبير بالليرة الجديدة (أو القديمة إذا `lira_mode` = قديمة)، والقديمة (إذا الوضع «الاتنين») نزلت للسطر الصغير لأنو الاتنين سوا أعرض من الخانة. «ل.س» بحجم نص الرقم وبلون باهت (طلبو: «شكلو مو حلو» كبير). «≈» بتضل إذا السعر محسوب من الدولار.
- **اللمعة:** خط ضو مايل بيمرق على حروف الشعار و«دار دهب» بس، مرة كل 6 ثواني (CSS `mask` = شفافية `logo_wide.png` نفسها، فالفراغ حوالين الحروف ما بيلمع). ما بتشتغل من `file://` (قيود CORS عالـmask)، بتشتغل عالموقع.
- **الحسبة:** ما انمست. **الكود:** gold-shop-app فرع `claude/project-thread-djv5fg` (PR 14)، ملف `shops/dar_dahab/screen/index.html` بس. **منشور:** `dardahab/tv/` (موقع 3e9b172) بموافقته. لازم PR 14 يندمج بـ `main` قبل إصدار دار دهب الجاي، وإلا سكربت النشر بيرجّع النسخة القديمة.
- **تعديل (2026-12-19 16:36 دمشق، طلب د. محمد بصور من التلفزيون، منشور بموافقته، موقع db9921c):** بالوضع السوري انشال الدولار من تحت كل الأرقام (بقيت بس «القديمة» إذا الوضع «الاتنين») وانشال سطر «الدولار» الأخير؛ الوضع الدولاري متل ما هو. آخر وضع بينحفظ بالمتصفح وبكوكي 10 سنين، لأنو كان يرجع للدولار لحالو. مبني فوق ثيمات الشاشة (gold-shop-app PR 16).
- **سؤال مفتوح:** الثواني 29–55 من فيديو الطلب ما انفهمت؛ انسأل إذا كان في طلب تالت.

## ٣٧-ج. حساب العرض: الريال وطرق الدفع السعودية — 2026-12-22 (طلب د. محمد، تنفيذ كريستين، وبموافقته عالمعاينة)
- **بحساب العرض بس:** الريال بدل `$` مع خيار «العملة» بالإعدادات؛ طرق الدفع كاش، مدى، فيزا، ماستركارد، وأخرى (أمريكان إكسبريس، تمارا، تابي)؛ عملات الدفع ريال سعودي ودولار أمريكي ويورو أوروبي بلا ليرة؛ «المتبقي على العميل» = المبلغ الإجمالي ناقص المستلم، تلقائي.
- **دار دهب والحسبة:** ما انمسّوا (التخزين والحساب بالدولار، والتحويل عند الكتابة والعرض).
- **الكود:** gold-shop-app فرع `claude/project-thread-8n08nj`، اندمج بـ `main` (PR 32)، لسا مو منشور.

## ٣٧-د. حساب العرض: نصوص فصحى سعودية — 2026-12-22 (طلب د. محمد، تنفيذ كريستين، وبموافقته)
- **بحساب العرض بس:** كل النصوص فصحى، «زبون» ← «عميل»، مصطلحات سوق الذهب السعودي، أسامي الأشهر الميلادية المستعملة بالسعودية، «سنتي» ← «مليغرام».
- **انشال من الديمو بس:** جملة دخول الموظف بنفس الإيميل، «الدعم الفني» مع العين، «تحديث التطبيق»، «مصدر الأسعار» (التحديث التلقائي بيضل)، و«دفعات الليرة» صارت «دفعات الريال».
- **اسم المحل بالديمو:** بيضل «دار دهب» (قرار د. محمد).
- **قاعدة للكود:** أي نص جديد بيبين بالديمو بينكتب `tx('نص المحل', 'النص الفصيح')` من `packages/gold_core/lib/src/terms.dart`، وممنوع جوّا `const`. دار دهب ما تغيّر عليها ولا كلمة.
- **الكود:** gold-shop-app، PR 31 اندمج بـ `main` (717b3f8)، **لسا مو منشور**.

## ٤٠. الليرة الجديدة فقط + نص شاشة الأسعار — 2026-12-21 (طلب د. محمد، تنفيذ كريستين، وافق، ونُشر بـ 1.3.27 — §41)
- **قرار:** ما في ليرة قديمة بعد اليوم. انشالت خانة «عرض الليرة» (جديدة / قديمة / الاثنتين) من دار دهب ومن الديمو، وكل المبالغ السورية بتنعرض بالليرة الجديدة بس: الأسعار، نافذة البيع، بطاقات البيع، الفواتير والتصدير، وشاشة التلفزيون. **هاد بيلغي** وضع «القديمة» و«الاثنتين» يلي بالقسم ٣٦ وبأي مكان تاني.
- **الحسبة والمحفوظ:** ما انمسوا. المبالغ محفوظة بالليرة الجديدة من الأول، والقديمة كانت عرض بس (×100). القيمة القديمة المخزّنة بـ `lira_mode` بتنتجاهل، وأول حفظ للإعدادات بيكتب `new`.
- **«عملة الواجهة»:** كانت موجودة من 1.3.26 (9 عملات، عرض فقط)، وضلّت متل ما هي.
- **نص الشاشة:** العنوان «ثيم شاشة الأسعار (داخل المتجر)»، وتحته «سوف يتم تعديل الشاشة تلقائياً في غضون دقيقة واحدة».
- **الكود:** gold-shop-app فرع `claude/project-thread-qktche`: `lib/data/models/settings.dart`، `prices_page.dart`، `shops/dar_dahab/screen/index.html`، وفحص `test/data/new_lira_only_test.dart`.

**تحديث §40 (2026-12-22):** د. محمد وافق. شاشة التلفزيون انتشرت على `dardahab/tv/` (الليرة الجديدة بس + جدول الأسعار بيعبّي المربع، العمود صار 760). تعديل التطبيق اندمج بـ `main` (gold-shop-app PR 28) و**لسا ما صدر**: بينزل مع إصدار دار دهب الجاي.

**فحص الأمان وتصليح دفعات الدين (2026-12-22):** د. محمد قرر: **أي تعديل أو إضافة أو إزالة بدها موافقته أولاً، مع شرح شو هي وشو بتعمل.** وبموافقته: سيرفر دار دهب انفحص قراءة بس، وبعدين انصلّح عطل دفعات الدين (`private.stamp()` كانت بتكتب `created_at` بجدول ما فيه هالخانة) بـ v155 وانطبّق على سيرفرو (gold-shop-app PR 34). باقي بنود تقرير الفحص ناطرة قراره بند بند.

**نصوص الديمو الفصحى (2026-12-22):** د. محمد وافق عليها وقرر اسم المحل بالديمو يضل «دار دهب»؛ اندمجت بـ `main` بلا نشر (§37-د).

## ٣٧-هـ. حساب العرض: قسم «المعروضات» واختيار القطعة بالبيع — 2026-12-22 (طلب د. محمد وموافقته عالمعاينة، تنفيذ كريستين)

- **«المعروضات»** (الإعدادات ← أدوات المحل، بالديمو بس): بطاقة لكل قطعة (صورة أو رسم، اسم، عيار، وزن، سعر حالي، رقم) مع بحث وأصناف وإضافة وتعديل وحذف. السعر = الوزن × (سعر الغرام + المصنعية)، ما بينخزن.
- **نافذة البيع:** زر + أو اقتراحات أثناء الكتابة؛ اختيار القطعة بيعبّي العيار والوزن والاسم والمبلغ الإجمالي والمدفوع، وكلها قابلة للتعديل. القطعة المباعة بتختفي، وبترجع إذا انحذف البيع أو انرجع. المسودة بتحفظ القطعة المختارة.
- **حدود:** القطع بالذاكرة فقط وبتنمسح بالخروج من الديمو؛ المحلات الحقيقية ما إلها القسم (بدو جدول سيرفر وتخزين صور، ما انعمل). الرسومات مؤقتة لحد صور القطع.
- **الكود:** gold-shop-app `lib/features/pieces/`، اندمج بـ `main` (PR 33) بلا نشر ولا رفع رقم نسخة. انضافت حزمة `image_picker`.

## ٤١. إصدار 1.3.27+41 — 2026-12-22 (طلب د. محمد، تنفيذ كريستين)

- **تحديث صغير اختياري** (`required=false`، `min_build` العام بقي 14). أندرويد وويندوز وويب انتشرت؛ الروابط انفحصت. الآيفون ما انبنى (بقي 1.3.12).
- **لدار دهب:** الليرة الجديدة فقط (§40)، تصليح «تعديل» والنموذج مفتوح بالبيع والشراء، المزامنة بتقرأ كل السجلات فوق الـ1000، وتصليح تسديد الديون (v155 كان مطبّق عالسيرفر).
- **للديمو:** الفصحى، الريال وطرق الدفع، المسودات، «المعروضات»، وتعديلات النوافذ (§37).
- **ملاحظة بناء:** مكتبة `image_picker` بتوقّع فحص lint على JDK 17 (`List.removeLast`)، فصار بناء الأندرويد بـ `release.yml` على JDK 21 (gold-shop-app PR 36 للنسخة، PR 38 للتصليح).

---

## ٤٢. خدمة إيميل مجانية بدل مرسل Supabase (2 بالساعة) — بحث 2026-12-19 (كريستين، بطلب د. محمد، **بحث بس، بلا تنفيذ**)

- **الوضع هلّق (من توثيق Supabase):** المرسل المدمج بـ Supabase محدود بـ **2 إيميل بالساعة** بكل الخطط. أول ما ينحط SMTP خاص من لوحة Supabase، الحد بيصير **30 بالساعة** (وبينزاد من إعدادات Rate Limits).
- **نقطة أساسية:** معظم الخدمات (Brevo، Resend، SES، Postmark…) بدها **دومين خاص** متحقق منه (سجلات DNS). Brevo ما عاد بيقبل مرسل `@gmail.com` (قواعد Google وYahoo للمرسلين)، وبيبدّل المرسل لدومينه. دار دهب **ما عندها دومين** (الموقع على github.io والإيميل Gmail).
- **المقارنة (مجاني):**
  - **Gmail SMTP** (`smtp.gmail.com`، إيميل المحل + App Password): ~500 بالـ24 ساعة، **بلا دومين**، الإيميل بيوصل من إيميل المحل نفسه. بدو تفعيل التحقق بخطوتين على حساب المحل. ضعفو: إذا انتجاوز الحد بينوقف الإرسال لحد 24 ساعة، ومربوط بحساب Google تبع المحل.
  - **Brevo:** 300 باليوم مجاناً للأبد (SMTP)، بدو دومين.
  - **Resend:** 3,000 بالشهر و100 باليوم، API + SMTP، بدو دومين (حتى 3 دومينات حسب توثيقهم الحالي).
  - **AWS SES / Postmark / SendGrid:** مو مجانية فعلياً للاستعمال الدائم أو بدها بطاقة ودومين. مستبعدة هلّق.
- **التوصية:** **Gmail SMTP على إيميل المحل** إذا ما عندو دومين؛ وإذا عندو دومين (~10$ بالسنة) فـ Brevo (أعلى حد مجاني) أو Resend (أسهل ربط). على حساب المحل مو حسابات د. محمد (القاعدة 11).
- **قرار د. محمد (2026-12-24، بيلغي رده يوم 2026-12-19 «منربط خدمة خاصة»):** ما منربط شي هلّق على دار دهب؛ ربط خدمة الإيميل **خطوة ثابتة بتجهيز كل زبون جديد، بدءاً من أول زبون** (§23).
- **الخطوات:** صاحب المحل بيفعّل التحقق بخطوتين وبيعمل App Password على إيميل المحل؛ بينحط **بالإيد** بلوحة Supabase (Authentication → SMTP Settings، `smtp.gmail.com` منفذ 465)، **مو بالشات**؛ بعدين منجرّب إيميل تأكيد.
- **ما تأكدت:** إذا Brevo أو Resend بيقبلوا تسجيل من سوريا.
- **مصادر:** supabase.com/docs/guides/auth/auth-smtp، brevo.com/free-smtp-server، resend.com/docs/knowledge-base/account-quotas-and-limits، support.google.com/mail/answer/22839.

## ٤٣. منع الجهاز المحظور من القراءة والكتابة (v156) — 2026-12-24 (موافقة د. محمد، تنفيذ كريستين)
- **المشكلة:** حظر الجهاز (v142) كان بـ `is_member()` بس، وسياسات القراءة والكتابة بتفحص `has_role()`، فالجهاز المحظور كان يضل يقرا ويكتب.
- **الحل:** نفس الفحص صار جوا `has_role()` (`supabase/migrations/20261225000000_v156_blocked_device.sql`). سيرفر بس، بلا تحديث للتطبيق.
- **التجربة:** Postgres محلي (مو مشروع Supabase): اختبار `v156_blocked_device.sql` وكل الاختبارات القديمة ناجحة، وقراءة 1000 سطر من 20 ألف بنفس السرعة.
- **الحالة:** PR 40 بـ gold-shop-app مندمج، وانطبّق على سيرفر دار ذهب 2026-12-24 بموافقته (دالة مؤقتة وانمسحت؛ كان في 0 أجهزة محظورة وقتها). كمان انصلّح اختبار الديمو السعودي يلي كان يفشل قبل الساعة 08:00 UTC.
- **سلوك:** العمليات يلي بتنعمل عالجهاز وهو محظور بتنركن «مرفوضة» وما بتنبعت لحالها بعد فك الحظر.
- **حدود:** الحظر على رقم الجهاز المسجّل؛ تطبيق معدّل بالإيد بيقدر يسجّل رقم جديد. الضمان الكامل هو إيقاف الحساب.

## ٤٤. النسخة اليومية المشفّرة على الجهاز — 2026-12-24 (موافقة د. محمد، تنفيذ كريستين)
- **شو:** نسخة مشفّرة من بيانات المحل بتنحفظ على جهاز المالك/المدير (ملفات التطبيق، أو IndexedDB بالمتصفح)، وحدة باليوم وآخر 7. القديمة ما بتنمسح إلا بعد ما تنكتب الجديدة وتنقرا.
- **التشغيل:** كل جهاز لحاله، بعد ما تنحط كلمة سر استرجاع (الكرت بـ «مساحة السيرفر»). ما بتنكتب من حساب المطوّر والكرت ما بيبين إلو. «احفظ النسخة» بيطلّعها كملف، و«افحص النسخة» بيتأكد إنها بتنفتح.
- **مين بيفتح:** كلمة سر صاحب المحل، ومفتاح المطوّر بعد تركيبه. المفتاح: كبسة «مفتاح فتح النسخ» بلوحة المطوّر، الملف الخاص بيضل عند د. محمد، والسطر العام بس بينحط بـ `developerBackupKey` (`lib/data/backup/backup_crypto.dart`). **لسا فاضي** لأنو الكبسة ما بتوصل إلا بإصدار.
- **استرجاع النسخة (2026-12-25، gold-shop-app #57، اندمج بموافقته ولسا ما انتشر):** كرت واحد «النسخة الاحتياطية» بدل الكرتين (اليومية التلقائية + «حفظ النسخة» ملف واحد فيه PDF وExcel وWord وملف الاسترجاع + «استرجاع نسخة»)، و`restore_shop` (v171 على main، وv165 على فرع السعودية) بيكتب بس بمحل فاضي على سيرفر جديد. انجرّب محلياً من النسخة لسيرفر جديد ونجح.
- **لسا مو معمول:** مشاركة الإعداد بين الأجهزة و«آخر جهاز».
- **ملاحظة للدمج:** لما يندمج فرع السعودية، v171 بيتطبّق بعد v165 وبيحل محلو؛ منحتفظ بكرت السعودية.
- **الحالة:** PR 37 بـ gold-shop-app مندمج 2026-12-24، بلا رفع رقم نسخة.
- **تنبيه:** أي دمج بيغيّر `pubspec.yaml` بيشغّل Release iOS لحالو (سجل iOS واقف على build 26)، فلازم ينلغى التشغيل أو يتصلّح الشرط. انلغى هالمرة.
- **مزامنة أكتر من 1000 سطر:** `lib/data/supabase/paging.dart` (PR 35)، نشرت مع 1.3.27.

## تحكّم القفل والأجهزة — متطلبات د. محمد (2026-12-24، مبني ومدموج، مو مشغّل عند أي محل)
- القفل لازم يكون قوي: على اسم الحساب وعلى الجهاز سوا، وما ينفك بمسح بيانات المتصفح أو بمتصفح أو جهاز تاني. ومنضيف حد لعدد الأجهزة.
- قفل «الصانع» (موظف المحل، مو ورشة): بإيد المطوّر، وبإيد المالك على صنّاعه.
- التطبيق المنزّل: 10 أيام بلا نت = شاشة قفل لحتى يتصل (هيك بالكود: `LicenseGate`).
- **تعارض (انحل تحت):** §19 بيقول القديم بيضل مفتوح للقراءة، بس شاشة قفل الترخيص بالكود بتغطي التطبيق كله.
- الموجود بالكود (main، 2026-12-24): إيقاف/إلغاء محل، حظر موظف، حظر جهاز، حد موظفين. ما في: حد أجهزة، ولا أفرع. معرّف الجهاز بالويب مخزّن بالمتصفح.
- الأفرع: بخيط لحالها.
- **موافقة د. محمد (2026-12-24):** الجهاز الجديد بدو موافقة (المطوّر أو المالك)، حد أجهزة لكل محل وموظف، قفل الحساب بيسكّر كل الأجهزة، وربط حظر أندرويد المنزّل بمعرّف الجهاز. شاشة الـ10 أيام فيها زر «افتح للقراءة فقط» (هاد بيحل التعارض مع §19).
- **نطاق الحماية (د. محمد، 2026-12-24):** بالقالب الأساسي لكل المحلات (دار ذهب، سوريا، السعودية، وأي محل جديد)، مو بس الديمو. اقتراح للتطبيق: أجهزة دار ذهب الحالية تنقبل تلقائياً وبلا حد لحتى تتقرر الأعداد.
- أعداد الأجهزة لسا ما تقررت (حسب الباقة، بيحددها بعدين).
- **الحالة (2026-12-24): السيرفر والتطبيق جاهزين بـ gold-shop-app PR 41 (مدموج 2026-12-24 بموافقته، وما انطبق على أي سيرفر حقيقي).** الملف `v157_device_approval.sql`:
  - مفتاح لكل محل بجدول `shop_device_rules`، **مطفي افتراضياً**. الموافقات بجدول `device_approvals`. الفحص جوا `is_member()` و`has_role()`.
  - وقت التشغيل بتنقبل أجهزة آخر 30 يوم. نسخ أقدم من 1.3.13 بتنقفل، فلازم نشوف `without_device` بـ `admin_shop_devices` قبل.
  - أول جهاز للمالك بمحل جديد بينقبل لحالو (وإلا ما بيبلّش المحل). الباقي كلو بموافقة.
  - دوال المالك: `owner_devices`، `owner_decide_device`، `owner_lock_member`. دوال المطوّر: `admin_shop_devices`، `admin_decide_device`، `admin_set_device_rules`.
  - قفل المالك بعمود `members.locked_by_owner`. حظر أندرويد بيضل بعد إعادة التنصيب بـ `client_devices.hardware_id`.
  - ملاحظة: الويب ما إلو معرّف ثابت، فالحماية فيه بالموافقة مو بالحظر.
  - **أزرار القاعدة (gold-hub PR 10، مدموج 2026-12-24 بموافقته، مو منشور):** شاشة «الأجهزة» بـ «أدوات متقدمة» (بدل «حظر الأجهزة»). لكل محل: مفتاح «الحماية»، حدود (أجهزة المحل / المالك / الموظف، رقم أو بلا حد)، موافقة / رفض / حظر / فك الحظر، وبلا شرح عالشاشة. سيرفر أقدم من v157 بيضل عنده الحظر القديم. الملف `lib/src/shop_devices.dart`، والاستدعاءات `ShopProtection` بـ `shop_link.dart`.
  - **قرار د. محمد (2026-12-24):** أعداد الأجهزة بيغيرها هو من القاعدة متل ما بدو. الحد بس يصغر ما بيشيل الأجهزة المقبولة من قبل، بيمنع قبول جديد، والزيادة بينحظرو باليد.
  - **تجربة أندرويد (2026-12-24): نجحت** على جوال د. محمد (موافقة وحظر) وعلى أندرويد وهمي (حذف التطبيق وتنصيبه: ضل محظور)، على سيرفر تجربة منفصل `device-test` بـ Supabase القاعدة (بيانات وهمية، بينحذف بموافقته).
  - انصلح بعد التجربة (gold-shop-app PR 50 و52، مدموجين): الدخول من جهاز ناطر أو محظور كان يطلّع «حسابك موقوف»، وأول دخول كان يسجّل الجهاز مرتين. الاتنين بيوصلوا مع أول إصدار بعد 1.3.28.
  - باقي: إصدار فيه التصليحين، وبعده تطبيق v157 على دار ذهب والتشغيل، بموافقة د. محمد.

---

## ٤٥. نظام الأفرع والمالك (مسودة السعودية) — 2026-12-24 (طلب د. محمد، **مبني بالديمو ومدموج (PR 44)، مو منشور**)

### المطلوب (كلام د. محمد)
- كل فرع إلو حساباتو ومخزونو. المالك بيشوف المجموع وكل شي، وبيشوف شو بيشوف «مشاهدة التقارير».
- نقل بضاعة بين فرع وفرع (كمية/عدد قطع).
- «الصانع» = موظف المحل نفسه بحسابه (مو ورشة). العدد محدود، والمالك ود. محمد بيقدرو يقفلوه.
- كلشي مربوط بـ«قاعدة البيانات» وإلو فيها صلاحية فوق الكل.
- لمسودة السعودية (الديمو). سوريا ودار دهب ما بينمسّو، والحسبة ما بتتغير.

### اقتراح كريستين (بانتظار الموافقة)
- الموظف على فرع واحد؛ المالك (ومشاهد التقارير إذا انعطى) على كل الأفرع مع فلتر.
- النقل نوعين: قطع من «المعروضات»، أو وزن بالغرام لكل عيار (مخزون الكود اليوم غرامات حسب العيار، مو عدد قطع). البضاعة ما بتنضاف للفرع المستلم قبل «تأكيد الاستلام». النقل مو بيعة وما بيدخل بالربح.
- حدود الأفرع/الموظفين/الأجهزة من «القاعدة».
- المراحل (§٢٣): ديمو ومعاينة، بعدين السيرفر، بعدين الإصدار.
- المعاينة: ملفات المشروع `branches/preview-1.png`.

### قرارات د. محمد على الفكرة (2026-12-24 ظهراً، بتغلب اقتراح كريستين فوق)
- المخزون خيار: بالغرام، أو بعدد القطع، أو التنين سوا.
- النقل: المالك، ومدير الفرع بس إذا المالك أعطاه هالصلاحية (بتنشال وبتنعطى).
- **الزباين مقسمين حسب الفرع** (ملغى اقتراح «مشتركين»): كل موظف بيشوف زباين فرعه، والمالك بيشوف الكل مقسمين.
- «مشاهدة التقارير»: المالك بيختار شو بيشوف.
- كل تطبيق/جهاز مبيّن بالإعدادات إنو تابع لأي فرع، والتحكم بهالإعدادات من «قاعدة البيانات».
- **معاينة `branches/preview-1.png` مرفوضة:** رسم مو من التطبيق. أي معاينة لازم تكون على تصميم دار ذهب/الديمو الفعلي، بلا شكل جديد.
- فحص الكود: مخزون المحل غرامات حسب العيار بس (`stock_page.dart`)؛ القطع موجودة بس بالديمو («المعروضات»)، مو كمخزون فرع.

### ملاحظات د. محمد على معاينة الأفرع (2026-12-24، بعد الظهر)
- التطبيق احترافي، رايق، راقي وعصري: **بلا شروحات على الشاشة وبلا كبسات أو خانات زيادة**.
- اسم الفرع سطر صغير جنب «المالك» (متل «المالك - فرع العليا»)، مو خانة بأدوات المحل.
- البحث أيقونة مكبرة صغيرة بدل خانة البحث العريضة (العملاء والمخزون).
- النقل: المرسل بيشوف «إرسال» بس، والمستلم بيشوف «تأكيد الاستلام» بس. المالك بيحدد أي مدير بيرسل وأي مدير بيأكد.
- المعاينة المعدّلة: ملفات المشروع `branches/preview-3.png` (بانتظار رأيه، بلا بناء).

### معاينة ٤ (2026-12-24)
- د. محمد وافق على: المخزون، النقل، «بانتظار الاستلام»، الموظفين وصلاحية الاستلام، الإعدادات.
- التعديل المطلوب: مكبرة العملاء أصغر وأحدث؛ المالك جنبه أسماء أفرعه بخط صغير بلا أقواس؛ الموظف/المدير دوره وفرعه. المعاينة `branches/preview-4.png` (بانتظار رأيه، بلا بناء).

### التنفيذ بالديمو (2026-12-24، بموافقة د. محمد «بلشي فيهم»)
- انبنى بحساب العرض بس: gold-shop-app PR 44 (`lib/data/fake/fake_branches.dart`، `lib/features/branches/`). بلا إطار حول سطر الأفرع (قراره).
- **«لوحة المالك» (2026-12-25، بموافقة د. محمد عالمعاينة والدمج):** gold-shop-app PR 62 مدموج بـ`claude/saudi-base`، مو منشور. الإعدادات ← أدوات المحل، للمالك بس: كل الأفرع سوا أو فرع واحد بالشهر (صافي الربح، المبيعات، عدد العمليات)، ترتيب الأفرع والموظفين، ومخزون كل فرع. نفس أرقام التقارير، والحسبة ما انلمست. بيانات عرض لحد ما تنبني الأفرع عالسيرفر، ووقتها بينضاف قفل الباقة (`owner_panel`). الكود: `lib/features/branches/owner_panel.dart`.
- لسا مو مقسم حسب الفرع: المصاريف، إغلاق الصندوق (إلا المبيعات)، الكسر، الورشة، التفصيل والتصليح. التحكم من «القاعدة» بعدد الأفرع مع مرحلة السيرفر.
- مرحلة السيرفر: أي صلاحية فرع تنبني فوق آخر نسخة من `private.is_member()` و`private.has_role()` (v157/v158)، ورقم الترقية بعد v158.

## ٤٦. سجل التغييرات (v158) — 2026-12-24 (موافقة د. محمد، تنفيذ كريستين)
- **وين:** السجل (`activity_log`) على سيرفر المحل، والتطبيق بس بيقراه.
- **صار ينكتب كمان:** دفعات البيع (إعادة الحفظ بلا تغيير ما بتنكتب)، إغلاق الصندوق، الإعدادات، مخزون البداية.
- **المسح:** «تنظيف» و«تصفير» عند المالك ما بيلمسوا السجل؛ استدعاء المطوّر بيمحيه.
- **قرار:** تحكّم المطوّر من القاعدة **مسح بس، بلا تعديل**. (شوفي تحت: انبنت بنفس اليوم.)
- **الحالة:** PR 43 مندمج، وv158 انطبّق لحاله على دار ذهب 2026-12-24 (دالة مؤقتة وانمسحت). تعديل الأجهزة (v157) **ما انطبّق** هناك.
- **لحد الإصدار الجاي:** التطبيق المنشور بيعرض البنود الجديدة بأسمائها التقنية، ونص «تنظيف» القديم بيقول إنه بيمحي سجل النشاط.
- **شاشة «امسح بس» (2026-12-24):** بالقاعدة من «النشاط» ← «سجل النشاط» (مسح سطر، الأقدم من 6 أشهر، الكل). مندمجة (hub PR 11 وshop-app PR 45) بموافقته، ودوال v159 انطبّقت على دار ذهب. **لسا ما صدر إصدار للقاعدة.**
- **قرار (2026-12-24):** كل نصوص البرامج بالفصحى، والعامية بس بالتواصل معه. شاشة السجل ونافذة التنظيف تفصّحوا، والباقي بخيط لحاله.
- **حدود:** صاحب مشروع Supabase (صاحب المحل) بيقدر يمحي من لوحة السيرفر نفسها.

## ٤٧. كل نصوص البرامج بالفصحى — 2026-12-24 (طلب د. محمد، تنفيذ كريستين)
- **القرار:** كل النصوص الظاهرة بكل البرامج بالفصحى، والعامية بس بالحكي معه.
- **المنفّذ (اندمج 2026-12-24 بموافقته، وما انعمل إصدار للتطبيقات):** gold-shop-app PR 46 وgold-hub PR 12. نصوص فقط، ما تغيرت حسبة ولا شكل (بس لفّ سطر بترويسة بطاقات القاعدة). دار دهب بتضل على كلماتها (غرام، زبون)، وصيغة السعودية `tx` متل ما هي. الاختبارات ناجحة بالاثنين. gold-market كان فصيح من قبل.
- سطر كشف حساب الزبون صار «لا توجد عليك مستحقات، شكراً ✦» (بطلبه).
- **باقي بموافقته:** رسائل الأخطاء يلي جاية من دوال السيرفر.

## ٤٨. تطبيق الناس: «ريلز» وتخزين الفيديو — 2026-12-24 (قرارات د. محمد، تنفيذ كريستين، **واجهة تجربة، مدموجة بـ main بموافقته، مو منشورة**)
- خانة «ريلز» بالشريط التحتاني (الاسم النهائي، بدل «شورتس»/«لمحات»): قطع المتاجر بملء الشاشة والسحب للأعلى. زر إعجاب (يد) بعدّاد، وحفظ بالمفضلة لحاله، و«اسأل المتجر»، ومشاركة، وصوت، وحجز. **بلا تعليقات** (لبعدين).
- الخانات: الرئيسية، المتاجر، ريلز، المفضلة، حسابي. «حجوزاتي» و«رسائلي» جوا «حسابي».
- شروط آبل (1.2) وغوغل للمحتوى: إبلاغ، حظر المتجر، موافقة على الشروط قبل أول رسالة (مبنية بالتجربة). باقي مع السيرفر: فلترة الفيديو، وصول البلاغات للقاعدة وإيقاف المخالف، سياسة الخصوصية.
- المتجر بيرفع (صورة أو فيديو)، ود. محمد بيتحكم من القاعدة.
- التخزين (معتمد، لسا ما انعمل): Cloudflare R2 واحد (مجاني 10GB، وبعدها 0.0185$/GB بالشهر حسب صفحتهم الرسمية بتاريخه)، وباقي البيانات Supabase. الصور بلا حد، الفيديو 30 ثانية وبينضغط بالجوال، حد 200 فيديو لكل متجر ويتغير من القاعدة. **بلا أي كلفة تخزين سنوية على زبون الدفعة الواحدة**، وما في اشتراكات شهرية لحتى يصير دخل ثابت.
- الكود: gold-market `main` (اندمج 2026-12-24).

---

## ٤٩. رمز التحقق الثاني لحساب المطوّر (v161 / v011) — 2026-12-24 (موافقة د. محمد، تنفيذ كريستين)
- **شو هو:** بعد كلمة السر بينطلب رمز 6 أرقام من تطبيق مصادقة (TOTP). كلمة السر لحالها ما بتعطي صلاحيات المطوّر.
- **السيرفر هو يلي بيمنع، مو الشاشة:** `private.second_code_ok()` (جلسة `aal2`، أو الحساب ما عليه رمز مفعّل)، ومربوطة بـ `private.is_developer()` على سيرفر المحل (v161) وبـ `is_developer()` و`is_admin()` على سيرفر القاعدة (v011).
- **الحالة:** gold-shop-app PR 48 وgold-hub PR 13 مدموجين. v161 انطبّق على دار ذهب وv011 على سيرفر القاعدة بموافقته 2026-12-24، وانفحصوا: حساب المطوّر لسا شغّال وما في رمز مفعّل. **نايم لحتى يفعّلو هو.** الشاشات **منشورة** 2026-12-24 (اختياري): دار ذهب 1.3.28+42 والقاعدة 0.0.24+24، أندرويد وويندوز وويب (آيفون ضل 1.3.12). v157 (موافقة الأجهزة) ضل مو مطبّق على دار ذهب، والتطبيق بيمشي بلاه (انفحص بالكود).
- **توقيع APK القاعدة:** ريبو القاعدة بلا سر توقيع، فـAPK الأكشنز بينوقّع من جديد بالكلاود (`apksigner` + المفتاح المشتق من `ANDROID_KEY_SEED_HUB`، بصمة `29:64:36:80`)، بلا بناء جديد. بعدها `tool/publish_site.sh full`.
- **الترتيب الإلزامي:** إصدار التطبيقين أولاً، بعدين التفعيل. النسخ القديمة ما بتعرف تطلب الرمز، فبتبيّن للمطوّر «بانتظار الموافقة».
- **القاعدة:** `lib/src/mfa.dart` و`mfa_screens.dart`. الرمز بينطلب بالدخول، وبعد القفل التلقائي بكلمة السر، وعند الاتصال بمحل عليه رمز. البصمة والـPIN ما بيطلبوه إذا الجلسة عابرة من قبل. الإدارة: الإعدادات ← «رمز التحقق» (للقاعدة)، وصفحة المحل ← «رمز التحقق» (لسيرفر المحل). كل سيرفر إلو تفعيل لحالو.
- **جهازين:** كل جهاز رمز مستقل (إضافة وإزالة). لازم جهازين، لأنو ضياع الجهاز الوحيد بيقفل الحساب.
- **تطبيق المحل:** حالة `AuthStatus.needsCode`، وشاشة الدخول بتطلب الرمز. جاهز لأي حساب عليه رمز، والموظفين والمالك ما بيتأثروا.
- **لبعدين:** خيار للمالك بس (مو للموظفين ولا للزباين)، إذا وافق د. محمد.

## ٥٠. باقي بنود فحص الأمان والعمليات المالية (v166 / v167 / v168 / v014) — 2026-12-25 (موافقة د. محمد على الـ12 بند سوا، تنفيذ كريستين)
- **الحالة:** مدموج بـ`main` (shop-app PR 54، hub PR 16). v166–v168 **مطبّقين على دار ذهب** 2026-12-25 (نفس عدد الصفوف ومحتواها، ونفس يلي بيشوفو المالك). v014 (دعم قراءة فقط) **مطبّق على سيرفر القاعدة** 2026-12-25 (نفّذو د. محمد من SQL Editor مع v015، وانفحصت الصلاحيات). التطبيقات **مو منشورة**.
- **تحديث 2026-12-25 (مساءً):** v014 انطبّق على سيرفر القاعدة (د. محمد من SQL Editor). v169 (تخفيف المزامنة §52) انطبّق على دار ذهب وانفحص. **انتشر دار ذهب 1.3.29+43 اختياري** (أندرويد، ويندوز، ويب؛ آيفون ضل 1.3.12) وفيه بنود الأمان والمزامنة واسترجاع النسخة. v170 وv171 مو مطبّقين على دار ذهب (v157 انطبّق بعدين ومطفي).
- **الحسبة ما تغيّرت.** بس رقم «المفروض» بإغلاق الصندوق صار يطرح يلي طلع.
- **حذف قابل للاسترجاع (v166):** الحذف صار علامة `deleted_at`، بيختفي من الشاشات وبيضل محفوظ. الزبون: `delete_customer`، وللمطوّر `deleted_customers` و`restore_customer`. **ما في شاشة استرجاع لسا.**
- **البيع دفعة وحدة (v166):** `save_records` بيحفظ السلة ودفعاتها والذهب المستبدل سوا أو ولا شي. تعديل على نسخة قديمة بينرفض (`GS411`) مع تنبيه. وزن صفر، أو مقبوض ما بيساوي دفعاتو: مرفوض.
- **الصندوق (v167، شكلو معتمد):** «طريقة الدفع» بالمشتريات والكسر والمصاريف (الافتراضي كاش دولار، وبالسعودية كاش ريال)، و«المفروض» = يلي فات ناقص يلي طلع. إغلاق واحد لليوم. أجور الورش وعربون الطلبات مو داخلين بالحساب.
- **المزامنة:** عملية عالقة ما بتوقّف الباقي (خطأ غير معروف: 3 محاولات وبتنركن). المرفوض بينبعت للقاعدة بـ«تقارير الأعطال»: الجدول ورقم الخطأ بس.
- **جهاز مشترك:** كل عملية معلّمة بصاحبها وما بتنبعت باسم غيره، والخروج بيمسح بيانات الجهاز.
- **رمز القفل:** بعد 5 محاولات غلط انتظار 30 ثانية، وبيتضاعف لحد 15 دقيقة، وبيضل بعد إغلاق التطبيق.
- **تشفير بيانات الجهاز:** AES-GCM (`lib/data/sync/sealed_store.dart`)، والمفتاح محمي بـ Android Keystore وWindows DPAPI (`device_store_io.dart`). الملفات القديمة بتتشفّر لحالها. إذا مخزن المفاتيح معطّل بيضل التطبيق شغّال بلا تشفير. آيفون وماك على حماية النظام، والويب ما بيحفظ شي.
- **بصمة ملف التحديث:** `sha256` بـ`latest.json`، وملف ما بيطابق بينمسح وما بينركّب (المحل والقاعدة).
- **نسخة سيرفر كل محل (v168):** `server_version()`، وبتبيّن بشاشة «نسخ التطبيق» بالقاعدة. **كل ملف SQL جديد لازم يحدّث رقمها** (فحص `server_version_test` بينبّه).
- **الدعم قراءة فقط فعلياً (v014 بسيرفر القاعدة):** كان بيقدر يعدّل تقارير الأعطال وملف التسليم ومفاتيح الإشعارات.
- **تطبيق السعودية** (`claude/saudi-base`): ما انلمس. وقت دمج `main` فيه في تعارض متوقع بـ`sale_form.dart` و`supabase_backend.dart`. الأرقام ما بتتعارض (عندو v160 وv162–v165).

## ٥٢. تخفيف ضغط المزامنة + تنضيف القاعدة (v169 / v013) — 2026-12-25 (طلب د. محمد «بلشي فيهم»، تنفيذ كريستين)
- **الحالة (2026-12-26):** **v013 مطبّق على سيرفر القاعدة** (د. محمد شغّلو من محرر SQL، ومفحوص: شغلة يومية `23 3 * * *`) ودالة `push` بمهلة 10 ثواني منشورة (نسخة 5، ما انجرّبت بإرسال حقيقي). **v169 مطبّق على دار دهب ومنشور بإصدار 1.3.29.** عند التطبيق على أي سيرفر جديد: v169 **قبل** v170.
- **المشكلة:** كل جهاز مفتوح كان ينزّل كل بيانات المحل كل 30 ثانية. قياس محلي على 14,600 بيعة (سنة بمعدل 40 باليوم): حوالي 1.2 ميغا مضغوطة بكل مرة، يعني حوالي 140 ميغا بالساعة لكل جهاز. خطة Supabase المجانية فيها 5 غيغا نقل بالشهر للمنظمة كلها.
- **الحل (v169):** السيرفر بيعطي كل عملية رقم متسلسل للمحل (`private.sync_state` و`private.sync_changes`، بتريغر عند الحفظ)، والجهاز بيسأل `sync_changes(shop, since)` وبيقرا بس السجلات يلي تغيّرت (`SyncEngine.pull(changesOnly: true)`).
- **متى بيقرا كل شي:** أول فتح للتطبيق، كل 6 ساعات، تغيّر اليوم أو الدور، عملية مرفوضة، أكتر من 1000 تغيير، سيرفر راجع من نسخة قديمة، أو سيرفر ما عليه v169. التطبيق القديم بيضل يشتغل متل ما هو.
- **ما تغيّر:** الحسبة، الشاشات، الصلاحيات (القراءة نفسها لسا عبر RLS).
- **قياسات:** 10 أجهزة عم تكتب سوا: 0 أخطاء، و11.2 ميلي ثانية بدل 10.9 لكل عملية. الحجم الزايد حوالي 260 بايت لكل سجل.
- **قاعدة لكل جدول جديد بيتزامن:** ملف SQL تبعو لازم يستدعي `private.sync_track('اسم_الجدول')`، وقراءتو بـ`pull` عبر `table(...)`. الجدول بلاها بينقرا كلو كل مرة (صح بس أثقل). **بيخص تطبيق السعودية** (القطع والمسودات) وقت الدمج، وفي تعارض متوقع بـ`supabase_backend.dart`.
- **القاعدة (v013):** كل يوم بينحذف تقرير العطل المحلول بعد 30 يوم من آخر مرة ظهر، والباقي بعد 180 يوم، وعدّادات الإشعارات بعد 90 يوم. إرسال الإشعار: 10 ثواني لكل موبايل، ويلي ما بيرد بينحسب فاشل والباقي بيكمل.
- **الفحوصات:** تطبيق المحل 476 اختبار ناجح، `supabase/tests/v169_sync_changes.sql` ناجح، دالة تنضيف القاعدة مجرّبة محلياً. دالة الإشعارات ما انفحصت بتشغيل حقيقي.

## ٥٣. صفحة «الأجهزة» لصاحب المحل: آخر ظهور + تسجيل الخروج من كل الأجهزة (v170) — 2026-12-25 (موافقة د. محمد، تنفيذ كريستين، **PR 56 بـ gold-shop-app مدموج بموافقته، مو مطبّق على أي سيرفر ومو منشور**)
- **تحديث 2026-12-25 (مساءً):** v170 **انطبّق على دار ذهب** بموافقة د. محمد، والكبسة موجودة بنسخة 1.3.29. الصفحة بتظهر لصاحب المحل بس لما تتشغّل حماية الأجهزة من القاعدة (لسا مطفية). الكلام تحت «مو مطبّق ومو منشور» **ملغى**.
- الموجود من قبل (v157): موافقة/رفض/حظر الأجهزة وقفل حساب الموظف. الصفحة بتظهر بس لما المطوّر يشغّل حماية الأجهزة للمحل (مو مشغّلة على دار ذهب).
- **آخر ظهور:** سطر تحت كل جهاز موافَق عليه: «متصل الآن» (خلال 6 دقايق) أو «آخر ظهور: قبل …».
- **تسجيل الخروج من كل الأجهزة:** زر أسفل الصفحة مع تأكيد. قرار د. محمد: **كل أجهزة المحل (المالك والموظفين) ما عدا الجهاز يلي عم يكبس**. أجهزة المطوّر مستثناة.
- السيرفر (v170): `owner_sign_out_all(shop)` بتحذف جلسات `auth.sessions`، و`device_ping()` بترجع false للجلسة الملغاة وبتحدّث `last_seen`. التطبيق بيسأل كل 5 دقايق وبيطلع لحالو.
- **حدود:** جهاز ما عم يسأل (نسخة قديمة أو تطبيق معدّل) بيضل توكنو شغّال لحتى يخلص؛ «حظر» بيسكّرو فوراً.
- الفحص: flutter analyze نضيف، 457 اختبار، SQL ‏v156/v157/v170 على Postgres محلي.

## ٥٤. الباقات وبيانات المحل وتنبيهات انتهاء الاشتراك (v012) — 2026-12-25 (طلب د. محمد وموافقته عالمعاينة، تنفيذ كريستين)
- **الحالة:** بموافقة د. محمد (2026-12-25): gold-hub PR 15 مدموج، v012 **انطبق** على سيرفر القاعدة، والإصدار **0.0.25+25 (اختياري) منشور** أندرويد وويندوز وويب. ما انجرّب إشعار فعلي ولا اختيار باقة على سيرفر محل حقيقي لسا.
- **الباقات الأربعة (السوق السعودي، من ملف الأسعار «Aurelian Gold Suite»)،** بالريال، السعر الأساسي ← بعد الخصم:
  - الأساسية: شهري 199 ← 149، دائم 8,900 ← 7,120. فرع واحد، مالك + 2، 1,000 قطعة، 5 مجموعات، عيارين، 5 ورشات.
  - الاحترافية: شهري 299 ← 249، دائم 12,900 ← 10,320. 3 فروع، مالك + 6، 2,000 قطعة، 10 مجموعات، 5 عيارات، 12 ورشة.
  - الشاملة: شهري 399 ← 349، دائم 18,900 ← 15,120. 5 فروع، مالك + 12، 5,000 قطعة، 20 مجموعة، كل العيارات، 20 ورشة.
  - الماسية: شهري 499 ← 449، دائم 21,900 ← 17,520. 10 فروع، مالك + 25، 10,000 قطعة، 50 مجموعة، كل العيارات، 40 ورشة.
  - خانة **«الأشكال» انشالت** (قرار د. محمد، وبيشيلها هو من البورتفوليو).
- **قرارات د. محمد:** القفل فعلي من هلق (مو تسجيل بس). الأربعة بيحلّوا محل «عادية/كاملة» للمحلات الجديدة، ودار ذهب بتضل متل ما هي. الموقع برابط خرائط Google. الوصف للباقة وللمحل. الدفع «دائم» أو «اشتراك شهري» (**السنوي ملغى**، بيلغي §٣٥ بهالنقطة).
- **بالقاعدة:** الإعدادات ← «الباقات» (تعديل الاسم والوصف والأسعار والحدود والمزايا، إضافة وحذف). صفحة المحل: اختيار باقة أو «مخصص» (أي تعديل لمحل بيخليه مخصص)، و«بيانات المحل» (الاسم، صاحبه، الجوال، البريد، السجل التجاري، الرقم الضريبي، المدينة، ساعات العمل، العنوان، الوصف، الموقع).
- **القفل الفعلي هلق:** اختيار الباقة بيفتح وبيسكّر مفاتيح سيرفر المحل الموجودة: الكسر، الورشة، طلبات التفصيل، التصليح، تنبيه السعر، الأسعار التلقائية، أدوات الإعدادات، وبيحدد عدد الموظفين. إذا سيرفر المحل ما وصلو التغيير، بيبين «لم تُطبَّق على المحل بعد» مع زر «تطبيق».
- **قفل باقي المزايا والحدود (v172، نسخة السعودية بس) — 2026-12-25:** بموافقة د. محمد («إي، القائمة كلها» ثم «إي، ادمجي») اندمجوا بفرع `claude/saudi-base`: gold-shop-app PR 61 و gold-hub PR 20. **مو بـ`main`، مو مطبّق على أي سيرفر، ومو منشور** (السعودية لسا بلا سيرفر)، وانجرّب محلياً بس.
  - **بالسيرفر:** `cashbox` و`expenses` (انفصلوا عن «أدوات الإعدادات»؛ وسيرفر أقدم بيضلوا تابعين إلها) و`customers` (العملاء والديون): الكتابة مرفوضة والقراءة بتضل، فالبيانات محفوظة وبترجع لما تنفتح.
  - **بالتطبيق بس:** `reports`، `zakat`، `whatsapp`، `zatca`.
  - **الحدود:** القطع والمجموعات (`display_pieces`)، الورشات (`workshop`)، العيارات (`shop_limits.karats`: العيارات المستعملة بالبيع والمعروضات). عند الحد الجديد مرفوض والقديم بيضل. شراء الذهب القديم بأي عيار مسموح دايماً.
  - **ما بتتقفل أبداً:** الحسبة، الأسعار اليومية، الصلاحيات والنسخ الاحتياطي، الدعم.
  - **بالقاعدة:** اختيار الباقة بيطبّق المفاتيح والحدود سوا؛ «مخصص» لمحل بلا باقة بيبلّش من المفتوح عندو هلق؛ «تجربة» بتشيل الحدود.
  - «المخزون بالقطعة» = «المعروضات» (أكّدها د. محمد 2026-12-25).
- **لسا بلا قفل:** الفروع، نقل البضاعة، مقارنة الأداء (بيانات عرض بس)، ولوحة المالك (انبنت ببيانات عرض، §٤٥؛ قفلها مع سيرفر الأفرع). الباركود إلو مفتاح `piece_barcode` بس مو مربوط بالباقات.
- **(قديم، قبل v172) كان بلا قفل:** باقي المزايا الموجودة (زكاة، تقارير، واتساب، ZATCA، مخزون لحالو، صندوق، مصروفات، نقل…) وباقي الحدود (فروع، قطع، مجموعات، عيارات، ورشات) بتنحفظ بس؛ بدها مفاتيح جديدة بتطبيق المحل. «أدوات الإعدادات» مفتاح واحد للمخزون والمصاريف والصندوق والسجل سوا.
- **مو موجودة بالكود (بحث سريع 2026-12-25):** باركود/QR للقطعة، الملصقات، دراسات الجدوى، ومزايا الماسية الثمانية.
- **التنبيهات:** إشعار لموبايل د. محمد كل يوم 10 الصبح بتوقيت الرياض: قبل 7 و3 ويومين ويوم ويوم الانتهاء، وبعد 1 و3 و7 أيام (الأقرب بين موعد الدفعة ونهاية الترخيص). جوا القاعدة موجودة من قبل (الترخيص 14 يوم، الدفعة 7). صاحب المحل: الشريط الموجود جوا تطبيقو من آخر 7 أيام قبل نهاية الترخيص.
- **التجديد الشهري:** «سجّل دفعة» لمحل شهري بيسأل، وبيمدد الموعد والترخيص شهر.
- **السيرفر (v012):** جداول `plans`، `shop_plans`، `shop_profiles`، وعمود `shops.license_until` (التطبيق بينسخو لما يقرا المحل، لأنو سيرفر القاعدة ما بيدخل على سيرفرات المحلات)، وcron `subscription-reminders-daily`. كلها إضافات.
- **v015 (2026-12-25):** موظفي الدعم بيقروا الباقات وبيانات المحلات بس، والتعديل للمدير. **مطبّق على سيرفر القاعدة** 2026-12-25 (gold-hub PR 19 مدموج). نفّذو د. محمد من SQL Editor مع v014، لأن سؤال التأكيد من أداة Supabase ما بيظهر عنده؛ فما بيبينوا بقائمة الـmigrations.
- **لبعدين:** رفع الشعار (بدو تخزين)، وربط بيانات المحل بتطبيق الزباين (لسا بلا سيرفر).

## ٣٨. تطبيق الناس + ترتيب القاعدة حسب البلد والنشاط — خطة (2026-12-19، طلب د. محمد، تخطيط بس بلا بناء)

> بيكمّل §8 (الأقسام التلاتة) و§15 (القاعدة). **تخطيط ومعاينة بس.** ولا شي من هون بيتبنى قبل «بلّشي»، وأي شغل بيمشي على §23 (واجهة + وضع تجربة + معاينة ← موصل واحد بوقتو ← إصدار مجمّع). ممنوع أي شي يأثر على دار ذهب أو زباين سوريا. معاينة: `public-app-plan/preview.png` بملفات المشروع (ومنسوخة هون: `previews/public-app/preview.png`).

### أ. الفكرة
- **تطبيق الناس:** مجاني للعامة، واجهتو ثابتة للكل (مو بهوية محل)، للذهب بس. متل هنقرستيشن بس محلات ذهب: بتتصفّح محلات، بتفوت عالمحل بتشوف قطعو، بتتواصل، وبتحجز قطعة.
- **المحل بيدفع ليعرض:** اشتراك عرض (شهري/سنوي). تطبيق كل محل فيه خيار **«اعرض بمتجري»** اختياري؛ يلي ما وافق ما بيبيّن ولا شي.
- **القاعدة فوق الكل:** منها بيتفعّل/بيطفى كل شي: المحل، ميزاتو بتطبيق الناس، الحجز، المراسلة، الإعلانات، وحتى التطبيق كلّو (صيانة).
- **الحجز:** مو حجز سعر مفتوح. **[ملغى 2026-12-21: السعر ما بيتثبّت، الحجز للقطعة بس]** الزبون بيحجز **القطعة** ~~بسعر مثبّت~~ **لمدة محددة** (مثلاً 24 ساعة، المحل بيحدد) مقابل **عربون صغير**. إذا ما إجا، القطعة بترجع للعرض، والعربون حسب سياسة المحل المكتوبة قبل الحجز.

### ب. كيف بينربطو (مقترح، بدو موافقة)
- **سيرفر مركزي جديد لتطبيق الناس** (Supabase، اسم مقترح `gold-market`)، منفصل عن سيرفر القاعدة وعن سيرفرات المحلات. هاد بيطابق §8 (تطبيق الناس لازم يشوف كل المحلات المشتركة).
- **المحل ← تطبيق الناس باتجاه واحد:** تطبيق المحل بيبعت **بس** القطع يلي التاجر اختارها (صورة، وزن، عيار، مصنعية، سعر الغرام) عبر دالة سيرفر بمفتاح خاص بالمحل. تطبيق الناس **ما بيقرأ أبداً** سيرفر المحل ولا حساباتو. الحسبة بالمحل **ما بتتغير**.
- **الحجز والمراسلة:** بينخزنو بسيرفر تطبيق الناس، وتطبيق المحل بيقراهم من هنيك (موصل جديد).
- **القاعدة ← تطبيق الناس:** القاعدة بتتحكم بجدول المحلات المعروضة والمفاتيح والاشتراكات، وكل عملية بتنسجل بـ `audit_log` متل هلق.
- **السعر اللحظي:** سعر الغرام بيجي من المحل نفسه (متل شاشة التلفزيون)، والأونصة من نفس مصدر الأسعار الحالي بالقاعدة (`fetch-prices`).

### ج. الحماية
- RLS على كل جدول: المستخدم بيشوف بياناتو بس؛ المحل بيكتب على قطعو وحجوزاتو بس؛ المطوّر بس من القاعدة.
- رقم الزبون مخفي عن المحل لحد ما يصير حجز مقبول أو هو يبعت رسالة.
- حدود على عدد الطلبات (حجوزات، رسائل، تسجيل) ضد الإزعاج، وتحقق بشري (captcha) عالتسجيل.
- الصور بحجم محدود وبتتضغط، وما بتنحط بيانات شخصية بالصور.
- حذف الحساب من جوا التطبيق (شرط أبل وجوجل).
- مفاتيح وأسرار بالسيرفر بس، ما بتنحط بالكود ولا بالشات.
- **بدها تحقق قبل البناء (ما تأكدت):** نظام حماية البيانات الشخصية السعودي (PDPL) وأي شروط لبيع/عرض الذهب أونلاين؛ كلفة رسائل SMS للتحقق بالجوال؛ بوابات الدفع (Apple Pay ومدى بدهن بوابة + سجل تجاري، §8)؛ رسوم Apple Developer (حوالي 99$ بالسنة) وجوجل بلاي (مرة وحدة).

### د. القصص المرقّمة
الصعوبة: 🟢 سهل · 🟡 متوسط · 🔴 صعب. المرحلة: **١** = أول نسخة، **٢** = بعدها، **٣** = لما يصير في دفع وسجل تجاري.

| # | القصة | وين | صعوبة | مرحلة |
|---|---|---|---|---|
| **حساب ودخول** |||||
| 1 | بتصفّح كضيف بلا حساب | ناس | 🟢 | ١ |
| 2 | بسجّل برقم جوالي (رمز SMS) أو إيميل، ولاحقاً Apple/Google | ناس | 🟡 | ١ |
| 3 | بعدّل ملفي (اسم، مدينة، لغة) وبحذف حسابي | ناس | 🟢 | ١ |
| **استكشاف** |||||
| 4 | بشوف سعر الذهب اللحظي (عيارات + أونصة) بالرئيسية | ناس | 🟢 | ١ |
| 5 | بشوف المحلات القريبة مني وبفلتر حسب المدينة | ناس | 🟡 | ١ |
| 6 | بتصفّح حسب التصنيف (خواتم، أساور، سلاسل، أطقم، ليرات وسبائك، أطفال) | ناس | 🟢 | ١ |
| 7 | ببحث وبفلتر (عيار، وزن، سعر، محل، نوع) | ناس | 🟡 | ١ |
| 8 | بشوف المحلات على خريطة | ناس | 🟡 | ٢ |
| **المحل والقطعة** |||||
| 9 | صفحة المحل: شعار، غلاف، تقييم، دوام، عنوان، سعر غرامو، قطعو | ناس | 🟢 | ١ |
| 10 | صفحة القطعة: صور وفيديو، وزن، عيار، مصنعية، **السعر محسوب لحظياً** | ناس | 🟡 | ١ |
| 11 | مفضلة للقطع، ومتابعة للمحلات | ناس | 🟢 | ١ |
| 12 | مشاركة قطعة أو محل برابط | ناس | 🟢 | ١ |
| **حجز** |||||
| 13 | بحجز قطعة (**بلا تثبيت سعر**، قرار 2026-12-21) لمدة يحددها المحل | ناس+محل | 🔴 | ١ (بلا دفع: العربون بالمحل) |
| 14 | المحل بيقبل أو بيرفض الحجز، وبوصلني إشعار | محل+ناس | 🟡 | ١ |
| 15 | عد تنازلي + رمز QR للحجز بفرجيه بالمحل | ناس+محل | 🟡 | ١ |
| 16 | الحجز بينتهي لحالو والقطعة بترجع للعرض | سيرفر | 🟡 | ١ |
| 17 | بدفع العربون أونلاين (Apple Pay / مدى / بطاقة) مع فاتورة | ناس | 🔴 | ٣ |
| **تواصل ودعم** |||||
| 18 | اتصال وواتساب مع المحل | ناس | 🟢 | ١ |
| 19 | مراسلة داخلية مع المحل (شات) | ناس+محل | 🔴 | ٢ |
| 20 | دعم التطبيق (تذكرة) وبلاغ على محل أو قطعة | ناس+قاعدة | 🟡 | ١ |
| 21 | تقييم المحل بعد حجز حقيقي بس | ناس | 🟡 | ٢ |
| **أدوات** |||||
| 22 | حاسبة زكاة الذهب | ناس | 🟢 | ١ |
| 23 | حاسبة سعر قطعة (وزن × سعر + مصنعية) وتحويل عيارات | ناس | 🟢 | ١ |
| 24 | تنبيه لما السعر يوصل لرقم بحددو | ناس | 🟡 | ٢ |
| 25 | رسم بياني للسعر | ناس | 🟢 | ٢ |
| 26 | التحقق من فاتورة المحل بـ QR | ناس+محل | 🟡 | ٢ |
| 27 | مساعد ذكي بيجاوب عن القطع والأسعار (بيكلّف) | ناس | 🔴 | ٣ |
| **إشعارات وإعدادات** |||||
| 28 | إشعارات: حالة الحجز، قطع جديدة من محلات بتابعها، عروض | ناس | 🟡 | ١ |
| 29 | لغة عربي/إنكليزي، عملة حسب البلد | ناس | 🟡 | ٢ |
| 30 | تحديث صغير اختياري (الافتراضي) وكبير بس بطلب د. محمد | ناس | 🟢 | ١ |
| **تطبيق المحل** |||||
| 31 | خيار «اعرض بمتجري» بالإعدادات: مقفول إلا إذا انفتح من القاعدة + اشتراك | محل | 🟡 | ١ |
| 32 | بختار أي قطع بتنعرض (مع صورها)، وبطفّي العرض بكبسة فبيختفي كل شي | محل | 🟡 | ١ |
| 33 | ملف المحل العام (دوام، عنوان، موقع، أرقام) | محل | 🟢 | ١ |
| 34 | مفاتيح: استقبال حجوزات، مراسلة، إظهار سعر الغرام | محل | 🟢 | ١ |
| 35 | إحصائيات: مشاهدات، مفضلة، حجوزات | محل | 🟡 | ٢ |
| 36 | القطعة المحجوزة بتتعلّم بمخزون المحل (بلا ما تتغير الحسبة) | محل | 🔴 | ٢ |
| **القاعدة** |||||
| 37 | قسم «تطبيق الناس»: مستخدمين، محلات معروضة، حجوزات | قاعدة | 🟡 | ١ |
| 38 | موافقة على محل جديد بدو يعرض + اشتراك العرض وتاريخ انتهائو | قاعدة | 🟡 | ١ |
| 39 | مفاتيح عامة: حجوزات، مراسلة، تسجيل جديد، صيانة | قاعدة | 🟢 | ١ |
| 40 | مراجعة البلاغات والتقييمات، وإخفاء قطعة أو محل | قاعدة | 🟡 | ١ |
| 41 | إعلانات مميزة (محل/قطعة بأول الصفحة) وبنرات الرئيسية | قاعدة | 🟡 | ٢ |
| 42 | رسالة/إشعار لكل المستخدمين أو لبلد | قاعدة | 🟡 | ٢ |
| 43 | تقارير الدخل من اشتراكات العرض والإعلانات | قاعدة | 🟡 | ٢ |
| **ترتيب القاعدة (بند 10)** |||||
| 44 | الرئيسية بالقاعدة: **بلد ← نشاط ← محلات** (مربع لكل بلد بعلمو وعدد محلاتو وحالتو) | قاعدة | 🟡 | ١ |
| 45 | إضافة بلد جديد، وإضافة نشاط (ذهب، عقارات…)؛ النشاط يلي ما إلو محلات ما بيبيّن | قاعدة | 🟢 | ١ |
| 46 | حقل «نوع النشاط» لكل محل بالسيرفر (هلق في `country` بس: SA/SY) | قاعدة | 🟢 | ١ |

### هـ. ترتيب القاعدة حسب البلد والنشاط (رأي كريستين)
- **موافقة على الفكرة:** بلد ← نشاط ← محلات أنظم، وبيخلّي القاعدة تكبر لأي شغل جاي.
- **بس:** تطبيق العقارات (لرفيقك عادل) **تطبيق تاني كلياً** (مو قالب الذهب)، فبيكون إلو repo وخريطة وخيط لحالو، والقاعدة بس بتعرضو كنشاط تحت بلدو. ما بنخلطو مع حسبة الذهب.
- هلق بالكود: جدول `shops` بالقاعدة فيه `country` (SA/SY) بس، فبدنا عمود `business_type` وجدول بلدان (تعديل صغير، بالمرحلة ١).

### و. المراحل المقترحة
- **٠ قرارات** (من د. محمد، تحت).
- **١ أول نسخة:** القصص يلي مرحلتها ١، بوضع تجربة وبيانات وهمية + معاينة، بعدين موصل وحد بوقتو (سيرفر تجربة أول).
- **٢:** شات، تقييمات، خريطة، تنبيه سعر، إعلانات، إحصائيات المحل.
- **٣:** دفع أونلاين وفواتير، ومساعد ذكي (لما يصير سجل تجاري وبوابة).

### ز. قرارات لازم د. محمد ياخدها (ما بتنقرر لحالها)
1. اسم التطبيق وشعارو وألوانو (المعاينة بذوقك الغامق كاقتراح بس).
2. أول بلد بينطلق فيه: سوريا ولا السعودية (السعودية موقّفة لحتى يجي زبون، حسب قرار 2026-12-13).
3. السيرفر المركزي الجديد على أي حساب (حساب الشركة ولا حسابك، §15 والقاعدة ١١).
4. الدخول: SMS (كلفة) ولا إيميل بالبداية.
5. سياسة العربون الافتراضية (بيرجع، بينحسم، أو المحل بيحدد).
6. سعر اشتراك العرض للمحلات.
7. موافقة على ترتيب «بلد ← نشاط» بالقاعدة، والعقارات بخيط لحالو.

### 2026-12-19 مسا — «بلّشي» للمرحلة ١ (طلب د. محمد: «تمام نبلش»)
- **repo مقترح:** `Dr-ajaj/gold-market` (خاص). الجلسة ما بتقدر تعمل repo بالمنظمة، فبيعملو د. محمد. لحد هداك الكود محفوظ كـ bundle بملفات المشروع: `public-app-plan/stage1/gold-market.bundle`.
- **التقنية:** Flutter (نفس القاعدة ودار ذهب)، عربي RTL، خط IBM Plex Sans Arabic، نسخة **0.0.1+1**، ألوان المعاينة (غامق سادة + رملي #D4C4A8، أزرار بيضاوية). **اقتراح بانتظار موافقتو.**
- **وضع تجربة كامل بلا سيرفر:** 4 محلات و14 قطعة وهميين (سوريا، ل.س)، الحالة بالذاكرة بـ `lib/src/store.dart` (بيتبدّل بموصل لاحقاً والشاشات بتضل).
- **الشاشات المعمولة (قصص المرحلة ١):** الرئيسية (سعر لحظي، تصنيفات، محلات قريبة، قطع مميزة، وصل جديد)، المحلات (فلتر مدينة، الأقرب/الأعلى تقييم، موثّق بس)، صفحة المحل (واتساب، اتصال، متابعة، أسعار غرامو، بلاغ)، صفحة القطعة (تفصيل السعر، حجز، مفضلة، مشاركة، بلاغ)، بحث وفلاتر (نوع، عيار، ترتيب)، المفضلة (قطع + محلات)، الدخول برقم الجوال + رمز (تجربة: أي 4 أرقام)، الحجز (تأكيد ← «بانتظار المحل» ← المحل بيقبل لحالو بعد 4 ثواني بالتجربة ← عد تنازلي + QR + إلغاء، والمنتهي بيروح عالسجل)، حسابي (تعديل، إشعارات، دعم مع أسئلة شائعة، خروج، حذف حساب)، أدوات: حاسبة زكاة (نصاب 85غ صافي، 2.5٪)، حاسبة قطعة، تحويل عيارات. تنبيه السعر والتحقق بـ QR والرسم البياني معلّمين «مرحلة ٢».
- **معاينة:** `public-app-plan/stage1/screens.png`. **خريطة:** `maps/public-app/` (347 عنصر، 437 رابط).
- **ما انعمل لسا من المرحلة ١:** جهة تطبيق المحل («اعرض بمتجري»، القصص 31–34) وجهة القاعدة (37–40، 44–46)، لأنن بيلمسو repos شغّالة (القالب الأساسي والقاعدة) وبدهن موافقة لحالهن. وكل السيرفر (بانتظار قرارات §38 ز).

### 2026-12-20 — قرارات د. محمد + أول نسخة تجربة منشورة
- **الاسم المؤقت:** Gold Market (الأيقونة والشكل بيتعدلو بعدين).
- **أول بلد:** سوريا والسعودية سوا.
- **السيرفر:** مؤجّل هلق (التطبيق بوضع تجربة). لما ينعمل: مؤقتاً على حساب د. محمد، ولاحقاً بينتقل لإيميل خاص بالمنظومة، ومنو بتنعمل التطبيقات الجديدة (المطوّر بيكون إيميل المنظومة). دار ذهب بتضل على إيميلو الحالي إذا النقل صعب.
- **منشور:** صفحة تنزيل بتتعرّف عالجهاز https://dr-ajaj.github.io/gold-market/ ، ويب `…/gold-market/app/`، أندرويد `…/gold-market/dl/gold-market-0.0.1.apk` (موقّع بمفتاح ثابت مشتق من سر الكلاود، فالتحديثات بتنزل فوقو). ويندوز: ما بينبنى بالكلاود (بدو GitHub Actions أو Azure)، آيفون = نسخة الويب.
- سكربت نشر دار ذهب بيحتفظ بأي مجلد مو محل، فمجلد `gold-market/` آمن.

### 2026-12-21 — الحجز للقطعة بس، التقييم، والفصحى (طلب د. محمد؛ gold-market؛ اعتمدو د. محمد 2026-12-24، وبينتشر مع الواجهة الرئيسية الجديدة)
- **الحجز للقطعة وليس للسعر (قرار د. محمد):** انشال «السعر المثبّت» و`Booking.lockedPrice`. بيبين «السعر الحالي (غير مثبّت)» وبيتحرك مع سعر الذهب، والسعر النهائي بينحسب وقت الاستلام وبينخصم منو العربون. انشال سطر «الباقي بالمحل» لأنو ما بينعرف قبل الاستلام.
- **التقييم (حسب القصة 21، معتمد 2026-12-24):** بس لمن أتمّ الشراء عبر حجز، تقييم واحد لكل حجز: نجوم 1–5 + تعليق اختياري. زر «قيّم المتجر» بحجوزاتي وبصفحة تقييمات المتجر، والكبس على رقم التقييم بيفتح الصفحة وفيها «كيف أقيّم المتجر؟». بالتجربة في زر «محاكاة إتمام الشراء»؛ لاحقاً بيصير لما المحل يمسح رمز الحجز.
- **الفصحى (قرار د. محمد):** كل نصوص تطبيق الناس بالفصحى، متجر بدل محل وعميل بدل زبون. بحاسبة الزكاة انشالت كلمة «النصاب» وصارت «الحد الأدنى لوجوب الزكاة: 85 غ» مع شرح. الحسبة ما تغيّرت.
- **تصليح:** رمز QR للحجز كان غامق على غامق بالثيم الفاتح، صار على خلفية بيضا.

### سجل القرارات
- 2026-12-19: د. محمد طلب خطة كاملة لتطبيق الناس (البند 9) وترتيب القاعدة حسب البلد والنشاط (البند 10). كريستين كتبت الخطة (46 قصة) والمعاينة. **ولا شي متقرر لسا**، بانتظار قرارات (ز).
- 2026-12-19 مسا: «تمام نبلش» ← انبنت المرحلة ١ لتطبيق الناس بوضع تجربة (فوق).
- 2026-12-21: د. محمد: الحجز للقطعة وليس للسعر، وكل نصوص تطبيق الناس بالفصحى. التقييم بعد الشراء بس.
- 2026-12-24: د. محمد اعتمد تصحيح الحجز والتقييم والفصحى، وينزل مع الواجهة الجديدة.
- 2026-12-24: د. محمد اختار للواجهة الرئيسية لتطبيق الناس اقتراح «ج» (حسب الميزانية) بلون **خمري فاتح**، مع ثيم داكن (زر القمر فوق) و«قطع وصلت اليوم» تحت كل شي. انركّبت بـ gold-market (PR للمراجعة، بلا نشر): الخمري وخط Zain على كل التطبيق، وصور تجربة على القطع. انشال من الرئيسية القديمة: خانة البحث (صارت أيقونة)، أزرار الفئات، المحلات القريبة، قسم «قطع مميزة/إعلان»، سعر الأونصة، والترحيب (بانتظار موافقتو عالشيل). باقي ينتظر إضافاتو وموافقتو قبل النشر.

### 2026-12-24 — قرارات الهوية والشكل (د. محمد)
- **الاسم:** Aurelian، والشعار حرف A بخط رفيع مع لمعة هادية بنفس توقيت حرف G القديم. فحص العلامة التجارية بالسعودية (SAIP) لسا ما انعمل، ولازم قبل الإطلاق الفعلي.
- **السعودية أول:** الريال والرياض هنن الافتراضي، والمحلات التجريبية بالرياض وجدة.
- **المتاجر الأقرب** بآخر الرئيسية، مع مدينة ومدى، وكمان من الإعدادات. مدموجة (PR 5).
- **شاشة البداية** (اللغة والعملة والمدينة) والترجمة الإنكليزية: مدموجة (PR 6).
- **الترويسة:** انرفض تقصيرها وتمويج طرفها (PR 7، مسكّر)، وانرفضت كمان أشكال وأفكار جديدة لفوق (2026-12-24 مساءً): بتضل على الشكل الأساسي.
- **الشريط التحتاني:** شريط زجاجي عائم نحيف بأيقونات خاصة (`lib/src/glass_nav.dart`). **معتمد ومدموج** (PR 9).
- **الداكن:** عند كبسة القمر الألوان بتنسحب لفوق، وبترجع بالكبسة التانية (`lib/src/theme_curtain.dart`)، وترويسة أغمق. معتمد ومدموج (PR 9).
- **الأيقونة:** A ذهبية على خمري `#4B0C1D`، بلا مربع. **خلفية الانترو:** خمري غامق `#2C0611` (اللون يلي بعتو د. محمد).
- **الدولة:** خيار الدولة مع المدينة بشاشة البداية وجوا التطبيق (السعودية، الإمارات، الكويت، قطر، الأردن؛ بلا سوريا). الدولة بتحدد المدن وبتقترح العملة. مدموج (PR 9).
- **الإصدار 0.0.5+5 (اختياري، وضع التجربة) انتشر 2026-12-24** ويب وأندرويد وويندوز: https://dr-ajaj.github.io/gold-market/ . فيه كل شي من 0.0.4: الواجهة الجديدة، الحجز والتقييمات، ريلز، الترجمة الإنكليزية، وكل يلي فوق. اسم الملفات صار `aurelian-0.0.5.*`، ومعرّف التطبيق بقي نفسه، فالتحديث بينزل فوق القديم.
- **صفحة التنزيل (2026-12-24، نشرها د. محمد بموافقته):** بيج `#EADFCD` بدل الأسود، صورة طقم ذهب على حرير أبيض (Unsplash، ملف `cover.jpg`) وطرفها بيدوب ببلور بالبيج (من تحت عالجوال، من الجنب عالكمبيوتر)، زر خمري واحد بيتغير حسب الجهاز، نصوص فصحى مختصرة. الملف `gold-market/index.html` بريبو الموقع، وبياخد الخطوط من `app/assets/`. انرفض الشكل الخمري الغامق وصورة شاشة البداية لهالصفحة.
- **توقيع أندرويد (تصحيح):** تطبيق الناس موقّع مباشرة من سر الكلاود `ANDROID_KEY_SEED_HUB` عبر `tool/derive_android_key.py` (بصمة `29:64:36:80…`، تأكدنا إنها نفس 0.0.4)، بلا أي اشتقاق إضافي.

## ٥٥. المخزون: سجل الحركة وجرد المدة — 2026-12-25 (موافقة د. محمد، تنفيذ كريستين، حساب العرض، gold-shop-app PR 58)
- **ملغى (بنفس اليوم):** كبسة «الجرد» وصفحة «تقرير الفروقات». د. محمد: المخزون أوتوماتيكي، ما بدو كبسة زيادة.
- **تحت «المخزون الحالي»:** بين قوسين حركة اليوم (داخل أو خارج).
- **الوزن الفعلي (اختياري):** بكبسة على رقم المخزون (بفرع محدد، مالك/مدير)، وبيطلع «فرق الوزن» بين قوسين. ما بيغيّر المخزون ولا الحسبة.
- **الرصيد الافتتاحي:** الدهب الموجود قبل استعمال البرنامج. بينكتب مرة لكل فرع وعيار، بينحفظ بـ«حفظ» بس، وبعدها بيتخبى وبيتعدل من قلم صغير.
- **سجل الحركة:** بيع، مرتجع، حذف بيع، شراء، حذف شراء، نقل واستلام، تعديل الرصيد الافتتاحي؛ فلتر العيار والفرع.
- **التصدير PDF/Excel:** للمدة المختارة: جرد لكل عيار (أول المدة، الداخل، الخارج، آخر المدة)، حركة المخزون، والعملاء بأرقامهم ومشترياتهم.
- **الحدود:** بالذاكرة بس (بلا سيرفر)، المحل الحقيقي ما بيشوف شي. الورشات مو داخلة بحسبة المخزون. حركة كل قطعة لحالها لاحقاً. الملفات: `settings/pages/stock_page.dart`، `stock_log_page.dart`، `export/stock_period.dart`، `data/fake/fake_branches.dart`.
- 2026-12-25: د. محمد: (1) طبّقي كبسة «تسجيل الخروج من كل الأجهزة»: **v170 انطبّق على دار ذهب**. (2) «إرجاع» المحذوف **3 أيام**، وبعدها بتختفي الكبسة وما في رجعة (معاينة بسجل العمليات، لسا ما انبنى). (3) القاعدة بتضل على **نفس حساب GitHub**، وما بدو حساب Firebase أو GitHub جديد. ملاحظة: أي مسار أو مستودع بنفس الحساب بيضل نفس النطاق بالمتصفح، فالفصل الحقيقي بدو نطاق أو استضافة تانية (مو مقرر).
- 2026-12-25: **«إرجاع» المحذوف** (موافقة د. محمد على المعاينة والدمج، تنفيذ كريستين): كبسة بسطر الحذف بسجل النشاط، **لصاحب المحل بس، 3 أيام** (السيرفر بيفرضها، وبعدها ما في رجعة). بيشمل البيع والشراء والمصروف والزبون (مع سجلاته) والدين والدفعة وإغلاق الصندوق. سطر الحذف صار يحفظ شو انحذف. السيرفر **v173** (`restore_deleted`؛ الرقم v172 مستعمل بفرع السعودية). gold-shop-app PR 63 و64 مدموجين. **مو مطبّق على دار ذهب ومو منشور**؛ عند التطبيق بينطبّق v171 قبلو لأنو v173 بيرفع `server_version()` لـ 173.

## ٥٦. سيرفر السعودية وطريقة تسليم محل جديد — 2026-12-25 (قرار د. محمد، تنفيذ كريستين)
- **الطريقة المعتمدة (ولكل زبون بعدين):** سيرفر المحل بينعمل على حساب Supabase تبع د. محمد (نفس إيميل GitHub)، منبني ومنجرّب عليه بإيميل مالك وهمي (`owner@saudi.test`). لما الزبون يعتمد: مجلد المحل بالكود (`saudi/<id>/`، مو مستودع جديد) بشكله وشعاره، تنضيف بيانات التجربة، إيميل الزبون، وبعدها نقل المشروع لحسابه. هاد بيلغي «مو على حسابنا أبداً» بـ `supabase/README.md` على فرع السعودية. للزبون يلي بعده: مشروع جديد.
- **شرط إلزامي (§20):** د. محمد بيضل Developer بمنظمة الزبون. بعد النقل: سطر بـ `shop_access` بالقاعدة، `DEV_SUPABASE_PAT` بيشمل منظمة الزبون (هو بيعدّله)، `hub_url`/`hub_key` بـ `shop.json`، وتجربة القفل فعلياً.
- **الحد المجاني:** مشروعين شغالين لكل Owner/Admin. الشغالين: `gold-hub` و`gold-saudi`. `device-test` موقوف (مو محذوف) بموافقته.
- **الحالة:** `gold-saudi` (ref `cucqucdvfmxboltpdirp`، فرانكفورت) انعمل. ملف التجهيز الواحد (`tool/server_setup.py saudi_base`) انبعتله ليشغّله من SQL Editor، **لسا ما تأكد إنو انطبّق**. رابط السيرفر ومفتاحه العام بـ `saudi/saudi_base/shop.json` على فرع `claude/project-thread-8kwjef` بـ gold-shop-app (مو مدموج).
- **زبون متوقع الأحد 2026-12-27**، وهاد السيرفر بيصير إله.
- **تحديث 2026-12-26:** الإعداد انطبّق على `gold-saudi` وانفحص (39 جدول كلها RLS، v172). اللصق الكبير بيعلّق على الموبايل، فالطريقة لكل زبون: الملف بينرفع لجدول مؤقت `setup_file` (بفحص md5) ود. محمد بيشغّل أمر قصير من SQL Editor. **نسخة الويب منشورة بموافقته:** `dr-ajaj.github.io/saudibase/app/` (1.3.29+43، بلا `TRIAL` لأنو TRIAL بيفتح بيانات وهمية بلا سيرفر). **باقي:** حساب `owner@saudi.test`، ربط القاعدة وفتح الأدوات، الأفرع على السيرفر.
- **تحديث 2026-12-26 (القاعدة):** حساب `owner@saudi.test` دخل بنسخة الويب. محل `saudi_base` («المحل الأول») انضاف بالقاعدة. بموافقة د. محمد: `claude/saudi-base` اندمج بـ`main` بـ gold-hub (PR 22، أقفال الباقات + شريط الدول فوق أقسام الدول)، و**قاعدة 0.0.26 ويب** منشورة (أندرويد وويندوز ضلّو 0.0.25). لسا: خرائط `maps/platform` ما تجدّدت.

## ٥٧. القاعدة: ترتيب المحلات حسب البلد — 2026-12-25 (طلب د. محمد واختيارو «أ»، تنفيذ كريستين، gold-hub PR 21 مدموج، مو منشور)
- صفحة «المحلات» بالقاعدة (موبايل وشاشة عريضة): قسم لكل بلد مع عدد محلاتو؛ السعودية، بعدين سوريا، بعدين أي رمز تاني مخزّن.
- بلا أي تعديل بالسيرفر (`shops.country` موجود). ترتيب «نشاط» من §38 ما انعمل.
- نموذج «محل جديد» لسا فيه السعودية وسوريا بس.

## ٥٨. إخفاء «تحديث التطبيق» و«النسخة المجانية»، ووقف SideStore — 2026-12-26 (طلب د. محمد، تنفيذ كريستين)
- انشال من تطبيق المحل (دار دهب والسعودية): خانة الإعدادات «تحديث التطبيق» وصفحتها، وزر «تحقق من التحديثات» بـ«حول التطبيق»، وخانة «النسخة المجانية». إشعار التحديث التلقائي والتحديث الإجباري باقيين. شارة «مجانية · باقي N يوم» بالرئيسية (أجهزة SideStore) باقية لحد ما يقرر.
- «حول التطبيق ← النوع» دايماً «نسخة مدفوعة»، بلا رقم الفئة. بسوريا فئتين 300 و500 (دار دهب 500)، والتفصيل بيبين بالقاعدة بس.
- الحالة: gold-shop-app PR 65 (main) وPR 67 (`claude/saudi-base`) مدموجين، بلا إصدار.
- SideStore موقّف: الآيفون والماك عن طريق الويب. PR 68 (صفحة التنزيل بلا SideStore، و`release-ios.yml` يدوي بس) **اندمج ونُشر بموافقته 2026-12-26** (ولكل التطبيقات يلي فيها نفس الصفحة؛ وما لقيت غير صفحة دار دهب).

## ٥٩. «ملف تسليم محل»: فحص فعلي وأزرار تنفيذ — 2026-12-26 (موافقة د. محمد «فحص + أزرار تنفيذ»، تنفيذ كريستين)
- **قاعدة ثابتة (طلب د. محمد):** كل ميزة أو خطوة جديدة بتلزم المحل بتنضاف لقائمة التسليم (`gold-hub/lib/src/handoff.dart` + ترقية قاعدة لاسم البند)، وكل ترقية سيرفر محل جديدة بترفع `latestShopServerVersion` (`handoff_checks.dart`، هلق 172).
- **٢٢ بند بأربع أقسام** (بدل ٨؛ «إيميل المطوّر» صار «اتصال القاعدة بالمحل»). **تلقائي ١٥:** سيرفر المحل، ترقياته، الاتصال، رمز الدخول الثاني، حساب المالك، بيانات المحل، الباقة والترخيص، العقد والدفعة، أقسام الباقة، صفحة المحل ونسخة الويب، أول دخول من جهاز المحل، الإشعارات، حماية الأجهزة، نسخة الإعدادات، بقاء المطوّر والقفل. **يدوي ٧:** مجلد المحل، خدمة الإيميل، المعروضات والقطع، مفتاح أندرويد، مسح بيانات التجربة، نقل السيرفر، تجربة القفل.
- **«تنفيذ» (كل كبسة بتأكيد):** الإشعارات، نسخة الإعدادات، بقاء المطوّر (إضافة لـ`shop_access` + فحص)، أقسام الباقة.
- **حدود:** فحوص سيرفر المحل بدها القاعدة مسجّلة دخول عليه؛ النسخة إعدادات بس.
- **الحالة:** gold-hub PR 24 **مدموج بـ`main`** (2026-12-26، دمجه د. محمد)، مو منشور. ترقية القاعدة **v016** (توسيع أسماء البنود بـ`shop_handoff` بس) مجرّبة محلياً، **انطبّقت على سيرفر القاعدة 2026-12-26 بموافقته** (انفحص القيد، والأسطر السبعة سليمة). معاينة: ملفات المشروع `hub-build/handoff-4/`.

## ٦٠. حظر المتصفح وهوية الجهاز بالويب ومفتاح النسخ (v174 + v175) — 2026-12-26 (طلب د. محمد، تنفيذ كريستين)
- **السبب:** تطبيق الويب ما كان يحفظ شي بين الفتحات، فكل فتحة كانت تنحسب جهاز جديد مع سطر «نجح» جديد بسجل الدخول. صار يحفظ **رقم الجهاز وعلامة تسجيل الدخول بس** (`lib/data/sync/device_store_web.dart`).
- **v174:** الجهاز المرفوض بينكتب بالسجل «مرفوض» مع السبب، مو «نجح».
- **v175 (قرار د. محمد):** حظر متصفح كان مسموح بيسكّر **كل** متصفحات هالحساب بهالمحل (خفي، ممسوح، متصفح تاني)، والحماية شغّالة أو مطفية. السماح لأي متصفح إلو من جديد بيرفع الحظر. حظر المطوّر ما بيرفعو إلا المطوّر. رفض متصفح ناطر بس بيسكّر هداك المتصفح لحالو. تطبيق الموبايل المثبّت ما بيتأثر بحظر المتصفح، وما حدا بيحظر الحساب يلي عم يستعملو.
- **«مفتاح فتح النسخ» (قرار د. محمد):** بالقاعدة بس. انشال من لوحة المطوّر بتطبيقات المحلات؛ بينضاف لشاشة السيرفرات والنسخ بالقاعدة (بخيطها، بعد المعاينة).
- **الحالة:** السعودية: v174+v175 مطبّقين على سيرفرها، وويب 1.3.30 (44) منشور. سوريا (دار دهب): ويب 1.3.30 (44) انرفع كتحديث صغير، مبني من نسخة 1.3.29 المنشورة + هالإصلاح بس (بلا استرجاع المحذوف v173 وبلا القسم ٥٨)؛ كود السيرفر عند د. محمد ليشغّلو، **بلا رفع `server_version`** لأنو v173 مو عليه. APK وويندوز بعدهن 1.3.29. gold-shop-app PR 66 (`claude/saudi-base`) وPR 69 (`main`).
- **v176 (طلب د. محمد: التعرّف التلقائي على الموجودين):** تشغيل الحماية بيقبل لحالو كل جهاز استُعمل بآخر 30 يوم، وكل جهاز كان ناطر واستُعمل وهي مطفية. والمتصفح المسجّل دخول بيحتفظ بقرارو (سماح أو حظر) لما يتغيّر رقمو. ما في داعي حدا يفتح الويب قبلها. مطبّق على السعودية، وبنفس كود سوريا يلي ناطر د. محمد يشغّلو (gold-shop-app PR 72).
- الحماية مطفية بالمحلين حالياً.
- ~~الترتيب: كل جهاز يفتح الويب مرة قبل التشغيل~~ (ملغى 2026-12-26، v176).

## ٦١. التنقل: كبسة القسم والسحب وسؤال التجاهل — 2026-12-26 (طلب وموافقة د. محمد، تنفيذ كريستين، مدموج بـ claude/saudi-base (PR 71 بـ gold-shop-app و27 بـ gold-hub)، مو منشور)
- **النطاق:** تطبيق السعودية (gold-shop-app) وقاعدة البيانات (gold-hub)، أساسهما claude/saudi-base. دار دهب ما بيتغير عندها شي (كل التغيير مشروط بوضع السعودية).
- **كبسة القسم المفتوح** وهو جوا صفحة فرعية بترجّع صفحة وحدة. بالقاعدة الشريط السفلي صار يضل ظاهر بالصفحات الفرعية.
- **السحب:** بأول القسم بينقل للقسم المجاور (سحب لليمين = القسم يلي عاليسار)، وبالصفحة الفرعية سحب لليسار = رجوع.
- **النوافذ السفلية يلي فيها كتابة تغيّرت:** الكبس برا أو ✕ أو رجوع بيسأل «تجاهل التغييرات؟». سحب النافذة لتحت لتسكيرها انلغى بهالنوافذ لأنو كان بيتخطى السؤال. نافذة البيع بتضل تنحفظ مسودة متل قبل. ما بيشمل: المربعات الصغيرة بخانة وحدة، ولا زر «إلغاء».
- **الفحوص:** تطبيق المحل 579 ناجحة (16 متخطاة)، القاعدة 106 ناجحة (2 متخطيتين). ما انجرّب على جوال حقيقي.
- **باقي:** إصدار. الخرائط بتتجدّد لما يوصل الفرع لـ main (الخرائط من main).

## القاعدة: كبسة «فتح التطبيق» — 2026-12-26 (طلب د. محمد، تنفيذ كريستين، gold-hub PR 26 مدموج 2026-12-26، مو منشور)
- بصفحة المحل، بنفس صف «الاشتراك/الموظفين/أكتر» عأقصى اليسار. بتفتح نسخة الويب المنشورة للمحل (`shopWebApps` بـ `lib/src/shop_screen.dart` حسب رقم المحل؛ محل جديد بينضاف سطرو هنيك). بلا تعديل سيرفر. بتلغي فكرة «لايف» ومفتاح تشغيلها.
- طلب د. محمد تبين كل أرقام المحل للمطوّر بلا ما يعرف المحل: **ما انبنى** (بيخالف مفتاح «الدعم الفني» بـ §٦ يلي صاحب المحل معتمد عليه). الخصوصية متل ما هي.

- **الحالة:** gold-hub فرع `claude/project-thread-dswppq` (PR، مو مدموج ولا منشور). ترقية القاعدة **v016** (توسيع أسماء البنود بـ`shop_handoff` بس) مجرّبة محلياً، **مو مطبّقة على سيرفر القاعدة**؛ لازم تنطبّق (بموافقته) قبل النشر. معاينة: ملفات المشروع `hub-build/handoff-4/`.

## ٦٢. «عقود المحلات» بتتسجل لحالها (v017) — 2026-12-26 (طلب د. محمد وموافقته عالمعاينة، تنفيذ كريستين)
- **الحالة:** gold-hub PR 25 مدموج، وv017 **مطبّق على سيرفر القاعدة** 2026-12-26 بموافقة د. محمد. **مو منشور.** رفع الملف وفتحو ما انجرّبوا على Supabase حقيقي.
- **محل إلو باقة:** العقد من طريقة الدفع (`billing.kind`): «دائم» بلا تاريخ نهاية، والشهري نهايتو موعد الدفعة وبيلحق «سجّل دفعة». محفّزات بالسيرفر على `billing` و`shop_plans`.
- **محل بلا باقة (متل دار دهب):** عقدو يدوي متل ما هو. المحل المضاف من «محل جديد» (بعد v017) عقدو تلقائي كمان.
- **بإيد د. محمد:** الملاحظات، وملف العقد (PDF أو صورة، حتى 10 ميغا، bucket خاص `contracts`). ملفات العقود **مو داخلة** بـ«تصدير نسخة كاملة من القاعدة».
- **«محل جديد»:** انشالت خانة «نهاية العقد».
- العقد الشهري التلقائي ما إلو تنبيه «انتهاء عقد» لحالو: تنبيه الدفعة بيغطّيه.


## ٦٣. «صحة السيرفرات»: حسب البلد + تنظيف السجلات + نسخة كاملة (v177 / v018) — 2026-12-26 (طلب د. محمد وموافقته عالمعاينة، تنفيذ كريستين، **مدموج، ومطبّق على gold-saudi والقاعدة، ومنشور بقاعدة 0.0.27 ويب**)
- **القاعدة ← صحة السيرفرات:** «سيرفر القاعدة» فوق، وكبسة صغيرة الكل/سوريا/السعودية، وضغطة على محل متصل بتفتح صفحتو.
- **صفحة المحل:** تنظيف «تاريخ أسعار الذهب والدولار»، «سجل الدخول والجلسات»، «سجل المهام التلقائية»، مع الإبقاء على لا شيء/30/90 يوم. آخر سعر ذهب وآخر سعر دولار بيضلّوا دايماً، وجلسات آخر 30 يوم ما بتنمسح (بتحمل موافقة الجهاز). **المبيعات والشراء والزبائن والمخزون والقطع والورشة وسجل التغييرات ما بتنمسح أبداً**، وما في كبسة لمسح بيانات المحل (قرار د. محمد).
- **«تنزيل نسخة كاملة»:** ملف JSON بكل بيانات المحل (بشكل `restore_shop`)، **مو مشفّر**. ما انبنت كبسة استرجاع إلو.
- **صفحة سيرفر القاعدة:** الحجم، تنظيف تقارير الأعطال المحلولة وعدّادات الإشعارات وسجل المهام، نسخة من جداول القاعدة، و«مفتاح فتح النسخ» (انتقل من تطبيقات المحلات للقاعدة بطلبو؛ القسم العام لازم ينزل بإصدار تطبيقات المحلات ليشتغل).
- **السيرفر:** المحلات `v177` (`storage_clean`، `shop_export`، للمطوّر بس)، القاعدة `v018` (`hub_server_status`، `hub_server_clean`). مجرّبين محلياً على Postgres 16.
- **نسخ إعدادات المحل بالقاعدة** ضلّت متل ما هي (ما بتنمسح).
- **تحديث 2026-12-26:** v177 (PR 74، وPR 75 لـ claude/saudi-base) وv018 طبّقهم د. محمد من SQL Editor وتأكدنا. دار دهب **لسا بلا v177**. **قاعدة دائمة (طلب د. محمد):** أي تعديل سيرفر جديد لازم ينضاف كمان لـ claude/saudi-base، لأنو ملف تجهيز أي سيرفر جديد بيتبنى منو (`tool/server_setup.py`).

## ٦٤. أسعار الذهب للسعودية: السعر العالمي + تبويبا سوريا والسعودية بالقاعدة — 2026-12-26 (طلب وموافقة د. محمد، تنفيذ كريستين، gold-hub PR 29، منشور ويب 0.0.27)
- **الطلب:** أسعار السعودية من «هيئة المعادن السعودية» بدل الليرة اليوم. **ما لقينا** أي جهة سعودية رسمية بتنشر سعر ذهب (هيئة المعادن يلي بتنشر هي السورية، §34)، فوافق على السعر العالمي المجاني.
- **تطبيق السعودية** (`claude/saudi-base`، `world_gold.dart`) كان أصلاً بيقرأ `https://xaus.com/api/v1/spot` من الجهاز، فما تعدّل شي. الريال = دولار × 3.75، والشرا = المبيع، واسم المصدر مخبّى. xaus.com مجاني ومسموح تجارياً بلا ضمان، وبيطلب رابط بالصفحات العامة.
- **القاعدة:** صفحة «أسعار الدهب» فيها تبويب سوريا (متل ما كان) وتبويب السعودية (ريال للجرام لعيارات 24/22/21/18/14، والأونصة بالدولار والريال). بدون تعديل سيرفر، والحسبة وأسعار سوريا ما تغيّرت. أندرويد وويندوز ما تغيّروا.

## ٦٥. «المراسلة» بين المالك والموظفين — 2026-12-26 (طلب وموافقة د. محمد، تنفيذ كريستين، gold-shop-app PR 77 و78 على claude/saudi-base)
- بدل شاشة «يومي» للموظف (ملغى: الموظف أصلاً بيشوف مبيعات يومه بالرئيسية).
- الدخول: الاسم فوق ← «المراسلة»، ونقطة على الاسم عند رسالة جديدة. بلا زر طاير، وبلا ظرف بصفحة الموظفين.
- المالك بيراسل الكل بكل الأفرع. المدير وموظفين فرعه بيراسلو بعض وبيراسلو المالك. الموظفين ما بيراسلو بعض، ولا المدراء بعض.
- بيبين دور المرسل وفرعه. نص وصور مضغوطة ورسايل صوتية (نفس مسجّل ومشغّل «راسل الدعم»)، «يكتب الآن»، وعلامة القراءة ✓✓. المحادثة كلها مع صورها بتنمسح بعد ٢٤ ساعة من آخر رسالة، وفي عدّاد ظاهر.
- المرحلة ١ (خلصت، PR 77): حساب العرض.
- المرحلة ٢ (2026-12-26، بأمر د. محمد «ادمجيهم وانشريهم»): gold-shop-app PR 78 (v179) وgold-hub PR 32 مدموجين. ويب السعودية **1.3.32+46 منشور** على `saudibase/app/`. **v179 لسا مو مطبّق على `gold-saudi`** (واقف على v178، بانتظار تأكيد د. محمد)، فالمحلات الحقيقية ما بيطلع عندها شي لحتى ينطبّق وتنفتح الكبسة.
  - السيرفر: `chat_messages` و`chat_media` (base64) و`chat_typing`، RLS بلا سياسات، وكل شي عبر `chat_state/send/media/read/typing`. المسح مع كل استعمال، وكل ساعة بمهمة `chat-purge-hourly`. الحد 30 رسالة بالدقيقة.
  - الكبسة `staff_chat` مسكّرة لحتى تنفتح من القاعدة، ومكانها بقسم السعودية (الترتيب بيبين مع إصدار القاعدة الجاي).
  - التطبيق بيسأل السيرفر كل دقيقة، وكل ٤ ثواني والمحادثة مفتوحة.
  - الإشعار والتطبيق مسكّر: عبر القاعدة (`push`، نوع `notify`)، ولتطبيق الويب المثبّت بس. تطبيق أندرويد الأصلي ما عندو إشعارات لسا.
  - الأفرع مو على السيرفر الحقيقي لسا، فالمدير بيراسل كل الموظفين واسم الفرع ما بيبين.
  - بناء ويب السعودية: `flutter build web --release --base-href /saudibase/app/ --pwa-strategy=none --no-web-resources-cdn --dart-define=SHOP=saudi_base --dart-define=APP_BUILD=<رقم البناء>` بعد `SHOP=saudi_base dart tool/shop_identity.dart`.

## ٦٧. الجوال بالعرض + لغة التطبيق (v181) — 2026-12-26 (طلب د. محمد وموافقته عالمعاينة «ابنيهم الاتنين»، تنفيذ كريستين، تطبيق السعودية بس، gold-shop-app PR 80 وgold-hub PR 35 مدموجين بأمر د. محمد «ادمجي وانشري»، **v181 مطبّق على `gold-saudi`، وويب السعودية 1.3.34+48 منشور**؛ أندرويد لسا)
- **الجوال بالعرض:** تصميم للجوال لحالو، مو تبع الديسكتوب. الخانات بشريط على جهة بداية القراءة (يمين بالعربي)، وكل صفحة لوحين كل واحد بيتحرك لحالو. حدود الشاشة: العرض أكبر من الطول، والطول أقل من 500، والعرض أقل من 1200 (`lib/core/layout/landscape.dart`). التابلت والديسكتوب ودار دهب متل ما هنن.
- **اللغة:** أول سطر بالإعدادات ← «التطبيق»، عربي أو إنجليزي، لكل جهاز لحالو (ما بتنبعت للسيرفر)، والموظف يلي ما بيشوف الإعدادات بيطلعلو هالسطر كمان. الإنجليزي بيقلب اتجاه الشاشة.
  - **بيضل عربي دايماً:** الفاتورة (نظام الفوترة السعودي بيطلب العربي)، وكشف الحساب، وملفات التقارير، والنسخ الاحتياطية (`Terms.inArabic`)، والأسماء يلي كتبها المحل.
  - **لأي نص جديد:** بينكتب بالعربي جوّا `tr('…')` أو `tx(نص المحل, نص السعودية)`، والقيم `{0}`، وترجمتو سطر بـ `lib/l10n/en.dart`. الفحص `test/l10n/english_test.dart` بيوقع إذا انتسى نص.
  - لوحة المطوّر جوّا التطبيق ما ترجمناها، لأنها للمطوّر بس.
- **الكبسات (v181):** `phone_landscape` و`app_language`، برا الباقات، مفتوحين لكل محل لحتى ينقفلو من القاعدة. القاعدة 0.0.30 بتعرضهن لحالها أول ما ينطبّق v181 على سيرفر المحل، بلا إصدار جديد. وإذا v181 مو مطبّق، الميزتين مفتوحين بلا كبسة.

## ٧٠. كبسة الرجوع + تنبيه السعر والوزن + رسالة آخر اليوم (v184) — 2026-12-26 (طلب د. محمد وموافقته عالمعاينة «ابني»، تنفيذ كريستين، تطبيق السعودية بس، gold-shop-app PR 84 وgold-hub PR 38 مدموجين بأمر د. محمد «ادمجي وانشري»، **v184 مطبّق على `gold-saudi`، ومنشور: السعودية 1.3.37+51 ويب وأندرويد، والقاعدة 0.0.33**)
- **حارس الغلط** (`lib/features/sales/entry_guard.dart`): سؤال قبل الحفظ إذا سعر الغرام أبعد من 10٪ عن سعر اليوم (لسجلات اليوم بس)، أو الوزن أكبر من ضعف أتقل قطعة بآخر 90 يوم (محل بأقل من 20 سجل: فوق 200 غ). بالبيع والشرا والكسر. مفتاح `entry_guard`.
- **رسالة آخر اليوم:** جدول `day_summary`، خانة بالإعدادات للمالك، إشعار كل يوم بالساعة المختارة (افتراضي 22 الرياض) عبر دالة `push` بالقاعدة. مفتاح `day_summary`. الإشعار بيوصل عالويب بس (تطبيق الأندرويد ما فيه إشعارات).
- **كبسة الرجوع (ويب بس):** `app_config.web_skip_build` + `web_channel()`؛ القاعدة ← المحل ← أكتر ← الصيانة والنسخة ← «نسخة الويب». نشر أحدث بيلغي الرجوع لحالو. أندرويد وويندوز: بدهن إصدار جديد بالكود القديم.
- **⚠ من هلّق نشر ويب السعودية بيصير بـ** `python3 tool/publish_web.py saudi_base build/web <مسار ريبو الموقع>` (بيحتفظ بالنسخة يلي قبل بـ `app-prev/`)، وبعدها commit وpush للموقع. النشر القديم بالنسخ اليدوي ما بيحفظ نسخة للرجوع.
- **ترتيب السيرفر:** v184 انطبّق قبل v183 (الماسية). ملف الماسية لازم ياخد رقم بعد 184 ويرفع `server_version`. ما تجرّب: جوال حقيقي، وصول الإشعار، وتشغيل النسخة القديمة عالسيرفر الجديد.

## ٧١. موظفو القاعدة بصلاحيات (hub v023 + shop v186) — 2026-12-27 (طلب د. محمد وموافقته عالمعاينة، تنفيذ كريستين، gold-hub PR 39 وgold-shop-app PR 86، **منشور: القاعدة 0.0.34، سيرفر القاعدة v023، gold-saudi v186**)
- 27 كبسة تُعطى و11 للمدير وحده. الأسماء بمكان واحد: `lib/src/staff/perms.dart`، ونفسها بقيد `developers_perms_known` (v023) وبجدول `private.staff_acts` (v186). كبسة جديدة = الثلاثة معاً، والاختبار يقارن.
- القاعدة: `private.can(key, shop)` بكل سياسة؛ ما لا يُذكر مغلق. `HubPrefs.can(key)` للشاشة فقط، و`blockedByReadOnly(context, key)`: بلا مفتاح = للمدير وحده.
- سيرفر المحل: الموظف بلا حساب هناك. القاعدة توقّع تذكرة 10 دقائق (`shop_ticket`، سرّ لكل محل بالـ Vault)، والمحل له باب واحد `staff_call`. إيقاف كبسة يصل المحل خلال 10 دقائق. الربط من صفحة الموظفين (`staff_key_set` + `admin_staff_key`)، ويحتاج سيرفر محل 186.
- أي دالة `admin_*` جديدة يحتاجها موظف تُضاف إلى `private.staff_acts`، وإلا فهي مرفوضة له.
- سجل نشاط المحل يصل الموظف بلا أرقام دائماً، حتى لو كان الدعم يراها. ملاحظة الترخيص الداخلية لا تصله أبداً.
- أول دخول: دالة `staff-login` تعطي رمزاً لمرة واحدة يرسله المدير (بدل بريد الدعوة: حدّ البريد المجاني 2 بالساعة).
- **كيف انطبّق (2026-12-27):** لصقهما د. محمد من SQL Editor، لأن سؤال تأكيد Supabase لا يظهر عنده (متل v014/v015)، فلا يظهران بقائمة الـmigrations. انفحصت الدوال والسياسات بعدها: مطابقة للملفين.
- **انتبه:** gold-saudi كان رجع إلى رقم 178 صباح 2026-12-27 لأن `v178_support_always_visible.sql` (main، PR 85) انطبّق عليه بعد v184، ورقمه مكرر مع `v178_support_media`. v186 أعاد الرقم. أي ملف جديد لـ gold-saudi رقمه أكبر من 186.
- لم يُجرَّب بعد: دخول موظف حقيقي على موبايل.
- ترتيب النشر: v023 ثم الدوال `staff-login` و`push` و`check-dev-access`، ثم v186 على gold-saudi، ثم دمج الفرعين وإصدار القاعدة. دار دهب خارجها (لصق يدوي). لا يحتاج إصداراً لتطبيق المحل.
- الاختبارات: `supabase/tests/run.sh` بالقاعدة، `v186_hub_staff.sql` بالمحل، `test/staff_test.dart`.

## ٧٢. المزايا الماسية والأفرع وكل ما كان «قريباً» (v187 + v188 + v189) — 2026-12-27 (طلب د. محمد «نخلص كل شي» وموافقته عالمعاينات و«ادمجي وانشري»، تنفيذ كريستين، gold-shop-app PR 87 وgold-hub PR 40، **منشور: السعودية 1.3.38+52 ويب وأندرويد، القاعدة 0.0.35، وv187 وv188 وv189 (PR 88) مطبّقين على gold-saudi ومطابقين**)
- **الوحيد الباقي «قريباً»:** الفاتورة الضريبية (قراره: بتضل ظاهرة وما بتنبني هلق).
- **الماسية** (`lib/features/diamond/`): `wealth` ميزان الثروة، `shield` الدرع الذهبي، `expert_eye` القطع الراكدة، `opportunity` تنبيه السعر، `vip` كبار العملاء، `showcase` المعرض الحي، `album` الألبوم الخاص، `seasons` بوصلة المواسم. المفاتيح ما تغيّرت أسماؤها لما تغيّرت الأسماء الظاهرة. الشكل الموحد: `DiamondPage` (عمود عالموبايل، عمودين بالعرض وعلى الآيباد واللابتوب).
- **غيرها:** `stickers` الملصقات (كبسة اختيارية)، `piece_qr` رمز القطعة، دراسة الجدوى (مع `expenses`)، `price_screen` شاشة الأسعار: مفتوحة للكل، جوا «الأسعار»، واسمها «(مبدئي)» بقراره؛ أي تصميم جديد بينضاف بـ `boardDesigns` (`price_board.dart`) والاختيار بـ `show_links.design`. خانة الألبومات بالشاشة مع التصميم النهائي.
- **روابط بلا حساب:** `show_links` + `show_page(token)`: `#/tv/…` و`#/album/…` و`#/prices/…`. حذف الرابط بيسكّره فوراً. الزائر بيشوف القطع المعروضة بس.
- **الأفرع:** `branches` (ومعها مقارنة الأداء)، `branch_transfer`، `owner_panel`. مسكّرة = مخفية بلا قفل (كلامه). عدد الأفرع من الباقة (`planServerLimits`).
  - السجل بلا سطر بـ `branch_of` = للفرع الرئيسي، فالمحل بفرع واحد ما بيتغير عليه شي. الموظف: `branch_staff` (بلا سطر = الرئيسي، `branch_id` فاضي = كل الأفرع).
  - السيرفر نفسه بيخفي سجلات الفرع التاني عن الموظف المربوط. القطعة بتنتقل بس لما الفرع المستلم يأكد (`receive_transfer`).
  - **v190 (PR 89، السعودية 1.3.39+53، مطبّق ومطابق 2026-12-27):** المصروفات وإغلاق الصندوق والكسر والورش والطلبات صاروا حسب الفرع بنفس القاعدة (كلام د. محمد: كل فرع لحاله، والمالك بيشوف كل واحد أو التنين مع بعض). إغلاق واحد باليوم **لكل فرع**. «كل الأفرع» بالصندوق عرض بس، والإغلاق بعد اختيار الفرع.
  - v190 سكّر كمان قراءة سجل النشاط والمخزون الافتتاحي عن موظف فرع تاني (`log_visible`، `in_main_branch`)، ورسالة آخر اليوم صار فيها سطر لكل فرع.
  - أي جدول جديد بدو ينقسم حسب الفرع: ضيفيه لـ `private.branch_tables()` ومعه trigger `branch_claim` وسياسة `<جدول>_branch`، ولـ `_owned` و`_look` بـ `fake_branches.dart`، وفلتر `b.inView(id)` بالقراءة.
  - v189: المدير بيراسل موظفين فرعه بس.
- **المزامنة:** أي ميزة إلها جدول وبتنقرا بس وهي مفتوحة لازم تنضاف لـ `_readBy` بـ `supabase_backend.dart`، وإلا بتنفتح وجدولها ما بينقرا.
- **الاختبارات:** `test/data/pg_server.dart` = Postgres حقيقي ورا التطبيق (بدها `PGHOST`)؛ `branch_drill_test.dart` مالك وموظف على جهازين، `restore_drill_test.dart`. 11 سيناريو قديم (v100، v129، v130، v132 لـ v135، v147، v148، v151، v166) بيفشلوا من قبل هالشغل.
- **التطبيق عالسيرفر:** ملفات بيلصقها د. محمد من SQL Editor (متل §٧١). التالي لـ gold-saudi رقمه أكبر من 190.
- ما تجرّب: جوال وطابعة وتلفزيون حقيقيين.

## ٧٣. أدوات إضافية + إيميلي مطوّر ومالك (v191) — 2026-12-27 (طلب د. محمد وأمره بالنشر، تنفيذ كريستين، gold-shop-app PR 90 وgold-hub PR 41)
- «أدوات المحل» للأساسية، والباقي بخانة «أدوات إضافية»، بلا اسم باقة. الأجهزة من القاعدة بس بالسعودية. المطوّر يلي هو مالك بيشوف أدوات المالك إذا الأرقام مو مخفية عنه. القاعدة إلها جلسة لحالها بالمتصفح (web/own_session.js).
- منشور: السعودية 1.3.40+54 ويب وأندرويد، القاعدة 0.0.36. **v191 (إخفاء إيميل المطوّر) بيلصقه د. محمد بإيدو على gold-saudi؛ لسا ما تأكدنا.** خرائط Graphify ما تجددت.

## دار دهب 1.3.31: «الدعم الفني» الجديد + القاعدة 0.0.40 — 2026-12-30 (طلب د. محمد «انشري»، تنفيذ كريستين)
- **دار دهب 1.3.31+45** (تحديث صغير، أندرويد وويندوز وويب): دعم بجلسة (طلب، قبول، محادثة بصور وصوت ورد، إنهاء بيمسح المحادثة). للمالك بس. انبنى من المنشور (1.3.30) + الدعم بس، من فرع `release/dardahab-1.3.31`.
- **السيرفر:** د. محمد لصق ملف الإغلاق وملف `dardahab-support-v2.sql` (كلامه). بلا رفع `server_version()`.
- **لسا مو منشور لدار دهب:** إزالة «وضع الخصوصية» (PR 85) وتحديث الكبسات للتطبيق المفتوح (PR 81). هنّي على `main`، فأول إصدار جاي من `main` بينزّلهن: **لازم ينسأل د. محمد قبلو.**
- **انتبه:** ملف `20270117000000_dardahab_support_session.sql` على `main` إلو نفس رقم `v179_staff_chat` بفرع السعودية. ما بينطبّق على سيرفر السعودية.
- **القاعدة 0.0.40:** الصفحة الرئيسية بتقرا الأرقام لحالها كل دقيقة وهي ظاهرة، وأول ما ترجعلها. ما تجرّبت على بيانات حقيقية.
- **لسا:** خرائط Graphify ما تجدّدت بعد هالشغل.

## «الشكل»: فاتح / غروب / ليلي — دار دهب 1.3.32 + القاعدة 0.0.41 — 2026-12-31 (طلب د. محمد «نفذيها وانشريها» بعد المعاينة، تنفيذ كريستين)
- **الكبسة:** بيضاوية صغيرة بطرف سطر «الشكل» (متل فيديو الشمس والغروب والقمر). الكبسة بتمشي فاتح ← غروب ← ليلي ← غروب ← فاتح. كبسة على السطر نفسه بتفتح «مزامنة مع نظام الجهاز؟»، وتحت العنوان: «اضغط هنا للمزامنة مع نظام الجهاز».
- **الألوان:** الغروب خمري غامق محروق بالتطبيقين (رفض البرتقالي والأزرق). ليلي دار دهب فحمي، وليلي القاعدة متل ما كان.
- **دار دهب 1.3.32+46** (تحديث صغير، أندرويد وويندوز وويب): انبنى من المنشور (1.3.31) + الكبسة بس، من فرع `release/dardahab-1.3.32`. التعديل منقول على `main`. إزالة «وضع الخصوصية» وتحديث الكبسات للتطبيق المفتوح **لسا مو منشورين** (لازم ينسأل قبل أول إصدار من `main`).
- **القاعدة 0.0.41:** على `main`. ما في `SITE_TOKEN`، فانتشرت بـ `tool/publish_site.sh` من فرع `built`.
- **لسا:** خرائط Graphify ما تجدّدت بعد هالشغل. ما انجرّب على تلفون حقيقي.

## دار دهب: سجلات الأسعار بتضل آخر قيمة بس — 2026-12-31 (طلب د. محمد، تنفيذ كريستين، **جاهز، لسا ما انطبّق**)
- **الملف:** `supabase/migrations/20270301000000_dardahab_price_latest_only.sql` بفرع `claude/dardahab-price-cleanup-1231` (gold-shop-app، مو مدموج). بيلصقه د. محمد بإيده بـ SQL Editor تبع دار دهب. بيرفض أي سيرفر تاني.
- **شو بيعمل:** triggers على `price_snapshots` و`price_fetch_log` بتخلي آخر قيمة بس، وبتمسح سجل `cron.job_run_details` الأقدم من يوم. ما في شاشة بتعرض تاريخ الأسعار (`watchHistory` مو مستعمل).
- **ميزات الجود لدار دهب:** طلبها بنفس الرسالة، ناطرة قرارو: دار دهب على قاعدة الجود، ولا نقل الميزات لكود دار دهب الحالي.

## «الكود الأخير» ونقل الميزات — 2026-12-31 (قرار د. محمد، كتبتو كريستين)
- **التسمية:** أحدث كود اسمو **«الكود الأخير»** (أو «كود تطبيقي»، «تطبيقي للصياغ»)، مو «قاعدة الجود». أي كود تاني بيتسمّى باسم محلو.
- **كل شي جديد** بينضاف عالكود الأخير، والتطبيقات الجديدة بتنبنى منو.
- **المحل يلي استلم نسختو** بيضل على إصدارو، وأي ميزة بدو ياها بتنضاف على كودو لحالو (متل دار دهب هلق).
- **دار دهب:** بتنتقل إلها **الميزات بس**، على كودها. ما بتتغير هويتها ولا بتنبنى من الكود الأخير.
- **الجود:** لسا على الكود الأخير وما تسلّم، فبياخد كل تعديل. إذا انلغى (فهد ما رد)، بينشال اسمو وشعارو ويصير الكود الأخير بواجهة افتراضية ناطرة زبون جديد.
- **ملفات بتتحدّث مع كل إضافة أو تعديل على الكود الأخير:** البورتفوليو، ملفات الأسعار والاشتراكات والرسوم، دليل الاستخدام، ملف المميزات.

## البيع بالصوت، «أسعار اليوم»، البحث بالوزن — 2026-12-31 (طلب د. محمد «ابني كلشي وانشري»، تنفيذ كريستين)
- **الكود الأخير 1.3.48+62** (فرع `claude/latest-features-1231`، لسا مو مدموج بـ `claude/joud-pub-1230c` — **أي شغل جديد بينبنى منو**): انتشر ويب وأندرويد وويندوز على `aljoud/`، تحديث عادي.
- **دار دهب 1.3.33+47** (فرع `release/dardahab-1.3.33`، من 1.3.32 + التلات ميزات بس، بلا تغيير هوية): انتشر، تحديث عادي.
- **الملفات:** `lib/features/sales/voice/`، `lib/features/customers/price_today.dart` و`weight_search.dart`. المفاتيح `voice_sale`، `price_today`، `weight_search` مفتوحة افتراضياً؛ إغلاقها من القاعدة بدو `v203` بالسيرفر (اختياري، ما انطبّق).
- **الصوت:** ما انجرّب على تلفون حقيقي. على آيفون (ويب) غالباً مو متاح.
- **نشر ويب الكود الأخير:** سكربت `beforeinstallprompt` مو موجود بـ `web/index.html` بالريبو؛ لازم ينضاف على `build/web/index.html` قبل `publish_web.py` (متل النسخة المنشورة).
- **لسا:** مزايا الكود الأخير الباقية لدار دهب (العشر أدوات، العملة، صورة الحساب، المخزون، المعروضات + ملف سيرفر)، صفحة طلب التجربة، تحديث البورتفوليو والأسعار والدليل وملف المميزات.

## طلب التجربة — القاعدة 0.0.42 + صفحة `try/` — 2026-12-31 (معاينة موافق عليها، تنفيذ كريستين)
- **الصفحة العامة:** `dr-ajaj.github.io/try/` (ريبو الموقع). بتنادي `request_trial` على سيرفر القاعدة بالمفتاح العام.
- **ملف السيرفر:** gold-hub `supabase/migrations/20270120000000_v025_trial_requests.sql`، **لسا ما انطبّق** (بيلصقه د. محمد بـ SQL Editor). قبلها الصفحة بتعطي «تعذّر إرسال الطلب». محدود: رقم واحد باليوم، ٢٠ طلب بالساعة و٦٠ باليوم. انجرّب على Postgres محلي.
- **القاعدة 0.0.42:** على `main`، انتشرت بـ `tool/publish_site.sh` من فرع `built` (نفس توقيع 0.0.41). «ابدأ التجربة» بيفتح واتساب برسالة جاهزة وبيسجّل تاريخ البدء. رابط التجربة نفسه بيبعته د. محمد بإيده (ما في تطبيق تجربة عام لسا).
- **دار دهب وأدوات الكود الأخير:** النقل على كوده طلع كبير (الأدوات معتمدة على طبقة البيانات والسيرفر الجديدة)، والقرار بين بنائه من الكود الأخير بهويته أو النقل على كوده **ناطر د. محمد**.

## تعديلات «قاعدة البيانات» — القاعدة 0.0.43 + الكود الأخير 1.3.50 — 2027-01-01 (طلب د. محمد «نفّذي وانشري بلا أسئلة»، تنفيذ كريستين)
- **القاعدة 0.0.43** (`gold-hub` main): باقات السوق السوري، حذف دفعة/فاتورة، تاريخ إنشاء المحل والانضمام، بحث وطي القوائم، «ربط الكل» والربط التلقائي، مدة للرسالة، سحب التنبيه (حذف/مقروء/تذكير) وسجلّو، عيارات المحل، تنظيف تلقائي يومي، شريط الجهاز بلون الشكل، ليلي أسود، خلفيات مرسومة بالكود، «الثلج».
- **الكود الأخير 1.3.50+64** (`claude/latest-features-1231`، ويب `aljoud/` بس): العيارات حسب الباقة أو يدوي، الترجمة جاهزة (دالة `translate` منشورة على gold-saudi؛ باقي حساب Azure Translator من صاحب المحل).
- **دالة `push`** بالقاعدة نسخة 8: بترجّع التوكنات الميتة للمحل وبتسجّل سبب الفشل بـ`push_log.error`.
- **السيرفرات:** القاعدة `v026`، الجود `v204`، دار دهب ملف `supabase/dardahab/20270211_...` — بيلصقهن د. محمد بـ SQL Editor.
- **نقل المحل بين الأقسام:** بيغيّر البلد بالقاعدة (وبيشيل باقة السوق التاني) بس. **ما في نقل مجلدات:** محل «مجوهرات الجود» رقمه بالقاعدة `saudi_base` ومجلده `shops/al_joud`، والمجلدات على فرع الإصدار مو `main`، والبلد بالمجلد بيغيّر سلوك التطبيق.
- **التنظيف «0 سطر»:** طبيعي لما ما في سجل أقدم من المدة. «المستعمل» = حجم القاعدة × 2 (تقدير).
- خرائط Graphify ما تجدّدت بعد هالشغل.

## ترجمة على الجهاز + خلفية العصر الحية — 2027-01-01 (طلب د. محمد «انشري مباشرة»، تنفيذ كريستين)
- **الكود الأخير 1.3.51+65:** الترجمة بملف ينزل أول كبسة (موديلات Mozilla/Bergamot، MPL-2.0)، بلا حساب ولا مفتاح. دالة `mt` على سيرفر المحل بتمرّر الملفات. 16 لغة؛ بلا ne/so/am. الويب بس (أندرويد وويندوز الزر مخفي لحد ما ينضاف محرك أصلي). دالة `translate` (Azure) انلغت من الكود.
- **القاعدة 0.0.44:** العصر = مخمل خمري مع قماش بيج متحرك (`shaders/velvet.frag`)، والصناديق بعمق 3D خفيف بالأشكال التلاتة.

## القاعدة 0.0.45 (2027-01-01)
- شريط الموبايل السفلي شفاف شوي (`RaisedBox(glass: true)`، بلا ضبابية).
- رئيسية الموبايل: سطر واحد للسيرفرات (بيفتح خط السيرفر والسيرفرات وشبكة النداء وصحة المحلات)، أهم 3 من «تحتاج إلى إجراء»، والمال وأعمالي والمحلات وآخر الحركات مطوية. الآيباد/العرض الواسع ما تغيّر.
- السلاسة: خلفية العصر بتنرسم صورة وحدة لكل خطوة (`velvet.dart`)، وأندرويد بيطلب أسرع وضع للشاشة (`MainActivity.kt`).
- قرار د. محمد: الخلفية **ما بتوقف** وإصبعه على الشاشة.

## القاعدة 0.0.48 و0.0.49 (2027-01-01)
- 0.0.48: المخمل والثلج بينرسموا كل إطار بلا قراءة صورة من المتصفح (`toImageSync` كان سبب لاق الويب، وما بينستعمل بكل إطار).
- 0.0.49 (قرار د. محمد بعد المعاينة): القوائم بتطلع من تحت مربعها (موديل «الدرج») بحركة، وبتنمسك من الخط السفلي وبتنرمى فبتتسكر مع خضّة (`under_drawer.dart`)؛ لد رفيع حول السيرفرات (`live_border.dart`)؛ زر «العمق (3D)» بالإعدادات؛ وبالعرض والتابلت نفس القوائم المطوية بعمودين.

## القاعدة 0.0.51 (2027-01-02)
- سلاسة بلا تغيير بالشكل: المخمل ما بيحسب إلا الظاهر (الصورة نفسها بالبكسل، مفحوصة)، الخلفية بطبقة لحالها، وبالقوائم الصندوق ما بيميل إذا الإصبع عم يسحب.
- 0.0.52 (وافق د. محمد): على الشاشة العريضة «الإعدادات» و«الرسائل» بعمودين وأزرار بيضاوية بقياس واحد، و«خروج» زر رفيع وعريض بلا مربع. الموبايل متل ما كان.

## القاعدة 0.0.53 — انترو الدخول واسم Database (2027-01-02، وافق د. محمد بعد المعاينة)
- انترو عند الفتح مرة بالتشغيل، 2.8 ثانية + تلاشي (`gold-hub/lib/src/intro.dart`): صباح موجة بتعبّي الألماسة، العصر قماشتين (بيج وخمري) بيلفّوا حوالين الجوهرة وبينفردوا ويروحوا، ليلي خيط ضو بيرسمها. بالويب بيبلّش بعد تحميل الصفحة. بينقطع إذا الجهاز طالب تقليل الحركة.
- الاسم بالإنجليزي **Database** (اختاره د. محمد) بخط Great Vibes بالانترو، وهو اسم الأيقونة والتبويب (أندرويد، ويب، iOS). العناوين العربية جوّا التطبيق وصفحة التنزيل واسم مثبّت ويندوز متل ما كانوا.
- «تخطّي الانترو بكبسة» انعرض وما انبنى (ما ردّ عليه).

## القاعدة 0.0.54 — الانترو والرجوع والشريط التحتي (2027-01-02، طلب د. محمد و«انشري بلا معاينة»)
- الانترو بس بالفتح الجديد: أندرويد ما بيعيده إذا النظام سكّر التطبيق بالخلفية ورجّعه (`savedInstanceState`، قناة `hub/app`).
- 0.0.55 (تصحيح د. محمد): بعد مسح التطبيق من الخلفية الانترو **بيطلع**، حتى عالويب، متل تطبيق المحلات؛ انشالت مهلة الـ6 ساعات. الويب ما بيعيده بس إذا المتصفح نفسه رمى الصفحة (`document.wasDiscarded`).
- الرجوع: بيطلع من المفتوح، بعدين للرئيسية، ومنها بس برّا التطبيق؛ وعلى أندرويد التطبيق بيضل بالخلفية (`moveTaskToBack`).
- شريط الموبايل: علامة الصفحة بتنساب بتموّج بين الأزرار، والسحب عليه بيقلّب الصفحات، بلا ومضة الكبس (`FloatingNav` بـ `shell/nav.dart`). الشريط الجانبي (العرض والتابلت) ما تغيّر.

## دار دهب 1.3.35: رسالة واتساب مع الفاتورة — 2027-01-01 (طلب د. محمد و«انشر»، تنفيذ كريستين)
- تحديث صغير (اختياري): أندرويد وويندوز وويب. رسالته بتنكتب مع صورة الفاتورة وفيها اسم الزبون (`invoice_message` بـ `shops/dar_dahab/shop.json`). على ويندوز (للزبون إله رقم) التطبيق بيلزق الصورة والرسالة لحالو وما بيكبس إرسال. **ما انجرّب على واتساب حقيقي.**
- الكود على فرع `release/dardahab-1.3.35` بـ gold-shop-app (مبني فوق 1.3.34). **`main` متأخر عن المنشور**: أي شغل جاي لدار دهب يبني فوق هالفرع.
- النشر التلقائي للموقع فشل بهالمرة، فانرفعت النسخة من الجلسة على `dardahab/` بس.
- خريطة `maps/dar-dahab` ما انعادت.

## نشر دار دهب لما مفتاح الموقع `SITE_TOKEN` مرفوض — 2027-01-01 (د. محمد: «دبري حالك»، ما يتطلب منه يجدده)
بتعملها الجلسة بنفسها، بعد «انشر» منه:
1. على فرع الإصدار: commit مؤقت يخلي job `publish` بـ `release.yml` هيك `if: false`، وتشغيل الـworkflow، وبعدها إرجاع الـcommit.
2. تنزيل ملفات المسودة `staging-<run id>` (APK، ملفات ويندوز، `web.tgz`) عبر `gh api`.
3. بنسخة من `main`: تشغيل `distribution/scripts/update_manifests.py` بنفس خيارات الـworkflow.
4. بنسخة من repo الموقع: تعديل `<slug>/` بس (`latest.json`، `dl/`، `app/`)، و**commit عادي بلا force push** حتى ما تنمسح تطبيقات تانية.
5. commit ملفات `distribution/` على `main` بـ `[skip ci]`، والتأكد إنو نشر GitHub Pages نجح.
