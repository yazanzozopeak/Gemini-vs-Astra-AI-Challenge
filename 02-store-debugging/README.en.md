# Challenge 2: Cedar Cart debugging

Cedar Cart is a fictional local order service: shopping cart, coupons, shipping, inventory, tax, invoice and returns. Run it on Python 3.12 using only the standard library. There is no network, persistence, real customer data or payment processing.

1. Copy [original-store](original-store/) and read its [contract](original-store/README.md). Run `python3 -B example.py` from that directory to see a sample invoice.
2. Repair your copy of `store.py` without changing the interface. The [exact shared model input](prompts/Store-Challenge-V2-ModelInput.txt) embeds the instruction, contract, store and example. Send only this file, not the grader or answers, if repeating the benchmark with a model.
3. When you are ready to grade, open the section below. Keep unknown model submissions in a disposable offline environment. The included evaluator does not provide an OS sandbox.

<details>
<summary>Spoilers: results, tests and solutions</summary>

| 27 Dec 2026, UTC | Gemini 4 Argon | GPT-6.3 Astra |
|---|---:|---:|
| Model ID | `google/gemini-4-argon-vertex` | `openai/gpt-6.3-astra` |
| Challenges found and repaired | 10/10 | 10/10 |
| Frozen tests passed | 33/33 | 33/33 |
| Wall time | 94.912 s | 83.699 s |
| Kaggle quota consumed | $0.147780 | $0.298512 |

Both received byte-identical input in independent single-request runs. Dollar figures are Kaggle free-quota consumption in this experiment, not actual charges. This is not a general model ranking.

The ten scored issues covered SKU accumulation, double discounts, minimum totals, expired coupons, free-shipping thresholds, inventory deduction, refund allocation, receipt idempotency, tax base and reconciliation with the checkout quote. [Detailed case-by-case comparison and snippets (Arabic)](comparison.md) · [Frozen tests](tests/README.md) · [Official recorded logs and screenshots](evidence/README.md)

Gemini's patch stayed close to the reference. Astra reworked validation and the authoritative order snapshot. A separate post-review audit verified seven pre-existing issues outside the frozen score. In the local invoice case, an order's saved amount changed from $10.80 to $0.01 in the reference and Gemini, while Astra kept $10.80. This was an in-memory test; nobody paid one cent. [Post-review invoice visibility](screenshots/post-review-invoice.webp).

[Gemini source](gemini-solution/store.py) · [Astra source](astra-solution/store.py). To view their visual fixture summaries, download and open their respective [Gemini HTML](gemini-solution/result-preview.html) and [Astra HTML](astra-solution/result-preview.html) locally.

</details>
