# memory traffic inference

Scores measure term overlap only. Verify every note against its source.

## 1. Synthetic example A · Table 1 (0.419)

INT8 matrix accelerator uses SRAM tiling to reduce memory traffic during inference.

- Node — 28 nm
- Precision — INT8
- Workload — matrix multiplication
- Measurement — simulation

## 2. Synthetic example B · Section 2 (0.384)

Sparse accelerator skips zero weights during convolution inference. Memory traffic includes sparse indices.

- Node — unknown
- Precision — INT4
- Workload — convolution
- Measurement — simulation

## Comparison checks
- Missing node metadata
- Different precision values
- Different workload values
Matching labels alone do not establish comparable benchmarks.
