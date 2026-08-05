# Part B – Capacity Reconciliation

## B1. KV Cache Capacity Estimation

### Given

From `model_spec.md`:

- GPU Memory = **24 GB**
- GPU Memory Utilization = **0.92**
- Runtime Overhead = **1.6 GB**
- Model Parameters = **4.2 Billion**
- Weight Precision = **FP16**
- Layers = **28**
- KV Heads = **8**
- Head Dimension = **128**
- KV Cache Precision = **FP16 (2 bytes/value)**
- Maximum Context Length = **4096 tokens**

### Step 1 – Available GPU Memory

GPU memory reserved for serving:

```
24 × 0.92 = 22.08 GB
```

Subtract runtime overhead:

```
22.08 − 1.6 = 20.48 GB
```

---

### Step 2 – Model Weights

FP16 uses 2 bytes per parameter.

```
4.2 × 10⁹ × 2
≈ 8.4 GB
≈ 7.82 GB
```

Remaining memory for KV cache:

```
20.48 − 7.82
≈ 12.66 GB
```

---

### Step 3 – KV Cache Memory per Token

Each token stores both Key and Value tensors.

```
2 × Layers × KV Heads × Head Dimension × 2 bytes

= 2 × 28 × 8 × 128 × 2

= 114,688 bytes/token
≈112 KB/token
```

---

### Step 4 – Maximum Concurrent 4096-token Requests

Available KV cache:

```
≈12.66 GB
```

Maximum cached tokens:

```
≈118,500 tokens
```

Maximum concurrent requests:

```
118,500 / 4096
≈28.9
```

### Final Answer

The theoretical KV-cache capacity is approximately **29 simultaneous 4096-token requests**.

The benchmark begins degrading between **24 and 32 concurrent requests**, which is consistent with this estimate.

---

# B2. Throughput Anomaly

For the long-context workload:

| Requests | Reported tok/s | KV Utilization | Preempted |
|----------:|---------------:|---------------:|----------:|
|16|1311.4|0.62|0|
|24|1607.4|0.93|0|
|32|1384.0|0.97|7|
|48|1298.5|0.97|23|

Throughput increases up to batch 24 but decreases afterwards despite additional concurrency.

The same rows show KV cache utilization increasing from 0.93 to 0.97 while scheduler preemption begins.

The benchmark suggests that KV-cache pressure, rather than additional concurrency alone, becomes the dominant factor limiting throughput once scheduler preemption begins. Instead, KV-cache saturation forces scheduler preemption, increasing memory-management overhead and reducing useful decoding throughput.

A practical deployment improvement would be to cap concurrency near the knee of the curve (around batch 24 for this workload) rather than increasing it further. This should avoid scheduler preemption while maintaining near-peak throughput.

---

# B3. Honest Goodput

The report concludes that longer prompts improve throughput and extrapolates the batch-24 result to predict approximately 3200 tok/s at batch 48.

This conclusion arises from interpreting `reported_tok_s` as decoder generation throughput, even though the metric measures total processed tokens.

The reported throughput is numerically consistent with counting both prompt tokens and generated tokens.

For the batch-24 long-context row:

- Requests = 24
- Prompt length = 3584
- Generated length = 512
- Wall-clock time = 61.16 s

Reported throughput:

```
24 × (3584 + 512)
──────────────────
      61.16

≈1607.3 tok/s
```

which matches the benchmark.

However, useful generation throughput ("goodput") is:

```
24 × 512
──────────
 61.16

≈200.9 generated tok/s
```

Thus, the benchmark is **not** demonstrating that longer prompts make decoding faster.

Instead, it shows that counting prompt ingestion together with generated tokens inflates the reported throughput.

The report should therefore state that `reported_tok_s` measures **total token processing throughput**, not decoder generation throughput.

This mirrors the conclusion from Part A: engineering decisions should be based on metrics that directly measure the quantity of interest rather than convenient proxy metrics. In Part A, the fertility denominator distorted the interpretation of tokenizer behaviour; here, combining prompt and generated tokens obscures true generation performance.

For production capacity planning, generation goodput together with latency therefore provides a more meaningful operational metric than relying solely on `reported_tok_s`.

---

# B4. Production Metric Recommendation

If I could monitor only one serving metric for capacity planning, I would choose **KV Cache Utilization**.

The benchmark shows:

- Healthy operation below 90% KV utilization.
- Near-maximum throughput around 93%.
- Scheduler preemption begins around 97%.
- After preemption starts, throughput decreases while latency increases.

KV cache utilization therefore provides an early warning before user-visible degradation occurs.

Consistent with the findings in Parts A and B3, this metric directly measures the resource that limits serving performance rather than acting as an indirect proxy.

As a secondary metric, I would also monitor **preempted sequences**, since any sustained increase indicates that the serving system has exceeded its practical KV-cache capacity.