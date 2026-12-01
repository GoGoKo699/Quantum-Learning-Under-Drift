"""Rational, physically attainable terminal and weak-SWAP deadline witnesses."""

from fractions import Fraction
from math import ceil, comb, floor

import numpy as np
import sympy as sp

from fixed_age_pilot import (
    same_epoch, one_recent, sym_aa, one_way_achievable, vector,
    symmetric, antisymmetric,
)

SEEDS = {
    Fraction(3, 4): [17,-43,146,-224,669,348,-71,145,-155,188,444,-274,7,-76,45,-466,-85,876],
    Fraction(1, 2): [275,-452,331,-65,126,125,-442,324,-330,-155,316,203,-206,-384,-357,-666,231,430],
    Fraction(1, 4): [-18,17,54,-273,-713,-214,-53,19,193,-135,105,546,120,-173,-196,282,522,-751],
    Fraction(1, 10): [-3,116,-29,47,-779,-58,18,-138,100,-526,-215,146,20,157,121,937,-36,-285],
}

PAIRS = [(0, 1), (0, 2), (1, 2)]
SYM = sp.Matrix.hstack(*(vector(i, i) for i in range(3)),
                       *(symmetric(i, j) for i, j in PAIRS))
ANTI = sp.Matrix.hstack(*(antisymmetric(i, j) for i, j in PAIRS))
PSYM = SYM * SYM.T
PANTI = ANTI * ANTI.T
TICKS = 10**10


def positive_root_count(coefficients, shift):
    """Exact Descartes variation for a shifted real-rooted polynomial."""
    from_highest = [
        sum(a * comb(len(coefficients)-1-i, j) * shift**(len(coefficients)-1-i-j)
            for i, a in enumerate(coefficients[:len(coefficients)-j]))
        for j in range(len(coefficients)-1, -1, -1)
    ]
    signs = [c > 0 for c in from_highest if c]
    return sum(a != b for a, b in zip(signs, signs[1:]))


def trace_norm_lower(matrix):
    """Certify a trace-norm lower bound by rational eigenvalue brackets."""
    den = sp.ilcm(*(item.q for item in matrix))
    numer = matrix * den
    coeffs = [int(c) for c in numer.charpoly().all_coeffs()]
    eigvals = np.linalg.eigvalsh(np.array(matrix, dtype=float))
    bound = 0
    for i, eig in enumerate(eigvals):
        lo, hi = floor(eig*TICKS)-2, ceil(eig*TICKS)+2
        while positive_root_count(coeffs, Fraction(lo*int(den), TICKS)) <= len(eigvals)-i-1:
            lo -= 10
        while positive_root_count(coeffs, Fraction(hi*int(den), TICKS)) > len(eigvals)-i-1:
            hi += 10
        bound += max(lo, -hi, 0)
    return Fraction(bound, TICKS)


def rational_filter(params):
    """Specify a rank-two Kraus seed via integer entries and a rational orbit weight."""
    x = np.asarray(params[:12], dtype=float).reshape(6, 2)
    y = np.asarray(params[12:], dtype=float).reshape(3, 2)
    v = (np.sqrt(2/3) * np.array(SYM, dtype=float) @ x / np.linalg.norm(x)
         + np.sqrt(1/3) * np.array(ANTI, dtype=float) @ y / np.linalg.norm(y))
    k = sp.Matrix(np.rint(v*10**6).astype(int).tolist()).T
    s = sp.trace(k*PSYM*k.T)
    a = sp.trace(k*PANTI*k.T)
    return k, min(6/s, 3/a)


def witness(q, weak=None):
    """Ignore surplus orbit completion outcomes by predicting with a fair coin."""
    q = sp.Rational(q)
    contrast = q*q*same_epoch + q*(1-q)*one_recent
    k, weight = rational_filter(SEEDS[Fraction(q)])
    pre = [sp.eye(9)]
    if weak is not None:
        a, b = map(sp.Rational, weak)
        assert a*a+b*b == 1 and a > b
        pre = [a*PSYM+b*PANTI, b*PSYM+a*PANTI]
    bound = Fraction(0)
    for prep in pre:
        action = sp.kronecker_product(k*prep, sp.eye(3))
        bound += trace_norm_lower(action*contrast*action.T)
    return Fraction(weight, 4)*bound


def strong_swap_terminal(q):
    """Exact projective early SWAP followed by two orbit-compression seeds."""
    q = sp.Rational(q)
    return q*(6*q+5)*(324+240*sp.sqrt(2))/102240 + 5*q/576


if __name__ == "__main__":
    assert one_way_achievable(sp.Integer(1)) == sp.Rational(223, 2880)
    for q in SEEDS:
        weak = (Fraction(209, 241), Fraction(120, 241)) if q >= Fraction(1, 2) else (
            Fraction(21, 29), Fraction(20, 29))
        print(f"q={str(q):>4} terminal ≥ {float(witness(q)):.12f}, "
              f"deadline terminal ≥ {float(witness(q, weak)):.12f}, "
              f"round-2 advantage {float(q*(weak[0]**2-weak[1]**2)/12):.12f}")
    print("Fixed age, optimal early SWAP and improved witness:",
          float(strong_swap_terminal(1)))
