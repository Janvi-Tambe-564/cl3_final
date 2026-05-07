import numpy as np
X = np.array([
[0.1, 0.2],
[0.15, 0.25],
[0.2, 0.3],
[0.8, 0.9],
[0.75, 0.85],
[0.9, 0.95]
])
y = np.array([0, 0, 0, 1, 1, 1])
num_detectors = 5
detectors = np.random.rand(num_detectors, 2)
print("Generated Detectors:\n", detectors)
def distance(a, b):
    return np.sqrt(np.sum((a - b)**2))
def predict(sample):
    threshold = 0.5
    for d in detectors:
        if distance(sample, d) < threshold:
            return 1 # Damage detected
    return 0
print("\nClassification Results:")

for i in range(len(X)):
    pred = predict(X[i])
    print("Input:", X[i], "Predicted:", pred, "Actual:", y[i])