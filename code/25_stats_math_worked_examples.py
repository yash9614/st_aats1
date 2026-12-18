"""Round 7: checks the worked numbers added from the Nrish_Karik_SataDience/Stats notes.

Covers math_foundations.md (vectors, cosine similarity, projection, matrices,
transformations, inverse, eigenvalues, derivatives, gradient descent),
probability_theory.md (card examples), distributions.md (binomial and Poisson)
and model_evaluation_metrics.md (adjusted R2).
Run: python code/25_stats_math_worked_examples.py
Deterministic: no randomness is used.
"""
import numpy as np
from scipy import stats


def show(label, value):
    print(f"{label}: {value}")


def r(x, k=4):
    return round(float(x), k)


# Vectors
show("sensor sum (3,5,7)+(2,4,6)", (np.array([3, 5, 7]) + np.array([2, 4, 6])).tolist())
show("discount amounts (100,200) x (0.10,0.15)", (np.array([100, 200]) * np.array([0.10, 0.15])).round(2).tolist())
show("cm to m: 0.01 x (160,170,180)", (0.01 * np.array([160, 170, 180])).round(2).tolist())
show("length (3,4)", np.linalg.norm([3, 4]))
show("length (2,3,6)", np.linalg.norm([2, 3, 6]))
show("unit vector of (3,4)", (np.array([3, 4]) / 5).tolist())
show("dot (2,3).(4,5)", 2 * 4 + 3 * 5)
a = np.array([1, 2, 0, 3, 1.0])
b = np.array([2, 0, 1, 1, 1.0])
show("cosine similarity ratings", (a @ b, r(np.linalg.norm(a), 3), r(np.linalg.norm(b), 3),
                                   r(a @ b / np.linalg.norm(a) / np.linalg.norm(b), 3)))

# Projection
x, v = np.array([4.0, 2.0]), np.array([3.0, 1.0])
proj = (x @ v) / (v @ v) * v
show("projection of (4,2) on (3,1)", (proj.round(3).tolist(), r((x - proj) @ v)))

# Matrices
A = np.array([[1, 2, 3], [4, 5, 6]])
B = np.array([[7, 8], [9, 10], [11, 12]])
show("matrix product", (A @ B).tolist())
show("transpose shape of 2x3", A.T.shape)

# Transformations
p = np.array([2, 1])
for name, M in [("scale x by 2", [[2, 0], [0, 1]]), ("rotate 90", [[0, -1], [1, 0]]),
                ("reflect x-axis", [[1, 0], [0, -1]]), ("shear", [[1, 1], [0, 1]])]:
    show(f"{name} of (2,1)", (np.array(M) @ p).tolist())

# Inverse
show("inverse of [[2,1],[1,1]]", np.linalg.inv([[2, 1], [1, 1]]).tolist())
show("f(4)=11 for 2x+3, inverse", (2 * 4 + 3, (11 - 3) / 2))

# Eigen
M = np.array([[4.0, 2.0], [2.0, 3.0]])
vals, vecs = np.linalg.eigh(M)
order = np.argsort(vals)[::-1]
vals, vecs = vals[order], vecs[:, order]
show("eigenvalues", vals.round(3).tolist())
show("eigenvectors (columns)", np.abs(vecs).round(3).tolist())
assert np.allclose(M @ vecs[:, 0], vals[0] * vecs[:, 0])

# Derivatives
show("d/dx 3x^4 at x=2", 12 * 2 ** 3)
show("tangent slope of x^2-6x+1 at 0", -6)

# Gradient descent
xs = np.array([1.0, 2.0, 3.0])
ys = xs.copy()
th = 0.5
for step in range(3):
    grad = 2 * np.mean((th * xs - ys) * xs)
    cost = np.mean((th * xs - ys) ** 2)
    show(f"GD step {step}: theta, gradient, J", (r(th), r(grad, 3), r(cost, 6)))
    th = th - 0.1 * grad

# Probability cards
show("P(king or queen)", r(8 / 52))
show("P(king or heart)", r(16 / 52))
show("P(heads then tails)", 0.25)
show("P(king then queen, no replacement)", r(4 / 52 * 4 / 51, 5))
show("P(king then queen, with replacement)", r((4 / 52) ** 2, 5))

# Distributions
show("Binomial n=5 p=0.5, P(X=3)", r(stats.binom.pmf(3, 5, 0.5)))
show("Poisson(3): P(5), P(<=3), P(>=5)",
     (r(stats.poisson.pmf(5, 3)), r(stats.poisson.cdf(3, 3)), r(stats.poisson.sf(4, 3))))

# Adjusted R2
show("adjusted R2: R2=0.85, N=50, p=5", r(1 - (1 - 0.85) * 49 / 44, 3))
