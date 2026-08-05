# Flam Assignment Notebook

## Initial Objective

Goal: Investigate the supplied benchmarking scripts, identify possible methodological flaws, validate them experimentally, and determine whether the reported conclusions are supported by evidence.

---

## Initial Hypotheses

After reading the starter kit, several potential issues appeared worth investigating:

1. Fertility might depend on how "words" are counted.
2. Lowercasing before tokenization might affect languages differently.
3. Averaging fertility per line might distort the reported value.
4. Serving throughput might be limited by KV-cache capacity rather than GPU compute.
5. The observed fertility differences may depend more on the evaluation metric than on the tokenizer itself.

These were treated as hypotheses rather than conclusions.

---

## Experiment 1 – Baseline Reproduction

Ran the provided fertility script on the supplied English and Hindi corpora.

Observation:

- English fertility ≈ 1.27
- Hindi fertility ≈ 7.45

This confirmed that the provided benchmark could be reproduced before making any modifications.

---

## Experiment 2 – Per-line vs Corpus Aggregation

Question:

Does averaging fertility per line materially change the result compared with computing fertility over the entire corpus?

Observation:

The corpus-level calculation differed only slightly from the original implementation.

Conclusion:

Aggregation strategy has only a minor effect for the supplied corpus and is unlikely to explain the reported conclusions.

---

## Experiment 3 – Lowercasing

Question:

Does lowercasing influence tokenizer fertility equally across languages?

Observation:

- English fertility changed slightly after lowercasing.
- Hindi remained unchanged.

Conclusion:

Lowercasing increased measured English fertility while leaving the supplied Hindi corpus unchanged, demonstrating that preprocessing can affect languages asymmetrically.

---

## Experiment 4 – Word Counting Across Tokenizers

Question:

Does the reported fertility depend primarily on the tokenizer or on the word-counting strategy?

Approach:

Compared GPT-2 and XLM-R tokenizers using both whitespace splitting and a Unicode-aware word definition on English, Hindi, Kannada and Tamil evaluation sets.

Observations:

- English fertility changed only slightly.
- Indic languages showed large reductions when Unicode-aware word segmentation was used.
- The same qualitative behaviour appeared for both GPT-2 and XLM-R.

Conclusion:

The denominator used in the fertility metric has a larger influence on the reported values than the tokenizer itself.

---

## Serving Benchmark Review

Compared theoretical KV-cache capacity with benchmark behaviour.

Observation:

Throughput increased until approximately batch 24.

Once KV utilization approached saturation, scheduler preemption appeared and throughput declined.

Conclusion:

The practical capacity limit is determined by KV-cache pressure rather than raw GPU compute.

---

## Final Conclusions

Confirmed:

- The reported fertility depends more on the denominator than on the tokenizer.
- Unicode-aware word segmentation substantially reduces reported fertility for Indic languages.
- Lowercasing introduces language-dependent preprocessing effects.
- Aggregation has only a minor impact on the supplied corpus.
- KV-cache utilisation explains the observed serving behaviour.

These findings directly informed the recommendations in Parts A, B and C.

