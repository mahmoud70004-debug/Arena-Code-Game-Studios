# PSL Handover Context (formerly Hermes Studio)

Canonical context for the next agent. Source: `hermes_studio_handover.txt`
(2026-11-27), renamed Hermes → PSL. The Arabic original is preserved below;
the English summary above it is the working reference.

## English summary

**Goal:** a full personal development platform in Python that runs smoothly on a
phone via Pydroid 3 (Android), giving a free, continuous Claude Code / Codex-like
experience to build and test projects (especially games and apps) with persistent
state, memory and files across app restarts.

**Environment (hard constraints):**
- Android phone, Pydroid 3, Python 3.13.
- `openai` package is **banned** (fails to build `jiter` via maturin — no wheels
  for `cpython-313`). Only external dependency: **httpx** (REST + tool calling +
  retry on 429/5xx).
- Provider: TokenRouter `https://api.tokenrouter.com/v1` (OpenAI-compatible).
  Default model: `deepseek/deepseek-v4.1-flash-1017-free` (tested, working).
- Optional GitHub sync via REST API (`GITHUB_TOKEN`/`GITHUB_REPO`/`GITHUB_BRANCH`).

**Design rules (red lines):**
1. 100% free-form conversation — no command system, no task lists (rejected).
2. Interactive first-run setup wizard (API key required; base URL/model with
   Enter-accept defaults; GitHub optional) → saved to `.env`.
3. Continuous session, no cold starts — atomic writes to `.hermes_data/`
   (`state.json`, `memory.md`, `ui_messages.json`, `activity.log`, `artifacts/`),
   background memory compression.
4. Local web UI at `http://127.0.0.1:8765` (dark RTL Arabic, mobile-responsive,
   model status, real image/file attach → `inbox/`), terminal input in parallel.
5. Model/tool loop on a background thread; save after every tool; periodic UI refresh.

**Layout:** `.env`, `workspace/` (sandboxed), `inbox/`, `.hermes_data/`.
**Tools:** `list_files`, `read_file`, `write_file`, `list_inbox`, `import_asset`,
`run_python`, `github_upsert`.

**Status at handover:** httpx installed; TokenRouter + DeepSeek model tested live;
setup wizard + free chat + web UI + attach + atomic persistence built.
**Next:** receive the full code file, review, continue improving.

**Priorities for the next agent:** (1) keep free-form + stdlib/httpx only;
(2) improve mobile visual UX (code rendering, image preview, workspace explorer,
in-UI settings); (3) smarter image/file handling (Base64 to vision models,
auto-extract); (4) resume incomplete tasks after interruption.

---

## النص الأصلي (العربية)

وثيقة نقل السياق والمواصفات الكاملة لتطوير منصة (Hermes Studio) — Handover Context &
Architecture Brief for Next AI Agent

ملاحظة هامة للوكيل المستلم: هذه الوثيقة تلخّص بالكامل تاريخ المحادثة، البيئة
التشغيلية، القرارات التصميمية المعتمدة والمرفوضة، والبنية الحالية للتطبيق.

### 1. الهدف العام للمشروع

بناء منصة تطوير شخصية متكاملة بلغة بايثون تعمل بسلاسة على الهاتف المحمول عبر
تطبيق (Pydroid 3) على نظام أندرويد، وتوفّر تجربة عمل حرة ومستمرة شبيهة بأدوات
(Claude Code) و(Codex) و(Hermes)، بحيث يتمكن المطور من بناء واختبار مشاريعه
(خاصة الألعاب والتطبيقات) والتواصل مع النموذج بحرية تامة، مع حفظ مستمر
للحالة والذاكرة والملفات دون فقدان السياق عند إغلاق التطبيق أو العودة إليه لاحقاً.

### 2. البيئة التشغيلية والقيود التقنية (مهم جداً)

- المنصة والجهاز: هاتف أندرويد يعمل عليه تطبيق (Pydroid 3) بإصدار Python 3.13.
- قيود الحزم على Pydroid 3:
  - تم استبعاد مكتبة (openai) الرسمية نهائياً لأن تثبيتها يفشل على Pydroid 3
    أثناء بناء حزمة (jiter) عبر (maturin) بسبب عدم توفر عجلات جاهزة (wheels)
    للمعمارية (Unsupported platform: cpython-313).
  - المكتبة الخارجية الوحيدة المعتمدة والمثبتة حالياً هي (httpx) للتواصل
    المباشر مع واجهة البرمجة (REST API) مع دعم استدعاء الأدوات (Tool Calling)
    وإعادة المحاولة التلقائية عند أخطاء الشبكة أو الضغط (429 / 5xx).
- مزود الذكاء الاصطناعي والنموذج:
  - المزود: TokenRouter عبر الرابط القياسي: https://api.tokenrouter.com/v1
    (واجهة متوافقة مع معيار OpenAI Chat Completions).
  - النموذج الافتراضي الذي تم اختباره وتأكيد عمله بنجاح:
    deepseek/deepseek-v4.1-flash-1017-free
- التكامل الاختياري مع GitHub: دعم رفع وتحديث الملفات مباشرة إلى مستودع GitHub
  عبر GitHub REST API باستخدام (GITHUB_TOKEN) و(GITHUB_REPO) و(GITHUB_BRANCH)
  دون الحاجة لتثبيت أداة git خارجية على الهاتف.

### 3. القرارات التصميمية المعتمدة والخطوط الحمراء (UX & Design Rules)

1. التواصل الحر المباشر 100% (رفض تام لنظام الأوامر وقوائم المهام): في نسخة
   أولية تم اقتراح واجهة تعتمد على أوامر نصية وقوائم مهام يدوية (مثل goal / task /
   done / run)، وقد رفضها المستخدم بشكل قاطع. القرار النهائي: يجب أن يكون التواصل
   مع النموذج حراً ومباشراً باللغة الطبيعية فور التشغيل (مثل Claude Code وCodex).
2. معالج إعداد داخلي تفاعلي عند أول تشغيل: يطلب مفتاح TokenRouter API Key
   (إجباري)، رابط المزود Base URL والنموذج Model (بقيم افتراضية جاهزة)، وبيانات
   GitHub (اختيارية). يتم حفظ جميع البيانات تلقائياً في ملف (.env).
3. استمرارية الجلسة والحفظ المتنوع في الخلفية: يتم حفظ السياق والذاكرة وحالة
   الأصول وسجل الرسائل تلقائياً في مجلد (.hermes_data/) باستخدام الكتابة الذرية
   (Atomic Write عبر ملف مؤقت ثم استبداله). يتم ضغط وتحديث الذاكرة المستمرة
   (memory.md) تلقائياً في الخلفية.
4. واجهة ويب محلية أنيقة + زر إرفاق الصور والملفات: خادم ويب محلي خفيف مدمج في
   بايثون (ThreadingHTTPServer) على العنوان http://127.0.0.1:8765 — تصميم داكن
   مريح باللغة العربية (RTL) متجاوب مع شاشة الهاتف، مع مؤشر حالة النموذج، وزر
   حقيقي لإرفاق الصور والملفات يرفعها إلى مجلد (inbox/)، مع بقاء الإدخال المباشر
   من الطرفية متاحاً بالتوازي.
5. العمل في خلفية أندرويد: يتم تنفيذ طلبات النموذج وحلقات استدعاء الأدوات في خيط
   خلفي منفصل (Background Thread) عن خادم الواجهة، مع حفظ الحالة بعد كل أداة
   وتحديث الواجهة دورياً.

### 4. البنية الحالية للملفات والأدوات داخل المشروع

- .env : يحفظ مفاتيح الربط وإعدادات المزود وGitHub تلقائياً.
- workspace/ : مجلد العمل المعزول الذي ينشئ فيه النموذج ملفات المشروع ويعدّلها
  ويشغّلها بأمان (مع منع الخروج خارج هذا المسار).
- inbox/ : مجلد استقبال الصور والملفات المرفقة من المستخدم عبر زر الرفع في الواجهة.
- .hermes_data/ : مجلد البيانات المستمرة ويضم: state.json، memory.md،
  ui_messages.json، activity.log، artifacts/.

- الأدوات المتاحة للنموذج حالياً (Tools): list_files، read_file، write_file،
  list_inbox، import_asset، run_python، github_upsert.

### 5. الوضع الحالي عند التوقف

- تم تثبيت مكتبة (httpx) على Pydroid 3 بنجاح.
- تم اختبار الاتصال الفعلي بنموذج (deepseek/deepseek-v4.1-flash-1017-free) عبر
  TokenRouter، وأثبتت التجربة نجاح الاتصال واستجابة النموذج بشكل سليم.
- تم إعداد النسخة المحدثة التي تجمع بين: معالج الإعداد الأولي، الحوار الحر،
  واجهة الويب المحلية، زر إرفاق الملفات/الصور، والحفظ الذري المستمر.
- الخطوة التالية مباشرة: سيقوم المستخدم بإرفاق ملف الكود الكامل الحالي، لتتولى
  مراجعته ومواصلة تطوير المنصة وتحسينها.

### 6. أولويات التطوير المقترحة للوكيل القادم

1. الحفاظ الصارم على مبدأ التواصل الحر (بدون أوامر أو قوائم مهام مفروضة) وعلى
   الاعتماد على مكتبات بايثون القياسية + httpx فقط.
2. الارتقاء بجودة الواجهة البصرية وتجربة الاستخدام على الهاتف (تحسين عرض
   الرسائل والأكواد، معاينة الصور والملفات المرفقة، عرض مستكشف بسيط لملفات
   workspace، أو إمكانية تعديل الإعدادات من داخل الواجهة بسهولة).
3. تعزيز التعامل الذكي مع الصور والملفات المرفقة (دعم إرسال الصور بصيغة Base64
   للنماذج البصرية أو استخراج البيانات من الملفات المرفوعة تلقائياً).
4. تقوية الاستمرارية على أندرويد بحيث إذا انقطع الاتصال أو أُعيد تشغيل السكربت
   أثناء مهمة طويلة، يتمكن الوكيل من اكتشاف آخر حالة غير مكتملة واستئنافها بسلاسة.
