<div align="center">
<img src="assets/banner/episode01.webp" alt="Actual captured Gemini and Astra WebGL car results" width="100%">

# Gemini vs Astra — AI Challenge | ZoZoPeaK AR
**Same prompt. Two models. Real results.**

[العربية](README.md) · [YouTube](https://www.youtube.com/@zozopeakar) · [ZoZoPeak Labs](https://zozopeaklabs.pages.dev/)
</div>

An independent educational comparison conducted on December 27, 2026 through Kaggle Community Benchmarks. Can two models build an original interactive sports car from a single prompt, then discover and fix bugs in a fictional Python store?

**Episode link:** to be added when published.

## Explore the challenges
- [Sports car: originals, prompts, metrics and screenshots](01-sports-car/README.md)
- [Store debugging: clean challenge entry point, original code and optional spoiler evidence](02-store-debugging/README.md)
- [Methodology](docs/methodology.md) · [Kaggle guide](docs/kaggle-guide.md) · [Reproduction guide](docs/reproduction-guide.md) · [Results](docs/results.md) · [FAQ](docs/faq.md)

### Sports car
| Gemini 4 Argon | GPT-6.3 Astra |
|---|---|
| ![Gemini car](01-sports-car/screenshots/gemini-exterior.webp) | ![Astra car](01-sports-car/screenshots/astra-exterior.webp) |
| [Original HTML](01-sports-car/gemini/Gemini-Car.html) · [Prompt](01-sports-car/prompts/Gemini-Car-Prompt.txt) | [Original HTML](01-sports-car/astra/Astra-Car.html) · [Prompt](01-sports-car/prompts/Astra-Car-Prompt.txt) |

| Recorded measurement | Gemini | Astra |
|---|---:|---:|
| Elapsed | 287.412 s | 248.570 s |
| Kaggle quota consumed | $0.425284 | $0.719160 |
| Input/output tokens | 446 / 21,175 | 400 / 17,899 |

Astra took 38.842 seconds less in this trial; Gemini consumed 40.86% less quota relative to Astra. See [visual comparison and caveats](01-sports-car/comparison.md).

### Python store
Open the [original buggy store](02-store-debugging/original-store/store.py) and [exact input](02-store-debugging/prompts/Store-Challenge-V2-ModelInput.txt). Attempt the challenge first, then inspect the answer key and test results.

<details>
<summary>Show official results (spoilers)</summary>

| Measurement | Gemini | Astra |
|---|---:|---:|
| Targeted bugs identified and fixed | 10/10 | 10/10 |
| Official tests | 33/33 | 33/33 |
| Elapsed | 94.912 s | 83.699 s |
| Free Kaggle quota consumed | $0.147780 | $0.298512 |

![Gemini discount test](02-store-debugging/screenshots/gemini-discount.webp)

Seven additional findings were evaluated separately after the frozen official tests. Invoice mutation changes a simulated historical record, not a customer's actual payment. [Store analysis](02-store-debugging/comparison.md).

</details>

## Run locally
Clone this repository, then serve it with `python3 -m http.server 8000 --bind 127.0.0.1`. Open the HTML paths listed above on localhost; use a WebGL-enabled browser and internet access to the pinned Three.js CDN dependency. For the Python store, follow its README and sandbox test commands. Never execute untrusted model code alongside personal files or credentials.

The raw saved outputs are not repaired. Captured WebGL pixels and local test outputs evidence the results; the Kaggle screenshots show later inspection of saved cells, not historical live inference. Quota USD estimates are **not actual paid charges**. Findings are specific to these four requests; no overall winner is declared. ZoZoPeak Labs is an upcoming project for practical experiments and tools. Independent, not endorsed by Google, OpenAI or Kaggle. [Rights and notices](LICENSE) · [Changelog](CHANGELOG.md).
