import numpy as np
from matplotlib import pyplot as plt
from sklearn.linear_model import SGDRegressor

n_epochs = 50

# create a dataset
np.random.seed(42)
m = 100 # number of instances
X = 2 * np.random.rand(m, 1) # column vector
y = 4 + 3 * X + np.random.randn(m, 1) # column vector with the noise

sgd_reg = SGDRegressor(
    max_iter = 1000, tol=1e-5, penalty= None,
    n_iter_no_change=100, eta0=0.01, random_state=42
)
sgd_reg.fit(X, y.ravel()) # y.ravel() because fit() expects 1d targets
print(sgd_reg.intercept_, sgd_reg.coef_)

X_new = np.array([[0], [2]])
y_predict = sgd_reg.predict(X_new)

fig, ax = plt.subplots(figsize=(12, 5))
ax.scatter(X, y)
ax.grid(True)
ax.set_xlabel("X")
ax.set_ylabel("y")
ax.set_ylim(0, 14)
ax.plot(X_new, y_predict, "r-", label="prediction")
plt.show()