# Day 2 — BB84 Quantum Engine Development

## Objectives

- Understand BB84 quantum state encoding.
- Implement Alice and Bob modules.
- Verify ideal quantum communication.
- Establish automated unit testing.

## Implemented Modules

### encoding.py
- BB84 quantum state preparation.
- Z-basis and X-basis encoding.
- Input validation.

### alice.py
- Random classical bit generation.
- Random basis selection.
- Quantum circuit preparation.
- Reproducible simulation.

### bob.py
- Independent basis selection.
- Quantum measurement circuit preparation.
- Batch execution using Qiskit Aer.
- Single-shot measurement per qubit.

## Integration Test Results

- Transmitted qubits: 20
- Matching bases: 10
- Mismatched bases: 10
- Errors in matching bases: 0
- Observed matched-basis QBER: 0%

## Automated Testing

| Module | Passed | Failed |
|---|---:|---:|
| Encoding | 9 | 0 |
| Alice | 6 | 0 |
| Bob | 5 | 0 |
| Total | 20 | 0 |

Test execution time: 0.43 seconds.

## Known Warnings

Two deprecation warnings originated from the
IBM Runtime translation plugin.

## Current Limitations

- Ideal noise-free simulation only.
- No eavesdropping simulation yet.
- No dedicated key sifting module yet.
- No finite-key security analysis.
- No information reconciliation.
- No privacy amplification.
- Randomness is intended for simulation,
  not production cryptography.
- Full code coverage has not been measured.

## Next Milestone

Implement the BB84 key sifting mechanism
and establish the QBER estimation module.
