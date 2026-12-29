# دليل إعادة التجربة / Reproduction guide

## 1. معاينة السيارة
```bash
git clone https://github.com/yazanzozopeak/Gemini-vs-Astra-AI-Challenge.git
cd Gemini-vs-Astra-AI-Challenge
python3 -m http.server 8000 --bind 127.0.0.1
```
افتح مسار HTML المذكور في [README السيارة](../01-sports-car/README.md). جرّب الألوان الستة، الأضواء، فتح الأبواب، الدوران التلقائي، عرض السائق وإرجاع الكاميرا. افحص Console؛ جرّب عرض 390×844. لا حاجة إلى حساب أو نموذج أو API. يتطلب اتصال Three.js CDN وإمكان WebGL.

## 2. متجر Python
ابدأ من [تحدي المتجر](../02-store-debugging/README.md) قبل رؤية الحلول. Python 3.12، المكتبة القياسية. شغّل المثال من مجلد الأصل. اقرأ [دليل الاختبارات](../02-store-debugging/tests/README.md) بعد انتهاء المحاولة. استخدم بيئة افتراضية معزولة عن بياناتك وشبكتك.

## 3. بصمات
من الجذر `sha256sum -c SHA256SUMS.txt` بعد تنزيل المستودع. الملف يضم البصمات الحالية لأصول المستودع؛ البصمات الأصلية للمدخلات والردود داخل metrics والمقارنات.

English: use a local static HTTP server for the original HTML, Python standard library for store fixtures and frozen evaluation. Do not execute arbitrary model code with access to real data or accounts. No new model inference is necessary to reproduce the included tests or images.
