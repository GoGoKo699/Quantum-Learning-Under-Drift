"""Verify the algebraic certificate for the exact fixed-age hybrid optimum."""

from sympy import Matrix, Poly, Rational, expand, simplify, sqrt, symbols


def schur_polynomial(z, b, a, c):
    ell = (a*z+c+(c-Rational(33, 2))*b)*(z+b)+Rational(33, 8)*b**2
    return (
        (ell+(22*z+16*b)*(z+b))*(ell-8*(z+b))*(ell+16*(z+b))
        - 1089*z*(z+b)**2*(ell+16*(z+b))
        - 576*b*(z+b)**2*(ell-8*(z+b))
    )


def verify():
    z, b = symbols("z b", nonnegative=True)
    radical = sqrt(2539)
    a = -11+1298/radical
    c = 4+Rational(1241, 2)/radical
    low_age_bound = (Rational(55), Rational(24), Rational(243, 10))
    assert all((hi-lo).is_nonnegative for lo, hi in zip(
        low_age_bound, (44+a, 8+c, 8+c), strict=True
    ))
    assert 3190**2 > 33**2*32*285
    assert Rational(22*32, 253)+16 < 22
    assert Rational(4642, 10)**2 < 4*4235*Rational(1316, 100)
    assert 150**2 < 4*36*Rational(15801, 100)

    # At v=0 the 3-by-3 block has the positive eigenvalue below.
    # Its tangent supplies the constant coefficient in b.
    lam = (-22*z+8+sqrt((22*z+8)**2+4356*z))/2
    tangency = Rational(1, 2)
    assert simplify(lam.diff(z).subs(z, tangency)-a) == 0
    assert simplify(lam.subs(z, tangency)-a*tangency-c) == 0
    assert (a+c-Rational(33, 2)).is_positive
    assert (c-Rational(33, 2)).is_negative
    assert (c-Rational(33, 2)+Rational(33, 16)).is_positive
    assert (c-8).is_positive

    p = Poly(schur_polynomial(z, b, a, c), b)
    lower_polynomials = {
        1: z**2*(27267*z**3+29390*z**2-47256*z+13149),
        2: z*(39044*z**3+37141*z**2-44741*z+13149),
        3: 30079*z**3+24416*z**2-9836*z+4383,
        4: 13160*z**2+8316*z+3179,
        5: 3105*z+1175,
        6: 309,
    }
    assert p.degree() == max(lower_polynomials)
    for power, lower in lower_polynomials.items():
        difference = Poly(p.coeff_monomial(b**power)-lower, z)
        assert all(simplify(coefficient).is_nonnegative
                   for coefficient in difference.all_coeffs())

    for power, outer_power, expected in (
        (1, 2, Rational(413937231, 1880960)),
        (2, 1, Rational(66096267, 37141)),
    ):
        g = expand(lower_polynomials[power]/z**outer_power)
        curvature = g.coeff(z, 2)
        minimum = g.subs(z, tangency)-g.diff(z).subs(z, tangency)**2/(4*curvature)
        assert minimum == expected > 0
    assert 9836**2 < 4*24416*4383

    u, v, w = Rational(1, 3), 0, Rational(2, 3)
    a_block = Matrix([[44*u, 0], [0, -22*u]])
    b_block = Matrix([[-22*u, 33*sqrt(u*w), 0],
                      [33*sqrt(u*w), 8*w, 0],
                      [0, 0, -16*w]])
    evaluated = sum(eigenvalue*multiplicity
                    for matrix in (a_block, b_block)
                    for eigenvalue, multiplicity in matrix.eigenvals().items()
                    if eigenvalue.is_positive)+8*w
    assert simplify(evaluated-(44+a)*u-(8+c)*(v+w)) == 0
    optimum = (57+radical)/1440
    assert simplify(evaluated/480-optimum) == 0
    return optimum


if __name__ == "__main__":
    print(f"Exact fixed-age hybrid advantage: {verify()}")
