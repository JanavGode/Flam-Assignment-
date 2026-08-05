# Experiments

## Objective

Investigate whether the reported tokenizer fertility comparison reflects tokenizer behaviour or is primarily influenced by the evaluation methodology.

---

## Experiment 1 – Corpus-level Aggregation

### Purpose

Compare per-line averaging with corpus-level fertility.

### Observation

- English fertility changed only slightly.
- Hindi fertility changed only slightly.

### Conclusion

Aggregation method has only a minor influence on the reported fertility for the supplied corpus.

---

## Experiment 2 – Lowercasing

### Purpose

Measure whether lowercasing affects fertility consistently across languages.

### Observation

- English fertility increased slightly after lowercasing.
- Hindi fertility remained unchanged.

### Conclusion

Lowercasing introduces language-dependent preprocessing into the benchmark and should be applied consistently when comparing languages.

---

## Experiment 3 – Word Definition

### Purpose

Evaluate whether the definition of a "word" affects the reported fertility metric.

### Observation

Replacing whitespace splitting with a Unicode-aware word definition substantially reduced the measured fertility for Hindi while English changed only slightly.

### Conclusion

The reported fertility is highly sensitive to the denominator used in the metric.

---

## Experiment 4 – Cross-tokenizer Validation

### Purpose

Determine whether the observed behaviour is specific to one tokenizer implementation.

### Observation

The experiment was repeated using GPT-2 and XLM-R tokenizers on English, Hindi, Kannada and Tamil (FLORES samples).

Across both tokenizer families, Unicode-aware word counting consistently reduced the reported fertility for the Indic languages, while English changed only slightly.

### Conclusion

The qualitative behaviour remained consistent across tokenizer implementations, indicating that the denominator has a larger influence on the reported fertility than the tokenizer itself.

---

## Overall Findings

The investigation shows that:

- Aggregation strategy has only a minor effect.
- Lowercasing introduces language-dependent preprocessing.
- Word definition strongly influences the reported fertility.
- Cross-tokenizer validation confirms that the denominator, rather than the tokenizer implementation, is the dominant source of variation in the reported metric.