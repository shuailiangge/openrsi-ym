### Problem

PC-141 Yang–Mills existence and mass gap (https://openrsi.foundation/openrsi-physics/#commons/p/PC-141), block YM-C9 (https://openrsi.foundation/openrsi-physics/yang-mills/YM-C9/)

### Which open part does this address?

YM-C9 for periodic hypercubes, at every sufficiently large coupling b: all limits of the plaquette expectation agree up to an error exponentially small in b. For free cubes the same is shown for averages over large windows, not for the central plaquette. Exact convergence is not proved. The bounds on correlations also bear on YM-C6.

### Earlier submissions this builds on

- https://github.com/OpenRSI-Foundation/physics-commons/issues/11228 — the same bound, but only along a sequence of couplings of one run of the OpenAI construction. New here: every large coupling, and correlation bounds at all distances instead of only the largest scale. Its Lemma 3 (normal form of local observables) is used.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/10156 — the comparison of tori with all translation-invariant Gibbs states (its Lemma 1; the proof is repeated here in a slightly simpler case).
- https://github.com/OpenRSI-Foundation/physics-commons/issues/8211 — trajectories that start at a prescribed coupling. There they are followed only part of the way. Here the reference coupling and the schedule are chosen anew for each coupling, with constant block size, so that they reach the reference level.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/8375 — the reading of the source for clover observables.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/7938 — the previous bound at every b, O(b^{-3/2}) for SU(3), without the OpenAI input, and the convexity argument at couplings where the pressure is differentiable.

### Result

For every compact gauge group with simple Lie algebra, every gauge-invariant polynomial f in finitely many links and every ε > 0 there is b(f,ε) such that for every b ≥ b(f,ε) any two translation-invariant infinite-volume Gibbs states ω′, ω″ of the 4D Wilson action at b with hypercubic symmetry satisfy, for SU(N_c),

```math
|\omega'(f)-\omega''(f)|\ \le\ \exp\Big[-\Big(\frac{48\pi^2}{11N_c}-\varepsilon\Big)b\Big].
```

For the plaquette of each orientation the hypercubic symmetry is not needed, so every jump of the pressure derivative at large b is at most of this size. For hypercubically symmetric f, and for the average of the plaquette over the four plaquettes at a corner, truncated two-point functions at distance |x−y| are at most e^{εb} min(|x−y|, ξ_b)^{-8} for every large b, where ξ_b = exp[12π²b/(11N_c)]. The proof relies on internal lemmas of the pinned Lean source of the OpenAI construction, whose statements and some proofs were read but not recompiled.

### Claim

partial result

### Checker verdict

```json
no checking program for this problem
```

### Materials

The complete proof and the check script are in this issue, under "Full proof" and "Check script" below. There is no separate repository.

### AI trajectory

No full trajectory is attached.

### Sources used

- https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464 (Lean files listed in Section 2 of the proof)
- https://github.com/OpenRSI-Foundation/physics-commons/issues/11228, /10156, /8375, /8211; #7938 through its summary in #11228
- https://www.alphaxiv.org/abs/2612.yang-mills-vacuum-phase-uniqueness (A. R. Cohen, related work, see Remark 1)
- https://openrsi.foundation/openrsi-physics/yang-mills/YM-C9/ and https://openrsi.foundation/openrsi-physics/yang-mills/YM-C6/

### Tools used

Claude for the literature check, reading of the Lean source, derivation, drafting and self-review, with two separate AI reviews, one of the source readings and one of the proofs. Python with NumPy for the check script.

### AI models and settings

Claude Opus 5.6

### Harness

Claude (claude.ai)

### Approximate AI working time

_No response_

### Tokens or cost

_No response_

### Contributors

Shuailiang Ge | Beijing Institute of Technology | https://inspirehep.net/authors/1513951 | shuailiangge | solver

### Notes

**Limits.** Upper bounds only. No uniqueness of the Gibbs state, no convergence of the central plaquette in free cubes, no mass gap and no bound on a mass. The threshold b(f,ε) is not explicit. The input (J1)–(J6) paraphrases compiled statements of the Lean source and in places their proofs; the family of histories used is assembled from compiled lemmas and has not itself been compiled. If one of these readings fails, the theorems are conditional on it. There has been no human review.

## Full proof

**What is proved.** At every sufficiently large coupling, local gauge-invariant observables can hardly distinguish the infinite-volume phases of four-dimensional lattice Yang–Mills theory. All translation-invariant Gibbs states at the same coupling $`b`$ give a fixed Wilson loop the same expectation up to $`\exp[-(\frac{48\pi^2}{11N_c}-\varepsilon)b]`$, after averaging over the hypercubic group or in states with that symmetry, once $`b`$ exceeds a threshold that depends on the loop and on $`\varepsilon`$. For the plaquette in each orientation the symmetry is not needed. Correlations of hypercubically symmetric observables, and of the plaquette averaged over a corner, are bounded by $`e^{\varepsilon b}|x-y|^{-8}`$ up to the distance $`\xi_b=\exp[\frac{12\pi^2}{11N_c}b]`$ predicted by asymptotic freedom, and by $`e^{\varepsilon b}\xi_b^{-8}`$ beyond.

**What was known.** #11228 has the first bound along a sequence $`b_N\to\infty`$, the bare couplings of one run of the OpenAI construction. It says nothing about the couplings between them. At every $`b\ge1`$ the best bound for the difference of two mean plaquettes that holds without further information is $`O(b^{-3/2})`$ (#7938, $`SU(3)`$). Convexity of the pressure gives equality of the orientation-averaged mean plaquettes at all but countably many $`b`$, but does not say which, and gives nothing for other loops or for correlations.

**The new point.** One run has growing block sizes, and the couplings it reaches leave growing gaps. I use a different run for each coupling. In the source the length of the first stage of the schedule and the reference coupling $`\mathsf b`$ are free. With $`\mathsf b`$ equal to a small multiple of the prescribed coupling $`\beta`$, and constant block size, the trajectories cover an interval of bare couplings whose length is of order $`\mathsf b`$, which is much longer than the step from one cutoff to the next. So $`\beta`$ is hit exactly, on all tori at once (Section 3). A new run for each $`\beta`$ means that "for $`N`$ large" is useless unless the bounds are uniform over the runs. The source proves its bounds in explicit form first, and these are uniform (Sections 2 and 4). It also re-derives the estimates needed here for histories whose reference coupling is not pinned, which is what the interval of couplings requires.

**What is not proved.** Uniqueness of the Gibbs state, exact convergence of the plaquette, a mass gap, or any bound on a mass. The ultraviolet input was read in the pinned source and not recompiled.

#### 1. Setting and results

$`G\subset U(m)`$ is closed with simple nonabelian Lie algebra $`\mathfrak g`$, $`P_\square=\frac1m\mathrm{Re\,tr}\,U_\square`$, and $`\mu_{n,\beta}`$ is the probability measure on the torus $`(\mathbb Z/n)^4`$ with density proportional to $`\exp[-\beta\sum_\square(1-P_\square)]`$. A *Gibbs state* at coupling $`\beta`$ is a probability measure on the link configurations of $`\mathbb Z^4`$ that satisfies the DLR equations of this action. TI means invariant under all lattice translations $`\tau_x`$; *symmetric* means invariant under the $`384`$ signed permutations of the axes. With $`-C_{\mathfrak g}\langle\cdot,\cdot\rangle`$ the Killing form and $`\langle X,Y\rangle=-\frac1m\mathrm{Re\,tr}(XY)`$ put

```math
\kappa=\frac{11C_{\mathfrak g}}{24\pi^2},\qquad \xi_\beta=e^{\beta/\kappa}.
```

For $`SU(N_c)`$ with weight $`\exp(b\sum_\square\mathrm{Re\,Tr}\,U_\square)`$ one has $`\beta=N_cb`$, $`\kappa=11N_c^2/(12\pi^2)`$ and $`\xi_\beta=\exp[\frac{12\pi^2}{11N_c}b]`$.

*Observables.* A *local polynomial* is a real gauge-invariant polynomial in the matrix entries, and their conjugates, of finitely many links. It is symmetric if the signed permutations about the origin leave it unchanged. For a coordinate plane $`P`$ let $`S_P(x)`$ be the average of $`1-P_\square`$ over the four plaquettes parallel to $`P`$ with a corner at $`x`$. Let $`\mathcal O`$ be the real linear span of the symmetric local polynomials and the six functions $`S_P(0)`$. For a local polynomial $`f`$ let $`\bar f=\frac1{384}\sum_sf\circ s\in\mathcal O`$. Write $`f_x=f\circ\tau_x`$ for the observable moved to $`x`$, and $`|x|=\max_i|x_i|`$.

**Theorem 1.** For every $`f\in\mathcal O`$ and $`\varepsilon>0`$ there is $`\beta(f,\varepsilon)`$ such that for **every** $`\beta\ge\beta(f,\varepsilon)`$:

(a) any two TI Gibbs states $`\omega',\omega''`$ at $`\beta`$ satisfy $`|\omega'(f)-\omega''(f)|\le\exp[-(4\kappa^{-1}-\varepsilon)\beta]`$;

(b) there is $`R=R(\beta,f,\varepsilon)`$ such that for every Gibbs state $`\nu`$ at $`\beta`$, translation invariant or not, every cube $`W`$ of side at least $`R`$ and every TI Gibbs state $`\omega`$ at $`\beta`$, $`\big|\frac1{|W|}\sum_{x\in W}\nu(f_x)-\omega(f)\big|\le2\exp[-(4\kappa^{-1}-\varepsilon)\beta]`$.

If $`f`$ is any local polynomial, then (a) holds for all *symmetric* TI Gibbs states and $`\beta\ge\beta(\bar f,\varepsilon)`$. As $`\omega(P_\square)=1-\omega(S_P)`$ for $`\square\parallel P`$, (a) covers a single plaquette of any orientation in every TI Gibbs state.

**Theorem 2.** For $`f_1,\dots,f_n\in\mathcal O`$, $`n\ge2`$, and $`\varepsilon>0`$ there is $`\beta_0`$ depending on them, such that for every $`\beta\ge\beta_0`$ there are numbers $`c_i`$, equal for equal observables, with the following property. For every TI Gibbs state $`\omega`$ at $`\beta`$ and all points with $`|x_i-x_j|\ge R\ge1`$ for $`i\ne j`$

```math
\Big|\omega\Big(\prod_{i=1}^n(f_{i,x_i}-c_i)\Big)\Big|\le e^{\varepsilon\beta}\min(R,\xi_\beta)^{-4n},\qquad
|\mathrm{Cov}_\omega(f_{1,x},f_{2,y})|\le e^{\varepsilon\beta}\min(|x-y|,\xi_\beta)^{-8}\quad(x\ne y).
```

**Corollary 3 (low energies).** Reflection positivity is understood about $`x_0=0`$ and $`x_0=\frac12`$, and $`\mathcal H_\omega`$, $`e^{-H_\omega}`$ are defined as in #10156. Let $`f`$ be some $`S_P(0)`$ or a symmetric local polynomial, and let the integer $`h\ge0`$ be such that $`f_{he_0}`$ depends only on links in $`\{x_0\ge0\}`$. For every $`\varepsilon>0`$, every large $`\beta`$, every reflection-positive TI Gibbs state $`\omega`$ at $`\beta`$ with reconstructed Hamiltonian $`H_\omega`$, and every $`0\lt E\le1`$

```math
\big\|\mathbf 1_{(0,E]}(H_\omega)\,[f_{he_0}]\big\|^2\le e^{\varepsilon\beta}\max(E,\xi_\beta^{-1})^{8}.
```

**Corollary 4 ($`SU(N_c)`$).** For every $`\varepsilon>0`$ there is $`b(\varepsilon)`$ such that for **every** $`b\ge b(\varepsilon)`$:

1. any two TI Gibbs states at $`b`$ satisfy $`|\omega'(P_\square)-\omega''(P_\square)|\le\exp[-(\frac{48\pi^2}{11N_c}-\varepsilon)b]`$ for each plaquette. The rate is $`21.533`$ for $`SU(2)`$ and $`14.355`$ for $`SU(3)`$, rounded down;
2. the pressure per site $`p(b)`$ satisfies $`p'(b+)-p'(b-)\le\exp[-(\frac{48\pi^2}{11N_c}-\varepsilon)b]`$;
3. (YM-C9) for $`SU(3)`$ all limits of the plaquette expectation in periodic hypercubes at $`b`$, of any sides tending to infinity, lie in an interval of length $`e^{-(14.35-\varepsilon)b}`$. If $`\nu`$ is any local limit of free cubes centred at the origin at $`b`$, the averages of $`\nu(P_\square)`$ over the plaquettes of a fixed orientation in windows $`[-R,R]^4`$ lie within $`e^{-(14.35-\varepsilon)b}`$ of this interval for all $`R\ge R_0(b,\varepsilon)`$.

Any first-order transition at large $`b`$ therefore has at most an exponentially small latent heat. Theorem 1 does not contradict the bulk transitions seen numerically for large $`N_c`$, which occur at finite $`b`$; the threshold $`b(\varepsilon)`$ is not explicit.

#### 2. Input from the Lean source

References are to `OpenAI-YM-20261028` at commit `3456e5e7`, files under `YM/`. Names with the prefix `Vintage` are produced by the command `vintage` (`UVExtension/Orchard/Barrel.lean`): it re-checks a lemma and its proof after replacing the structure `Selected` of admissible histories (`RG/History.lean` 234) by a weaker one (`UVExtension/Orchard/First.lean` 11), in which the coupling at level $`0`$ is not required to equal the reference value $`\mathsf b`$ and may depend on the torus. All other clauses, among them the band condition below, are kept. The structures `Family.Makes`, `Bolt` and `Nest` built on it are restated by hand in the same file.

**(J1) Schedules.** (`uv_havens`, `UVExtension/Gale/Havens.lean` 25; `Paid`, `Delays`, `Bar`, `Large`, `Price/Intent.lean`; `Wait.engine`, `PhysicalNext/RG_NEXT_COMPLETE_REPEATABLE_NONLINEAR_STEP/Pane/Divisors.lean`; `Fits`, `RG/History.lean`.) Choices are made in this order.

1. The number $`j_0\ge4`$ of the first stage and the orders and support exponents of all stages, freely up to monotonicity and lower bounds; the support exponents must be at least $`100`$ (`Draft`). I take $`j_0=7`$. Then constants of each stage are fixed. For stage $`7`$ I write $`c_*\ge1`$ (`columns`), $`\delta_*\ge0`$ (`drift`), $`\varsigma_*`$ (`supportExponent`), and $`K_*\ge1`$ for the multiplier `W.K` with $`64K_*^2\le c_*`$ (`roomCost`).
2. Block sizes $`L_j`$, odd and nondecreasing in $`j`$, above any prescribed lower bounds that exceed certain others. Write $`L_*=L_7`$.
3. *Delays*. There is a choice $`V`$ of delays such that the rest holds for every choice $`V'\ge V`$. One component of the delays is a function `scaleEntry`, used only as follows: level $`i+1`$ may have a stage $`j>j_0`$ only if $`s_i\ge`$ `scaleEntry` $`(j,\mathsf b)`$. Another, `betaEntry`, bounds $`\mathsf b`$ from below by a number that depends on $`V'`$ only through its value at $`j_0`$.
4. The reference coupling $`\mathsf b`$, any number above a bound that depends on the value of `betaEntry` at $`j_0`$ only (`Bar`).
5. A schedule: stages $`J(0)=J(1)=7`$, $`J(i)\le J(i+1)\le J(i)+1`$, blocks $`L_{J(i+1)}`$ from level $`i+1`$ to level $`i`$, $`D_i=\prod_{i'\lt i}L_{J(i'+1)}`$, $`s_i=\log D_i`$, and periods $`L^{\rm per}_p\in4\mathbb N`$, strictly increasing in $`p`$.

Put $`\hat\beta_i=\mathsf b+\kappa s_i`$ and $`B_i=\lceil(\log\hat\beta_i)^2\rceil`$ (`coverSize`).

*Consequence (long first stage).* For every $`N`$ and every $`\mathsf b`$ above a bound $`\mathsf b_0`$ that does not depend on $`N`$ there is a schedule with $`J(i)=7`$ for all $`i\le N+1`$, hence $`D_i=L_*^i`$ for $`i\le N`$. Indeed, replace the function `scaleEntry` of $`V`$ by its maximum with the constant $`(N+2)\log L_*`$. This is allowed in step 3 and leaves `betaEntry` unchanged. The first level $`i+1`$ with $`J(i+1)>7`$ then has $`s_i\ge(N+2)\log L_*`$, while $`s_i=i\log L_*`$. The constants of steps 1 and 2 do not depend on $`N`$ or $`\mathsf b`$.

**(J2) Trajectories.** (`Arc`, `Arc.bought`, `FullVolume/Arc.lean`; `still`, `enroll`, `FullVolume/Rods.lean` 26–57; `Competes`, `Shoot/Reach.lean` 95.) For every $`N`$ and $`p`$ there are $`\ell\le r`$ and, for every $`x\in[\ell,r]`$, densities $`u_i`$ on the torus of side $`L^{\rm per}_pD_i`$, $`0\le i\le N`$, with couplings $`\beta_i(x)\in[\frac12\hat\beta_i,2\hat\beta_i]`$, such that $`u_N`$ is the Wilson density at coupling $`\beta_N(x)=x`$; $`u_i`$ is the image of $`u_{i+1}`$ under the block-spin kernel; $`|\beta_{i+1}(x)-\beta_i(x)-\kappa\log L_{J(i+1)}|`$ is at most the drift constant of the stage $`J(i+1)`$; and

```math
\beta_0(\ell)=\tfrac34\mathsf b,\qquad \beta_0(r)=\tfrac54\mathsf b .
```

Every step carries the certificates (`Protected`, `Accurate`) that (J3) needs.

**(J3) Insertions along arbitrary choices of trajectories.** Choose for every $`(N,p)`$ one trajectory of (J2). These choices form an admissible history in the weaker sense (compare the proof of `rod`, `FullVolume/Rods.lean` 61, where the special choice $`\beta_0=\mathsf b`$ is made; the clause on the running coupling is `traject`, `UVExtension/Orchard/First.lean` 55). `Vintage…Bandage.squad` (source: `MergeProof/Marco.lean` 30) and `Vintage…Legato.chaletrail` (source: `MergeProof/Inns.lean` 33) hold for every such history and give what follows. Their other hypotheses concern the schedule and its constants and are verified in the proof of `uv_havens`.

Let $`V=\mathbb Ce_0\oplus Q`$ be the space of labels of weight at most $`4`$ as in #8375 and #11228: $`e_0`$ is the constant, $`\dim Q=21`$, all labels in $`Q`$ have weight $`4`$. $`|\cdot|`$ is the $`\ell^1`$ norm in the basis of the source, $`v\mapsto v_Q`$ the projection along $`e_0`$. As $`4+3\le J(0)`$, level $`0`$ is the reference level for weight $`4`$. There are numbers $`t_N\in(0,1]`$, a linear map $`E`$ from $`V`$ to local gauge-invariant functions, and invertible linear maps $`\tau_{N,p}`$ (`terminal`), such that the insertion

```math
O_{N,p}(\tau_{N,p}a;x)=D_N^4\,E[S_Na]_x,\qquad S_Ne_0=e_0,\quad S_N=t_N^{-2}\ \text{on }Q,
```

satisfies $`O_{N,p}(e_0;x)=1`$. Moreover (`Sung.clocks`, `Extra/SOURCE_HISTORIES/Song.lean` 100; `direction` and `Paper.Clocks`, `Bid/Loan.lean` 64–99) for $`a\in V`$ there are vectors $`x_i\in V`$, $`0\le i\le N`$, with $`x_N=a`$ and $`x_0=\tau_{N,p}a`$, numbers $`\rho_i\ge0`$ with $`\rho_N\le|a_Q|`$, and invertible linear maps $`B_i`$ that commute with the projection to $`Q`$, with $`|B_iz|\le K|z|`$ and

```math
|x_i-B_iy_i|\le|(x_{i+1})_Q|+\rho_{i+1},\qquad\rho_i\le K|(y_i)_Q|+\rho_{i+1},\qquad(y_i)_Q=(x_{i+1})_Q ,\tag{1}
```

where $`K`$ is the multiplier of the stage of level $`i+1`$. In a schedule with $`J(i)=7`$ for $`i\le N+1`$ one has $`3K\le c_*`$.

**(J4) Chessboard norms.** Let $`\mu_p`$ be the Wilson measure at cutoff $`N`$ on the torus of side $`L^{\rm per}_pD_N`$. If $`s`$ divides $`D_N`$, the torus is tiled by cubes of side $`s`$, an even number in each direction, with walls halfway between lattice planes; the position of the tiling is arbitrary. For a gauge-invariant bounded function $`F`$ of the links in one cell, $`\|F\|_s`$ is the root of order the number of cells of $`|\mu_p(\prod F^{\rm refl})|`$, the product over the reflected (in odd cells also conjugated) copies of $`F`$ in all cells. It is a seminorm, $`\|F\|_s\le\|F\|_\infty`$, $`|\mu_p(F)|\le\|F\|_s`$, and

```math
\Big|\mu_p\Big(\prod_iF_i\Big)\Big|\le\prod_i\|F_i\|_s\quad\text{for functions }F_i\text{ of links in distinct cells.}\tag{2}
```

(`rootTest`, `Cells/Tiling.lean`; `seamless`, `Cells/Packing.lean`. This is the classical consequence of reflection positivity.) If $`F`$ is a function of links near $`0`$, $`\|F\|_s`$ refers to the cell centred at $`0`$. *Change of position:* if $`s\mid S\mid D_N`$ and a point $`x`$ has distance at least $`3s`$ from the walls of a tiling of side $`S`$, then the translate $`F_x`$ has norm at most $`\|F\|_s`$ in that tiling, provided $`F`$ lives in the centred cell of side $`s`$ (`offset`, `Push/RELAY_DIFFERENCE/Placement.lean` 232).

**(J5) Explicit bound for insertions.** (`Vintage…Accent.tent`, source `MergeProof/Balloon.lean` 22, with `expense`, line 20 there; the factor `plumR` is written out in `UVExtension/Tide/Falls.lean` 33–36; `treasury_stage`, `Vac/Treasury.lean` 115; `opens`, `Overlay/Prior.lean`.) Let $`0\le l\le k\lt N`$ with $`D_k/D_l\ge B_k^2`$, and suppose $`J(i)=7`$ for $`i\le N`$. For all $`p`$ and all $`v\in V`$ with $`|v|\le A`$

```math
\|O_{N,p}(v;0)\|_{D_N/D_l}\le\exp\Big[\Big(\frac{D_k}{D_l}\Big)^4\mathcal T_k+6\Big]\;D_k^4\;\hat\beta_k^{\,\varpi}\;A\,c_*^{\,k+1}.\tag{3}
```

$`\varpi`$ depends on $`G`$ only (`winter`). $`\mathcal T_k`$ is at most $`C_*(1+\log\hat\beta_k)`$ as soon as $`\hat\beta_k`$ exceeds an absolute constant, with $`C_*`$ depending on $`G`$ and the constants of stage $`7`$.

**(J6) Other realizations.** (`Vintage…solaris`, used in `UVExtension/Fallow/Fantail.lean` 25; the explicit form is in its ingredients `inviting`, `MergeProof/Parterre.lean` 20, and `figment`, `MergeProof/Figment.lean` 34; `cider`, `MergeProof/Biscuit.lean` 49; `stakes`, `MergeProof/Strudel.lean` 21.) Let $`E'`$ be a linear map from $`V`$ to local polynomials that is *sound* and satisfies the *cost condition*, in the sense of #11228, (I5) and Section 4, at the order and power of stage $`7`$. There are constants $`C'`$ and $`\beta'`$, depending on $`E'`$, $`G`$ and the constants of stage $`7`$, such that if $`\hat\beta_N\ge\beta'`$ and $`J(i)=7`$ for $`i\le N`$, then for all large $`p`$ and each basis vector $`e`$ of $`V`$ there is $`a_e\in V`$ with $`|a_e|\le C'`$ and

```math
\big\|D_N^4E'[S_Ne]_0-O_{N,p}(\tau_{N,p}a_e;0)\big\|_{D_N/D_l}\le\exp\Big[\Big(\frac{D_k}{D_l}\Big)^4\mathcal T_k+5\Big]\,D_k^4\,C'\hat\beta_N^{\,C'}\Big(\frac{D_k}{D_N}\Big)^{1/8}\tag{4}
```

for all $`l\le k\lt N`$ with $`D_k/D_l\ge B_k^2`$.

*On the uniformity in (J6).* `solaris` itself is stated for all large $`N`$ along one schedule, which would not suffice here. In its proof this phrase stands for conditions at level $`N`$: `sanded`, `cover_tops` and `mitt` hold when $`\hat\beta_N`$ exceeds a bound that depends only on $`G`$ and the stencils of $`E,E'`$ (see their proofs in `Matter.lean` and `Straw.lean` of `MergeProof` and in `Push/RELAY_DIFFERENCE/Birth.lean` 34); the torus must be larger than the stencil; $`N>0`$; and the cost of $`E'`$ at the order and power of level $`N`$ must be finite and nonnegative. The remaining hypothesis `flight` is needed only for the invertibility of $`e\mapsto a_e`$, which is not used here. `inviting` and `figment` are statements about a single $`N`$ and $`p`$. The bound on $`|a_e|`$ is the first conclusion of `figment`, and the quantity $`E`$ of `figment` is, by its definition in `inviting`, bounded by a power of $`\hat\beta_N`$ times a constant depending on $`E'`$, $`G`$ and stage $`7`$. (J5) contains no such phrase.

#### 3. A run through a prescribed coupling

Fix $`0\lt\eta\le\frac1{100}`$ and $`n\ge2`$. Choose the block size $`L_*`$ so large that

```math
\delta_*\le\eta\kappa\log L_*,\qquad\log c_*\le\eta\log L_*,\qquad L_*\ge7n .\tag{5}
```

This is possible by (J1), because $`c_*,\delta_*`$ are fixed before $`L_*`$. Given $`\beta`$ put

```math
\mathsf b=8\eta\beta,\qquad N=\Big\lfloor\frac{\beta-\mathsf b}{\kappa\log L_*}\Big\rfloor .
```

For large $`\beta`$ take the schedule of (J1) with these $`\mathsf b`$ and $`N`$. Then $`D_i=L_*^i`$ for $`i\le N`$, and

```math
\beta-\kappa\log L_*\lt\mathsf b+\kappa s_N\le\beta,\qquad 8\eta\beta\le\hat\beta_i\le\beta\ (i\le N),\qquad L_*^{-1}\xi_\beta^{1-8\eta}\le D_N\le\xi_\beta .\tag{6}
```

**Lemma 1.** For all large $`\beta`$ and **all** $`p`$, $`\beta`$ lies in the interval $`[\ell,r]`$ of (J2) at the cutoff $`N`$.

*Proof.* By (J2) and (5), $`\ell\le\frac34\mathsf b+\kappa s_N+N\delta_*`$ and $`r\ge\frac54\mathsf b+\kappa s_N-N\delta_*`$, with $`N\delta_*\le\eta\kappa s_N\le\eta\beta`$. As $`\mathsf b/4=2\eta\beta`$, (6) gives $`\ell\le\mathsf b+\kappa s_N-\eta\beta\lt\beta`$ and $`r\ge\mathsf b+\kappa s_N+\eta\beta>\beta-\kappa\log L_*+\eta\beta\ge\beta`$ for large $`\beta`$. $`\square`$

For each large $`\beta`$ apply (J3) to a history that uses at the cutoff $`N`$ and every $`p`$ the trajectory with top coupling $`\beta`$, and any trajectories at the other cutoffs. From now on $`\mu_p`$ is the Wilson measure at coupling exactly $`\beta`$ on the torus of side $`n_p=L^{\rm per}_pD_N`$.

#### 4. Chessboard norms of local observables

**Lemma 2.** $`|(\tau_{N,p}a)_Q|\le2c_*^N|a_Q|`$ for all $`a\in V`$ and all $`p`$.

*Proof.* Let $`\gamma_i=|(x_i)_Q|`$. The projection commutes with $`B_i`$ and does not increase the norm. So (1) gives $`\gamma_i\le K\gamma_{i+1}+\gamma_{i+1}+\rho_{i+1}`$ and $`\rho_i\le K\gamma_{i+1}+\rho_{i+1}`$. Hence $`\gamma_i+\rho_i\le3K(\gamma_{i+1}+\rho_{i+1})\le c_*(\gamma_{i+1}+\rho_{i+1})`$, and $`\gamma_N+\rho_N\le2|a_Q|`$. $`\square`$

**Proposition 3.** Let $`f\in\mathcal O`$ and let $`\eta,L_*`$ be as in Section 3. Put $`\Gamma_\beta=L_*\lceil(\log\beta)^2\rceil^2`$. There is $`\beta_1`$ such that for all $`\beta\ge\beta_1`$, all $`p\ge p(\beta)`$ and all $`s=L_*^i`$ with $`\Gamma_\beta\le s\le D_N`$

```math
\|f-\mu_p(f)\|_s\le s^{-4}\,\xi_\beta^{\,5\eta}.
```

*Proof.* *Reduction.* Let $`E'`$ be the map of #8375 with $`E'[e_0]=1`$ and $`E'[q_{PP}]=2S_P(0)`$. By Lemma 3 of #11228, for a symmetric local polynomial $`f`$ there are $`\lambda\in\mathbb R`$, $`q_*=\sum_Pq_{PP}\in Q`$ and a map $`E'_f`$, sound and satisfying the cost condition, with $`f=f(1)+\lambda E'[q_*]+E'_f[q_*]-E'[q_*]`$. So every $`f\in\mathcal O`$ is a constant plus a linear combination, with coefficients that do not depend on $`\beta`$, of finitely many functions $`g=E''[q]`$, where $`q\in Q`$ and $`E''`$ is one of finitely many maps to which (J6) applies. It is enough to find for each such $`g`$ a number $`c'`$ with $`\|g-c'\|_s\le s^{-4}\xi_\beta^{4\eta}`$: then the same holds for $`f`$ up to a constant factor, and replacing the constant by $`\mu_p(f)`$ at most doubles the norm, because $`|\mu_p(f)-c'|\le\|f-c'\|_s`$. The number $`c'`$ need not be real.

*The levels.* Let $`s=D_N/D_l`$. By (6) $`B_i\le\lceil(\log\beta)^2\rceil`$ for $`i\le N`$. Let $`k`$ be the least level $`\ge l`$ with $`D_k/D_l\ge B_k^2`$. As $`B_l>1`$, $`k>l`$. For $`l\le i\lt\min(k,N+1)`$ we have $`D_i\lt D_l\lceil(\log\beta)^2\rceil^2`$. If $`k\ge N`$, then $`i=N-1`$ (or $`l=N`$) gives $`s=D_N/D_l\lt\Gamma_\beta`$, a contradiction. So $`k\lt N`$, and $`D_k/D_l=L_*D_{k-1}/D_l\lt\Gamma_\beta`$. The exponentials in (3) and (4) are therefore at most $`\exp[C\Gamma_\beta^4(1+\log\beta)]=e^{o(\beta)}`$, and so are the powers of $`\hat\beta_k`$, $`\hat\beta_N`$ and $`\Gamma_\beta`$. Here $`C`$ and $`o(\beta)`$ may depend on $`f`$, $`\eta`$, $`n`$ and $`L_*`$, but not on $`l`$ or $`p`$.

*The estimate.* Write $`q=\sum_eq_ee`$ and $`a=\sum_eq_ea_e`$, so $`|a|\le C'|q|`$. Since $`S_Nq=t_N^{-2}q`$, (4) says

```math
t_N^{-2}D_N^4\,g=O_{N,p}(\tau_{N,p}a;0)+\mathsf R,\qquad\|\mathsf R\|_s\le D_k^4e^{o(\beta)}\le D_l^4e^{o(\beta)} .
```

Let $`\tau_{N,p}a=\alpha e_0+v`$ with $`v\in Q`$. The first term is $`\alpha+O_{N,p}(v;0)`$. By Lemma 2 $`|v|\le2c_*^NC'|q|`$, and (3) with $`A=2c_*^NC'|q|`$ gives

```math
\|O_{N,p}(v;0)\|_s\le D_l^4\,e^{o(\beta)}\,c_*^{2N+1}\le D_l^4\,e^{o(\beta)}\,\xi_\beta^{2\eta},
```

because $`c_*^{2N}\le e^{2\eta s_N}\le\xi_\beta^{2\eta}`$ by (5) and (6). With $`c'=t_N^2D_N^{-4}\alpha`$ and $`t_N\le1`$ this is $`\|g-c'\|_s\le D_N^{-4}D_l^4\xi_\beta^{2\eta}e^{o(\beta)}\le s^{-4}\xi_\beta^{4\eta}`$ for large $`\beta`$. $`\square`$

The bound is scale invariant: the action density has dimension four, and $`s`$ is the size of the cell. The factor $`\xi_\beta^{5\eta}`$ collects the slow renormalization of the labels.

#### 5. From tori to all Gibbs states

**Lemma 4** (#10156, Lemma 1). Fix $`\beta`$, the schedule and $`N`$, and let $`p\to\infty`$ along a sequence. Let $`F_{1,p},\dots,F_{n,p}`$ be gauge-invariant functions of the links in a fixed finite set, converging uniformly, and suppose that for each $`p`$ there is a tiling of side $`S\mid D_N`$, with $`S`$ independent of $`p`$, in which they live in distinct cells and $`\prod_i\|F_{i,p}\|_S\le g`$. Let $`F=\lim_p\prod_iF_{i,p}`$. Then $`|\omega(F)|\le g`$ for every TI Gibbs state $`\omega`$ at $`\beta`$.

*Proof.* Let $`F_p=\prod_iF_{i,p}`$ and let $`C\ge1`$ bound all $`|F_p|`$. (i) Let $`\mathsf B`$ be the set of links based in a cube of side $`n_p`$, identified with the links of the torus. By the DLR equations the law of these links under $`\omega`$, given the others, has density proportional to $`e^{-A}`$, where $`A`$ is $`\beta`$ times the sum of $`1-P_\square`$ over the plaquettes that meet $`\mathsf B`$. It differs from the action of the torus in $`O(n_p^3)`$ plaquettes, so $`\omega|_{\mathsf B}\le e^{\delta_p}\mu_p`$ with $`\delta_p=c\beta n_p^3`$. (ii) The cells in question lie in a fixed bounded region. Choose an even multiple $`w`$ of $`S`$, larger than this region. The translates $`F_{p,u}`$ of $`F_p`$ by $`wu`$, $`u\in\mathbb Z^4`$, are products of functions in distinct cells, distinct also for different $`u`$, and translation by an even number of cells does not change the norms. Let $`\mathcal U`$ be a set of $`\nu\ge\frac12(n_p/w)^4`$ such $`u`$ for which $`F_{p,u}`$ lives inside $`\mathsf B`$ away from its boundary. (iii) Let $`\theta\in\mathbb R`$ and $`0\lt\lambda\le1/C`$. As $`e^x\le1+x+x^2`$ for $`|x|\le1`$,

```math
\exp\Big(\lambda\sum_{u\in\mathcal U}\mathrm{Re}(e^{i\theta}F_{p,u})\Big)\le\prod_{u\in\mathcal U}\Big(1+\lambda^2C^2+\tfrac\lambda2e^{i\theta}F_{p,u}+\tfrac\lambda2e^{-i\theta}\overline{F_{p,u}}\Big).
```

Expand the product and use (2) and $`\|\overline F\|_S=\|F\|_S`$: its $`\mu_p`$-expectation is at most $`(1+\lambda^2C^2+\lambda g)^\nu`$. (iv) By translation invariance, Jensen's inequality and (i), $`\lambda\nu\,\omega(\mathrm{Re}(e^{i\theta}F_p))\le\delta_p+\nu(\lambda g+\lambda^2C^2)`$. Divide by $`\lambda\nu`$ and let $`p\to\infty`$; $`\delta_p/\nu\to0`$ because $`w`$ and $`\beta`$ are fixed. Then let $`\lambda\to0`$ and choose $`\theta`$. $`\square`$

#### 6. Proofs of the results

Given $`\varepsilon`$ and the observables, take $`\eta=\min(\frac1{100},\frac{\kappa\varepsilon}{200n})`$, with $`n=2`$ for Theorem 1. For given $`\beta`$ choose a sequence $`p\to\infty`$ along which $`\mu_p(f_i)`$ converges for each of the finitely many observables, and let $`c_i`$ be the limits. No Gibbs state enters these choices.

*Theorem 1(a).* Lemma 4 with the single function $`f-\mu_p(f)`$ in the centred cell of side $`s=D_N`$, Proposition 3 and (6) give for every TI Gibbs state

```math
|\omega(f)-c|\le D_N^{-4}\xi_\beta^{5\eta}\le L_*^4\,\xi_\beta^{-4+37\eta}\le\tfrac12e^{-(4/\kappa-\varepsilon)\beta}\tag{7}
```

for large $`\beta`$. This gives (a). If $`\omega`$ is symmetric, $`\omega(f)=\omega(\bar f)`$ for every local polynomial $`f`$.

*Theorem 1(b).* Suppose that at some $`\beta\ge\beta(f,\varepsilon)`$ there are Gibbs states $`\nu_j`$ and cubes $`W_j`$ with sides tending to infinity for which the window average differs from $`c`$ by at least $`\Delta=e^{-(4/\kappa-\varepsilon)\beta}`$. The averages of the translates of $`\nu_j`$ over $`W_j`$ are Gibbs states at $`\beta`$, because the DLR equations are linear and translation invariant. By compactness a subsequence converges to a Gibbs state $`\lambda`$ at $`\beta`$. It is TI, since $`|W_j\triangle(W_j+e)|/|W_j|\to0`$, and $`|\lambda(f)-c|\ge\Delta`$, against (7). So the window average differs from $`c`$ by less than $`\Delta`$ for all cubes of side at least $`R`$, and (7) for $`\omega`$ gives (b).

*Theorem 2.* Let $`R_*=\min(R,D_N)`$. *Case $`R_*\lt L_*^2\Gamma_\beta`$.* Then $`R\lt D_N`$ for large $`\beta`$, so $`\min(R,\xi_\beta)=R\lt L_*^2\Gamma_\beta=e^{o(\beta)}`$. The product is at most $`\prod_i2\|f_i\|_\infty`$, which is smaller than $`e^{\varepsilon\beta}(L_*^2\Gamma_\beta)^{-4n}`$ for large $`\beta`$. *Case $`R_*\ge L_*^2\Gamma_\beta`$.* Let $`S`$ be the largest power of $`L_*`$ that is at most $`R_*`$, and $`s=S/L_*`$. Then $`S\mid D_N`$ and $`s\ge L_*^{-2}R_*\ge\Gamma_\beta`$. In each coordinate direction a tiling of side $`S`$ can be placed in $`S`$ ways, and each of the $`n`$ points excludes at most $`6s+1`$ of them if it is to have distance at least $`3s`$ from the walls. As $`n(6s+1)\le7ns\le S`$ by (5), with strict inequality for $`s>1`$, there is a tiling in which all $`x_i`$ have this distance. They lie in distinct cells, because $`|x_i-x_j|\ge S`$: two points of the same cell differ by less than $`S`$ in every coordinate. By (J4) and Proposition 3 the function $`f_{i,x_i}-\mu_p(f_i)`$ has norm at most $`s^{-4}\xi_\beta^{5\eta}`$ in its cell. The tiling can be taken the same for all large $`p`$. Lemma 4 gives

```math
\Big|\omega\Big(\prod_i(f_{i,x_i}-c_i)\Big)\Big|\le s^{-4n}\xi_\beta^{5n\eta}\le L_*^{8n}R_*^{-4n}\xi_\beta^{5n\eta}.
```

By (6) $`R_*\ge L_*^{-1}\xi_\beta^{-8\eta}\min(R,\xi_\beta)`$, so the right side is at most $`L_*^{12n}\xi_\beta^{37n\eta}\min(R,\xi_\beta)^{-4n}`$, and $`37n\eta/\kappa\le\frac{37}{200}\varepsilon`$. This proves the first bound, even with $`\varepsilon/2`$ in place of $`\varepsilon`$. The covariance is $`\omega((f_{1,x}-c_1)(f_{2,y}-c_2))-(\omega(f_1)-c_1)(\omega(f_2)-c_2)`$; the first bound for the pair $`f_1,f_2`$, with the same run and the same $`c_i`$, and the third expression in (7) for the means give the claim. $`\square`$

*Corollary 3.* Let $`c`$ be the number of Theorem 2 for $`f_1=f_2=f`$, $`F=f_{he_0}-c`$, and let $`\rho`$ be the spectral measure of $`[F]`$ for $`H_\omega`$. (Equal observables have equal $`c_i=\lim_p\mu_p(f_i)`$.) Reflection in $`x_0=0`$ maps $`f_{he_0}`$ to $`f_{-he_0}`$, since $`f`$ is invariant under reflections of the axes. With $`t=\lceil1/E\rceil\le2/E`$

```math
e^{-2}\rho([0,E])\le\int e^{-t\lambda}d\rho(\lambda)=\omega\big((f_{-he_0}-c)(f_{(h+t)e_0}-c)\big)\le e^{\varepsilon\beta/2}\min(E^{-1},\xi_\beta)^{-8},
```

as the points have distance $`2h+t\ge E^{-1}`$. Constants are annihilated by $`\mathbf 1_{(0,E]}(H_\omega)`$. $`\square`$

*Corollary 4.* Part 1 is Theorem 1(a) for $`S_P`$; $`4\beta/\kappa=\frac{48\pi^2}{11N_c}b`$. *Part 2.* The pressure $`p(b)=\lim_nn^{-4}\log\int\exp(b\sum_\square\mathrm{Re\,Tr}\,U_\square)\,dU`$ on tori is convex and finite. Where it is differentiable, every limit $`\omega_{b'}`$ of periodic hypercubes at $`b'`$ satisfies $`p'(b')=6N_c\,\omega_{b'}(P_\square)`$. Let $`b'\downarrow b`$ through such points. A weak limit of the $`\omega_{b'}`$ is a TI Gibbs state at $`b`$ with $`6N_c\,\omega_+(P_\square)=p'(b+)`$. In the same way there is $`\omega_-`$ for $`p'(b-)`$. Apply part 1 with a smaller $`\varepsilon`$. *Part 3.* Limits of periodic hypercubes are TI Gibbs states, and limits of free cubes centred at the origin are Gibbs states, so parts (a) and (b) of Theorem 1 apply. The average of $`S_P`$ over a window differs from that of $`1-P_\square`$ over its plaquettes by $`O(1/R)`$. Here $`48\pi^2/33=14.3557\ldots`$, and the difference to $`14.35`$ absorbs factors of $`2`$. $`\square`$

#### 7. Remarks

1. **Meaning and related work.** In continuum language the theorems are what one expects if phases can differ only through condensates of operators of dimension at least four. For the continuum limit of the OpenAI construction, and assuming the bundle `Core` of the source, A. R. Cohen [3] shows that condensates of dimension below four agree in all phases and that the values of dimension-four fields differ by a single number per phase. The statements differ: here all TI lattice Gibbs states at every large bare coupling are compared, with an error bound. I have not checked the Lean files of [3].
2. **Exponents.** Along the couplings $`b_N`$ of #11228 the exponent $`8`$ in Theorem 2 is optimal at distances $`\theta D_N=\xi^{1+o(1)}`$: its Theorem 3 gives matching lower bounds in reflection-positive states. At a general coupling no lower bound is proved here. A matching lower bound at distances up to $`\xi_\beta^{1-\varepsilon}`$ would, with Theorem 2, bound the plaquette mass by $`\xi_\beta^{-1+2\varepsilon}`$ at every large $`\beta`$.
3. **Why a run for each coupling.** With one run a coupling in a gap could only be followed part of the way, as in #8211. The insertions would then have to be analysed for truncated histories, which the source does not provide. A fresh schedule for each $`\beta`$ avoids this, at the price of checking that every constant is uniform.
4. **Asymmetric observables** in states without hypercubic symmetry are not covered, except for the plaquettes.
5. **Reliance on the source.** (J1)–(J6) paraphrase statements that I read and did not recompile. Four points go beyond quoting: the long first stage (J1); the use in (J3) of arbitrary trajectories of (J2), where the source uses special ones; the hypotheses of `chaletrail`, taken from the proof of `uv_havens` and not from its statement; and the uniformity in (J6), read off from the proof of `solaris`. Lemmas 1, 2 and 4, Proposition 3 and Section 6 are proved here and are not formalized. Lemma 3 of #11228 is quoted. Two separate AI reviews were made before submission, one of the source readings and one of the proofs, and their corrections are included. There has been no human review.

#### 8. Checks

`check.py` confirms: the inclusion of Lemma 1 and the lower bound in (6) for $`4000`$ random parameter sets with extreme and random drifts; the recursion of Lemma 2 in $`2000`$ random cases; the placement of tilings in Theorem 2 for $`3000`$ random point sets. It also computes the curvature correlation of the free lattice Maxwell field on a $`64^4`$ torus: $`\pi^2t^4c(t)=1.19`$ and $`1.09`$ at $`t=6`$ and $`8`$, approaching the continuum value $`1`$, so its square decays with the exponent $`8`$ of Theorem 2. None of this tests the Lean input.

#### References

1. OpenAI, Lean source *OpenAI-YM-20261028*, commit\
   [3456e5e75cf8d4cd558955a5c7638fba2d68f464](https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464).
2. OpenRSI Physics Commons, submissions #7938, #8211, #8375, #10156 and #11228, and blocks YM-C6 and YM-C9.
3. A. R. Cohen, *One phase or many? What OpenAI's formal Yang–Mills construction proves about its vacuum, and where it stops*, alphaXiv [2612.yang-mills-vacuum-phase-uniqueness](https://www.alphaxiv.org/abs/2612.yang-mills-vacuum-phase-uniqueness), December 2026 (AI-written note).

## Check script

<details><summary>check.py (NumPy, runs in a few seconds; consistency checks only)</summary>

```python
"""Consistency checks (NumPy). They do not test the Lean input.
1) Section 3: for random one-step drifts the prescribed coupling lies between the end points of the arc, and D_N is large enough.
2) Lemma 2: the recursion with random multipliers stays below 2 c^N.
3) Section 6: tilings with all points 3s away from the walls and in distinct cells exist.
4) Scaling in the free theory: the lattice Maxwell curvature correlation tends to 1/(pi^2 t^4), so that of its square decays like t^(-8)."""
import numpy as np
rng=np.random.default_rng(20261229)
kap=11*9/(12*np.pi**2); bad=0; worst=9.
for t in range(4000):
    eta=10**rng.uniform(-3,-1.2); logL=rng.uniform(3,40); beta=kap*logL/eta*rng.uniform(1.01,50)
    b=8*eta*beta; N=int((beta-b)//(kap*logL)); d=eta*kap*logL
    mode=rng.integers(3); step=(lambda:N*d if mode==0 else -N*d if mode==1 else (rng.uniform(-d,d,min(N,2000)).sum()))
    left=.75*b+N*kap*logL+step(); right=1.25*b+N*kap*logL+step()
    bad+=not(left<=beta<=right); worst=min(worst,(N*logL-((1-8*eta)*beta/kap-logL)))
print("1) failures:",bad,"; min of s_N minus its lower bound:",round(worst,6)); assert bad==0 and worst>=-1e-9
w=0
for t in range(2000):
    n=rng.integers(1,30); K=1+rng.exponential(5); cs=64*K*K; c=r=1.; lb=np.log(2)
    for _ in range(n):
        a=rng.random(4); e=rng.random(); c,r=a[0]*K*c+a[1]*e*(c+r),a[2]*K*c+a[3]*e*r; lb+=np.log(cs)
    w=max(w,np.log(c+r)-lb)
print("2) largest log ratio to the bound:",round(w,3)); assert w<=0
fail=0
for t in range(3000):
    n=rng.integers(2,6); s=int(rng.choice([1,3,9,27])); Lb=int(7*n+rng.integers(1,30))|1; Sd=s*Lb
    x=np.cumsum(rng.integers(Sd,3*Sd,size=(n,4))*np.eye(4,dtype=int)[rng.integers(4,size=n)],axis=0)+rng.integers(0,Sd,4)
    cells=[]
    for a in range(4):
        z=[o for o in range(Sd) if all(3*s<=(v-o)%Sd<Sd-3*s for v in x[:,a])]
        if not z: fail+=1; break
        cells.append((x[:,a]-z[0])//Sd)
    else: fail+=len({tuple(c) for c in np.array(cells).T})<n
print("3) failures:",fail); assert fail==0
M=64; q=2*np.pi*np.arange(M)/M; k2=2-2*np.cos(q); A=k2[:,None]+k2[None,:]          # directions 0,3 and 1,2
c0=np.zeros(M)                                                                    # sum over q1,q2,q3 at each q0
P=A                                                                               # k1^2+k2^2
for i in range(M):
    D=P[:,:,None]+k2[None,None,:]+k2[i]; D[D==0]=np.inf; c0[i]=(P[:,:,None]/D).sum()/M**3
c=np.fft.ifft(c0).real; ts=np.array([3,4,5,6,8])
print("4) pi^2 t^4 c(t):",[(int(t),round(float(np.pi**2*t**4*c[t]),3)) for t in ts]); assert abs(np.pi**2*6**4*c[6]-1)<.25
```

</details>

### Confirmation

- [x] Every reference is real and was opened by me or my agent; no number, citation or quote is invented.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.