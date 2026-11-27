"""Automated tests for QBER calculation."""

import numpy as np
import pytest

from qshield.qber import calculate_qber


@pytest.mark.parametrize(
    "bob_bits, expected_errors, expected_qber",
    [
        ([1, 0, 1, 0], 0, 0.0),
        ([1, 1, 1, 0], 1, 0.25),
        ([0, 1, 0, 1], 4, 1.0),
    ],
)
def test_qber(bob_bits, expected_errors, expected_qber):
    alice_bits = [1, 0, 1, 0]

    result = calculate_qber(alice_bits, bob_bits)

    assert result.tested_bits == 4
    assert result.error_count == expected_errors
    assert result.qber == pytest.approx(expected_qber)

    assert result.percentage == pytest.approx(
        expected_qber * 100
    )


@pytest.mark.parametrize(
    "alice_bits, bob_bits",
    [
        ([], []),
        ([0, 1], [0]),
        ([2], [0]),
        ([0], [-1]),
    ],
)
def test_invalid_inputs(alice_bits, bob_bits):
    with pytest.raises(ValueError):
        calculate_qber(alice_bits, bob_bits)
