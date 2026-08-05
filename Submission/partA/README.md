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

The experiment shows that replacing whitespace splitting with a Unicode-aware word definition reduces measured Hindi fertility from approximately **7.52** to **4.41**, while English remains unchanged.

This indicates that the reported fertility comparison is highly sensitive to the choice of denominator and therefore should not be interpreted as a tokenizer property alone.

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