"""Reproduce the fixed-age and hidden-refresh qutrit comparisons."""

from fractions import Fraction

import sympy as sp

from coherent import (
    SEEDS, PANTI, PSYM, antisymmetric, one_recent, one_way_achievable,
    same_epoch, strong_swap_terminal, symmetric, vector, witness,
)
from fixed_age_pilot import assisted_ppt_same_epoch, classical_older_then_assist_newest
from hybrid import Q_VALUES, certify, hybrid_operator
from fixed_age_exact import verify as verify_fixed_age_hybrid


def verify_sector_receiver():
    p = (37+9*sp.sqrt(2))/71
    symmetric_rows = sp.Matrix.hstack(sp.sqrt(p)*vector(0, 0),
                                     sp.sqrt(1-p)*symmetric(0, 1))
    antisymmetric_rows = sp.Matrix.hstack(antisymmetric(0, 1), antisymmetric(0, 2))/sp.sqrt(2)
    contributions = []
    for columns, dim, scale in ((symmetric_rows, 6, sp.Rational(5, 11)),
                                (antisymmetric_rows, 3, sp.Integer(1))):
        embed = sp.kronecker_product(columns, sp.eye(3))
        fixed = embed.T*same_epoch*embed
        assert (embed.T*one_recent*embed-scale*fixed).applyfunc(sp.simplify).is_zero_matrix
        total_positive = sum(eig*count for eig, count in fixed.eigenvals().items() if eig > 0)
        contributions.append(dim*total_positive/2)
    assert sp.simplify(sum(contributions)-strong_swap_terminal(1)) == 0
    assert contributions[1] == sp.Rational(5, 576)


def main():
    q75 = sp.Rational(3, 4)
    ppt_unassisted = assisted_ppt_same_epoch(1)
    ppt_assisted = assisted_ppt_same_epoch(2)
    assert ppt_unassisted == sp.Rational(49, 720)
    assert ppt_assisted == sp.Rational(109, 1080)
    assert q75*q75*ppt_unassisted+q75*(1-q75)/24 == sp.Rational(59, 1280)
    assert q75*q75*ppt_assisted+q75*(1-q75)/16 == sp.Rational(263, 3840)
    assert one_way_achievable(sp.Integer(1)) == sp.Rational(223, 2880)
    assert one_way_achievable(q75) == sp.Rational(49, 960)
    assert sp.simplify(classical_older_then_assist_newest(sp.Integer(1))
                       -(57+sp.sqrt(2539))/1440) == 0
    assert sp.simplify(classical_older_then_assist_newest(q75)
                       -sp.Rational(9, 320)-sp.sqrt(35986)/7680) == 0
    assert PSYM*PANTI == sp.zeros(9) and PSYM+PANTI == sp.eye(9)
    verify_sector_receiver()
    exact_hybrid = verify_fixed_age_hybrid()
    print(f"Exact fixed-age hybrid {exact_hybrid}.")
    print(f"Fixed age: no-Bell PPT {ppt_unassisted}, one-Bell PPT {ppt_assisted}, "
          "one-newer optimum 1/16, original coherent receiver 223/2880.")
    print("q        hybrid interval                   coherent        early prediction")
    for q in Q_VALUES:
        rational_q = sp.Rational(q)
        d = rational_q*same_epoch+(1-rational_q)*one_recent
        matrix, den = hybrid_operator(q)
        assert 3*d[:9, :9] == sp.Matrix(matrix)/den
        lower, upper, _, _, _ = certify(q)
        if q in SEEDS:
            early = (Fraction(209, 241), Fraction(120, 241)) if q >= Fraction(1, 2) else (
                Fraction(21, 29), Fraction(20, 29))
            terminal, causal = witness(q), witness(q, early)
            if q >= Fraction(1, 2):
                assert early[0]**2-early[1]**2 >= Fraction(1, 2)
        else:
            terminal = causal = strong_swap_terminal(q)
            assert lower <= exact_hybrid <= upper < Fraction(74577, 10**6)
        assert terminal > upper and causal > upper
        print(f"{str(q):5} [{float(lower):.12f}, {float(upper):.12f}] "
              f"{float(terminal):.12f}  {float(causal):.12f}")
    a = (324+240*sp.sqrt(2))/102240
    u = sp.Rational(74577, 10**6)
    assert 5*a+sp.Rational(5, 576)-sp.Rational(1, 48) > 0
    assert 6*a+sp.Rational(1, 16)-u > 0
    assert (5*a+sp.Rational(5, 576)-sp.Rational(1, 16)
            +sp.Rational(81, 100)*(6*a+sp.Rational(1, 16)-u)) > 0


if __name__ == "__main__":
    main()
