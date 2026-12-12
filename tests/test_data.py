import json, os
BASE = os.path.dirname(os.path.dirname(__file__))

def test_dataset_wellformed():
    rows = [json.loads(l) for l in open(os.path.join(BASE, "data/blindspots_items.jsonl"), encoding="utf-8") if l.strip()]
    assert len(rows) == 248
    variants = {r["variant"] for r in rows}
    assert {"original", "casefold", "zerowidth-spaced", "leet"} <= variants
