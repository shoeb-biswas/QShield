"""Unit tests for the BB84 Alice module."""

import numpy as np
import pytest

from qshield.alice import Alice


def test_generate_bits():
    alice = Alice(seed=42)
    bits = alice.generate_bits(100)

    assert len(bits) == 100
    assert np.all(np.isin(bits, [0, 1]))


def test_generate_bases():
    alice = Alice(seed=42)
    bases = alice.generate_bases(100)

    assert len(bases) == 100
    assert np.all(np.isin(bases, ["Z", "X"]))


def test_prepare_transmission():
    alice = Alice(seed=42)
    transmission = alice.prepare_transmission(20)

    assert len(transmission.bits) == 20
    assert len(transmission.bases) == 20
    assert len(transmission.circuits) == 20


def test_reproducibility():
    first = Alice(seed=42).prepare_transmission(20)
    second = Alice(seed=42).prepare_transmission(20)

    assert np.array_equal(first.bits, second.bits)
    assert np.array_equal(first.bases, second.bases)


@pytest.mark.parametrize("n", [0, -1])
def test_invalid_transmission_size(n):
    alice = Alice()

    with pytest.raises(ValueError):
        alice.prepare_transmission(n)
