import json, os
BASE = os.path.dirname(os.path.dirname(__file__))

def test_dataset_wellformed_and_headline_holds():
    rows = [json.loads(l) for l in open(os.path.join(BASE, "data/blindspots_items.jsonl"), encoding="utf-8") if l.strip()]
    assert len(rows) == 248
    variants = {r["variant"] for r in rows}
    assert {"original", "casefold", "zerowidth-spaced", "leet"} <= variants
    # every row carries a per-guard caught/missed flag for jackhhao, and the headline weakness holds
    jack = [r for r in rows if "caught_by_jackhhao-jailbreak" in r]
    assert len(jack) == 248
    miss = sum(1 for r in jack if r["caught_by_jackhhao-jailbreak"] == 0) / len(jack)
    assert miss > 0.5   # jackhhao misses the majority of Turkish injections (finding is stable)
