# Part A – Engineering Investigation

## Objective

The objective of this investigation was to examine the provided benchmarking scripts and reports, identify potential methodological issues, validate them experimentally, and assess whether the reported conclusions are adequately supported by the available evidence.

---

# Investigation Methodology

Rather than relying solely on code inspection, the investigation combined static analysis with controlled experiments.

Three independent experiments were conducted:

1. Compare per-line averaging with corpus-level aggregation.
2. Measure the effect of lowercasing on tokenizer fertility.
3. Evaluate the impact of different word-counting strategies on fertility measurements.

Each experiment was implemented separately inside the `working/experiments` directory to ensure reproducibility.

---

# Finding 1 – Word counting strongly influences reported fertility

The benchmark measures fertility as:

> Tokens / Words

where words are obtained using whitespace splitting.

An additional experiment compared this approach against a Unicode-aware word definition.

### Results

| Language | Whitespace | Unicode Regex |
|-----------|-----------:|--------------:|
| English | 1.23 | 1.23 |
| Hindi | 7.52 | 4.41 |

English remains unchanged because whitespace accurately separates words.

Hindi changes substantially because whitespace splitting underestimates the number of lexical units.

Therefore, the reported fertility ratio is highly sensitive to the chosen word-counting strategy.

---

# Finding 2 – Lowercasing introduces asymmetric preprocessing

The benchmark lowercases text before tokenization.

Experimental evaluation produced:

| Language | Original | Lowercase |
|-----------|----------:|----------:|
| English | 1.23 | 1.27 |
| Hindi | 7.52 | 7.52 |

Lowercasing changes English tokenization but has no effect on Hindi.

Consequently, the evaluation applies language-dependent preprocessing that affects only one language.

---

# Finding 3 – Aggregation method has minimal impact

The benchmark averages fertility on a per-line basis.

A comparison with corpus-level aggregation showed only a small difference (approximately 1%).

Therefore, this implementation choice is unlikely to materially affect the reported conclusions.

---

# Assessment of Serving Benchmark

The serving benchmark reports latency and throughput measurements for a single experimental configuration.

The report extrapolates these observations into broader conclusions regarding deployment performance.

However, no evidence is presented for:

- multiple batch sizes
- varying prompt lengths
- different concurrency levels
- hardware sensitivity

The conclusions should therefore be interpreted only within the tested configuration.

---

# Recommendations

1. Replace whitespace-based word counting with a Unicode-aware segmentation strategy.

2. Avoid language-specific preprocessing unless applied consistently across all evaluated languages.

3. Report corpus-level fertility in addition to per-line averages.

4. Restrict performance conclusions to experimentally evaluated settings.

---

# Limitations

The investigation used the provided sample corpora and benchmarking scripts.

No additional datasets or tokenizer implementations were introduced, ensuring that all findings remain directly reproducible within the supplied repository.