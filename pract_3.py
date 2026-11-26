from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_bloch_multivector
import matplotlib.pyplot as plt

qc = QuantumCircuit(1)

print("Applying T-Gate")
state1 = Statevector.from_instruction(qc)
qc.h(0)
qc.t(0)
state2 = Statevector.from_instruction(qc)

print("Initial State: ",state1);
print("Final State: ",state2);

fig1 = plot_bloch_multivector(state1);
fig1.text(0.5,0.002, "Before Gate", ha="center", fontsize=12)
plt.show()
fig2 = plot_bloch_multivector(state2);
fig2.text(0.5,0.002, "After T-Gate", ha="center", fontsize=12)
plt.show()