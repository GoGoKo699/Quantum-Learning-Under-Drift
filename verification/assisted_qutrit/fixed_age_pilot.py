"""Gwen’s exact small-case certificates for the proposed distributed drift readout."""

from fractions import Fraction
from itertools import combinations, permutations, product

import numpy as np
import sympy as s
from scipy.optimize import linprog


d = 3
labels = list(product(range(d), repeat=3))
index = {label: n for n, label in enumerate(labels)}
identity = s.eye(d**3)


def permutation(order):
    result = s.zeros(d**3)
    for column, label in enumerate(labels):
        result[index[tuple(label[k] for k in order)], column] = 1
    return result


def partial_transpose_test(matrix):
    return s.Matrix(d**3, d**3, lambda row, col: matrix[
        index[labels[row][:2] + labels[col][2:]],
        index[labels[col][:2] + labels[row][2:]],
    ])


def sign(order):
    return (-1)**sum(order[j] > order[k] for j, k in combinations(range(3), 2))


perms = list(permutations(range(3)))
totally_symmetric = sum(map(permutation, perms), s.zeros(d**3)) / 6
totally_antisymmetric = sum((sign(p)*permutation(p) for p in perms), s.zeros(d**3)) / 6
sym_aa = (identity + permutation((1, 0, 2))) / 2
sym_a1b = (identity + permutation((2, 1, 0))) / 2
sym_a2b = (identity + permutation((0, 2, 1))) / 2
sectors = (
    totally_symmetric, sym_aa - totally_symmetric,
    identity - sym_aa - totally_antisymmetric, totally_antisymmetric,
)

# Two old specimens are unlabeled Bernoulli mixtures of the state P and I/d.
# Each matrix is hypothesis(signal) minus hypothesis(background), with fair labels.
same_epoch = (totally_symmetric / s.trace(totally_symmetric)
              - sym_aa / s.trace(sym_aa)
              + (sym_a1b + sym_a2b) / s.trace(sym_a1b)
              - 2*identity / d**3) / 4
one_recent = (sym_a2b / s.trace(sym_a2b) - identity / d**3) / 2
one_recent_sym = ((sym_a1b + sym_a2b) / (2*s.trace(sym_a1b)) - identity / d**3) / 2


def simultaneous_spectrum(matrices):
    blocks = [((), s.eye(matrices[0].rows))]
    for matrix in matrices:
        divided = []
        for signature, basis in blocks:
            restriction = (basis.T*basis).inv()*basis.T*matrix*basis
            assert basis*restriction == matrix*basis
            for value, _, vectors in restriction.eigenvects():
                new_basis = basis*s.Matrix.hstack(*vectors)
                divided.append((signature + (value,), new_basis))
        blocks = divided
    assert sum(basis.cols for _, basis in blocks) == matrices[0].rows
    return [signature for signature, _ in blocks]


def rational_vector(values):
    out = [Fraction(float(x)).limit_denominator(100000) for x in values]
    assert max(abs(float(x)-y) for x, y in zip(out, values, strict=True)) < 1e-8
    return s.Matrix([s.Rational(x.numerator, x.denominator) for x in out])


def assisted_ppt_same_epoch(k):
    # Full SU(d) twirl, swap of Alice's two input systems, isotropic resource twirl.
    # The binary accept effect has variables for each data sector and isotropic block.
    spectra = simultaneous_spectrum([partial_transpose_test(p) for p in sectors])
    resource_spectra = [(s.Integer(1),)] if k == 1 else [
        (s.Rational(sign, k), 1-s.Rational(sign, k)) for sign in (1, -1)
    ]
    inequalities = s.Matrix([[a*b for a in alpha for b in beta]
                             for alpha in spectra for beta in resource_spectra])
    cols = inequalities.cols
    A = inequalities.col_join(-inequalities).col_join(s.eye(cols)).col_join(-s.eye(cols))
    b = s.Matrix([1] * inequalities.rows + [0] * inequalities.rows + [1]*cols + [0]*cols)
    weights = [1] if k == 1 else [1, 0]
    c = s.Matrix([s.trace(p*same_epoch)*weight/2 for p in sectors for weight in weights])
    lp = linprog(-np.array(c, dtype=float).ravel(), A_ub=np.array(A, dtype=float),
                 b_ub=np.array(b, dtype=float).ravel(), bounds=[(None, None)]*cols,
                 method='highs')
    assert lp.success
    x = rational_vector(lp.x)
    y = rational_vector(-lp.ineqlin.marginals)
    assert all(entry >= 0 for entry in b-A*x)
    assert all(entry >= 0 for entry in y)
    assert A.T*y == c
    assert (c.T*x)[0] == (b.T*y)[0]
    return (c.T*x)[0]


def vector(a, b):
    return s.eye(d*d)[:, a*d+b]


def symmetric(a, b):
    return (vector(a, b) + vector(b, a))/s.sqrt(2)


def antisymmetric(a, b):
    return (vector(a, b) - vector(b, a))/s.sqrt(2)


def one_way_achievable(q):
    # Alice separates her two-input exchange symmetry sectors and performs a
    # U(3) covariant rank-two compression in each, then teleports the two-level
    # result. She broadcasts the sector, basis and teleportation bits. Bob
    # counterrotates his input and measures the corresponding Helstrom effect.
    delta = q*q*same_epoch + q*(1-q)*one_recent_sym
    total = s.Integer(0)
    for size, v in [(6, s.Matrix.hstack(vector(0, 0), symmetric(0, 1))),
                    (3, s.Matrix.hstack(antisymmetric(0, 1), antisymmetric(0, 2)))]:
        w = s.kronecker_product(v, s.eye(d))
        eigenvalues = (w.T*delta*w).eigenvals()
        total += s.Rational(size, 4)*sum(value*multiplicity
                                         for value, multiplicity in eigenvalues.items() if value > 0)
    return total


def classical_older_then_assist_newest(q):
    # Measure the oldest specimen by a complete basis measurement. Given its
    # index j, one of two Kraus operators compresses the newest Alice input to
    # span(e_j, e_l), with amplitudes 1/sqrt(2) on e_j and 1 on an orthogonal
    # ray. The two orthogonal choices sum their squared Kraus operators to I.
    # Teleport the output and report both labels. All six outcomes are retained.
    delta = q*q*same_epoch + q*(1-q)*one_recent
    one_old_outcome = delta[:d*d, :d*d]
    v = s.Matrix.hstack(s.eye(d)[:, 0]/s.sqrt(2), s.eye(d)[:, 1])
    w = s.kronecker_product(v, s.eye(d))
    return 3*sum(value*multiplicity for value, multiplicity
                 in (w.T*one_old_outcome*w).eigenvals().items() if value > 0)


if __name__ == '__main__':
    unassisted = assisted_ppt_same_epoch(1)
    matched = assisted_ppt_same_epoch(2)
    assert unassisted == s.Rational(49, 720)
    assert matched == s.Rational(109, 1080)
    assert one_way_achievable(s.Integer(1)) == s.Rational(223, 2880)
    q = s.Rational(3, 4)
    two_ref = one_way_achievable(q)
    one_ref = q/16
    convex_no_assistance = q*q*unassisted + q*(1-q)/24
    assert two_ref == s.Rational(49, 960)
    assert convex_no_assistance == s.Rational(59, 1280)
    assert two_ref > one_ref > convex_no_assistance
    hybrid_q = classical_older_then_assist_newest(q)
    hybrid_same_epoch = classical_older_then_assist_newest(s.Integer(1))
    assert hybrid_q > two_ref
    assert hybrid_same_epoch < one_way_achievable(s.Integer(1))
    print('same epoch PPT k=1:', unassisted, 'k=2:', matched)
    print('q=3/4 one-way:', two_ref, 'one-ref:', one_ref,
          'unassisted two-ref upper:', convex_no_assistance)
    print('hybrid at q=3/4:', hybrid_q, 'same-epoch hybrid:', hybrid_same_epoch)
