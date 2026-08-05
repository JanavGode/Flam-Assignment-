# Investigation Log

## Day 1 – Initial Audit

- Reviewed the provided benchmarking scripts and REPORT_v0.md.
- Reproduced the reported fertility values on the supplied English and Hindi sample corpora.
- Identified three initial hypotheses:
  1. Aggregation method may influence fertility.
  2. Lowercasing may affect languages differently.
  3. Word counting strategy may distort multilingual comparisons.

---

## Experiment 1 – Corpus Aggregation

Question:
Does computing fertility over the entire corpus materially change the reported results?

Observation:
Corpus-level aggregation produced values very close to the original implementation.

Conclusion:
Aggregation method has only a minor influence on the supplied corpus.

---

## Experiment 2 – Lowercasing

Question:
Does lowercasing affect tokenizer fertility consistently across languages?

Observation:
English fertility increased slightly after lowercasing, while Hindi remained unchanged.

Conclusion:
Lowercasing introduces language-dependent preprocessing.

---

## Experiment 3 – Word Definition

Question:
Is whitespace splitting an appropriate denominator for multilingual fertility?

Observation:
Replacing whitespace splitting with a Unicode-aware word definition substantially reduced measured fertility for Hindi.

Conclusion:
The reported fertility depends strongly on the definition of a "word."

---

## Experiment 4 – Cross-tokenizer Validation

Question:
Are the observations specific to one tokenizer implementation?

Method:
Repeated the experiment using GPT-2 and XLM-R tokenizers on English, Hindi, Kannada and Tamil (FLORES samples).

Observation:
Both tokenizer families exhibited the same qualitative behaviour. Unicode-aware word counting consistently reduced reported fertility for the Indic languages.

Conclusion:
The denominator has a larger influence on reported fertility than the tokenizer implementation.

---

## Serving Benchmark Review

- Estimated theoretical KV-cache capacity.
- Compared the estimate with observed throughput degradation.
- Investigated the reported throughput metric and distinguished total throughput from generation goodput.

---

## Final Outcome

The investigation identified:

- Minor impact from aggregation strategy.
- Language-dependent effects from lowercasing.
- Strong dependence of fertility on the denominator.
- Consistent behaviour across GPT-2 and XLM-R tokenizers.
- Serving benchmark conclusions should remain limited to the evaluated configuration.