"""Tests for parameter estimation and sample removal."""

import numpy as np
import pytest

from qshield.parameter_estimation import estimate_parameters


def test_sample_removal():
    alice = np.arange(100) % 2
    bob = alice.copy()

    result = estimate_parameters(
        alice, bob,
        sample_fraction=0.25,
        seed=123
    )

    assert result.sample_size == 25
    assert result.remaining_length == 75

    assert len(np.intersect1d(
        result.sample_indices,
        result.remaining_indices
    )) == 0

    combined = np.concatenate([
        result.sample_indices,
        result.remaining_indices
    ])

    assert np.array_equal(
        np.sort(combined), np.arange(100)
    )

    assert np.array_equal(
        result.alice_remaining,
        alice[result.remaining_indices]
    )

    assert np.array_equal(
        result.bob_remaining,
        bob[result.remaining_indices]
    )


def test_sample_qber():
    alice = np.zeros(100, dtype=int)
    bob = alice.copy()
    bob[:10] = 1

    result = estimate_parameters(
        alice, bob,
        sample_fraction=0.25,
        seed=123
    )

    expected_qber = np.mean(
        alice[result.sample_indices]
        != bob[result.sample_indices]
    )

    assert result.qber_result.qber == pytest.approx(
        expected_qber
    )


def test_reproducibility():
    alice = np.arange(100) % 2
    bob = alice.copy()

    first = estimate_parameters(alice, bob, seed=42)
    second = estimate_parameters(alice, bob, seed=42)

    assert np.array_equal(
        first.sample_indices,
        second.sample_indices
    )


@pytest.mark.parametrize(
    "alice, bob, fraction",
    [
        ([], [], 0.25),
        ([0], [0], 0.25),
        ([0, 1], [0], 0.25),
        ([0, 1], [0, 1], 0),
        ([0, 1], [0, 1], 1),
    ],
)
def test_invalid_inputs(alice, bob, fraction):
    with pytest.raises(ValueError):
        estimate_parameters(alice, bob, fraction)
