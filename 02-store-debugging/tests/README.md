# إعادة التحكيم | Re-run the frozen tests

**Spoilers:** this directory contains the archived V2 tests and reference solution. Python 3.12 and the standard library only. Use a disposable offline VM/container with no credentials or user files for unfamiliar submissions. The evaluator's temporary directory and timeout are not an OS sandbox.

From the `02-store-debugging/` directory:

```bash
python3 -B tests/evaluate.py original-store/store.py
python3 -B tests/evaluate.py tests/reference/store.py
python3 -B tests/evaluate.py gemini-solution/store.py
python3 -B tests/evaluate.py astra-solution/store.py
```

The original exits **1 on purpose**: 10 failing defect fixtures, 23 passing controls. Reference, Gemini, and Astra each pass 33/33 and exit 0. To check a repair, replace only the first command's file path with your edited copy. The evaluator runs the trusted suite against a temporary copy of just that file.

These tests are the byte-identical frozen scorer. Findings were also mapped manually to distinct root causes; the test score alone does not count how many roots the model reported. Post-review findings are **not included** in the scorer. See [Evidence](../evidence/README.md) for archived vs. local checks.
