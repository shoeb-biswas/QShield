"""Alice: quantum state sender for BB84."""

from dataclasses import dataclass

import numpy as np
from qiskit import QuantumCircuit

from .encoding import encode_bit


@dataclass
class AliceTransmission:
    bits: np.ndarray
    bases: np.ndarray
    circuits: list[QuantumCircuit]


class Alice:
    """Generate and encode BB84 quantum states."""

    def __init__(self, seed: int | None = None):
        self.rng = np.random.default_rng(seed)

    def generate_bits(self, n: int) -> np.ndarray:
        if n <= 0:
            raise ValueError("Number of bits must be positive.")

        return self.rng.integers(0, 2, size=n)

    def generate_bases(self, n: int) -> np.ndarray:
        if n <= 0:
            raise ValueError("Number of bases must be positive.")

        return self.rng.choice(["Z", "X"], size=n)

    def prepare_transmission(self, n: int) -> AliceTransmission:
        bits = self.generate_bits(n)
        bases = self.generate_bases(n)

        circuits = [
            encode_bit(int(bit), str(basis))
            for bit, basis in zip(bits, bases)
        ]

        return AliceTransmission(
            bits=bits,
            bases=bases,
            circuits=circuits
        )
