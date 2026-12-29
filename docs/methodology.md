# المنهجية / Methodology

تاريخ المحاولات الرسمية: 27 ديسمبر 2026. نموذج واحد في كل طلب، محاولة واحدة لكل نموذج ولكل تحدٍّ، مدخل متطابق بايتاً ببايت في كل تحد. المعرفان كما ظهرا في Kaggle:
- `google/gemini-4-argon-vertex`
- `openai/gpt-6.3-astra`

## المدخل والمخرج
- السيارة: ملف HTML خام كامل دون تعديل أو استخراج سياج. نفس البرومت من [الملفات](../01-sports-car/prompts/Gemini-Car-Prompt.txt)؛ سجل SHA-256 بجانب القياسات.
- المتجر: طلب واحد مستقل يتضمن المواصفات والكود الأصلي والمثال. نفس [ModelInput.txt](../02-store-debugging/prompts/Store-Challenge-V2-ModelInput.txt)، دون عدد الأخطاء أو الاختبارات المخفية أو مرجع الإصلاح. استخراج ملف Python من الرد كما أُعيد دون إصلاح. التقييم في Python 3.12.16.
- الوضع الافتراضي لكل مزود. لم يتلق أي نموذج نتيجة المنافس. في المتجر حد المحاولة 600 ثانية، لا أدوات خارجية. هذه ليست قياسات لمجموعة كبيرة من المدخلات أو قياسات latency محضة.

## كيف تم التحكيم؟
- السيارة: التحقق من WebGL الحقيقي وتفاعلات الماوس والتقريب واللون والأضواء والأبواب والمقصورة، ومنفذ هاتف محاكى 390×844. جودة الشكل ملاحظة تحريرية، لا درجة موضوعية. وفرت ملفات npm الأصلية عند فشل CDN دون تعديل الكود.
- المتجر: 10 اختبارات لعشرة جذور مستقلة، و23 اختبار حماية، المجموع 33. الأصل 23/33، والمرجع 33/33. النموذجان 33/33؛ الاكتشاف من تحليل الإجابة والإصلاح من الاختبار. اختبارات ما بعد التحدي خارج القياس المجمد. [تفاصيل](../02-store-debugging/comparison.md).
- عزل التنفيذ الأصلي: Python مع network namespace وبيئة دون ملفات الحساب؛ لا حسابات أو متاجر أو مدفوعات. لا ينفذ نموذج في إعادة اختبار الملفات المحلية.

## أدلة القياس
الصور من نواتج النموذج الفعلية والتسجيلات المحلية. لقطة Kaggle هي فحص لاحق للخلايا والنتائج المحفوظة، وليست لحظة تنفيذ النموذج الأصلية. لا نعيد تمثيلها كتسجيل تاريخي. يوضح سجل المصادر في كل تحدٍ ما استُخدم. السجلات الكاملة الخاصة والفيديوهات الضخمة غير مضمنة، لتقليل الحجم وحماية الخصوصية. ملفات القياس والصور المقتطعة بدون بيانات الحساب، والأصول البرمجية محفوظة.

`cost_usd` استهلاك من الحصة المجانية المقدرة بالدولار وقت التجربة، وليس دفعاً فعلياً أو سعراً عالمياً للنموذج. `elapsed_seconds` زمن الطلب الفعلي حول الاستدعاء لا backend latency. لا فائز عام.

## English
One independent request per model per challenge, identical raw prompt bytes and default provider settings. Car HTML and extracted store code were retained, not repaired. Store score was frozen before inference (10 targeted cases + 23 guards); seven supplementary findings remain outside the score. Visual quality is editorial, phone viewport simulation is not device compatibility testing, four requests are not a population-wide benchmark. Saved Kaggle cell views are subsequent inspection, not a reconstruction of past live execution. Dollar figures are consumption of free benchmark quota and are not invoices.
