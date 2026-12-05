import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import add_dummy_feature
# generate some linear-looking data
rng = np.random.default_rng(42)
m = 100 # number of instances
X = 2 * rng.random((m, 1)) # column vector
y = 4 + 3 * X + rng.standard_normal((m, 1)) # column vector with the noise

X_b = add_dummy_feature(X) # adding X0 = 1 as a bias
# the formula for normal equation is (Xt X)^-1*Xt*y
# where Xt is transposed X and ^-1 is inverse, the complexity of this approach is about O(n^3)
# we use @ for matrix multiplication.
theta_best = np.linalg.inv(X_b.T @ X_b) @ X_b.T @ y
print(theta_best)

# make predictions
X_new = np.array([[0], [2]])
X_new_b = add_dummy_feature(X_new)
y_predict = X_new_b @ theta_best
print(y_predict)

# linear regression model
lin_reg = LinearRegression()
lin_reg.fit(X, y)
print(lin_reg.intercept_, lin_reg.coef_)
y_predict = lin_reg.predict(X_new)
print(y_predict)

fig, ax = plt.subplots(figsize=(10, 5))
ax.scatter(X, y)
ax.plot(X_new, y_predict, "r-", label="predictions")
ax.grid(True)
ax.set_xlabel("X")
ax.set_ylabel("y")
ax.set_ylim(0, 14)
plt.show()



