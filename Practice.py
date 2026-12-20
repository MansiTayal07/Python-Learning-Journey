import numpy as np
from pathlib import Path

root = Path(__file__).resolve().parent.parent
d = np.load(root / "data" / "processed" / "sub01_ses01_cond1.npz")
X, y, times = d["X"], d["y"], d["times"]

print("X shape:", X.shape) # it shoul be the number of rows and coloumns
print("Number of trials:", X.shape[0])
print("Number of channels:", X.shape[1])
print("Samples per trial:", X.shape[2])

print("First trial, first channel, first 5 samples:")
print(X[0, 0, :5])

print("Labels of the first 10 trials:", y[:10])

only_up = X[y == 0]
print("Shape of UP trials only:", only_up.shape)

print("Seconds per trial:", X.shape[2] / 256)