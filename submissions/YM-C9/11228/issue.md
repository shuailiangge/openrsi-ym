### Problem

PC-141 Yang–Mills existence and mass gap (https://openrsi.foundation/openrsi-physics/#commons/p/PC-141), block YM-C9 (https://openrsi.foundation/openrsi-physics/yang-mills/YM-C9/)

### Which open part does this address?

YM-C9 for periodic hypercubes, along a sequence of couplings b_N → ∞ with b_{N+1}/b_N → 1: all limits of the plaquette expectation agree up to an error exponentially small in b_N, whether or not the pressure is differentiable at b_N. For free cubes the same is shown for averages over large windows, not for the central plaquette. The bounds on correlations also bear on YM-C6.

### Earlier submissions this builds on

- https://github.com/OpenRSI-Foundation/physics-commons/issues/10156 — my earlier comparison of tori with all translation-invariant Gibbs states (its Lemma 1 is used) and lower bound on the plaquette's low-energy spectral weight. New here is the matching upper bound, which its Remark 4 left open, for the corner-averaged plaquette, and the extension from the plaquette to all local gauge-invariant polynomials.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/8375 — the reading of the ultraviolet input for clover observables.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/7938 — the bound O(b^{-3/2}) at every b ≥ 1 on the difference of plaquette means of two translation-invariant Gibbs states for SU(3), the convexity argument at couplings where the pressure is differentiable, and the surface estimate for free cubes, which is used in the last statement of Corollary 4. The bound here is exponential in b, but only along b_N and with the OpenAI input.

### Result

For every compact gauge group with simple Lie algebra there are couplings b_N → ∞ with b_{N+1}/b_N → 1 and lengths D_N (D_N = exp[(12π²/(11N_c) + o(1)) b_N] for SU(N_c)) such that for every gauge-invariant polynomial f in finitely many links, every ε > 0 and all large N, any two translation-invariant infinite-volume Gibbs states ω′, ω″ at b_N with hypercubic symmetry satisfy

```math
|\omega'(f)-\omega''(f)|\ \le\ D_N^{-4+\varepsilon}\ =\ \exp\Big[-\Big(\frac{48\pi^2}{11N_c}-\varepsilon'\Big)b_N\Big]\quad\text{for }SU(N_c).
```

For the plaquette of each orientation the hypercubic symmetry is not needed, so a jump of the pressure derivative at b_N has at most this size. In reflection-positive states the correlation of the corner-averaged plaquette at time distance θD_N is D_N^{-8+o(1)} from above and below. The proof relies on internal lemmas of the pinned Lean source of the OpenAI construction, whose statements were read but not recompiled.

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
- https://github.com/OpenRSI-Foundation/physics-commons/issues/10156, /8375, /7938, /6570; #7196 through its summary in #7938
- https://github.com/Greyyy-HJC/PC-141-C9/blob/67fac64ca279b6f466b836b0f7400dc928136274/stationary.md (supplement to #7938, Sections S1 and S6)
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

**Limits.** Couplings along a sequence only. No uniqueness of the Gibbs state, no convergence of the central plaquette in free cubes, no mass gap. At the couplings where the pressure is differentiable, equality of the orientation-averaged plaquette means is already known from convexity. The input (I1)–(I6) paraphrases compiled statements of the Lean source, in two places it combines or reopens the proofs of compiled lemmas, and the run used is deduced from compiled lemmas and has not itself been compiled. If one of these readings fails, the theorems are conditional on it. There has been no human review.

## Full proof

**What is proved.** Run the OpenAI construction, with suitably chosen block sizes, for a compact gauge group with simple Lie algebra, and let $`\beta_N\to\infty`$ be its bare couplings at lattice spacing $`1/D_N`$. The Wilson theory at $`\beta_N`$ may have many infinite-volume Gibbs states. I show that local observables can hardly tell them apart. Every gauge-invariant polynomial in finitely many links, for instance every product of Wilson loops, has the same expectation in all translation-invariant Gibbs states with hypercubic symmetry, up to $`D_N^{-4+\varepsilon}`$ for $`N`$ large depending on the polynomial. For the plaquette in each orientation the hypercubic symmetry is not needed. For $`SU(N_c)`$ with weight $`\exp(b\sum_\square\mathrm{Re\,Tr}\,U_\square)`$ the error is $`\exp[-(\frac{48\pi^2}{11N_c}-\varepsilon)b_N]`$. If there is a first-order transition at $`b_N`$, its latent heat is at most of this size. In reflection-positive states the correlation of the plaquette, averaged over the four plaquettes at a corner, is $`D_N^{-8+o(1)}`$ at time distances of order $`D_N`$, from above and below.

**What was known.** Convexity of the pressure $`p(b)`$ settles one observable at most couplings: wherever $`p`$ is differentiable, that is for all but countably many $`b`$, all translation-invariant Gibbs states have the same plaquette mean, averaged over the six orientations (written out in #7938, Section S6 of its supplement). It is not known whether the $`b_N`$ are among the exceptional couplings, and convexity in $`b`$ says nothing about other Wilson loops, about a single orientation in a state without hypercubic symmetry, or about correlations. At every $`b\ge1`$ #7938 shows for $`SU(3)`$ that two translation-invariant Gibbs states have plaquette means, in each orientation, that differ by $`O(b^{-3/2})`$. In #10156 I bounded this difference at $`b_N`$ by a constant times the amplitude with which the plaquette creates states of energy in $`(0,K/D_N]`$, without an upper bound for that amplitude (its Remark 4). The lower bound $`D_N^{-8-\varepsilon}`$ on the correlation is from #8375 and #10156.

**The new point.** The missing piece is an upper bound on the renormalized label of the plaquette. The source records only that one renormalization step enlarges a label by at most a slowly growing factor times $`L^4`$, where $`L`$ is the block size. The factor $`L^4`$ comes from the constant field alone. The more detailed one-step statement from which this is derived separates the constant from the rest (Section 2, (I4)). Iterating it on the non-constant part gives the bound $`D_N^{\varepsilon}`$ (Lemma 2). Lemma 1 of #10156 then transfers it from the tori to all translation-invariant Gibbs states. The tests for nontriviality used in #8375 and #10156 are not needed for the upper bounds.

**What is not proved.** Uniqueness of the Gibbs state, any statement at couplings other than the $`\beta_N`$, a mass gap, and convergence of the central plaquette in free cubes, which YM-C9 asks for. The ultraviolet input consists of statements of the pinned Lean source, which I read but did not recompile (Section 2).

#### 1. Setting and results

Notation is that of #10156. $`G\subset U(m)`$ is closed with simple nonabelian Lie algebra $`\mathfrak g`$, $`P_\square=\frac1m\mathrm{Re\,tr}\,U_\square`$, and $`\mu_{n,\beta}`$ is the probability measure on the torus $`(\mathbb Z/n)^4`$ with density proportional to $`\exp[-\beta\sum_\square(1-P_\square)]`$. For $`SU(N_c)`$, $`\beta=N_cb`$. A *Gibbs state* at coupling $`\beta`$ is a probability measure on the link configurations of $`\mathbb Z^4`$ that satisfies the DLR equations of this action. TI means invariant under all lattice translations $`\tau_x`$. A Gibbs state is *symmetric* if it is invariant under the $`384`$ signed permutations of the axes. Local limits of periodic hypercubes are TI and symmetric. With $`-C_{\mathfrak g}\langle\cdot,\cdot\rangle`$ the Killing form and $`\langle X,Y\rangle=-\frac1m\mathrm{Re\,tr}(XY)`$ put $`\kappa_G=11C_{\mathfrak g}/(24\pi^2)`$, so $`\kappa_{SU(N_c)}=11N_c^2/(12\pi^2)`$.

*Observables.* A *local polynomial* is a gauge-invariant polynomial in the matrix entries, and their conjugates, of finitely many links of $`\mathbb Z^4`$, for instance a product of Wilson loops. It is *symmetric* if it is unchanged by the signed permutations $`s`$ about the origin. For a coordinate plane $`P`$ let $`S_P(x)`$ be the average of $`1-P_\square`$ over the four plaquettes parallel to $`P`$ with a corner at $`x`$. Let $`C_P(x)=\frac18\sum(U-U^*)`$ be the clover field strength of #8375, summed over the holonomies of these four plaquettes, and $`\mathcal Q=\frac13(\langle C_{01},C_{23}\rangle-\langle C_{02},C_{13}\rangle+\langle C_{03},C_{12}\rangle)`$ the clover charge density. Let $`\mathcal O`$ be the complex linear span of the symmetric local polynomials (among them the constants) and of $`S_P(0)`$ and $`\langle C_P(0),C_{P'}(0)\rangle`$ for all planes $`P\ne P'`$.

**Theorem 1 (local observables in different phases).** There is a run of the construction, with odd integers $`D_N`$ and couplings $`\beta_{N,p}`$, such that the following holds for every choice of a limit point $`\beta_N`$ of $`(\beta_{N,p})_{p\ge1}`$ for each $`N`$. One has $`\beta_N/\log D_N\to\kappa_G`$ and $`\log D_{N+1}/\log D_N\to1`$. For every $`f\in\mathcal O`$ there are numbers $`c_N(f)`$, and for every $`\varepsilon>0`$ there is $`N(f,\varepsilon)`$, such that for all $`N\ge N(f,\varepsilon)`$:

(a) $`|\omega(f)-c_N(f)|\le D_N^{-4+\varepsilon}`$ for every TI Gibbs state $`\omega`$ at $`\beta_N`$;

(b) there is $`R=R(N,f,\varepsilon)`$ such that for **every** Gibbs state $`\nu`$ at $`\beta_N`$, translation invariant or not, and every cube $`W\subset\mathbb Z^4`$ of side at least $`R`$

```math
\Big|\frac1{|W|}\sum_{x\in W}\nu(f\circ\tau_x)-c_N(f)\Big|\le2D_N^{-4+\varepsilon} .
```

If $`f`$ is any local polynomial and $`\bar f=\frac1{384}\sum_sf\circ s`$, then $`|\omega(f)-c_N(\bar f)|\le D_N^{-4+\varepsilon}`$ for every *symmetric* TI Gibbs state $`\omega`$ at $`\beta_N`$ and $`N\ge N(\bar f,\varepsilon)`$.

As $`\omega(P_\square)=1-\omega(S_P)`$ for $`\square\parallel P`$, part (a) covers a single plaquette of any orientation in every TI Gibbs state. The threshold $`N(f,\varepsilon)`$ does not depend on the state or on the choice of the limit points.

**Theorem 2 (correlations at physical distances).** With the same data let $`f_1,\dots,f_n\in\mathcal O`$, $`r>0`$ and $`\varepsilon>0`$. There is $`N_0`$ such that for all $`N\ge N_0`$, every TI Gibbs state $`\omega`$ at $`\beta_N`$ and all points with $`|x_i-x_j|_\infty\ge rD_N`$ for $`i\ne j`$

```math
\Big|\omega\Big(\prod_{i=1}^n\big(f_i\circ\tau_{x_i}-c_N(f_i)\big)\Big)\Big|\le D_N^{-4n+\varepsilon},\qquad |\mathrm{Cov}_\omega(f_1\circ\tau_{x_1},f_2\circ\tau_{x_2})|\le D_N^{-8+\varepsilon}.\tag{1}
```

**Theorem 3 (two-sided bounds).** The run can be chosen such that in addition there is $`K<\infty`$ with the following property. Let $`F`$ be $`S_P(0)`$ with $`P`$ orthogonal to the time axis, or $`\mathcal Q(e_0)`$. For every $`\varepsilon>0`$, all $`N\ge N(\varepsilon)`$ and every reflection-positive TI Gibbs state $`\omega`$ at $`\beta_N`$, with Hamiltonian $`H_\omega`$ as in #10156,

```math
D_N^{-8-\varepsilon}\le\big\|\mathbf 1_{(0,K/D_N]}(H_\omega)[F]\big\|^2\le D_N^{-8+\varepsilon}.\tag{2}
```

For each fixed $`\theta>0`$, uniformly in $`\omega`$,

```math
\lim_{N\to\infty}\frac{\log\mathrm{Cov}_\omega\big(S_P(0),S_P(\lfloor\theta D_N\rfloor e_0)\big)}{\log D_N}=\lim_{N\to\infty}\frac{\log\big[-\omega\big(\mathcal Q(0)\mathcal Q(\lfloor\theta D_N\rfloor e_0)\big)\big]}{\log D_N}=-8 .
```

For a single plaquette $`P_\square`$ in place of $`S_P(0)`$ the lower bounds are in #10156. The upper bounds are proved here only for the average $`S_P`$.

**Corollary 4 ($`SU(N_c)`$).** Let $`b_N=\beta_N/N_c`$, so $`b_N\to\infty`$, $`b_{N+1}/b_N\to1`$ and $`D_N=\exp[(\frac{12\pi^2}{11N_c}+o(1))b_N]`$. For every $`\varepsilon>0`$ and all large $`N`$:

1. *Mean plaquette.* Any two TI Gibbs states $`\omega',\omega''`$ at $`b_N`$ satisfy
```math
|\omega'(P_\square)-\omega''(P_\square)|\le\exp\Big[-\Big(\frac{48\pi^2}{11N_c}-\varepsilon\Big)b_N\Big].
```
The rate is $`21.533`$ for $`SU(2)`$ and $`14.355`$ for $`SU(3)`$, rounded down. In symmetric states the same holds for every fixed local polynomial instead of $`P_\square`$, for $`N`$ large depending on it.

2. *Latent heat.* Let $`p(b)`$ be the pressure per site. The jump $`p'(b_N+)-p'(b_N-)`$ is at most $`\exp[-(\frac{48\pi^2}{11N_c}-\varepsilon)b_N]`$.

3. *YM-C9 along $`b_N`$.* For $`SU(3)`$ let $`I_N`$ be the smallest interval containing all limits of the plaquette expectation in periodic hypercubes at $`b_N`$, of any sides tending to infinity. Its length is at most $`e^{-(14.35-\varepsilon)b_N}`$. Let $`\nu`$ be any local limit of free cubes centred at the origin at $`b_N`$. The averages of $`\nu(P_\square)`$ over the plaquettes of a fixed orientation in windows $`[-R,R]^4`$ are within $`e^{-(14.35-\varepsilon)b_N}`$ of $`I_N`$ for all $`R\ge R_0(N,\varepsilon)`$, where $`R_0`$ does not depend on $`\nu`$. If one also uses the surface estimate of #7938 (Section S6), then in the free cube of side $`m`$ at $`b_N`$ all but at most $`C_{N,\varepsilon}m^3`$ of the individual means $`1-\langle S_P(x)\rangle`$ are within $`e^{-(14.35-\varepsilon)b_N}`$ of $`I_N`$.

YM-C9 asks for a single limit at each large $`b`$. For periodic boxes convexity gives this at all but countably many $`b`$. Part 3 covers the couplings $`b_N`$ whether or not they are exceptional, up to an exponentially small error; the previous bound that holds without knowing this is $`O(b^{-3/2})`$, at every $`b`$. For the central plaquette of a free cube the best bounds remain those of #6570, #7196 and #7938.

#### 2. Input

References are to the October source `OpenAI-YM-20261028` at commit `3456e5e7`. $`N`$ is the level, $`p`$ the period index, $`\mu_{N,p}=\mu_{L_pD_N,\beta_{N,p}}`$. Items (I1)–(I3) and (I5) are those of #8375 and #10156, where the source lines are discussed. (I4) is new.

**(I1) Insertions.** $`V=\mathbb Ce_0\oplus Q`$, $`\dim V=22`$, is the space of labels of weight at most $`4`$, that is of $`\mathrm{Ad}(G)`$-invariant polynomials of weight at most $`4`$ in the Taylor coefficients of a potential in radial gauge. $`e_0`$ is the constant, and $`Q`$ is spanned by the $`21`$ labels $`q_{PP'}=\sum_aF^a_PF^a_{P'}`$, $`P\le P'`$, all of weight exactly $`4`$. Let $`|\cdot|`$ be the $`\ell^1`$ norm in the basis of the source (`coeffSize`), which consists of $`e_0`$ and a basis of $`Q`$, and let $`v\mapsto v_Q`$ be the projection to $`Q`$ along $`e_0`$. There are numbers $`t_N\in(0,1]`$, invertible linear maps $`\tau_{N,p}`$ of $`V`$ and a linear map $`E`$ from $`V`$ to local polynomials, such that $`O_{N,p}(v;x)=D_N^4E[S_N\tau_{N,p}^{-1}v]\circ\tau_x`$ with $`S_Ne_0=e_0`$ and $`S_N=t_N^{-2}`$ on $`Q`$. $`\tau_{N,p}`$ maps $`\mathbb Ce_0`$ to itself and $`O_{N,p}(e_0;x)=1`$. For every $`\varepsilon>0`$, $`\|\tau_{N,p}^{-1}\|\le D_N^\varepsilon`$ and $`t_N\ge D_N^{-\varepsilon}`$ for $`N\ge N(\varepsilon)`$ and all $`p`$. In the source $`\tau_{N,p}`$ is `terminal`: it maps the coefficient vector of an insertion at the cutoff to its coefficient vector at the reference level. (#8375, (L1), (L4) and Section 3.)

**(I2) Chessboard estimate.** The torus of side $`L_pD_N`$ is tiled by cubes of side $`s=D_N/D_l`$, $`l\le N`$. For a bounded gauge-invariant function $`F`$ of the links inside a cell, $`\|F\|_{\rm ch}`$ is its chessboard norm, the $`\#\{\text{cells}\}`$-th root of the modulus of the expectation of the product of its reflected copies in all cells. The expectation of a product of copies of functions in distinct cells is at most the product of their norms. (#10156, (I2).)

**(I3) Bounded families.** A family $`F_{N,p}(x)`$ of gauge-invariant functions, translation covariant and depending on links in $`x+\Sigma_F`$ with a fixed finite $`\Sigma_F`$, is *bounded* if there are constants $`c_l`$ such that for every large $`l`$, all $`N\ge N(l)`$ and all $`p`$ the function $`F_{N,p}(0)`$ has chessboard norm at most $`c_l`$ on the cell of side $`D_N/D_l`$ centred at $`0`$. It is $`\mathcal O(D_N^{-\alpha})`$ if $`D_N^{\alpha'}F`$ is bounded for every $`\alpha'\lt\alpha`$. If $`\sup|v_{N,p}|<\infty`$, then $`O_{N,p}(v_{N,p};x)`$ is bounded. Sums of bounded families and their multiples by bounded numbers $`c_{N,p}`$ are bounded. *Placement:* for bounded families $`F_1,\dots,F_n`$ and $`r>0`$ there are constants $`c_i`$ and a level $`l`$ such that for all large $`N`$, all $`p`$ and all points with $`|x_i-x_j|_\infty\ge rD_N`$ there is a tiling of side $`D_N/D_l`$ in which the $`F_i(x_i)`$ are copies in distinct cells of functions with norms at most $`c_i`$. (#10156, (I3).)

**(I4) One renormalization step.** Let $`v\in V`$ be a coefficient vector at the cutoff, $`x_N=v`$, and let $`x_i\in V`$, $`\ell_0\le i\le N`$, be the coefficient vectors at the coarser levels of the insertion with vector $`v`$, so that $`x_{\ell_0}=\tau_{N,p}v`$ at the reference level $`\ell_0`$. There are numbers $`\rho_i\ge0`$, the sizes of the irrelevant remainders, with $`\rho_N\le|v_Q|`$, and for every $`\ell_0\le i\lt N`$ an invertible linear map $`B_i`$ of $`V`$ that commutes with the projection to $`Q`$, such that

```math
|B_iz|\le K_i|z|,\qquad |x_i-B_iy_i|\le e_i\big(|(x_{i+1})_Q|+\rho_{i+1}\big),\qquad \rho_i\le K_i|(y_i)_Q|+e_i\rho_{i+1}.\tag{3}
```

Here $`y_i`$ is $`x_{i+1}`$ with the coefficient of a label of weight $`w`$ multiplied by $`L^{4-w}`$, where $`L`$ is the size of the block. All labels in $`Q`$ have weight $`4`$, so $`(y_i)_Q=(x_{i+1})_Q`$. Moreover $`0\lt e_i\le1\le K_i`$ and $`3K_i\le\mathsf c_{i+1}`$, where the numbers $`\mathsf c_i\ge1`$ satisfy $`\prod_{i\le N}\mathsf c_i\le D_N^{\varepsilon}`$ for every $`\varepsilon>0`$ and $`N\ge N(\varepsilon)`$. All of this is uniform in $`p`$ and $`v`$.

(`direction`, `barunit`, `roomCost`, `Paper.Clocks`, in particular its fields `owns`, `thick`, `outfeet`, in `Bid/Loan.lean` 34–99; $`K_i`$ is `W.K (J (i+1))`, $`e_i`$ is `barunit`, $`\mathsf c_i`$ is `columns`, the projection to $`Q`$ is `core`, `Labels/Reference.lean` 123. Every run satisfies these statements for $`N\ge\ell_0`$: `Ties.scrim`, `FullVolume/Cross.lean` 65–73, contains `Geyser` with its fields `cost` and `aim`, `MergeProof/Badlands.lean` 38–50, and `Sung.clocks`, `Extra/SOURCE_HISTORIES/Song.lean` 100, gives `Paper.Clocks` for the entries of the insertions. `reads`, `Source/Insertion.lean` 111, identifies $`x_{\ell_0}`$ with $`\tau_{N,p}v`$. The bound on the product is `columnLogs_le`, `Work/D01.lean` 34. That labels in $`Q`$ have weight exactly $`4`$ follows from the simplicity of $`\mathfrak g`$, #8375, Section 3. The coarser consequence `front`, `Insertion.lean` 97, has the factor $`\mathsf c_{i+1}L^4`$.)

**(I5) Other realizations.** Let $`E'_1,E'_2,\dots`$ be countably many linear maps from $`V`$ to local polynomials that are *sound* in the sense of the source: $`E'[e_0]=1`$; $`E'`$ is covariant under signed permutations and compatible with complex conjugation; and on the links of a radial-gauge potential, rescaled by $`h`$, $`E'[v]`$ has the same derivatives at $`h=0`$ up to order $`4`$ as the label $`v`$. Suppose each satisfies the *cost condition* recalled in Section 4. Then there is a run such that for every $`k`$ there are a constant $`C_k`$ and, for large $`N`$ and all $`p`$, invertible linear maps $`\Pi^{(k)}_{N,p}`$ of $`V`$ with $`\|\Pi^{(k)}_{N,p}\|,\|(\Pi^{(k)}_{N,p})^{-1}\|\le C_k`$, for which

```math
D_N^4\,E'_k[S_Na]\circ\tau_x=O_{N,p}\big(\tau_{N,p}\Pi^{(k)}_{N,p}a;x\big)+R^{(k)}_{N,p}(a;x),\qquad R^{(k)}(a;\cdot)=\mathcal O(D_N^{-1/32}),\tag{4}
```

for every $`a\in V`$.

*Source.* For one $`E'`$ and with a bound on $`\|\Pi^{-1}\|`$ this is (L7) of #8375, from `solaris` (`MergeProof/Canopy.lean` 36) and `ocean` (`FullVolume/Ocean.lean` 42). Two points are added. *(i) The bound on $`\Pi`$.* `Hearth`, the conclusion of `solaris`, records only the bound on $`\Pi^{-1}`$. But $`\Pi`$ is there the average over signed permutations and conjugation (`decor`) of a map that sends the $`j`$-th basis vector to a vector $`w_j`$ whose distance from the basis vector is at most a constant `sliver`, which is $`\le\frac12`$. This inequality is what `inviting` and `figment` (`Parterre.lean` 20 and `Figment.lean` 34 in `MergeProof`) give together with the hypothesis `flight` of `Braze`, and it is the hypothesis of `cheaper` (`MergeProof/Marimba.lean` 35), which returns $`\Pi`$. Choosing $`\Pi`$ with this property in the last step of `solaris` gives $`\|\Pi\|\le C`$ with $`C`$ depending on the label space only (`chipcost`, `Marimba.lean` 21; `patch_cost`, `Extra/SOURCE_HISTORIES/Motion.lean` 126), and `ocean` applies to this choice. *(ii) Countably many realizations.* The three conditions on the run in Section 10 of #8375 involve, at a level whose stage is $`j`$, the cost $`w^{(k)}(j)`$ of $`E'_k`$ and the size $`\sigma_k`$ of its stencil, and they are needed for all large levels only. Impose them with $`\max_{k\le j}w^{(k)}(j)`$ and $`\max_{k\le j}\sigma_k`$ in place of the cost and the stencil size. The block-size floors and the delays may be chosen as arbitrary functions of $`j`$ after the stage constants, so this is possible, and since the stage tends to infinity the conditions then hold for each $`k`$ at all large levels.

**(I6)** For the lower bound in Theorem 3: the statements (1) and (2) of #10156 with their proofs, for a run as in (I5) whose list contains the map $`E'`$ of #8375.

#### 3. Two lemmas

**Lemma 1 (#10156, Lemma 1).** Fix $`N`$ and let $`\beta_{N,p}\to\beta`$ along a sequence of $`p\to\infty`$. For these $`p`$ let $`G_p`$ be gauge-invariant functions of the links in a fixed finite set, converging uniformly to $`G_\infty`$. Suppose that for each $`p`$ there is a tiling as in (I2), with side independent of $`p`$, in which $`G_p`$ is a product of copies in distinct cells, in a fixed bounded region, of functions whose chessboard norms have product at most $`g`$, with $`g`$ independent of $`p`$. Then $`|\omega(G_\infty)|\le g`$ for every TI Gibbs state $`\omega`$ at coupling $`\beta`$.

The proof compares $`\omega`$ on a cube of side $`L_pD_N`$ with $`\mu_{N,p}`$, at the cost of a factor $`e^{o(\text{volume})}`$, and applies Jensen's inequality and the chessboard estimate to $`\exp(\lambda\sum_u G_p\circ\tau_u)`$ with many disjoint translates.

**Lemma 2 (upper bound on labels).** For every $`\varepsilon>0`$ there is $`N(\varepsilon)`$ such that for all $`N\ge N(\varepsilon)`$, all $`p`$ and all $`v\in V`$

```math
|(\tau_{N,p}v)_Q|\le D_N^{\varepsilon}\,|v_Q| .
```

*Proof.* Let $`x_i,\rho_i`$ be as in (I4) and $`c_i=|(x_i)_Q|`$. Since $`B_i`$ commutes with the projection, $`(x_i)_Q=B_i(y_i)_Q+(x_i-B_iy_i)_Q`$. The projection does not increase the norm, and $`(y_i)_Q=(x_{i+1})_Q`$. So (3) gives

```math
c_i\le K_ic_{i+1}+e_i(c_{i+1}+\rho_{i+1}),\qquad \rho_i\le K_ic_{i+1}+e_i\rho_{i+1}.
```

Adding these and using $`e_i\le1\le K_i`$, $`c_i+\rho_i\le3K_i(c_{i+1}+\rho_{i+1})\le\mathsf c_{i+1}(c_{i+1}+\rho_{i+1})`$. As $`c_N+\rho_N\le2|v_Q|`$, iteration down to $`\ell_0`$ gives $`|(\tau_{N,p}v)_Q|\le2|v_Q|\prod_{i\le N}\mathsf c_i\le2D_N^{\varepsilon/2}|v_Q|`$ for large $`N`$. $`\square`$

Together with (I1) this says that the renormalization of the $`21`$ quadratic labels is slow in both directions.

#### 4. Realizations for general observables

Let $`E'`$ be the map of #8375: $`E'[e_0]=1`$, $`E'[q_{PP}]=2S_P(0)`$, $`E'[q_{PP'}]=\langle C_P(0),C_{P'}(0)\rangle`$ for $`P\ne P'`$. It is sound and satisfies the cost condition (#8375, Section 10). Put $`q_*=\sum_Pq_{PP}`$.

**Lemma 3.** Let $`f`$ be a real symmetric local polynomial, $`f(1)`$ its value at the trivial configuration. There are $`\lambda\in\mathbb R`$ and a linear map $`E'_f`$ that is sound and satisfies the cost condition, such that

```math
f=f(1)+\lambda E'[q_*]+\big(E'_f[q_*]-E'[q_*]\big).\tag{5}
```

*Proof.* *Expansion of $`f`$.* Evaluate $`f`$ on the links of a radial-gauge potential rescaled by $`h`$. The coefficient of $`h^w`$ is a polynomial of weight $`w`$ in the Taylor coefficients of the potential, invariant under $`\mathrm{Ad}(G)`$. By (I1) it vanishes for $`w=1,2,3`$, and for $`w=4`$ it is a label $`q\in Q`$. As $`f`$ is symmetric, $`q`$ is invariant under the action of the signed permutations on $`Q`$. This action permutes the six $`q_{PP}`$ transitively. If $`P\ne P'`$, there is an axis that lies in $`P`$ and not in $`P'`$, and its reflection maps $`q_{PP'}`$ to $`-q_{PP'}`$. So $`q`$ has no component along the $`q_{PP'}`$ with $`P\ne P'`$, and $`q=\lambda q_*`$.

*Definition of $`E'_f`$.* Let $`g=f-f(1)-\lambda E'[q_*]`$. This is a real symmetric local polynomial whose expansion in $`h`$ starts at order $`5`$ or later. Let $`\phi`$ be the linear functional on $`V`$ with $`\phi(e_0)=0`$, $`\phi(q_{PP})=\frac16`$ and $`\phi(q_{PP'})=0`$ for $`P\ne P'`$. It is real and invariant under signed permutations, and $`\phi(q_*)=1`$. Put $`E'_f[v]=E'[v]+\phi(v)g`$. Then (5) holds, and $`E'_f`$ inherits the properties of a sound realization from $`E'`$, since $`g`$ is gauge invariant, symmetric and real, and does not contribute up to order $`h^4`$. Take as stencil a cube $`[-R,R]^4`$ that contains the links of $`f`$ and $`E'`$.

*Cost.* The condition asks for a constant $`w`$, depending on the order $`k`$ and the power $`P'`$, with the following property. Let $`0\lt t\le1`$ and let $`U`$ be a configuration in which all plaquettes that touch the stencil satisfy $`\|U_\square-1\|\le\sqrt m\,t`$. Then the derivatives of order $`l\le k`$ of the values on $`Q`$, in directions $`A`$ with $`|A(e)|\le t(1+|e|_\infty)^{P'}`$, are at most $`w\,t^2`$, uniformly in the torus and the site. (The source also asks for smoothness and gauge invariance, which polynomials have, and for a bound $`w`$ on the value on $`e_0`$, which is $`1`$. On a torus the values are computed from the periodic lift of $`U`$, so one can argue on $`\mathbb Z^4`$.) It is enough to check $`g`$. If $`t\ge t_0`$ this holds because all derivatives of $`g`$ of order $`\le k`$ are bounded. For small $`t`$ choose a gauge in which the links of a spanning tree of the stencil are $`1`$. By the lattice Stokes estimate all links in the stencil are then $`e^{A_e}`$ with $`|A_e|\le Ct`$. The change of gauge rotates the directions $`A(e)`$ and does not change their norm. The function $`A\mapsto g(e^A)`$ vanishes at $`0`$. Its differential at $`0`$ is a linear functional on a sum of copies of $`\mathfrak g`$ that is invariant under constant gauge transformations, so it is $`0`$, because $`\mathfrak g`$ is simple and nonabelian. Hence $`g=O(t^2)`$, its first derivatives in the given directions are $`O(t\cdot t)`$, and those of order $`l\ge2`$ are $`O(t^l)`$. $`\square`$

*The run.* The real symmetric local polynomials with links in $`[-R,R]^4`$ and degree at most $`n`$ form a finite-dimensional space. Choose bases for all $`R,n`$, and let $`f_1,f_2,\dots`$ be the list of all basis elements. From now on fix a run as in (I5) for the maps $`E',E'_{f_1},E'_{f_2},\dots`$

*A basis.* $`\mathcal O`$ is spanned by the countable set consisting of $`1`$, the $`f_j`$, and the functions $`S_P(0)`$ and $`\langle C_P(0),C_{P'}(0)\rangle`$, $`P\ne P'`$. Choose from it a basis $`\mathcal B`$ of $`\mathcal O`$ that contains $`1`$ and all $`S_P(0)`$ and $`\langle C_P(0),C_{P'}(0)\rangle`$; these $`22`$ functions are linearly independent because their labels are.

**Lemma 4 (normal form).** There are real numbers $`c_{N,p}(f)`$, $`f\in\mathcal B`$, extended linearly to $`f\in\mathcal O`$, with $`c_{N,p}(1)=1`$ and $`c_{N,p}(\langle C_P(0),C_{P'}(0)\rangle)=0`$, such that for every $`f\in\mathcal O`$ and $`\varepsilon>0`$

```math
F^{f,\varepsilon}_{N,p}(x)=D_N^{4-\varepsilon}\big(f\circ\tau_x-c_{N,p}(f)\big)
```

is a bounded family.

*Proof.* It is enough to treat $`f\in\mathcal B`$. By (5) every $`f\in\mathcal B`$ is a real linear combination of $`1`$ and of functions $`E'_k[a]`$ with $`a\in Q`$ real, for maps of the list. Let $`f=E'_k[a]`$ and write $`\tau_{N,p}\Pi^{(k)}_{N,p}a=\alpha_{N,p}e_0+q_{N,p}`$, $`q_{N,p}\in Q`$. Lemma 2 for $`v=\Pi^{(k)}_{N,p}a`$ and $`\|\Pi^{(k)}\|\le C_k`$ give $`|q_{N,p}|\le D_N^{\varepsilon}`$ for all large $`N`$ and all $`p`$. As $`S_Na=t_N^{-2}a`$, (4) reads

```math
D_N^4\,f\circ\tau_x=t_N^2\alpha_{N,p}+t_N^2O_{N,p}(q_{N,p};x)+t_N^2R^{(k)}_{N,p}(a;x).
```

With $`c'_{N,p}(f)=D_N^{-4}t_N^2\alpha_{N,p}`$ the family $`D_N^{4-\varepsilon}(f\circ\tau_x-c'_{N,p}(f))=O(t_N^2D_N^{-\varepsilon}q_{N,p};x)+t_N^2D_N^{-\varepsilon}R^{(k)}(a;x)`$ is bounded by (I3), as $`t_N\le1`$. The same holds for the linear combinations. By (I2) $`|\mu_{N,p}(f)-c'_{N,p}(f)|\le cD_N^{-4+\varepsilon}`$ for large $`N`$ and all $`p`$. Since $`\mu_{N,p}(f)`$ is real, the family stays bounded if $`c'_{N,p}(f)`$ is replaced by its real part. For $`f=\langle C_P(0),C_{P'}(0)\rangle`$ there is an axis that lies in exactly one of $`P,P'`$. The reflection of this axis changes the sign of $`f`$ and preserves $`\mu_{N,p}`$, so $`\mu_{N,p}(f)=0`$ and $`c'_{N,p}(f)`$ may be replaced by $`0`$. $`\square`$

In particular $`c_{N,p}(\mathcal Q(0))=0`$.

#### 5. Proofs of Theorems 1–3

*Limits.* Fix $`N`$ and a limit point $`\beta_N`$ of $`(\beta_{N,p})_p`$. For $`f\in\mathcal B`$ and $`N`$ large, depending on $`f`$, Lemma 4 and (I2) show that $`c_{N,p}(f)`$ is bounded in $`p`$. Choose a sequence of $`p\to\infty`$, depending on $`N`$, with $`\beta_{N,p}\to\beta_N`$, along which these numbers converge for all such $`f\in\mathcal B`$. Let $`c_N(f)`$ be the limits, put $`c_N(f)=0`$ for the $`f\in\mathcal B`$ for which $`N`$ is not yet large, and extend $`c_N`$ linearly to $`\mathcal O`$. No Gibbs state enters these choices. Another choice of the sequence changes $`c_N(f)`$ by at most $`2D_N^{-4+\varepsilon}`$, by Theorem 1(a). Each $`f\in\mathcal O`$ is a combination of finitely many elements of $`\mathcal B`$. So for all $`N\ge N(f)`$ the functions $`F^{f,\varepsilon}_{N,p}(x)`$ converge uniformly along the sequence to $`F^{f,\varepsilon}_N(x)=D_N^{4-\varepsilon}(f\circ\tau_x-c_N(f))`$.

*Theorem 1.* Lemma 1 with one factor, for the bounded family $`F^{f,\varepsilon/2}`$, gives $`|\omega(F_N^{f,\varepsilon/2}(0))|\le c`$ with a constant $`c`$ that does not depend on $`N\ge N(f,\varepsilon)`$ or $`\omega`$. This is $`|\omega(f)-c_N(f)|\le cD_N^{-4+\varepsilon/2}\le D_N^{-4+\varepsilon}`$, for large $`N`$, and proves (a). If $`\omega`$ is symmetric then $`\omega(f)=\omega(\bar f)`$ for every local polynomial $`f`$, and $`\bar f\in\mathcal O`$.

For (b) suppose that at some $`N\ge N(f,\varepsilon)`$ there are Gibbs states $`\nu_j`$ at $`\beta_N`$ and cubes $`W_j`$ with sides tending to infinity for which the inequality fails. Then $`\lambda_j=|W_j|^{-1}\sum_{x\in W_j}\nu_j\circ\tau_x^{-1}`$ are Gibbs states at $`\beta_N`$, because the DLR equations are linear and translation invariant. The configuration space is compact and the conditional expectations of local continuous functions are continuous, so a subsequence converges weakly to a Gibbs state $`\lambda`$. It is TI, because $`|W_j\triangle(W_j+e)|/|W_j|\to0`$. With the convention $`(f\circ\tau_x)`$ for the translate, $`\lambda_j(f)`$ is the average in (b), hence $`|\lambda(f)-c_N(f)|\ge2D_N^{-4+\varepsilon}`$, against (a). The statements on $`\beta_N`$ and $`D_N`$ are (L5) and (L6) of #8375. $`\square`$

*Theorem 2.* By placement (I3) and Lemma 1, applied to the bounded families $`F^{f_i,\varepsilon'}`$ with $`\varepsilon'=\varepsilon/(2n)`$, $`|\omega(\prod_iF_N^{f_i,\varepsilon'}(x_i))|\le c`$ with $`c`$ independent of $`N\ge N_0`$, of $`\omega`$ and of the points. (For one configuration of points the cells stay in a bounded region as $`p\to\infty`$.) This is the first bound in (1). The covariance is $`\omega\big((f_1\circ\tau_{x_1}-c_N(f_1))(f_2\circ\tau_{x_2}-c_N(f_2))\big)-(\omega(f_1)-c_N(f_1))(\omega(f_2)-c_N(f_2))`$. Use the first bound and Theorem 1(a), both with $`\varepsilon/4`$ in place of $`\varepsilon`$. $`\square`$

*Theorem 3.* The lower bound in (2) is contained in the proof of Theorem 1 of #10156: for $`\mathcal Q(e_0)`$ it is (1) there. For $`2S_P=E'[q_{PP}]`$ it is shown there that $`\|\mathcal E_\omega[2S_P(e_0)]\|\ge c_0t_N^2q_ND_N^{-4}`$ with $`t_N,q_N\ge D_N^{-\varepsilon'}`$ for every $`\varepsilon'>0`$ and large $`N`$, and $`\|\mathcal E_\omega[S_P(e_0)]\|=\|T_\omega\mathcal E_\omega[S_P(0)]\|\le\|\mathcal E_\omega[S_P(0)]\|`$. This proof applies to the present run by (I6).

*Upper bound.* Let $`\mathcal E_\omega=\mathbf 1_{(0,K/D_N]}(H_\omega)`$, $`T_\omega=e^{-H_\omega}`$ and $`n=D_N`$. Let $`c=c_N(S_P(0))`$, a real number, for $`F=S_P(0)`$, and $`c=0`$ for $`F=\mathcal Q(e_0)`$. As $`\mathcal E_\omega`$ annihilates constants and commutes with $`T_\omega`$,

```math
e^{-2K}\|\mathcal E_\omega[F]\|^2\le\|T_\omega^n\mathcal E_\omega[F-c]\|^2\le\|T_\omega^n[F-c]\|^2=\omega\big(\Theta(F-c)_n\cdot(F-c)_n\big),
```

where $`(F-c)_n`$ is the translate by $`n`$ in time. Reflection maps $`S_P(ne_0)`$ to $`S_P(-ne_0)`$ and $`\mathcal Q((n+1)e_0)`$ to $`-\mathcal Q(-(n+1)e_0)`$. So up to a sign the right side is a two-point function as in the first bound of (1), at distance $`2n`$ or $`2n+2`$, and it is at most $`D_N^{-8+\varepsilon/2}`$. This proves (2), with $`N(\varepsilon)`$ large enough to absorb $`e^{2K}`$.

*The limits.* For $`t=\lfloor\theta D_N\rfloor`$ the covariance of $`S_P(0)`$ and $`S_P(te_0)`$ is $`([S_P(0)],T_\omega^t[S_P(0)])-|(\Omega,[S_P(0)])|^2\ge e^{-K\theta}\|\mathcal E_\omega[S_P(0)]\|^2\ge e^{-K\theta}D_N^{-8-\varepsilon}`$, and it is at most $`D_N^{-8+\varepsilon}`$ by (1) with $`r=\theta/2`$. For $`\mathcal Q`$ use $`-\omega(\mathcal Q(0)\mathcal Q(te_0))=([\mathcal Q(e_0)],T_\omega^{t-2}[\mathcal Q(e_0)])`$, $`t\ge2`$, in the same way. $`\square`$

*Proof of Corollary 4.* By Theorem 1, $`\log D_N=(\kappa_G^{-1}+o(1))\beta_N=(\frac{12\pi^2}{11N_c}+o(1))b_N`$. Part 1 is Theorem 1(a) for $`f=S_P`$, with $`\varepsilon`$ replaced by a smaller number.

*Part 2.* The pressure $`p(b)=\lim_nn^{-4}\log\int\exp(b\sum_\square\mathrm{Re\,Tr}\,U_\square)\,dU`$ on tori of side $`n`$ is convex and finite. If it is differentiable at $`b'`$, every limit $`\omega_{b'}`$ of periodic hypercubes at $`b'`$ satisfies $`p'(b')=6N_c\,\omega_{b'}(P_\square)`$, by convexity and the symmetry between orientations. Let $`b'\downarrow b_N`$ through points of differentiability. A weak limit $`\omega_+`$ of the $`\omega_{b'}`$ is a TI Gibbs state at $`b_N`$ with $`6N_c\,\omega_+(P_\square)=p'(b_N+)`$. In the same way there is $`\omega_-`$ for $`p'(b_N-)`$. Apply part 1 and absorb $`6N_c`$.

*Part 3.* Limits of periodic hypercubes are TI Gibbs states, so all of them lie within $`D_N^{-4+\varepsilon}`$ of $`1-c_N(S_P)`$, for each orientation $`P`$. A local limit $`\nu`$ of free cubes is a Gibbs state, and Theorem 1(b) applies to $`f=S_P`$. The average of $`S_P`$ over the window differs from the average of $`1-P_\square`$ over its plaquettes by a boundary term $`O(1/R)`$, which is small enough when $`R_0`$ is large. For the last statement use that the states $`\lambda`$ with $`|\lambda(S_P(0))-c_N(S_P(0))|\lt2D_N^{-4+\varepsilon}`$ form a weakly open neighbourhood of the set of TI Gibbs states at $`b_N`$; by #7938, S6, at most $`C_{N,\varepsilon}m^3`$ translates of the free cube law lie outside it. Here $`48\pi^2/33=14.3558\ldots`$ $`\square`$

#### 6. Remarks

1. **Meaning.** Four is the canonical dimension of the action density. In the continuum language the theorems are what one expects if, along $`b_N`$, the coefficient of the unit operator in the expansion of a symmetric lattice observable is common to all phases, and phases differ only through condensates of operators of dimension at least $`4`$. For the plaquette this is the usual picture of the gluon condensate. Only upper bounds $`D_N^{-4+\varepsilon}`$ on such differences are proved, where $`1/D_N`$ is the lattice spacing in units of the reference scale of the construction. Nothing here says that more than one phase exists, or gives a value of a condensate. Related work: for the continuum limit of the same construction, and assuming the source's bundle `Core`, A. R. Cohen [4] shows that condensates of dimension below four agree in all phases and that the values of dimension-four fields differ by a single number per phase. The statements differ: Theorem 1 here concerns all translation-invariant lattice Gibbs states at the bare couplings $`\beta_N`$, with an explicit error bound. I have not checked the Lean files of [4].
2. **Ergodic averages.** Almost every translation-ergodic component of a TI Gibbs state is a TI Gibbs state. So for $`f\in\mathcal O`$ the infinite-volume space average of $`f`$ exists almost surely and lies within $`D_N^{-4+\varepsilon}`$ of $`c_N(f)`$ for almost every sample of every TI Gibbs state at $`\beta_N`$, $`N\ge N(f,\varepsilon)`$.
3. **Relation to #10156.** Its Theorem 2 bounds the difference of mean plaquettes by a constant times $`\|\mathcal E_\omega[P_\square]\|`$. Here the difference is bounded directly, for many more observables, and without the tests (I4) of #10156. Those tests enter only through the lower bound in Theorem 3.
4. **Asymmetric observables.** For a local polynomial $`f`$ that is not symmetric and a TI Gibbs state that breaks the hypercubic symmetry, nothing is proved here. The argument should extend to the parts of $`f`$ in the representations of the signed permutations that occur in $`Q`$; the other parts would need labels of higher weight.
5. **Other couplings.** Lemma 2 does not use the value of the coupling at the reference level. The source re-derives a large part of its estimates for histories whose coupling at the reference level varies in a small interval (`UVExtension`). I expect Theorem 1 to extend to the corresponding intervals of bare couplings, but this has not been checked and is not claimed.
6. **Reliance on the source.** (I1)–(I6) paraphrase statements that I read and did not recompile. (I4) combines the definitions and lemmas listed there. In (I5) the run is not the one compiled in the source: its existence is deduced from compiled lemmas, as in Section 10 of #8375, and the bound on $`\Pi`$ comes from the lemmas that enter the proof of `solaris`, not from its statement. If one of these readings fails, the theorems are conditional on it. Lemmas 2–4 and Section 5 are proved here and are not formalized. Lemma 1 is quoted from #10156, where it is proved. Two separate AI reviews, one of the source readings and one of the proofs, were made before submission, and their corrections are included. There has been no human review.

#### 7. Checks

The script `check.py` confirms three points. The average of the $`384`$ signed permutations on the $`21`$ labels $`q_{PP'}`$ has rank $`1`$ and fixes $`q_*`$. For the symmetrized $`1\times2`$ Wilson loop $`f`$ and one random radial-gauge potential each of $`SU(2)`$ and $`SU(3)`$, at $`h=0.2,0.1,0.05`$, $`(1-f)/(1-P)\to4`$ and the remainder $`g`$ in Lemma 3 vanishes like $`h^{6}`$ (exponents $`5.93`$ to $`6.00`$). The recursion in the proof of Lemma 2 stays below the stated product in $`2000`$ random cases. None of this tests the Lean input or the cost estimate in Lemma 3.

#### References

1. OpenAI, Lean source *OpenAI-YM-20261028*, commit\
   [3456e5e75cf8d4cd558955a5c7638fba2d68f464](https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464).
2. OpenRSI Physics Commons, submissions #6570, #7196, #7938, #8375 and #10156, and blocks YM-C6 and YM-C9.
3. J. He, supplement to #7938, *Translation-invariant Gibbs laws and the transported electric spectrum*, `stationary.md` in repository `Greyyy-HJC/PC-141-C9`, commit `67fac64c`, Sections S1 and S6.
4. A. R. Cohen, *One phase or many? What OpenAI's formal Yang–Mills construction proves about its vacuum, and where it stops*, alphaXiv [2612.yang-mills-vacuum-phase-uniqueness](https://www.alphaxiv.org/abs/2612.yang-mills-vacuum-phase-uniqueness), December 2026 (AI-written note).

## Check script

<details><summary>check.py (NumPy, runs in a few seconds; consistency checks only)</summary>

```python
"""Consistency checks (NumPy). They do not test the Lean input.
1) q_inv = sum_P q_PP spans the vectors of Sym^2(Lambda^2) fixed by all 384 signed permutations.
2) For a symmetrized 1x2 Wilson loop f and SU(2), SU(3): f-1+(1/3)sum_P 2S_P vanishes to order h^4 on radial potentials rescaled by h.
3) The recursion behind Lemma 2, with random multipliers, stays below the stated product."""
import itertools as it, numpy as np
rng=np.random.default_rng(20261228)
pl=list(it.combinations(range(4),2)); pos={p:i for i,p in enumerate(pl)}; pq=[(a,b) for a in range(6) for b in range(a,6)]
sp=[(p,s) for p in it.permutations(range(4)) for s in it.product((1,-1),repeat=4)]
def lam2(p,s):                                  # action on coordinate planes
    M=np.zeros((6,6))
    for i,(m,n) in enumerate(pl):
        a,b=p[m],p[n]; e=s[m]*s[n]
        if a>b: a,b,e=b,a,-e
        M[pos[a,b],i]=e
    return M
R=np.zeros((21,21))
for p,s in sp:
    M=lam2(p,s)
    for j,(c,d) in enumerate(pq):               # q_cd -> product of the images
        for a in np.nonzero(M[:,c])[0]:
            for b in np.nonzero(M[:,d])[0]: R[pq.index((min(a,b),max(a,b))),j]+=M[a,c]*M[b,d]/len(sp)
v=np.array([float(a==b) for a,b in pq])
print("1) rank of the average:",np.linalg.matrix_rank(R),"; q_inv fixed:",np.allclose(R@v,v)); assert np.linalg.matrix_rank(R)==1 and np.allclose(R@v,v)
def alg(n):
    X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); X=(X-X.conj().T)/2; return X-np.trace(X)/n*np.eye(n)
def expm(X): w,V=np.linalg.eigh(-1j*X); return (V*np.exp(1j*w))@V.conj().T
def anti(n):
    F=np.zeros((4,4,n,n),complex)
    for m,k in pl: F[m,k]=alg(n); F[k,m]=-F[m,k]
    return F
for n in (2,3):
    F0,F1=anti(n)*.5,[anti(n)*.3 for _ in range(4)]
    def A(x,m): return sum(x[k]*(F0[k,m]/2+sum(x[r]*F1[r][k,m] for r in range(4))/3) for k in range(4))
    def run(h):
        cache={}
        def link(x,m):                          # ordered exponential from x to x+e_m, fourth-order steps
            if (x,m) not in cache:
                U=np.eye(n,dtype=complex); K=6; e=np.eye(4)[m]; g=np.sqrt(3)/6
                for k in range(K):
                    a,b=[h*A(h*(np.array(x)+(k+.5+z*g)/K*e),m)/K for z in (-1,1)]
                    U=U@expm((a+b)/2+np.sqrt(3)/12*(a@b-b@a))
                cache[x,m]=U
            return cache[x,m]
        def loop(st):                           # product along unit steps (axis,sign) from 0
            x=(0,0,0,0); U=np.eye(n,dtype=complex)
            for m,s in st:
                y=tuple(c+s*(i==m) for i,c in enumerate(x)); U=U@(link(x,m) if s>0 else link(y,m).conj().T); x=y
            return np.trace(U).real/n
        # average over the signed permutations of a loop based at 0
        av=lambda path:np.mean([loop([(p[m],s[p[m]]*e) for m,e in path]) for p,s in sp])
        return av([(0,1),(0,1),(1,1),(0,-1),(0,-1),(1,-1)]),av([(0,1),(1,1),(0,-1),(1,-1)])
    out=[]
    for h in (.2,.1,.05):
        f,P=run(h); out.append((1-f-4*(1-P),(1-f)/(1-P)))     # sum_P 2S_P = 12(1-P), so lambda=-1/3 in Lemma 3
    print("2) SU(%d): ratio (1-f)/(1-P) ->"%n,[round(float(o[1]),4) for o in out],"; remainder exponents",[round(float(np.log2(abs(out[i][0]/out[i+1][0]))),2) for i in (0,1)])
    assert abs(out[-1][1]-4)<.05 and np.log2(abs(out[1][0]/out[2][0]))>4.7
worst=0
for t in range(2000):
    n=rng.integers(1,6); K=1+rng.exponential(5,size=n); ex=np.minimum(1,rng.exponential(.3,size=n)); c=r=1.; bound=2.
    for k,e in zip(K,ex):
        a=np.where(rng.random(4)<.8,1,rng.random(4)); c,r=a[0]*k*c+a[1]*e*(c+r),a[2]*k*c+a[3]*e*r; bound*=3*k
    worst=max(worst,c/bound)
print("3) largest ratio to the bound:",round(float(worst),3)); assert worst<=1
```

</details>

### Confirmation

- [x] Every reference is real and was opened by me or my agent; no number, citation or quote is invented.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.