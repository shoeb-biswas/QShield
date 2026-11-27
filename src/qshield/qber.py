"""Quantum Bit Error Rate calculation for BB84."""

from dataclasses import dataclass

import numpy as np


@dataclass
class QBERResult:
    tested_bits: int
    error_count: int
    error_indices: np.ndarray

    @property
    def qber(self) -> float:
        return self.error_count / self.tested_bits

    @property
    def percentage(self) -> float:
        return self.qber * 100


def calculate_qber(
    alice_bits: np.ndarray,
    bob_bits: np.ndarray
) -> QBERResult:
    """Calculate QBER from two aligned bit arrays."""

    alice_bits = np.asarray(alice_bits)
    bob_bits = np.asarray(bob_bits)

    if alice_bits.ndim != 1 or bob_bits.ndim != 1:
        raise ValueError("Inputs must be one-dimensional.")

    if len(alice_bits) == 0:
        raise ValueError("Cannot calculate QBER for empty bits.")

    if len(alice_bits) != len(bob_bits):
        raise ValueError("Bit arrays must have equal length.")

    if not np.all(np.isin(alice_bits, [0, 1])):
        raise ValueError("Invalid Alice bits.")

    if not np.all(np.isin(bob_bits, [0, 1])):
        raise ValueError("Invalid Bob bits.")

    error_mask = alice_bits != bob_bits
    error_indices = np.flatnonzero(error_mask)

    return QBERResult(
        tested_bits=len(alice_bits),
        error_count=len(error_indices),
        error_indices=error_indices
    )
