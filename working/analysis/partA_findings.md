# Findings

## Finding 1 – The reported fertility depends more on the denominator than on the tokenizer

The benchmark defines fertility as:

> Tokens / Words

where the denominator is computed using whitespace splitting.

To determine whether the reported fertility is primarily affected by the tokenizer or by the denominator definition, the experiment was repeated using two tokenizer families (GPT-2 and XLM-R) together with both whitespace splitting and a Unicode-aware word definition.

Across both tokenizers, replacing whitespace splitting with a Unicode-aware denominator consistently reduced the measured fertility for Hindi, Kannada and Tamil, while English changed only slightly.

This indicates that the dominant source of variation in the reported fertility is the definition of a "word" rather than the tokenizer implementation itself.

---

## Finding 2 – Lowercasing introduces asymmetric preprocessing

The benchmark lowercases English text before tokenization.

Lowercasing increased the measured English fertility while producing no measurable change for the supplied Hindi corpus.

This occurs because English contains case distinctions that influence tokenization, whereas the Hindi sample does not.

Therefore, lowercasing introduces language-dependent preprocessing that should either be applied consistently across all evaluated languages or omitted when comparing fertility.

---

## Finding 3 – Aggregation has only a minor effect

The benchmark computes fertility by averaging per-line fertility values.

Repeating the calculation using corpus-level aggregation produced nearly identical fertility estimates for the supplied corpus.

Therefore, aggregation strategy is unlikely to explain the benchmark conclusions.

The serving benchmark also evaluates only a single workload and hardware configuration, so deployment conclusions should remain limited to the measured experimental setting.