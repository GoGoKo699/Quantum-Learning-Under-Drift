# Exact hybrid value at fixed age

Use the [hybrid seed reduction](assisted_qutrit_prediction.md#optimizing-the-older-measured-hybrid) at common epoch. Take a trace-one seed with Kraus rows
$`{\sqrt{u}\langle0|+\sqrt{v}\langle1|,\sqrt{w}\langle2|}`$,
where $`u,v,w\ge0`$ and $`u+v+w=1`$. The seed reduction gives
$`\mathbb E u=1/3`$. The three compressed blocks of the conditional difference
multiplied by 720 are

```math
A=\begin{pmatrix}
44u+8v&33\sqrt{uv}\\33\sqrt{uv}&-22u+8v
\end{pmatrix},\qquad
B=\begin{pmatrix}
-22u-16v&33\sqrt{uw}&24\sqrt{vw}\\
33\sqrt{uw}&8w&0\\24\sqrt{vw}&0&-16w
\end{pmatrix},\qquad 8w.
```

Write $`T_+(X)`$ for the sum of positive eigenvalues. The scaled hybrid
advantage per seed is $`[T_+(A)+T_+(B)+8w]/480`$.
Let

```math
a=-11+\frac{1298}{\sqrt{2539}},\qquad
c=4+\frac{1241}{2\sqrt{2539}}.
```

We prove the affine majorant
$`T_+(A)+T_+(B)+8w\le(44+a)u+(8+c)(v+w)`$.
Since equality holds at $`(u,v,w)=(1/3,0,2/3)`$, this proves that the
optimal fixed-age hybrid advantage is $`(57+\sqrt{2539})/1440`$.
The attaining receiver measures the older qutrit in a basis. After outcome
$`|0\rangle`$, its two Kraus operators on the newer specimen have rows
$`(\langle0|/\sqrt2,\langle1|)`$ and $`(\langle0|/\sqrt2,\langle2|)`$.
The two effects sum to identity. Both normalized seeds have
$`(u,v,w)=(1/3,0,2/3)`$ up to a unitary fixing $`|0\rangle`$.
Alice teleports the two-dimensional output. Bob applies the corresponding
Helstrom test to it and the current qutrit.

For $`253u\le32v`$, both candidates for $`T_+(A)`$ are at most $`22v`$.
They are the trace $`22u+16v`$ and the larger eigenvalue
$`11u+8v+33\sqrt{u(u+v)}`$. To bound $`T_+(B)`$, split off the
$`\{1,2\}`$ block with entries $`-22u,8w,33\sqrt{uw}`$, and put
$`-16v,-16w,24\sqrt{vw}`$ in a second $`\{1,3\}`$ block.
The sum of positive eigenvalues is subadditive. The first block's
largest eigenvalue is at most $`55u+9.4w`$, and the second's is at most
$`2v+6.9w`$. Each bound follows by subtracting the block from the
claimed bound times identity. The two determinants are respectively
$`4235u^2-464.2uw+13.16w^2`$ and
$`36v^2-150vw+158.01w^2`$. Both have negative discriminant and
nonnegative diagonal constraints. Thus the combined bound is
$`55u+24v+24.3w\le (44+a)u+(8+c)(v+w)`$.

For $`253u\ge32v`$, each of $`A`$ and $`B`$ has at most one strictly
positive eigenvalue away from singular endpoints. For $`A`$ this
follows from its eigenvalues
$`11u+8v\pm33\sqrt{u(u+v)}`$. The difference
$`1089u(u+v)-(11u+8v)^2=968u^2+913uv-64v^2`$ is nonnegative
when $`253u\ge32v`$.
For $`B`$ the two lower diagonal entries have opposite signs and
$`\det B=80w^2(253u-32v)`$. Continuity handles endpoints.
Using
```math
\sqrt{u(u+v)}\le u+v/2-\frac{v^2}{8(u+v)}
```
gives $`T_+(A)\le44u+33v/2+8v-33v^2/[8(u+v)]`$.
The bound on the square root follows by rationalizing the difference
between $`u+v/2`$ and the square root.
It remains to show $`T_+(B)\le\Lambda`$, where

```math
\Lambda=au+cw+(c-33/2)v+\frac{33v^2}{8(u+v)}.
```

To check this bound, divide by $`w>0`$, put $`z=u/w`$, $`b=v/w`$,
and set $`\ell=(az+c+(c-33/2)b)(z+b)+33b^2/8`$.
One has $`\ell/(z+b)>8`$. For $`b\le z`$ lower-bound the
negative linear contribution by $`(c-33/2)z`$, and for $`b>z`$
lower-bound the quadratic contribution by $`33b/16`$.
Thus the two lower diagonal entries of
$`(\Lambda I-B)/w`$ are positive. The Schur complement sign
is the sign of the polynomial

```math
p=(\ell+(22z+16b)(z+b))(\ell-8(z+b))(\ell+16(z+b))
 -1089z(z+b)^2(\ell+16(z+b))
 -576b(z+b)^2(\ell-8(z+b)).
```

The constant coefficient in $`b`$ is nonnegative because
$`az+c`$ is the tangent majorant of the largest eigenvalue of
$`\left[\begin{smallmatrix}-22z&33\sqrt z\\33\sqrt z&8\end{smallmatrix}\right]`$
at $`z=1/2`$. This eigenvalue equals the positive trace of the block,
which is concave in $`z`$ by the variational formula for the
positive trace after a diagonal congruence. Differentiating gives
the slope $`a`$ and the intercept $`c`$ stated above. For the other
coefficients, the following table gives coefficientwise rational
lower bounds in ascending powers of $`b`$.

| Power | Lower polynomial in $`z`$ |
| --- | --- |
| 1 | $`z^2(27267z^3+29390z^2-47256z+13149)`$ |
| 2 | $`z(39044z^3+37141z^2-44741z+13149)`$ |
| 3 | $`30079z^3+24416z^2-9836z+4383`$ |
| 4 | $`13160z^2+8316z+3179`$ |
| 5 | $`3105z+1175`$ |
| 6 | $`309`$ |

The coefficient comparisons are algebraic in $`\sqrt{2539}`$.
For the cubic factors of the first two rows, if $`g`$ is the
factor and $`\gamma`$ its positive quadratic coefficient, then
$`g(z)\ge g(1/2)+g'(1/2)(z-1/2)+\gamma(z-1/2)^2`$ for
$`z\ge0`$. The respective minima of the quadratics are
$`413937231/1880960`$ and $`66096267/37141`$.
The third row is positive by the negative discriminant of its
quadratic part, and the remaining rows have positive coefficients.
Hence $`p\ge0`$. The Schur complement proves the stated
affine majorant, including endpoints by continuity.

The [symbolic verifier](fixed_age_exact.py) checks the coefficient comparisons,
positivity bounds and equality using exact arithmetic.

The [symbolic certificate](../verification/assisted_qutrit/fixed_age_exact.py) checks the radical coefficient comparisons and the attaining seed.
