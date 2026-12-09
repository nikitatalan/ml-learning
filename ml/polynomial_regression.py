import numpy as np
from matplotlib import pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import add_dummy_feature, PolynomialFeatures

np.random.seed(42)
m = 100
X = 6 * np.random.rand(m, 1) - 3
y = 0.5 * X**2 + X + 2 + np.random.randn(m, 1)

poly_features = PolynomialFeatures(degree = 2, include_bias = False)
X_poly = poly_features.fit_transform(X)
print(X[0], X_poly[0])
lin_reg = LinearRegression()
lin_reg.fit(X_poly, y)
print(lin_reg.intercept_, lin_reg.coef_)
y_predict = lin_reg.predict(X_poly)

fig, ax = plt.subplots(figsize=(12, 5))
ax.scatter(X, y)
ax.grid(True)
ax.set_xlabel("X")
ax.set_ylabel("y")
# creating new data points, because previous ones were randomly ordered
X_new = np.linspace(-3, 3, 100).reshape(-1, 1)   # 100 sorted points from -3 to 3
X_new_poly = poly_features.transform(X_new)      # transform, NOT fit_transform, cause our model is already trained
y_new = lin_reg.predict(X_new_poly)
ax.plot(X_new, y_new, "r-", label="prediction")
ax.legend()
plt.show()