# Part C – Decision Memo

## Recommendation

I recommend **Option (b): deploying a small (≤1B parameter) inference-time rewriting model** after the primary assistant because it offers the best balance between engineering effort, deployment risk and the available project constraints.

The objective is to transform formal responses into natural conversational language for Hindi, Kannada, Tamil, Telugu, Bengali and Marathi without modifying the main assistant model.

---

# Assumptions

- Existing assistant quality is acceptable except for conversational tone.
- The base model already produces factually correct answers.
- Only style adaptation is required.
- One NVIDIA A100 (80 GB) is available for two weeks.
- Human review time is limited to approximately 20 hours before launch.
- No external API budget is available.

These assumptions are used only for planning-level estimation because no production quality measurements are provided in the assignment.The available one-week timeline is sufficient for building and evaluating a lightweight rewriting prototype, but not for training or fine-tuning a production translation model.

---

# Why not SFT?

Although supervised fine-tuning could permanently improve style, it requires:

- collecting high-quality training pairs,
- multiple training iterations,
- extensive multilingual evaluation,
- higher regression risk.

Given the available reviewer time and launch schedule, this is a relatively high-risk approach.

---

# Why not Prompt Engineering?

Prompt engineering is inexpensive but difficult to make consistent across six languages.

Small prompt changes may produce significantly different outputs, making behaviour difficult to guarantee in production.

It is suitable as an initial baseline but not as the primary production solution.

---

# Why a Rewriter?

A lightweight rewriting model isolates style transformation from factual reasoning.

Advantages include:

- minimal changes to the existing serving stack,
- straightforward rollback,
- independent iteration without retraining the main model,
- lower engineering risk while enabling iterative evaluation before broader deployment.

---

# Back-of-the-envelope arithmetic

Assume:

- 20,000 synthetic rewriting pairs
- Average pair length ≈ 250 tokens

Training corpus:

```
20,000 × 250

≈5 million tokens
```

This dataset comfortably fits within the available compute budget for a ≤1B parameter model.

Reviewer throughput:

```
20 hours

≈300 responses/hour

≈6000 reviewed responses
```

This is sufficient for targeted quality evaluation rather than exhaustive annotation.

Serving cost:

The rewriter executes only for the supported languages, reducing unnecessary inference overhead for other requests.

---

# Success Metric

At least **90%** of reviewed responses should be judged by the native reviewer as:

- conversational,
- grammatically correct,
- meaning-preserving.

---

# Kill Criterion

If after one week fewer than **80%** of reviewed outputs satisfy the success criteria, discontinue the rewriter approach and fall back to prompt engineering for launch.

---

# Day-1 Experiment

Generate approximately **500 formal → conversational response pairs** for Hindi and Kannada.

Evaluate the rewritten outputs using the multilingual evaluation methodology established in Part A, including the newly prepared Kannada and Tamil evaluation sets.

The reviewer evaluates:

- conversational tone,
- grammatical correctness,
- meaning preservation.

This experiment establishes whether rewriting quality justifies further development before investing additional engineering effort.

---

# Final Recommendation

The rewriting model provides the best balance between implementation effort, deployment risk, available compute resources, limited reviewer bandwidth and the three-week launch schedule while allowing rapid iteration and straightforward rollback.