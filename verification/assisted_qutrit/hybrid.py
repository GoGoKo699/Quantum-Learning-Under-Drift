"""Certified hybrid terminal values using integer eigenvalue brackets and a 2D net."""

from fractions import Fraction
from functools import lru_cache
from math import ceil, floor, sqrt
from sys import argv

import numpy as np
from scipy.optimize import minimize_scalar, linprog


Q_VALUES = [Fraction(1), Fraction(3, 4), Fraction(1, 2), Fraction(1, 4), Fraction(1, 10)]
LOWER_TOL = 10**10


def hybrid_operator(q):
    """Return integer numerator of the conditional hypothesis difference divided by q."""
    m, n = q.numerator, q.denominator
    result = [[0] * 9 for _ in range(9)]
    for i in range(3):
        for j in range(3):
            ij, ji = 3*i+j, 3*j+i
            result[ij][ij] += -10*n-6*m-6*m*(i == 0)+24*m*(j == 0)
            result[ij][ji] += 30*n-6*m+9*m*((i == 0)+(j == 0))
    return result, 720*n


def score(s, p0, matrix):
    """Seed score. s is the first singular weight and p0 its overlap with |0>."""
    first = np.array([sqrt(s*p0), sqrt(s*(1-p0)), 0.])
    second = np.array([0., 0., sqrt(1-s)])
    w = np.kron([first, second], np.eye(3))
    return .75 * np.abs(np.linalg.eigvalsh(w @ matrix @ w.T)).sum()


def feasible_seed(q, matrix):
    def objective(s):
        return score(s, 1/(3*s), matrix)
    opt = minimize_scalar(lambda s: -objective(s), bounds=(1/3, 1), method="bounded",
                          options={"xatol": 1e-13})
    s = max([1/3, opt.x, 1.], key=objective)
    # Estimate a dual slope. Certification below is valid for any rational slope.
    p0 = 1/(3*s)
    h = 1e-6
    slope = (score(s+h, p0, matrix)-score(s-h, p0, matrix))/(2*h*p0)
    return s, objective(s), Fraction(round(slope*10**7), 10**7)


def positive_roots(block, denominator, shift):
    """Count eigenvalues > shift/LOWER_TOL using integer Descartes signs."""
    diag = [LOWER_TOL * block[i][i] - shift * denominator for i in range(len(block))]
    a = diag[0]
    if len(block) == 1:
        coefficients = [1, -a]
    else:
        b = diag[1]
        u = LOWER_TOL * block[0][1]
        if len(block) == 2:
            coefficients = [1, -a-b, a*b-u*u]
        else:
            c = diag[2]
            v, w = LOWER_TOL*block[0][2], LOWER_TOL*block[1][2]
            coefficients = [1, -a-b-c, a*b+a*c+b*c-u*u-v*v-w*w,
                            -a*b*c+a*w*w+b*v*v+c*u*u-2*u*v*w]
    signs = [coefficient > 0 for coefficient in coefficients if coefficient]
    return sum(a != b for a, b in zip(signs, signs[1:]))


def norm_brackets(blocks, denominator):
    """Give exact bounds for the trace norm, using floating roots only as hints."""
    lower = upper = 0
    for block in blocks:
        approx = np.linalg.eigvalsh(np.asarray(block, dtype=float)/denominator)
        for i, eig in enumerate(approx):
            lo, hi = floor(eig*LOWER_TOL)-2, ceil(eig*LOWER_TOL)+2
            while positive_roots(block, denominator, lo) <= len(block)-i-1:
                lo -= 10
            while positive_roots(block, denominator, hi) > len(block)-i-1:
                hi += 10
            lower += max(lo, -hi, 0)
            upper += max(abs(lo), abs(hi))
    return Fraction(lower, LOWER_TOL), Fraction(upper, LOWER_TOL)


def lattice_score(matrix, scale, t, u):
    """Rational coordinate angles theta=2 atan(t), phi=2 atan(u)."""
    a, b, c, d = t.numerator, t.denominator, u.numerator, u.denominator
    tc, ts, td = b*b-a*a, 2*a*b, b*b+a*a
    uc, us, ud = d*d-c*c, 2*c*d, d*d+c*c
    k00, k01, k12 = tc*uc, tc*us, ts*ud
    kden = td*ud
    rows = [[(j, k00), (3+j, k01)] for j in range(3)]
    rows += [[(6+j, k12)] for j in range(3)]
    # Eigenblocks from simultaneous phases on the last input basis vector.
    blocks = [[[sum(matrix[i][j]*a*b for i,a in rows[r] for j,b in rows[s])
                for s in ids] for r in ids] for ids in ((0,1), (2,3,4), (5,))]
    lo, hi = norm_brackets(blocks, scale*kden*kden)
    occupation = Fraction(k00*k00, kden*kden)
    return Fraction(3,4)*lo, Fraction(3,4)*hi, occupation


def certify(q, tolerance=Fraction(1, 10**6)):
    matrix, scale = hybrid_operator(q)
    s, feasible, slope = feasible_seed(q, np.array(matrix)/scale)
    # Certify a feasible lower point algebraically via rational theta and u related
    # to nearby angles, or use a mixture of two nearby rational points.
    theta = np.arccos(sqrt(s))
    phi = np.arccos(sqrt(1/(3*s)))
    t = Fraction(float(np.tan(theta/2))).limit_denominator(100000)
    center = np.tan(phi/2)
    den = 10**5
    candidates = [(t, Fraction(max(0,floor(center*den)-3),den)),
                  (t, Fraction(ceil(center*den)+3,den))]
    if s == 1/3:
        candidates = [(Fraction(floor(np.tan(theta/2)*den),den), Fraction(0)),
                      (Fraction(ceil(np.tan(theta/2)*den),den), Fraction(0))]
    f0, _, p0 = lattice_score(matrix, scale, *candidates[0])
    f1, _, p1 = lattice_score(matrix, scale, *candidates[1])
    mix = (Fraction(1,3)-p1)/(p0-p1)
    assert 0 <= mix <= 1, (q, s, p0, p1)
    lower = mix*f0+(1-mix)*f1

    @lru_cache(None)
    def upper_eval(t, u):
        _, hi, occupation = lattice_score(matrix, scale, t, u)
        return hi - slope*(occupation-Fraction(1,3))

    # For each fixed Hermitian sign H, |H|<=I, both diagonal second
    # derivatives of (3/4) Tr(H K Delta K*) - slope * occupation are
    # bounded by 3 + 10|slope|. Multilinear interpolation preserves this
    # error bound when one maximizes over H.
    derivative_bound = 3+10*abs(slope)
    target = lower + tolerance
    todo = [(Fraction(0), Fraction(1), Fraction(0), Fraction(1))]
    worst = Fraction(0)
    while todo:
        a,b,c,d = todo.pop()
        corners = max(upper_eval(t,u) for t in (a,b) for u in (c,d))
        if corners > target:
            raise RuntimeError(f"{q} dual upper at a grid point exceeds target: {float(corners)} vs {float(target)}")
        ceiling = corners + derivative_bound*((b-a)**2+(d-c)**2)/8
        if ceiling <= target:
            worst = max(worst, ceiling)
        else:
            p, r = (a+b)/2, (c+d)/2
            todo.extend([(a,p,c,r), (a,p,r,d), (p,b,c,r), (p,b,r,d)])
    return q*lower, q*worst, s, slope, upper_eval.cache_info().currsize


if __name__ == "__main__":
    for q in map(Fraction, argv[1:]) if argv[1:] else Q_VALUES:
        lo, hi, s, slope, samples = certify(q)
        print(f"q={str(q):>4} {float(lo):.12f} <= hybrid <= {float(hi):.12f} "
              f"(s={s:.9f}, slope={float(slope):.7f}, {samples} samples)", flush=True)
