# Day 3 — Key Sifting and QBER Engine

## Objectives

- Implement BB84 basis reconciliation.
- Calculate Quantum Bit Error Rate (QBER).
- Implement random parameter estimation.
- Remove publicly disclosed sample bits.
- Validate the ideal BB84 pipeline.

## Implemented Modules

### sifting.py

- Vectorized basis matching.
- Sifted bit extraction.
- Original matching indices.
- Sifting efficiency calculation.
- Input validation.

### qber.py

- Quantum Bit Error Rate calculation.
- Error count and error indices.
- Percentage-based reporting.
- Input validation.

### parameter_estimation.py

- Random sampling without replacement.
- Sample-based QBER estimation.
- Public sample removal.
- Remaining key material extraction.
- Reproducible simulation.

## Experimental Results

### Key Sifting

- Transmitted bits: 8
- Sifted bits: 5
- Sifting efficiency: 62.50%

### QBER Verification

| Scenario | Expected | Observed |
|---|---:|---:|
| No errors | 0% | 0% |
| Moderate errors | 25% | 25% |
| All bits incorrect | 100% | 100% |

### Parameter Estimation

- Original sifted bits: 100
- Artificially introduced errors: 10
- Public sample size: 25
- Sample errors: 3
- Estimated QBER: 12%
- Remaining key material: 75 bits
- Sample overlap: 0

The difference between the full-string error rate
and sample QBER is due to sampling fluctuation.

## Automated Testing

| Module | Passed | Failed |
|---|---:|---:|
| Encoding | 9 | 0 |
| Alice | 6 | 0 |
| Bob | 5 | 0 |
| Sifting | 8 | 0 |
| QBER | 7 | 0 |
| Parameter estimation | 8 | 0 |
| Integration | 1 | 0 |
| Total | 44 | 0 |

- New tests: 24
- Total passing tests: 44
- Execution time: 0.92 seconds
- Deprecation warnings: 4

## Current Limitations

- Ideal quantum channel only.
- No eavesdropping simulation yet.
- No physical quantum channel noise.
- No finite-key confidence bounds.
- No authenticated classical channel implementation.
- No information reconciliation.
- No privacy amplification.
- Simulation-grade randomness.
- Code coverage has not been measured.

The remaining key material is not a final secure key.

## Next Milestone

Develop a configurable BB84 simulation pipeline,
centralized experiment configuration, and
scientific baseline benchmarking.

