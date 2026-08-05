# Part A – Engineering Investigation

## Objective

The objective of this investigation was to examine the provided benchmarking scripts and reports, identify potential methodological issues, validate them experimentally, and assess whether the reported conclusions are adequately supported by the available evidence.

---

## Corpus

The investigation used only the supplied English and Hindi sample corpora (`eng_sample.txt` and `hin_sample.txt`) included in the starter kit.

- Languages: English and Hindi
- Size: Approximately 10 parallel sentence pairs
- Domain: Mixed toy sample provided for smoke testing
- Preprocessing: NFC normalization and the preprocessing implemented in the supplied script unless otherwise stated during individual experiments.

Because the corpus is intentionally small and not representative of production traffic, the reported fertility values should be interpreted only as measurements on the supplied sample rather than general multilingual behaviour.

---

# Investigation Methodology

Rather than relying solely on code inspection, the investigation combined static analysis with controlled experiments.

Three controlled experiments were conducted:

1. Compare per-line averaging with corpus-level aggregation.
2. Measure the effect of lowercasing on tokenizer fertility.
3. Evaluate the impact of different word-counting strategies on fertility measurements.

Each experiment was implemented separately inside the `working/experiments` directory to ensure reproducibility.

---

# Finding 1 – The reported fertility depends more on the denominator than on the tokenizer

The benchmark defines fertility as:

> Tokens / Words

where the denominator is computed using whitespace splitting.

To determine whether the reported fertility is primarily affected by the tokenizer or by the denominator definition, the experiment was repeated using two different tokenizers (GPT-2 and XLM-R) and two different word-counting strategies (whitespace splitting and a Unicode-aware word definition).

### Results

| Language | GPT-2 (Whitespace) | GPT-2 (Unicode) | XLM-R (Whitespace) | XLM-R (Unicode) |
|-----------|-------------------:|----------------:|-------------------:|----------------:|
| English | 1.24 | 1.22 | 1.41 | 1.38 |
| Hindi | 7.78 | 4.18 | 1.52 | 0.81 |
| Kannada | 22.30 | 7.07 | 2.60 | 0.83 |
| Tamil | 24.54 | 7.15 | 2.49 | 0.73 |

Across both tokenizers, replacing whitespace splitting with a Unicode-aware word definition consistently reduces the reported fertility for Indic languages, while English changes only slightly.

The same qualitative behaviour appears for both GPT-2 and XLM-R despite their different tokenization algorithms. This indicates that the dominant source of distortion is the denominator used in the fertility metric rather than the tokenizer implementation itself.

This experiment therefore suggests that reported fertility values should not be interpreted as tokenizer properties alone unless the denominator is defined consistently across languages.

---

# Finding 2 – Lowercasing introduces asymmetric preprocessing

The benchmark lowercases text before tokenization.

Experimental evaluation produced:

| Language | Original | Lowercase |
|-----------|----------:|----------:|
| English | 1.23 | 1.27 |
| Hindi | 7.52 | 7.52 |

The experiment shows that lowercasing increases the measured English fertility (1.23 → 1.27) while producing no measurable change for the supplied Hindi corpus.

Consequently, the preprocessing step has language-dependent effects that should be considered when comparing fertility across languages.

---

# Finding 3 – Aggregation method has minimal impact

The benchmark averages fertility on a per-line basis.

The corpus-level aggregation produced nearly identical results (approximately 1.28 vs. 1.27 for English and 7.60 vs. 7.52 for Hindi).

Therefore, aggregation choice has only a minor influence for the supplied corpus.

---

# Assessment of Serving Benchmark

The serving benchmark reports latency and throughput measurements for a single experimental configuration.

The report extrapolates these observations into broader conclusions regarding deployment performance.

The benchmark evaluates only the supplied workload and hardware configuration.

Although throughput and latency are reported, the available evidence does not establish that the same behaviour would hold under different prompt lengths, hardware configurations or deployment settings.

Therefore, conclusions should be limited to the evaluated benchmark configuration.

---

# Recommendations

1. Replace whitespace-based word counting with a Unicode-aware word segmentation strategy to reduce language-dependent denominator bias.

2. Either remove lowercasing or apply preprocessing consistently across all evaluated languages.

3. Report both corpus-level and per-line fertility to demonstrate that aggregation does not materially affect conclusions.

4. Clearly distinguish benchmark observations from deployment recommendations and avoid extrapolating beyond the evaluated configuration.

---

# Limitations

The investigation used the provided sample corpora and benchmarking scripts.

No additional datasets or tokenizer implementations were introduced, ensuring that all findings remain directly reproducible within the supplied repository.

The experiments evaluate only the supplied English and Hindi corpora and should not be interpreted as measurements of all multilingual tokenization behaviour.