from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Create a quantum circuit
qc = QuantumCircuit(1, 1)

# Create superposition
qc.h(0)

# Measure the qubit
qc.measure(0, 0)

# Initialize quantum simulator
simulator = AerSimulator()

# Transpile the circuit
compiled_circuit = transpile(qc, simulator)

# Execute the circuit
result = simulator.run(
    compiled_circuit,
    shots=1024
).result()

# Display results
counts = result.get_counts()

print("QShield Quantum Engine Test")
print(qc.draw())
print("Measurement Results:", counts)
print("Quantum simulation completed successfully!")
