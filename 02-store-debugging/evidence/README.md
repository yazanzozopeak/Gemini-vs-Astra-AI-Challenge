# Evidence index | فهرس الأدلة

Official run date: 2026-12-27 UTC. This directory curates public-safe evidence from the original official archive, not a second run of the models.

| Evidence | Gemini | Astra |
|---|---|---|
| Kaggle counters and timings | [metrics](gemini-metrics.json) | [metrics](astra-metrics.json) |
| Code extraction and fingerprints | [extraction](gemini-extraction.json) | [extraction](astra-extraction.json) |
| Recorded frozen tests | [JSON and raw log](gemini-test-results.json) | [JSON and raw log](astra-test-results.json) |
| Check of the 10 visual scenarios | [comparison](gemini-visual-comparison.json) | [comparison](astra-visual-comparison.json) |
| Actual checkout scenario | [discount after repair](../screenshots/gemini-discount.webp) | [discount after repair](../screenshots/astra-discount.webp) |

- [Protocol verification](protocol-verification.json): sanitized copy, excludes the account's quota balance. It records exact prompt/response matching against the native result at the time of the run and fingerprints for the model submissions. Both packaged code hashes were rechecked against it.
- [Frozen baseline logs](original-test-results.json) and [reference logs](reference-test-results.json): 23/33 and 33/33 respectively.
- [Local test verification](reproduction-check.json) and [visual test-log excerpt](../screenshots/frozen-test-log.webp): local rerun of preserved Python code, not Kaggle inference; the image presents literal log text.
- [Supplemental summary](supplemental-summary.json) and [saved invoice comparison](../screenshots/post-review-invoice.webp): separate post-review checks; the screenshot is a browser capture of a purpose-built visualization populated by actual fixture outputs, not the Kaggle interface or proof of a real payment.
- Raw videos, private-account notebook links, unredacted native JSON/ZIPs, and production files are excluded. The initial official verification was based on native records; the selected evidence here can establish only what is shown, not the private account's complete state.
- PNG browser captures were reviewed for private information and compressed to WebP. This package has no external runtime dependencies or bundled third-party stock/branding.

## Saved Kaggle cell views
The following images are cropped screenshots of actual recorded saved output cells, captured after inference, with account navigation removed. [Gemini](gemini-saved-kaggle.webp), [Astra](astra-saved-kaggle.webp). Original raw responses: [Gemini](gemini-raw-response.txt), [Astra](astra-raw-response.txt).
