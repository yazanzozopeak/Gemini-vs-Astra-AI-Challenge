<div align="center">

<img src="assets/banner/episode01.webp" alt="نتيجتا السيارتين الأصليتان من Gemini 4 Argon وGPT-6.3 Astra" width="100%">

# Gemini vs Astra — تحديات الذكاء الاصطناعي | ZoZoPeaK AR

**برومت واحد. نموذجان. تجربتان قابلتان للتحقق.**

![Three.js](https://img.shields.io/badge/Three.js-0.160.1-138A9E)
![Python](https://img.shields.io/badge/Python-3.12-D4AF37)
![Trials](https://img.shields.io/badge/Official%20attempts-4-0B2545)
![Store tests](https://img.shields.io/badge/Store%20tests-33%2F33%20each-138A9E)

[English documentation](README.en.md) · [قناة يوتيوب](https://www.youtube.com/@zozopeakar) · [ZoZoPeak Labs](https://zozopeaklabs.pages.dev/)

</div>

## عن الحلقة

هل يستحق أن تختار نموذجاً أغلى أو أسرع؟ اختبرنا نموذجين في تصميم سيارة رياضية تفاعلية من الصفر وإصلاح متجر Python يحتوي على أخطاء منطقية. هذه مستندات الحلقة الأولى، وليست اختباراً شاملاً للذكاء أو توصية تجارية. أُجريت المحاولات الرسمية في 27 ديسمبر 2026.

**الحلقة:** سيُضاف رابط الفيديو هنا عند نشره.

## ابدأ من هنا

| التحدي | المطلوب | جرب بنفسك |
|---|---|---|
| 🚘 السيارة ثلاثية الأبعاد | تصميم وتفاعل من برومت فقط | [التحدي والملفات](01-sports-car/README.md) |
| 🛒 المتجر | اكتشاف وإصلاح أخطاء وظيفية | [نسخة التحدي والتعليمات](02-store-debugging/README.md) |
| 🔍 التحقق | المدخلات والأدلة وقيود القياس | [المنهجية](docs/methodology.md) · [إعادة التجربة](docs/reproduction-guide.md) |

## 01 — السيارة الرياضية

| Gemini 4 Argon | GPT-6.3 Astra |
|---|---|
| ![AETHEL V10](01-sports-car/screenshots/gemini-exterior.webp) | ![VEYRA S6](01-sports-car/screenshots/astra-exterior.webp) |
| [ملف HTML الأصلي](01-sports-car/gemini/Gemini-Car.html) | [ملف HTML الأصلي](01-sports-car/astra/Astra-Car.html) |
| [البرومت](01-sports-car/prompts/Gemini-Car-Prompt.txt) | [البرومت](01-sports-car/prompts/Astra-Car-Prompt.txt) |

| القياس | Gemini 4 Argon | GPT-6.3 Astra |
|---|---:|---:|
| وقت الطلب | 287.412 ثانية | 248.570 ثانية |
| استهلاك حصة Kaggle | $0.425284 | $0.719160 |
| Input / Output tokens | 446 / 21,175 | 400 / 17,899 |

في هذه المحاولة كان Astra أسرع بـ **38.842 ثانية**، وGemini أقل استهلاكاً بـ **40.86%** من استهلاك Astra. [المقارنة التفصيلية](01-sports-car/comparison.md) تعرض الحدود والأدلة؛ الجمال البصري تقدير تحريري.

## 02 — متجر Cedar Cart

[حمّل النسخة الأصلية](02-store-debugging/original-store/store.py) و[تعليمات النموذج](02-store-debugging/prompts/Store-Challenge-V2-ModelInput.txt). جرب إصلاح الأخطاء قبل فتح النتائج أدناه.

<details>
<summary>⚠️ إظهار النتائج الرسمية (حرق التحدي)</summary>

| القياس | Gemini 4 Argon | GPT-6.3 Astra |
|---|---:|---:|
| الأخطاء المستهدفة المكتشفة والمصلحة | 10/10 | 10/10 |
| الاختبارات الرسمية | 33/33 | 33/33 |
| الوقت | 94.912 ثانية | 83.699 ثانية |
| استهلاك حصة Kaggle | $0.147780 | $0.298512 |

![اختبار الخصم المكرر على Gemini](02-store-debugging/screenshots/gemini-discount.webp)

العيوب الإضافية خارج التقييم الرسمي، ومنها قابلية تغيير سجل الفاتورة بعد الشراء، وليست دفعاً حقيقياً. [التفسير والمقارنة والأدلة](02-store-debugging/comparison.md).

</details>

## شغل النتائج محلياً

```bash
git clone https://github.com/yazanzozopeak/Gemini-vs-Astra-AI-Challenge.git
cd Gemini-vs-Astra-AI-Challenge
python3 -m http.server 8000 --bind 127.0.0.1
```

افتح [Gemini](http://127.0.0.1:8000/01-sports-car/gemini/Gemini-Car.html) أو [Astra](http://127.0.0.1:8000/01-sports-car/astra/Astra-Car.html). يلزم WebGL واتصال بالمكتبة المثبتة الإصدار من jsDelivr. لا مفتاح API. أما المتجر فمشروع Python محلي معزول، دون خدمات أو دفعات حقيقية. اتبع [دليل التشغيل](docs/reproduction-guide.md) والأوامر في README الخاص بالمتجر. نفّذ مخرجات النماذج فقط في بيئة تجريبية منفصلة.

## المصداقية

نفس البرومت حرفياً، محاولة واحدة لكل نموذج ولكل تحدٍّ، ولم نصلح إجابات النماذج. الأرقام هي استهلاك من حصة Kaggle المجانية لا فاتورة دفع. لا يوجد فائز عام. اللقطات من النتائج الفعلية وواجهات الاختبار المحفوظة، وليست صوراً مولّدة لتزييف النتيجة. [المنهجية](docs/methodology.md) · [Kaggle](docs/kaggle-guide.md) · [الأرقام](docs/results.md) · [الأسئلة الشائعة](docs/faq.md).

**ZoZoPeak Labs** مشروع قادم للتجارب والأدوات العملية. هذا مستودع تعليمي مستقل من ZoZoPeaK AR، وليس برعاية Google أو OpenAI أو Kaggle.

[الحقوق والتراخيص](LICENSE) · [سجل التغييرات](CHANGELOG.md)
