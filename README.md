# QShield

### Quantum Communication Security Platform

QShield is an open-source quantum communication
security simulation platform designed to explore,
simulate, and evaluate Quantum Key Distribution
(QKD) protocols under realistic noise and
eavesdropping scenarios.

## Project Objectives

- Implement the BB84 Quantum Key Distribution protocol.
- Simulate quantum communication channels.
- Detect potential eavesdropping attempts.
- Analyze Quantum Bit Error Rate (QBER).
- Evaluate quantum channel noise.
- Implement key reconciliation and privacy amplification.
- Demonstrate secure messaging using derived keys.
- Develop an interactive security dashboard.

## Planned Features

- BB84 Quantum Engine
- Eavesdropping Simulation
- Quantum Noise Modeling
- QBER Analysis
- Security Assessment Engine
- Quantum Key Management
- AES-GCM Encryption Demonstration
- Interactive Streamlit Dashboard

## Technology Stack

- Python
- Qiskit
- Qiskit Aer
- Qiskit IBM Runtime
- Streamlit
- NumPy
- Pandas
- Matplotlib
- Cryptography
- Pytest

## Installation

Create and activate a compatible Python environment,
then install the dependencies:

    pip install -r requirements.txt

## Research Areas

- Quantum Computing
- Quantum Cryptography
- Quantum Key Distribution
- Quantum Communication
- Quantum Information Security

## Project Status

Under active development.

## Limitations

QShield is a simulation and educational research
platform. It is not a deployed optical QKD network
or a production-certified cryptographic system.

## Developer

MD. Shoeb Hossain
B.Sc. in Software Engineering
Daffodil International University, Bangladesh


## Implemented Components

- BB84 quantum state encoding
- Alice quantum state preparation
- Bob quantum measurement
- Ideal Alice-Bob integration
- Vectorized BB84 key sifting
- Quantum Bit Error Rate calculation
- Random parameter estimation
- Public sample removal
- Ideal BB84 pipeline integration
- Automated unit testing

## Running Tests

From the project root directory:

    PYTHONPATH=src python -m pytest tests/ -v

Current baseline: 44 passing tests.

## Development Journal

- [Day 2 — BB84 Quantum Engine](docs/day02.md)
- [Day 3 — Key Sifting and QBER Engine](docs/day03.md)
