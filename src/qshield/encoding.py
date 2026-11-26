"""Quantum state encoding for the BB84 protocol."""

from qiskit import QuantumCircuit


def encode_bit(bit: int, basis: str) -> QuantumCircuit:
    """Encode a classical bit into a BB84 quantum state."""

    if bit not in (0, 1):
        raise ValueError("Bit must be 0 or 1.")

    if basis not in ("Z", "X"):
        raise ValueError("Basis must be Z or X.")

    circuit = QuantumCircuit(1)

    if bit == 1:
        circuit.x(0)

    if basis == "X":
        circuit.h(0)

    return circuit
