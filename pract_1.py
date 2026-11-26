from qiskit import QuantumCircuit

qc = QuantumCircuit(2)

print("Initial Circuit: ");
print(qc) 
qc.h(0)
print("After applying H gate: ");
print(qc);
