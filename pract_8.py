from qiskit import QuantumCircuit
from qiskit.quantum_info import DensityMatrix, Kraus, state_fidelity, purity, entropy
import numpy as np
import matplotlib.pyplot as plt

qc = QuantumCircuit(1)
qc.h(0)

rho0 = DensityMatrix.from_instruction(qc)


def bit_flip(p):
    return Kraus([
        np.sqrt(1 - p) * np.eye(2),
        np.sqrt(p) * np.array([[0, 1], [1, 0]])
    ])


def phase_flip(p):
    return Kraus([
        np.sqrt(1 - p) * np.eye(2),
        np.sqrt(p) * np.array([[1, 0], [0, -1]])
    ])


def depolarizing(p):
    I = np.eye(2)
    X = np.array([[0, 1], [1, 0]])
    Y = np.array([[0, -1j], [1j, 0]])
    Z = np.array([[1, 0], [0, -1]])

    return Kraus([
        np.sqrt(1 - 3 * p / 4) * I,
        np.sqrt(p / 4) * X,
        np.sqrt(p / 4) * Y,
        np.sqrt(p / 4) * Z
    ])


def amplitude_damping(gamma):
    return Kraus([
        np.array([[1, 0], [0, np.sqrt(1 - gamma)]]),
        np.array([[0, np.sqrt(gamma)], [0, 0]])
    ])


channels = {
    "Bit Flip": bit_flip,
    "Phase Flip": phase_flip,
    "Depolarizing": depolarizing,
    "Amplitude Damping": amplitude_damping
}

noise_levels = [0.00, 0.25, 0.50, 0.75, 1.00]

results = {}

print("Initial Density Matrix:")
print(rho0.data)
print("Initial Purity:", round(purity(rho0).real, 4))
print("Initial Entropy:", round(entropy(rho0, base=2).real, 4))

for name, channel_function in channels.items():
    results[name] = {
        "Fidelity": [],
        "Purity": [],
        "Entropy": []
    }

    print("\n" + "=" * 50)
    print(name, "CHANNEL")
    print("=" * 50)

    for p in noise_levels:
        channel = channel_function(p)
        rho_final = rho0.evolve(channel)

        fidelity = state_fidelity(rho0, rho_final).real
        state_purity = purity(rho_final).real
        state_entropy = entropy(rho_final, base=2).real

        results[name]["Fidelity"].append(fidelity)
        results[name]["Purity"].append(state_purity)
        results[name]["Entropy"].append(state_entropy)

        print("\nNoise Level:", p)
        print("Fidelity:", round(fidelity, 4))
        print("Purity:", round(state_purity, 4))
        print("Entropy:", round(state_entropy, 4))

        if p == 1.00:
            print("\nDensity Matrix at Maximum Noise:")
            print(np.round(rho_final.data, 4))

metrics = ["Fidelity", "Purity", "Entropy"]

for metric in metrics:
    plt.figure(figsize=(8, 5))
    
    for name in channels:
        plt.plot(
            noise_levels,
            results[name][metric],
            marker='o',
            label=name
        )
    
    plt.xlabel('Noise Parameter: ')
    plt.ylabel(metric)
    plt.title(metric + " vs Noise Level")
    plt.xticks(noise_levels)
    plt.grid(True)
    plt.legend()
    plt.show()