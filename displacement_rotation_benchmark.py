import pennylane as qml
from pennylane import numpy as np

dev = qml.device("default.gaussian", wires=4)

@qml.qnode(dev)
def circuit(alpha=2.5):
    for i in range(4):
        qml.Displacement(alpha * np.random.randn(), alpha * np.random.randn(), wires=i)
    qml.Rotation(1.7, wires=range(4))
    return [qml.expval(qml.X(i)) for i in range(4)]

print(circuit(shots=10000))
