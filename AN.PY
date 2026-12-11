# Artificial neuron: no extra libraries needed
inputs = [2.0, 3.0]
weights = [0.4, 0.6]
bias = 0.5
z = sum(x * w for x, w in zip(inputs, weights)) + bias
print("Weighted sum:", z)
print("Neuron output (ReLU):", max(0.0, z))