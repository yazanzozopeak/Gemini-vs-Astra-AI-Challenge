# مقارنة السيارة الرياضية / Sports-car comparison

## النتائج المقاسة

| القياس | Gemini 4 Argon | GPT-6.3 Astra |
|---|---:|---:|
| Model ID | google/gemini-4-argon-vertex | openai/gpt-6.3-astra |
| تاريخ التشغيل (UTC) | 2026-12-27 10:14:49 | 2026-12-27 10:58:31 |
| وقت الطلب (ثانية) | 287.412 | 248.570 |
| استهلاك حصة Kaggle (USD) | 0.425284 | 0.719160 |
| Input / Output tokens | 446 / 21175 | 400 / 17899 |

Astra أسرع بـ38.842 ثانية. Gemini أقل استهلاكاً بنسبة (0.719160−0.425284)/0.719160 = 40.8638%. القياس من [Gemini Metrics](metrics/Gemini-Car-Metrics.json) و[Astra Metrics](metrics/Astra-Car-Metrics.json)، وليس من وقت الفيديو أو لوحة رصيد مقربة. لا دفع خارجي. اختلاف عدد التوكنات مع تطابق النص متوقع بسبب tokenizer مختلف.

### بصمات الأصل
- كلا البرومتين نفس 1961 بايت، SHA-256 `9c371c6346d233135c618ff07e4122f53fb85e138b63e5b10ee8ccf31f719ed4`.
- Gemini raw HTML `b98c915442b44ee996b1cfe3f887a72b34aaa2616657ec5cdf510c8f0f3b129e`.
- Astra raw HTML `18aedf64931ad610546ef6dbaa8b19c5e376b9c2c4b2f57a5c32fd8af54602e4`.
- كلا الملفين الكاملين مطابقان للرد الخام؛ لم يُصلح شيء.

## التقييم الوظيفي والبصري

| الاختبار | Gemini | Astra |
|---|---|---|
| هندسة 3D | جسم منحني، أسطح بارامترية ومواد منفصلة | جسم هندسي متعدد الأجزاء مع فتحات كبيرة ومواد منفصلة |
| الدوران والتقريب | OrbitControls ودوران تلقائي، لمس وقرص | OrbitControls ودوران تلقائي، لمس وقرص |
| الألوان | 6، ألوان الأبواب تتغير | 6، ألوان الأبواب تتغير |
| الأضواء | إضاءة أمامية وخلفية قابلة للتبديل؛ حزم مثلثة مبالغ بها | إضاءة أمامية وخلفية قابلة للتبديل؛ أقل بروزاً على خلفية فاتحة |
| الأبواب | تتحرك حول مفاصل Y/Z، بعض الفواصل بارزة | بابان يتحركان على مفاصل، واضحان من الخارج |
| المقصورة | مقاعد، مقود، لوحة، كونسول؛ داكنة، المقود كبير من الداخل | مقاعد، مقود، عدادات وكونسول أكثر قابلية للقراءة ولكن مبسطة |
| الهاتف 390×844 | 11 تحكماً ضمن الشاشة؛ قص السيارة ملحوظ في الوضع الابتدائي | 11 تحكماً ضمن الشاشة؛ السيارة كاملة ابتدائياً وعند reset وقد تُقص عند التقريب |
| إعادة المنظور | Exterior View | Reset view يعيد الكاميرا، لا يلغي اللون أو الأبواب |
| شعار | اسم سيارة مبتكر | رمز SVG على شكل V؛ قد يخالف شرط منع الشعارات حرفياً |

هذه ملاحظات موثقة من الاختبار السابق. لا ادعاء بمطابقة WCAG أو نجاح على كل هاتف فعلي. الواقعية والجمال تقييم تحريري وليس مقياساً علمياً. لم يظهر خطأ JavaScript في جلسة التحقق بعد توفير ملفات Three.js المثبتة الإصدار بشكل متطابق؛ تعطل CDN في إحدى المحاولات الأولية وجرى توفير ملفات npm الأصلية دون إصلاح كود النموذج.

## أدلة الفحص
- [Gemini desktop capture interactions](evidence/gemini-verified-capture-results.json) و[mobile layout](evidence/gemini-mobile-results.json).
- [Astra desktop capture interactions](evidence/astra-verified-capture-results.json) و[mobile layout](evidence/astra-mobile-results.json).
- صور الواجهة من الردود الأصلية، ولقطات Kaggle من قراءة خلايا محفوظة لاحقاً، لا تصوير لحظي لطلب النموذج.
- الإطارات الأصلية (من مقطع 413 إطاراً/30fps): exterior 0، rear 112، doors 298، interior 387. غيّرنا حجم الصور فقط، دون إعادة تصميم النتائج. اختُبرت الإضاءة الخلفية في زاوية خلفية، لا تدقيق شامل لكل زاوية.
- رابط [Three.js MIT license](https://github.com/mrdoob/three.js/blob/r160/LICENSE).

English summary: both models produced complete procedural Three.js documents with six paints, orbit/zoom, light toggles, animated doors and a driver view. Gemini's stronger curves and dramatic lamps are distinct from Astra's geometry and brighter studio. Gemini's initial phone framing clips the car; Astra's close zoom may clip it and its V-shaped badge may breach the no-logo constraint. These are bounded observations, not a score or general winner.

## New local verification (29 December 2026)

Both original files served on localhost with the official pinned package (downloaded from npm, core module byte-matched to jsDelivr) using a Chromium headless software renderer and routing only the original library URLs. [Desktop control smoke check](evidence/local-desktop-control-check.json): both canvases rendered, 11 controls each and doors state changed, no console errors. [First smoke attempt](evidence/local-smoke-check.json): Gemini emulated portrait mobile passed pixel-change check; element-screenshot stabilization timed out on three cases, including Astra mobile, not an inference result or proven model error. The earlier saved mobile test remains evidence for both.
