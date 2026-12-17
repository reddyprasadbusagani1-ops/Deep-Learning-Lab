import numpy as np

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([0, 0, 0, 1])

weights = np.zeros(2)
bias = 0

learning_rate = 0.1
epochs = 10

def activation(z):
    return 1 if z >= 0 else 0

for epoch in range(epochs):
    for i in range(len(X)):
        z = np.dot(X[i], weights) + bias
        prediction = activation(z)
        error = y[i] - prediction

        weights = weights + learning_rate * error * X[i]
        bias = bias + learning_rate * error

print("Perceptron AND Gate Results")

for i in range(len(X)):
    z = np.dot(X[i], weights) + bias
    prediction = activation(z)
    print(X[i], "Expected:", y[i], "Predicted:", prediction)

print("Final Weights:", weights)
print("Final Bias:", bias)