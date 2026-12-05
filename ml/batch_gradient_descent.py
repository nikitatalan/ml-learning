import numpy as np
from matplotlib import pyplot as plt
from sklearn.preprocessing import add_dummy_feature

eta = 0.1 # learning rate
n_epochs = 500

rng = np.random.default_rng(42)
m = 100 # number of instances
X = 2 * rng.random((m, 1)) # column vector
y = 4 + 3 * X + rng.standard_normal((m, 1)) # column vector with the noise
X_b = add_dummy_feature(X)

# prediction points
X_new = np.array([[0], [2]])
X_new_b = add_dummy_feature(X_new)

m = len(X_b) # number of instances
theta_init = rng.standard_normal((2, 1)) # randomly initialized model parameters

eta_list = np.array([0.1, 0.5])
fig, axes = plt.subplots(1, len(eta_list), figsize=(12, 5), sharey=True)

theta_list = []
for i, eta in enumerate(eta_list):
    ax = axes[i]
    ax.scatter(X, y)
    ax.grid(True)
    ax.set_xlabel("X")
    ax.set_ylabel("y")
    ax.set_ylim(0, 14)
    theta = theta_init.copy()
    for epoch in range(n_epochs):
        gradients = 2 / m * X_b.T @ (X_b @ theta - y)
        theta = theta - eta * gradients
        y_predict = X_new_b @ theta
        if i == 0:
            ax.plot(X_new, y_predict, "r-", label=f"eta = {eta}")
        elif i == 1:
            ax.plot(X_new, y_predict, "y-", label=f"eta = {eta}")



plt.show()
