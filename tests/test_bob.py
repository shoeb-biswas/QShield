"""Unit tests for the BB84 Bob module."""

import numpy as np
import pytest

from qshield.bob import Bob
from qshield.encoding import encode_bit


def test_generate_bases():
    bob = Bob(seed=123)
    bases = bob.generate_bases(100)

    assert len(bases) == 100
    assert np.all(np.isin(bases, ["Z", "X"]))


def test_matching_basis_measurement(monkeypatch):
    bob = Bob(seed=123)

    circuits = [
        encode_bit(0, "Z"),
        encode_bit(1, "Z"),
        encode_bit(0, "X"),
        encode_bit(1, "X"),
    ]

    monkeypatch.setattr(
        bob,
        "generate_bases",
        lambda n: np.array(["Z", "Z", "X", "X"])
    )

    measurement = bob.receive(circuits)

    assert np.array_equal(
        measurement.results,
        [0, 1, 0, 1]
    )


def test_original_circuit_unchanged():
    bob = Bob()
    circuit = encode_bit(1, "X")
    original = circuit.copy()

    bob.prepare_measurement(circuit, "X")

    assert circuit == original


def test_invalid_basis():
    bob = Bob()
    circuit = encode_bit(0, "Z")

    with pytest.raises(ValueError):
        bob.prepare_measurement(circuit, "Y")


def test_empty_transmission():
    bob = Bob()

    with pytest.raises(ValueError):
        bob.receive([])
