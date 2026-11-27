"""End-to-end integration test for ideal BB84."""

import numpy as np

from qshield.alice import Alice
from qshield.bob import Bob
from qshield.sifting import sift_keys
from qshield.parameter_estimation import estimate_parameters


def test_ideal_bb84_pipeline():
    alice = Alice(seed=42)
    bob = Bob(seed=123)

    transmission = alice.prepare_transmission(128)

    measurement = bob.receive(
        transmission.circuits
    )

    sifted = sift_keys(
        transmission.bits,
        transmission.bases,
        measurement.results,
        measurement.bases
    )

    assert sifted.total_bits == 128
    assert sifted.sifted_length >= 2

    assert np.array_equal(
        sifted.alice_bits,
        sifted.bob_bits
    )

    estimation = estimate_parameters(
        sifted.alice_bits,
        sifted.bob_bits,
        sample_fraction=0.25,
        seed=456
    )

    assert estimation.qber_result.qber == 0.0

    assert (
        estimation.sample_size
        + estimation.remaining_length
        == sifted.sifted_length
    )

    assert np.array_equal(
        estimation.alice_remaining,
        estimation.bob_remaining
    )

    assert len(np.intersect1d(
        estimation.sample_indices,
        estimation.remaining_indices
    )) == 0
