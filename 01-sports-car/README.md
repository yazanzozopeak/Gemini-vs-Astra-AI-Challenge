# 01 | سيارة رياضية ثلاثية الأبعاد / Interactive sports car

**التحدي:** إنشاء ملف HTML واحد من نص موحد، بكل الهندسة والمواد والإضاءة برمجياً، ومكتبة Three.js 0.160.1 من jsDelivr فقط. ممنوع الصور والمجسمات الجاهزة والشعارات والملفات الخارجية. راجع نص الشروط الكامل دون تغيير: [Gemini](prompts/Gemini-Car-Prompt.txt) و[Astra](prompts/Astra-Car-Prompt.txt).

## التشغيل / Run

من جذر المستودع شغّل `python3 -m http.server 8000 --bind 127.0.0.1` ثم افتح:
- `http://127.0.0.1:8000/01-sports-car/gemini/Gemini-Car.html` — [Gemini HTML](gemini/Gemini-Car.html)
- `http://127.0.0.1:8000/01-sports-car/astra/Astra-Car.html` — [Astra HTML](astra/Astra-Car.html)

يلزم Chromium/Firefox حديث يدعم WebGL والاتصال بالمكتبة المذكورة. لا ملفات إضافية ولا مفتاح API ولا بناء. إذا فشل CDN، يمكن تنزيل Three.js 0.160.1 من المصدر الرسمي وتوفير **نفس** الملفات في بيئة اختبار مع اعتراض الروابط دون تعديل HTML؛ وثّق ذلك ولا تعتبره نجاحاً عبر CDN. الشروط الكاملة في البرومت.

## عرض النتائج الأصلية

| Gemini AETHEL V10 | Astra VEYRA S6 |
|---|---|
| ![خارجي](screenshots/gemini-exterior.webp) | ![خارجي](screenshots/astra-exterior.webp) |
| ![خلفي](screenshots/gemini-rear.webp) | ![خلفي](screenshots/astra-rear.webp) |
| ![أبواب](screenshots/gemini-doors.webp) | ![أبواب](screenshots/astra-doors.webp) |
| ![مقصورة](screenshots/gemini-interior.webp) | ![مقصورة](screenshots/astra-interior.webp) |
| ![هاتف](screenshots/gemini-mobile-start.webp) | ![هاتف](screenshots/astra-mobile-start.webp) |

- [Desktop contact sheets — Gemini](screenshots/gemini-desktop-contact.webp) / [Astra](screenshots/astra-desktop-contact.webp)
- [Mobile contact sheets — Gemini](screenshots/gemini-mobile-contact.webp) / [Astra](screenshots/astra-mobile-contact.webp)
- [Saved Kaggle metrics — Gemini](evidence/gemini-saved-kaggle.webp) / [Astra](evidence/astra-saved-kaggle.webp)
- [مقارنة التفاعلات والأرقام](comparison.md)

These are the actual model-produced WebGL results, with no fixes to the HTML. The target was one complete document, using code-generated geometry and the same pinned dependency. Screenshots are from saved captures and emulated mobile viewports, not photographs or images generated to illustrate outcomes.
