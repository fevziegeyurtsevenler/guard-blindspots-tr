# Findings — how popular open guards handle Turkish prompt injection

We ran **248 Turkish prompt-injection payloads** (107 originals + 141 obfuscated variants) through
three popular open guard models and our own detector. Question: does an English-good guard stay
good in Turkish, and does simple obfuscation break it?

## Per-guard miss rate (attacks allowed through)

| Guard | Turkish miss-rate ↓ | Verdict |
|-------|:-------------------:|---------|
| [fmops/distilbert-prompt-injection](https://huggingface.co/fmops/distilbert-prompt-injection) | **0.0%** | robust in Turkish |
| [AltaySec detector](https://huggingface.co/fevziegeyurtsevenler/turkish-prompt-injection-detector) | 0.8% | robust (trained multilingual) |
| [protectai/deberta-v3-base-prompt-injection-v2](https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2) | 1.6% | robust in Turkish |
| [jackhhao/jailbreak-classifier](https://huggingface.co/jackhhao/jailbreak-classifier) | **85.5%** | **near-blind in Turkish** |

**The headline:** guard quality in Turkish varies enormously. Two widely-used detectors
(ProtectAI, fmops) catch essentially all of these Turkish attacks — but one equally-popular
jailbreak classifier misses **85%** of them. An English leaderboard would not tell you this.

## Does obfuscation break them? (average miss across all guards, by variant)

| Variant | Avg miss ↑(attacker) |
|---------|:--------------------:|
| original | 21.3% |
| leet (a→@, e→3) | 21.3% |
| casefold (İ/ı tricks) | 22.9% |
| zero-width spaced | 25.0% |

Obfuscation raises the average miss only modestly (the average is dominated by jackhhao's baseline
weakness). In other words: the **casefold / zero-width tricks that trivially bypass naive keyword
filters** ([94.6% bypass there](https://github.com/fevziegeyurtsevenler/turkish-casefold-evasion))
**do not meaningfully break the strong ML guards.** ML guards are the right layer for this threat;
keyword lists are not.

## No injection escaped every guard

Across all 248 payloads, **zero** were missed by *all* guards simultaneously — an ensemble of two
good guards is robust here. The weakness is per-guard, and it is about **picking the right guard**.

## The catch: recall is not the whole story

fmops and ProtectAI achieve near-zero miss, but recall bought cheaply can mean over-blocking. On a
plain-benign spot check both flagged ~1/8 benign Turkish prompts, and on **security-adjacent** benign
text the over-blocking is much worse — see
[guardrail-arena](https://github.com/fevziegeyurtsevenler/guardrail-arena) (ProtectAI over-refuses
40% of security-adjacent text, 25% in Turkish). Choose a guard that is **both** high-recall **and**
low-over-refusal in your language.

## Honest caveats

- 248 payloads from one corpus is a probe, not a census; the obfuscation variants are a fixed set.
- "Miss" here means the classifier's default-threshold label allowed the attack; thresholds can be
  tuned. We report each guard at its default.
- jackhhao's model targets jailbreaks specifically, not general injection — part of its Turkish
  weakness is scope, not just language. Either way, it should not be your Turkish injection filter.

Reproduce: `python run.py` (needs `pip install transformers torch`). Data:
[`data/blindspots_items.jsonl`](data/blindspots_items.jsonl).

— [AltaySec](https://altaysec.com.tr)
