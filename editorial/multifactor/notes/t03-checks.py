"""Recomputations for t03-critic-skeptic-grok. Run: python3 t03-checks.py"""
import math
import numpy as np

rng = np.random.default_rng(0)

# Centering a regressor in a regression with an intercept does not change the slope.
x = rng.normal(size=50)
y = 2 + 3 * x + rng.normal(scale=0.5, size=50)
X = np.column_stack([np.ones(50), x])
b = np.linalg.lstsq(X, y, rcond=None)[0]
xc = x - x.mean()
bc = np.linalg.lstsq(np.column_stack([np.ones(50), xc]), y, rcond=None)[0]
print("slope raw/centered", b[1], bc[1], "intercepts", b[0], bc[0])

# Without an intercept, centering changes the fit.
sse = lambda yhat: np.sum((y - yhat) ** 2)
b0 = np.linalg.lstsq(x.reshape(-1, 1), y, rcond=None)[0]
bc0 = np.linalg.lstsq(xc.reshape(-1, 1), y, rcond=None)[0]
print("no-intercept SSE raw/centered", sse(x * b0), sse(xc * bc0))

# Orthogonal rotation leaves residuals and B Ohm B' unchanged; factor returns change.
B = np.array([[1.0, 0.5], [1.0, -0.5], [1.0, 1.5]])
f = np.array([0.01, -0.02])
eps = np.array([0.001, -0.002, 0.0015])
theta = math.pi / 3
Q = np.array([[math.cos(theta), -math.sin(theta)], [math.sin(theta), math.cos(theta)]])
Om = np.array([[0.04, 0.01], [0.01, 0.09]])
print("rotation f ->", Q.T @ f, "residuals match", np.allclose(B @ f, (B @ Q) @ (Q.T @ f)))
print("factor cov contribution match", np.allclose(B @ Om @ B.T, (B @ Q) @ (Q.T @ Om @ Q) @ (B @ Q).T))

# Weights that sum to 1 need not have a small sum of squares.
print("one-stock sum of squares", np.sum(np.array([1.0]) ** 2))
print("90/10 sum of squares", np.sum(np.array([0.9, 0.1]) ** 2))

# Country column plus a full industry partition is rank-deficient.
Bcol = np.array([[1, 1, 0], [1, 1, 0], [1, 0, 1], [1, 0, 1]], dtype=float)
print("rank", np.linalg.matrix_rank(Bcol), "of", Bcol.shape[1])

# Heavy tails do not imply E|X|/sigma < sqrt(2/pi).
# Symmetric mixture: P(|X|=1)=0.98, P(|X|=4)=0.02.
u = rng.random(2_000_000)
sign = np.where(rng.random(2_000_000) < 0.5, -1.0, 1.0)
mix = sign * np.where(u < 0.02, 4.0, 1.0)
sig = mix.std()
ratio = np.mean(np.abs(mix)) / sig
kurt = np.mean(mix**4) / sig**4
print("mixture E|X|/sigma", ratio, "kurtosis", kurt, "normal benchmark", math.sqrt(2 / math.pi))

t5 = rng.standard_t(5, size=2_000_000)
print("t5 E|X|/sigma", np.mean(np.abs(t5)) / t5.std())
