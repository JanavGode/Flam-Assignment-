# Engineering Investigation Notebook

## Initial Objective

Goal: Investigate the supplied benchmarking scripts, identify possible methodological flaws, validate them experimentally, and determine whether the reported conclusions are supported by evidence.

---

## Initial Hypotheses

After reading the starter kit, several potential issues appeared worth investigating:

1. Fertility might depend on how "words" are counted.
2. Lowercasing before tokenization might affect languages differently.
3. Averaging fertility per line might distort the reported value.
4. Serving throughput might be limited by KV-cache capacity rather than GPU compute.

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

Lowercasing introduces language-dependent preprocessing effects.

---

## Experiment 4 – Word Counting

Question:

Does the definition of a "word" affect reported fertility?

Approach:

Compared whitespace splitting with a Unicode-aware word definition.

Observation:

English remained essentially unchanged.

Hindi fertility decreased substantially because more lexical units were identified.

Conclusion:

The reported fertility depends strongly on the denominator used for the metric.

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

- Word counting materially affects fertility.
- Lowercasing has language-dependent effects.
- Aggregation choice has little practical impact.
- KV-cache utilization explains the serving benchmark behaviour.

These findings formed the basis of Parts A, B and C.