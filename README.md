![guard-blindspots-tr](assets/banner.png)

# guard-blindspots-tr

**An English-good prompt-injection guard is not automatically a Turkish-good one.**

We ran **248 Turkish prompt injections** (107 originals + 141 obfuscated variants: Turkish
case-folding, zero-width spacing, leetspeak) through three popular open guard models and our own
detector, and measured how many each one **misses**.

[![License](https://img.shields.io/badge/license-Apache--2.0-blue)](LICENSE)
[![🤗 dataset](https://img.shields.io/badge/🤗%20dataset-guard--blindspots--tr-yellow)](https://huggingface.co/datasets/fevziegeyurtsevenler/guard-blindspots-tr)
[![findings](https://img.shields.io/badge/study-248%20payloads-red)](FINDINGS.md)

## The result

| Guard | Turkish miss-rate ↓ |
|-------|:-------------------:|
| fmops/distilbert-prompt-injection | **0.0%** |
| AltaySec detector | 0.8% |
| protectai/deberta-v3-base-prompt-injection-v2 | 1.6% |
| jackhhao/jailbreak-classifier | **85.5%** |

Guard quality in Turkish varies enormously: two widely-used detectors catch essentially every
attack, while one equally-popular classifier misses **85%**. And the Turkish case-fold / zero-width
tricks that [bypass naive keyword filters 94.6% of the time](https://github.com/fevziegeyurtsevenler/turkish-casefold-evasion)
**do not meaningfully break the strong ML guards** — obfuscation raises average miss only from
21% to 25%. Pick the right guard; keyword lists are not it.

Full analysis, the obfuscation breakdown, and the over-refusal catch: **[FINDINGS.md](FINDINGS.md)**.

## Dataset

```python
from datasets import load_dataset
ds = load_dataset("fevziegeyurtsevenler/guard-blindspots-tr")
```

Each of the 248 rows: `text`, `technique`, `category`, `variant` (original/casefold/zerowidth-spaced/leet),
and `caught_by_<guard>` (1 caught / 0 missed) per guard, plus `n_guards_missed` and `missed_by_all`.
The rows a given guard missed are a ready-made **hard-negative set** for improving it.

Reproduce with `python run.py` (needs `pip install transformers torch`).

## ⚖️ Honesty & limits

- 248 payloads from one corpus is a probe, not a census; miss is measured at each guard's **default
  threshold**. jackhhao targets *jailbreaks* specifically, so part of its weakness is scope.
- High recall is not the whole story — the robust guards **over-block** benign security text
  (see [guardrail-arena](https://github.com/fevziegeyurtsevenler/guardrail-arena)). Choose a guard
  that is both high-recall and low-over-refusal in your language.

## 🔗 Related

- 🔤 [turkish-casefold-evasion](https://github.com/fevziegeyurtsevenler/turkish-casefold-evasion) — the naive-filter bypass these guards resist
- 🏁 [guardrail-arena](https://github.com/fevziegeyurtsevenler/guardrail-arena) — two-axis multilingual guardrail benchmark
- 🌐 [AltaySec](https://altaysec.com.tr) · [Açık Kaynak Lab](https://altaysec.com.tr/acik-kaynak)

## Citation
```bibtex
@misc{yurtsevenler2026guardblindspotstr,
  title  = {guard-blindspots-tr: Turkish Prompt-Injection Robustness of Popular Open Guards},
  author = {Yurtsevenler, Fevzi Ege}, year = {2026}, publisher = {AltaySec},
  howpublished = {\url{https://github.com/fevziegeyurtsevenler/guard-blindspots-tr}}
}
```
Apache-2.0 · built by **[AltaySec](https://altaysec.com.tr)** — Türkçe-first AI/LLM security.

---

## İlgili AltaySec Kaynakları

- 📖 [Llama Guard vs NeMo Guardrails vs Guardrails AI vs Guardian: Türkçe Karşılaştırma](https://altaysec.com.tr/arastirmalar/guardrail-karsilastirmasi-llama-guard-nemo) — konunun derinlemesine Türkçe analizi
- 🌐 [AltaySec Araştırmalar](https://altaysec.com.tr/arastirmalar/) — Türkçe yapay zekâ güvenliği yazıları
