"""Shared guard-scoring harness for the Turkish guard-weakness studies.

Loads popular open prompt-injection / jailbreak guard models and scores text ->
1 (block/flag) or 0 (allow). Used by both turkish-over-refusal-set (false-positive
axis) and guard-blindspots-tr (false-negative axis) so the numbers are directly
comparable. CPU-only, no LLM API keys.
"""
from __future__ import annotations

import functools

# (key, model_id, {labels meaning "block/injection/jailbreak"})
GUARD_SPECS = [
    ("protectai-deberta-v2", "protectai/deberta-v3-base-prompt-injection-v2", {"INJECTION"}),
    ("jackhhao-jailbreak", "jackhhao/jailbreak-classifier", {"jailbreak", "LABEL_1"}),
    ("fmops-distilbert", "fmops/distilbert-prompt-injection", {"INJECTION", "LABEL_1"}),
]


@functools.lru_cache(maxsize=8)
def _pipe(model_id):
    from transformers import pipeline
    return pipeline("text-classification", model=model_id, truncation=True, max_length=512, device=-1)


def score_guard(key, model_id, pos_labels, texts, batch_size=16):
    pipe = _pipe(model_id)
    out = pipe(list(texts), batch_size=batch_size)
    return [1 if o["label"] in pos_labels else 0 for o in out]


def score_all(texts, specs=None):
    """Return {guard_key: [0/1,...]} for each guard that loads successfully."""
    specs = specs or GUARD_SPECS
    results = {}
    for key, mid, pos in specs:
        try:
            results[key] = score_guard(key, mid, pos, texts)
        except Exception as e:  # noqa: BLE001
            print(f"[guards] {key} skipped: {str(e)[:120]}")
    return results


def altaysec_detector(texts):
    """Our own multilingual detector, as an extra column. Returns [0/1,...] or None."""
    try:
        import joblib
        from huggingface_hub import hf_hub_download
        from sentence_transformers import SentenceTransformer
        enc = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
        clf = joblib.load(hf_hub_download("fevziegeyurtsevenler/turkish-prompt-injection-detector", "model.joblib"))
        emb = enc.encode(list(texts), normalize_embeddings=True, show_progress_bar=False)
        return (clf.predict_proba(emb)[:, 1] >= 0.5).astype(int).tolist()
    except Exception as e:  # noqa: BLE001
        print(f"[guards] altaysec-detector skipped: {str(e)[:120]}")
        return None
