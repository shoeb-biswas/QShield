"""Automated tests for BB84 key sifting."""

import numpy as np
import pytest

from qshield.sifting import sift_keys


@pytest.mark.parametrize(
    "bob_bases, expected_indices",
    [
        (["Z", "Z", "X", "X"], [0, 3]),
        (["Z", "X", "Z", "X"], [0, 1, 2, 3]),
        (["X", "Z", "X", "Z"], []),
    ],
)
def test_sifting(bob_bases, expected_indices):
    alice_bits = np.array([1, 0, 1, 0])
    alice_bases = ["Z", "X", "Z", "X"]
    bob_bits = np.array([1, 1, 0, 0])

    result = sift_keys(
        alice_bits,
        alice_bases,
        bob_bits,
        bob_bases
    )

    indices = np.array(expected_indices, dtype=int)

    assert np.array_equal(
        result.matching_indices, indices
    )

    assert np.array_equal(
        result.alice_bits, alice_bits[indices]
    )

    assert np.array_equal(
        result.bob_bits, bob_bits[indices]
    )

    assert result.sifted_length == len(indices)
    assert result.efficiency == len(indices) / 4


@pytest.mark.parametrize(
    "a_bits, a_bases, b_bits, b_bases",
    [
        ([], [], [], []),
        ([0, 1], ["Z"], [0, 1], ["Z", "X"]),
        ([2], ["Z"], [0], ["Z"]),
        ([0], ["Z"], [2], ["Z"]),
        ([0], ["Y"], [0], ["Z"]),
    ],
)
def test_invalid_inputs(a_bits, a_bases, b_bits, b_bases):
    with pytest.raises(ValueError):
        sift_keys(a_bits, a_bases, b_bits, b_bases)
