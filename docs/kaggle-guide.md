# إعادة تجربة Kaggle / Kaggle guide

المصدر الرسمي: [Kaggle Benchmarks documentation](https://www.kaggle.com/docs/benchmarks) · [SDK](https://github.com/Kaggle/kaggle-benchmarks/).

1. سجّل دخول Kaggle وتحقق من أهلية الوصول والحصة الحالية؛ قد يلزم التحقق من الهاتف. الإتاحة والحصة والأسعار تتغير؛ لا تفترض توفر المعرفين حالياً.
2. افتح Community Benchmarks، أنشئ Task خاصاً، وحدد النص من ملف المدخل الكامل. لا ترسل الحلول أو الاختبارات المخفية.
3. تحقق من SHA-256 محلياً باستخدام `sha256sum`. استخدم نفس البايتات لكل نموذج، لا تغيّر السطور أو الترميز.
4. اختر المعرف المناسب من `kbench.llms` إذا كان متاحاً. نفّذ مرة واحدة في سياق جديد لكل نموذج. احفظ النص الخام والوقت وإحصاءات التوكنات والاستهلاك من سجل الطلب. لا تعالج الكود قبل الاختبار.
5. لا تعتبر حالة COMPLETED أو BooleanResult دليلاً على صحة الكود. طبّق [التحكيم المحلي](reproduction-guide.md).
6. لا تضف بطاقة أو تدفع لمجرد تكرار هذه التجربة. لا يلزم Kaggle لمعاينة الملفات الموجودة في المستودع.

مثال هيكلي توضيحي لا يُعيد تشغيل شيء تلقائياً؛ راجع واجهة SDK الحالية قبل استخدامه:

```python
from pathlib import Path
import hashlib
import kaggle_benchmarks as kbench
source = Path("prompt.txt").read_bytes()
print(hashlib.sha256(source).hexdigest())
prompt = source.decode("utf-8")
@kbench.task(name="independent_challenge")
def challenge(llm):
    result = llm.prompt(prompt)
    print(result)
# challenge.run(llm=kbench.llms["<verified model id>"])
```

English: create a private task using the official instructions; verify eligibility and model availability; use byte-identical input with a fresh independent context, one attempt, save raw output and request metrics. Do not equate an SDK completion result with correctness. Running the commented call is optional and may consume quota. No notebook credentials or private notebook links are distributed.
