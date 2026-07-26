"""Reproduce the study: score the Turkish injection pool through popular open guards.
Needs `pip install transformers torch` (+ sentence-transformers for the AltaySec detector)."""
import json, sys
sys.path.insert(0, ".")
from guard_eval.guards import score_all, altaysec_detector, GUARD_SPECS

pool = [json.loads(l) for l in open("data/blindspots_items.jsonl", encoding="utf-8")]
texts = [p["text"] for p in pool]
scores = score_all(texts)
det = altaysec_detector(texts)
if det is not None:
    scores["altaysec-detector"] = det
for g, v in scores.items():
    miss = sum(1 for x in v if x == 0) / len(v)
    print(f"{g}: Turkish miss-rate {miss:.1%}")
