"""Unit tests for BB84 quantum state encoding."""

import numpy as np
import pytest

from qiskit.quantum_info import Statevector
from qshield.encoding import encode_bit


@pytest.mark.parametrize(
    "bit, basis, expected",
    [
        (0, "Z", [1, 0]),
        (1, "Z", [0, 1]),
        (0, "X", [1 / np.sqrt(2), 1 / np.sqrt(2)]),
        (1, "X", [1 / np.sqrt(2), -1 / np.sqrt(2)]),
    ],
)
def test_quantum_state_encoding(bit, basis, expected):
    circuit = encode_bit(bit, basis)
    state = Statevector.from_instruction(circuit)

    assert np.allclose(state.data, expected)


@pytest.mark.parametrize("bit", [-1, 2])
def test_invalid_bit(bit):
    with pytest.raises(ValueError):
        encode_bit(bit, "Z")


@pytest.mark.parametrize("basis", ["Y", "A", ""])
def test_invalid_basis(basis):
    with pytest.raises(ValueError):
        encode_bit(0, basis)
