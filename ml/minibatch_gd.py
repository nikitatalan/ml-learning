import numpy as np
from matplotlib import pyplot as plt
from sklearn.preprocessing import add_dummy_feature

n_epochs = 50
t0, t1 = 5, 50 # learning schedule hyperparameters

# create a dataset
np.random.seed(42)
m = 100 # number of instances
X = 2 * np.random.rand(m, 1) # column vector
y = 4 + 3 * X + np.random.randn(m, 1) # column vector with the noise
X_b = add_dummy_feature(X)

# random initialization of theta
theta = np.random.randn(2, 1)

# learning schedule function for decreasing a learning rate eta
def learning_schedule(t):
    return t0 / (t + t1)

batch_size = 20
t = 0

for epoch in range(n_epochs):
    batch_indices = np.random.permutation(m) # shuffling the indexes of datapoints
    for iteration in range(0, m, batch_size):
        batch_indx = batch_indices[iteration:iteration+batch_size]
        Xi = X_b[batch_indx]
        yi = y[batch_indx]
        gradients = 2 / len(batch_indx) * Xi.T @ (Xi @ theta - yi)
        t += 1
        eta = learning_schedule(t)
        theta = theta - eta * gradients
print(theta)

X_new = np.array([[0], [2]])
X_new_b = add_dummy_feature(X_new)
y_predict = X_new_b @ theta

fig, ax = plt.subplots(figsize=(12, 5))
ax.scatter(X, y)
ax.grid(True)
ax.set_xlabel("X")
ax.set_ylabel("y")
ax.set_ylim(0, 14)
ax.plot(X_new, y_predict, "r-", label="prediction")
plt.show()
