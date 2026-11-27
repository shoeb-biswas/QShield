"""Basis reconciliation and key sifting for BB84."""

from dataclasses import dataclass

import numpy as np


@dataclass
class SiftingResult:
    alice_bits: np.ndarray
    bob_bits: np.ndarray
    matching_indices: np.ndarray
    total_bits: int

    @property
    def sifted_length(self) -> int:
        return len(self.alice_bits)

    @property
    def efficiency(self) -> float:
        return self.sifted_length / self.total_bits


def sift_keys(
    alice_bits: np.ndarray,
    alice_bases: np.ndarray,
    bob_bits: np.ndarray,
    bob_bases: np.ndarray
) -> SiftingResult:
    """Retain bits where Alice and Bob used matching bases."""

    alice_bits = np.asarray(alice_bits)
    alice_bases = np.asarray(alice_bases)
    bob_bits = np.asarray(bob_bits)
    bob_bases = np.asarray(bob_bases)

    arrays = (alice_bits, alice_bases, bob_bits, bob_bases)

    if any(arr.ndim != 1 for arr in arrays):
        raise ValueError("Inputs must be one-dimensional.")

    n = len(alice_bits)

    if n == 0:
        raise ValueError("Input arrays cannot be empty.")

    if any(len(arr) != n for arr in arrays):
        raise ValueError("All input arrays must have equal length.")

    if not np.all(np.isin(alice_bits, [0, 1])):
        raise ValueError("Invalid Alice bits.")

    if not np.all(np.isin(bob_bits, [0, 1])):
        raise ValueError("Invalid Bob bits.")

    if not np.all(np.isin(alice_bases, ["Z", "X"])):
        raise ValueError("Invalid Alice bases.")

    if not np.all(np.isin(bob_bases, ["Z", "X"])):
        raise ValueError("Invalid Bob bases.")

    mask = alice_bases == bob_bases

    matching_indices = np.flatnonzero(mask)

    return SiftingResult(
        alice_bits=alice_bits[mask],
        bob_bits=bob_bits[mask],
        matching_indices=matching_indices,
        total_bits=n
    )
