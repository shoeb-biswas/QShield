"""Parameter estimation and public sample removal for BB84."""

from dataclasses import dataclass

import numpy as np

from .qber import QBERResult, calculate_qber


@dataclass
class ParameterEstimationResult:
    qber_result: QBERResult
    sample_indices: np.ndarray
    remaining_indices: np.ndarray
    alice_remaining: np.ndarray
    bob_remaining: np.ndarray
    original_length: int

    @property
    def sample_size(self) -> int:
        return len(self.sample_indices)

    @property
    def remaining_length(self) -> int:
        return len(self.alice_remaining)


def estimate_parameters(
    alice_bits: np.ndarray,
    bob_bits: np.ndarray,
    sample_fraction: float = 0.25,
    seed: int | None = None
) -> ParameterEstimationResult:
    """Estimate sample QBER and remove all disclosed bits."""

    alice_bits = np.asarray(alice_bits)
    bob_bits = np.asarray(bob_bits)

    if alice_bits.ndim != 1 or bob_bits.ndim != 1:
        raise ValueError("Inputs must be one-dimensional.")

    if len(alice_bits) != len(bob_bits):
        raise ValueError("Bit arrays must have equal length.")

    n = len(alice_bits)

    if n < 2:
        raise ValueError("At least two sifted bits are required.")

    if not np.all(np.isin(alice_bits, [0, 1])):
        raise ValueError("Invalid Alice bits.")

    if not np.all(np.isin(bob_bits, [0, 1])):
        raise ValueError("Invalid Bob bits.")

    if not 0 < sample_fraction < 1:
        raise ValueError("Sample fraction must be between 0 and 1.")

    sample_size = max(
        1,
        min(n - 1, int(n * sample_fraction))
    )

    rng = np.random.default_rng(seed)

    sample_indices = np.sort(
        rng.choice(n, size=sample_size, replace=False)
    )

    qber_result = calculate_qber(
        alice_bits[sample_indices],
        bob_bits[sample_indices]
    )

    remaining_mask = np.ones(n, dtype=bool)
    remaining_mask[sample_indices] = False

    remaining_indices = np.flatnonzero(remaining_mask)

    return ParameterEstimationResult(
        qber_result=qber_result,
        sample_indices=sample_indices,
        remaining_indices=remaining_indices,
        alice_remaining=alice_bits[remaining_mask],
        bob_remaining=bob_bits[remaining_mask],
        original_length=n
    )
