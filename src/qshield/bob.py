"""Bob: quantum state receiver for BB84."""

from dataclasses import dataclass

import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator


@dataclass
class BobMeasurement:
    bases: np.ndarray
    results: np.ndarray


class Bob:
    """Receive and measure BB84 quantum states."""

    def __init__(self, seed: int | None = None):
        self.rng = np.random.default_rng(seed)
        self.simulator = AerSimulator()

    def generate_bases(self, n: int) -> np.ndarray:
        if n <= 0:
            raise ValueError("Number of bases must be positive.")

        return self.rng.choice(["Z", "X"], size=n)

    def prepare_measurement(
        self,
        circuit: QuantumCircuit,
        basis: str
    ) -> QuantumCircuit:

        if basis not in ("Z", "X"):
            raise ValueError("Basis must be Z or X.")

        measurement = circuit.copy()

        if basis == "X":
            measurement.h(0)

        measurement.measure_all()

        return measurement

    def receive(
        self,
        circuits: list[QuantumCircuit]
    ) -> BobMeasurement:

        if not circuits:
            raise ValueError("No quantum circuits received.")

        bases = self.generate_bases(len(circuits))

        measurement_circuits = [
            self.prepare_measurement(circuit, str(basis))
            for circuit, basis in zip(circuits, bases)
        ]

        compiled = transpile(
            measurement_circuits,
            self.simulator
        )

        simulation_seed = int(
            self.rng.integers(0, 2**31 - 1)
        )

        result = self.simulator.run(
            compiled,
            shots=1,
            memory=True,
            seed_simulator=simulation_seed
        ).result()

        results = np.array([
            int(result.get_memory(i)[0], 2)
            for i in range(len(circuits))
        ])

        return BobMeasurement(
            bases=bases,
            results=results
        )
