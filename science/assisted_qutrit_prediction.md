# Two past qutrits and one Bell pair

Alice receives the older qutrit $`O`$ and the newer qutrit $`N`$. Bob receives the current qutrit $`B`$. They share one Bell pair independent of the source and may send classical messages from Alice to Bob. The [compressed SWAP measurement](https://github.com/GoGoKo699/Entanglement-Assisted-Swap-Test) supplies the sharp one-specimen benchmark and the compression and teleportation method. The [Haar refresh model](model.md) supplies the latent path, the fair signal/background labels, and the prediction deadlines. We use its three-dimensional instance.

With two past specimens from the same hidden epoch, an explicit receiver achieves final-round accuracy above random guessing of approximately $`0.0800569621`$. The optimal receiver that measures the older specimen before receiving the newer one has exact advantage $`(57+\sqrt{2539})/1440\approx0.0745753408`$. The coherent receiver also achieves strictly greater three-round average accuracy than every such hybrid at every positive persistence. At the tested refresh rates it can retain a final-round advantage even while producing an informative second-round prediction.

## Source and score

Write $`P`$ for the current latent Haar pure state, $`\mu=I/3`$, and $`\sigma(P)=(P+\mu)/2`$ for an unlabeled past specimen. The independent refresh probability per transition is $`r`$ and the persistence is $`q=1-r`$. The fixed-age experiment has a common latent state for all three specimens. In the deadline experiment, the first two predictions are due at Alice's arrivals and the third at Bob's arrival. If Bob reports all three decisions, Alice can send the first two guesses as bits when due.

Let $`\Delta`$ be the joint input density operator for current signal minus that for current background. Define the common-epoch and newest-only operators by

```math
D=\mathbb E_P[\sigma(P)\otimes\sigma(P)\otimes(P-\mu)],
\qquad
J=\mu\otimes\mathbb E_P[\sigma(P)\otimes(P-\mu)].
```

Independently averaging the hidden refreshes gives

```math
\Delta(q)=q^2D+q(1-q)J.
```

If the latest transition refreshes, the current pure state averages to $`\mu`$ independently of Alice's inputs and contributes zero. If only the older transition refreshes, the older input averages independently to $`\mu`$. The receiver has access to the mixture and knows $`q`$. The flags enter the analysis through the mixture weights.

For fair labels, a branch with subnormalized contrast $`X`$ contributes $`\|X\|_1/4`$ to the advantage when Bob uses the Helstrom decision. This expression charges the branch with its actual probability. The average score for the deadline experiment is the sum of the three round advantages divided by three.

Write $`F_{ij}`$ for SWAP on two slots and $`C`$ for the cyclic permutation of all three. The normalized Haar moments are the projectors onto the symmetric tensors divided by their dimensions. Using the two- and three-copy projectors yields

```math
D=-\frac{I}{135}-\frac{F_{ON}}{360}
 +\frac{F_{OB}+F_{NB}}{90}+\frac{C+C^\dagger}{240},
\qquad J=\frac{F_{NB}}{72}-\frac{I}{216}.
```

The order of the two past slots matters when $`0\lt q\lt 1`$. The term $`J`$ singles out the newer specimen.

## One-way compression

Every one-way receiver with one Bell pair can refine Alice's POVM on her inputs and Bell half into rank-one effects. Bob's quantum state in a refined branch is the input contrast compressed by a linear map $`K`$ from Alice's inputs to a qubit. In coordinates the effect vector is the vectorized complex conjugate of $`K`$ times $`\sqrt 2`$. Taking the trace over Alice's half of the Bell pair gives $`(K\otimes I)\Delta(K^\dagger\otimes I)`$. The maps satisfy $`\sum K^\dagger K=I`$. Refinement cannot lower the score, by the triangle inequality. Conversely any such compression instrument followed by qubit teleportation implements the same flagged Bob states using one Bell pair. Bob may store his qubit until his specimen arrives.

Both $`D`$ and $`J`$ commute with a common unitary on all three qutrits. A normalized two-row seed $`K`$ may be used as a Haar orbit of compression maps on Alice's two inputs. Bob receives the orbit label and uses the corresponding conjugated decision. The orbit average of $`K^\dagger K`$ acts as $`\mathrm{Tr}(K^\dagger KP_+)/6`$ on the symmetric subspace and $`\mathrm{Tr}(K^\dagger KP_-)/3`$ on the antisymmetric subspace, where $`P_\pm=(I\pm F_{ON})/2`$. These are the two irreducible summands of the two-qutrit representation. One can use a finite orbit average with the same effects by convex hull compactness in finite dimensions. All continuous or finite orbit labels are classical.

## Fixed age

The exact one-newer Bell benchmark is $`1/16`$. Its two Werner sectors have signed masses $`+1/6`$ and $`-1/6`$. The compressed SWAP flags identify those sectors with probabilities $`3/4`$ and $`1/2`$, respectively. Including the inconclusive flag gives a total variation in signed mass of $`1/4`$ in trace-norm convention, hence advantage $`1/16`$. The [single-reference PPT converse](https://github.com/GoGoKo699/Entanglement-Assisted-Swap-Test/blob/main/science/converse.md) makes this an upper bound as well.

| Fixed-age comparison | Advantage over a fair guess |
| --- | ---: |
| One newer specimen, one Bell pair, optimum | 0.0625000000 |
| Two past specimens, unassisted PPT optimum | 0.0680555556 |
| Two past specimens, older-measured hybrid, one Bell pair, optimum | 0.0745753408 |
| Two past specimens, coherent, one Bell pair, original receiver | 0.0774305556 |
| Two past specimens, coherent, one Bell pair, improved receiver | 0.0800569621 |
| Two past specimens, assisted PPT optimum | 0.1009259259 |

The original receiver separates the local SWAP sectors and twirls a rank-two seed in each. The symmetric rows are the bras of $`|00\rangle`$ and $`(|01\rangle+|10\rangle)/\sqrt{2}`$, each weighted by $`1/\sqrt 2`$. The antisymmetric rows use $`(|01\rangle-|10\rangle)/\sqrt{2}`$ and $`(|02\rangle-|20\rangle)/\sqrt{2}`$ with the same weights. Scale the two orbit instruments by the square roots of the respective sector dimensions. The sector contributions are $`11/160`$ and $`5/576`$, summing to $`223/2880`$.

Changing the squared row weights in the symmetric seed to $`p,1-p`$ gives the symmetric contribution

```math
\frac{11}{1440}\left(3+3p+\sqrt{1+74p-71p^2}\right).
```

The diagonal entries and a coupled two-dimensional block in the seed compression give this expression by the Helstrom rule. The symmetric contribution is maximal within these seeds at $`p=(37+9\sqrt2)/71`$. The antisymmetric contribution stays at $`5/576`$. At general persistence, the contributions of these fixed seeds scale by $`q(5+6q)/11`$ and $`q`$, respectively. The verifier checks the two compressed operators for these scalings.

The fixed-age PPT bounds are $`49/720`$ without the pair and $`109/1080`$ with the pair. To reproduce them, twirl the binary accepting effect by the common qutrit unitary, by exchange of Alice's inputs, and, for the assisted case, by the isotropic resource twirl. The data part has four blocks, the total symmetric and antisymmetric blocks and the two mixed-symmetry blocks distinguished by Alice's exchange parity. The Bell factor has its maximally entangled block and its orthogonal complement. The four data projectors have commuting Bob partial transposes. Diagonalizing them jointly gives a linear program enforcing positivity of both effects and of their Bob partial transposes. Its certificate verifies feasible rational primal and dual variables with matching objective. These bounds refer to PPT, a relaxation of the physical measurement constraint.

## Optimizing the older-measured hybrid

The older specimen is measured before the newer one arrives. The record of that measurement is classical, and the Bell pair is available for the newer input. Rank-one refinement of the older POVM can only improve the score. By common-unitary covariance the best conditional score is independent of the rank-one outcome ray, so a basis measurement suffices. For the outcome $`|0\rangle`$, let $`P_0=|0\rangle\langle 0|`$, $`P_N=P_0\otimes I`$, $`P_B=I\otimes P_0`$, and $`F=F_{NB}`$. The conditional hypothesis contrast is $`qH_q`$. The Haar moments give

```math
720H_q=(30-6q)F+9q(P_N+P_B)F
 -(10+6q)I-6qP_N+24qP_B.
```

To optimize the terminal compression, let $`G=K^\dagger K`$ be a trace-one positive Gram operator of rank at most two. The seed score without the probability scale is the trace norm of $`(\sqrt G\otimes I)H_q(\sqrt G\otimes I)`$. It is concave in $`G`$. Indeed half of it is the maximum of $`\mathrm{Tr}(XH_q)`$ over $`0\le X\le G\otimes I`$, using $`\mathrm{Tr}_B H_q=0`$. Convex combinations of the maximizing effects are feasible for convex combinations of the Gram operators.

A rotation fixing $`P_0`$ brings the support of every rank-two Gram operator to the span of $`u=\cos\phi\,|0\rangle+\sin\phi\,|1\rangle`$ and $`|2\rangle`$. Averaging within the support over phases of $`|2\rangle`$ preserves $`x=\langle 0|G|0\rangle`$ and can only improve the seed score. Thus the optimal ensemble can use

```math
K(\theta,\phi)=
\begin{pmatrix}
\cos\theta\cos\phi&\cos\theta\sin\phi&0\\
0&0&\sin\theta
\end{pmatrix},
\qquad 0\le\theta,\phi\le\pi/2.
```

The proper stabilizer twirl sends each Gram operator to $`xP_0+(1-x)(I-P_0)/2`$, so completeness is the single moment condition $`\mathbb E x=1/3`$ for a probability ensemble of seeds, with orbit effects scaled by three. The exact optimization is the concave envelope at $`x=1/3`$ of the seed score $`f=(3/4)\|(K\otimes I)H_q(K^\dagger\otimes I)\|_1`$, multiplied by $`q`$. In particular any slope $`\lambda`$ gives the upper bound

```math
\beta_{\rm hyb}(q)\le q\max_{\theta,\phi}
\left[f(\theta,\phi)-\lambda(x-1/3)\right].
```

The verifier brackets this continuum maximum. It uses $`\theta=2\arctan t`$ and $`\phi=2\arctan u`$ for rational $`t,u`$ in the unit square. At a grid point the compressed contrast is a rational symmetric matrix with blocks of size at most three. Integer sign variations in its characteristic polynomials certify the eigenvalue brackets. For interpolation, write the norm as a maximum over Hermitian signs of operator norm at most one. For each fixed sign the two diagonal second derivatives of the objective in rational coordinates have absolute value at most $`3+10|\lambda|`$. This follows from $`\|H_q\|_\infty\le1/15`$ by interpolating in $`q`$ between $`H_0`$ and $`H_1`$, and from the Hilbert–Schmidt norms of each of $`K,\partial K,\partial^2 K`$ being at most one in each angle. The derivatives of $`2\arctan t`$ have absolute value at most two. The scalar interpolation error on a rectangle of side lengths $`h_1,h_2`$ is bounded by $`(3+10|\lambda|)(h_1^2+h_2^2)/8`$. This bound holds for every sign before maximizing. The lower end of each enclosure comes from a complete ensemble of two rational seeds whose mean occupation is exactly $`1/3`$.

At fixed age, the optimal hybrid uses two windows after the older basis outcome. Each window has amplitude $`1/\sqrt 2`$ on the outcome ray and unit amplitude on one of the two orthogonal rays. Its fixed-age advantage is $`(57+\sqrt{2539})/1440`$. An [analytic affine majorant](assisted_qutrit_hybrid_exact.md) proves optimality. At persistence $`3/4`$ it achieves $`9/320+\sqrt{35986}/7680`$, ahead of the original coherent sector receiver's $`49/960`$. A compression with matrix elements connecting Alice's exchange sectors closes and reverses that gap.

| Persistence | Optimal hybrid, certified interval | Coherent terminal witness | Coherent terminal witness with an informative round-2 prediction |
| ---: | ---: | ---: | ---: |
| 1 | 0.07457534 (exact value rounded) | 0.08005696 | 0.08005696 |
| 3/4 | [0.05282548, 0.05282623] | 0.05460885 | 0.05405711 |
| 1/2 | [0.03336609, 0.03336654] | 0.03436517 | 0.03358815 |
| 1/4 | [0.01593222, 0.01593248] | 0.01627815 | 0.01627282 |
| 1/10 | [0.00627073, 0.00627084] | 0.00631777 | 0.00631514 |

Each coherent column is an achievable lower bound. At $`q=3/4`$, the unassisted two-reference PPT upper bound is $`59/1280`$, the one-newer assisted optimum is $`3/64`$, and the assisted two-reference PPT upper bound is $`263/3840`$. The two-reference upper bounds follow by convexly combining the common-epoch PPT values with the newest-only optima. At one fixed age the PPT linear program is exact, while the convex bounds at $`q=3/4`$ allow the upper-bound receiver to know which transition occurred.

## Earlier predictions under hidden refreshes

At the first arrival, averaging the unknown Haar signal makes the two hypotheses identical. Alice can guess and keep the specimen. At the second arrival, the local contrast is proportional to the two-qutrit Werner difference. Measuring $`F_{ON}`$ and reporting signal in the symmetric sector gives optimal second-round advantage $`q/12`$. An older-measured hybrid has at most $`q/24`$ by the one-reference unassisted bound. The Bell pair gives neither lab a second copy of the old signal.

At fixed age $`D`$ commutes with $`F_{ON}`$. The second-round projective measurement leaves the terminal contrast unchanged when averaged over the two sectors. The optimized symmetric seed and the original antisymmetric seed can therefore follow this measurement with their full terminal performance. At any persistence the projective measurement followed by those seeds gives terminal advantage

```math
C(q)=Aq(5+6q)+\frac{5q}{576},
\qquad A=\frac{324+240\sqrt{2}}{102240}.
```

This receiver commits to its first two predictions before Bob's specimen arrives. The hybrid terminal upper bound is $`q(1-q)/16+Uq^2`$ for any fixed-age hybrid upper bound $`U`$. It follows by applying the trace-norm triangle inequality to the two unobserved branches, allowing a different receiver for each in the bound. The exact fixed-age value $`U=(57+\sqrt{2539})/1440`$ yields the average-score gap

```math
\frac{q(5A+5/576-1/48)+q^2(6A+1/16-U)}{3}>0
\quad\text{for every }0\lt q\le1.
```

Both coefficients are positive. Even the comparison class used to bound the hybrid may optimize its second- and third-round scores separately. The same formula gives a strict terminal-only gap after a full second-round SWAP when $`q\ge0.81`$.

For the other tested persistence values, use a weak SWAP measurement when the second specimen arrives. Its Kraus operators are $`aP_++bP_-`$ and $`bP_++aP_-`$, with $`a^2+b^2=1`$ and $`a>b`$. Predict signal on the first branch. Its advantage is $`(a^2-b^2)q/12`$. Keep the branch label and use it in Bob's final Helstrom decision. The last table column uses $`(a,b)=(209,120)/241`$ at $`q=3/4,1/2`$ and $`(a,b)=(21,20)/29`$ at $`q=1/4,1/10`$. At $`q=3/4,1/2`$, the early score is at least the hybrid's second-round maximum. At $`q=0`$, every round has zero advantage.

The result concerns the mean score on three arrivals with one Bell pair. The same expected score holds for disjoint blocks that discard history and receive a new pair at each block. The bounds leave room between the best known coherent terminal receiver and PPT. The point checks and the small-refresh interval above leave the full terminal-only comparison at arbitrary persistence open. The repeated-stream scaling and long-run memory questions remain as in the [drift model](model.md).

## Provenance and reproduction

Gwen's pilot supplied the sector seeds, fixed-age PPT programs and original window hybrid. The new comparison determines the exact fixed-age hybrid optimum and certifies narrow enclosures under refresh, constructs coherent receivers that beat those enclosures, and gives a three-deadline mean-score separation for every positive persistence. The [verification instructions](../verification/README.md#one-bell-pair-and-two-past-qutrits) reproduce the bounds and witnesses.

The closest timing comparison is [Spencer-Wood, Jeffers and Croke, Phys. Rev. A **105**, 062447 (2022)](https://doi.org/10.1103/PhysRevA.105.062447), which analyzes measurement disturbance when clustering three qubits drawn from two unknown pure states. The present source has per-specimen signal/background labels, hidden refreshes, and a one-Bell Alice–Bob cut. For the measurement and Haar-moment ingredients, see [Watrous's theory bridge](../learning/WATROUS_BRIDGE.md) and [Arunachalam and Schatzki's compressed comparison](https://doi.org/10.4230/LIPIcs.STACS.2025.11).
