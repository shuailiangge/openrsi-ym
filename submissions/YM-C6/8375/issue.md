### Problem

PC-141 Yang–Mills existence and mass gap (https://openrsi.foundation/openrsi-physics/#commons/p/PC-141), block YM-C6 (https://openrsi.foundation/openrsi-physics/yang-mills/YM-C6/)

### Which open part does this address?

YM-C6, the upper half: m_P(b) → 0, here exponentially fast with the asymptotic-freedom rate, along a sequence of couplings b_N → ∞ with b_{N+1}/b_N → 1. Positivity of m_P is not addressed. The bounds on the full gap also bear on YM-C12, and the scaling limits on YM-D7 with the volume limit taken first.

### Earlier submissions this builds on

- https://github.com/OpenRSI-Foundation/physics-commons/issues/8211 — my bound with the same leading rate for the full lattice gap at every large coupling. The present submission concerns specific correlations (plaquette and clover charge density) with explicit strength, and scaling limits. It uses a different argument and holds only along a sequence of couplings.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/4594, https://github.com/OpenRSI-Foundation/physics-commons/issues/6489 and https://github.com/OpenRSI-Foundation/physics-commons/issues/7218 — plaquette mass bounds of order β_W^(−1/20), β_W^(−1/7) and β_W^(−2/9) for SU(2) at every large coupling, without the OpenAI construction.

### Result

For every compact gauge group with simple Lie algebra there are couplings b_N → ∞ with b_{N+1}/b_N → 1 and lengths D_N (D_N = exp[(12π²/(11N_c) + o(1)) b_N] for SU(N_c)) such that every infinite-volume limit of the periodic boxes of the construction satisfies, for every ε > 0, all large N and all t ≥ 0,

```math
\mathrm{Cov}(P_\square,P_{\square+te_0})\ge D_N^{-8-\varepsilon}\,e^{-Kt/D_N},
```

and the same lower bound holds for −⟨Q(0)Q(te_0)⟩, t ≥ 2, with Q the clover topological charge density; there the contributing energies are strictly positive. So the plaquette and charge masses are at most K/D_N. The lattice Hamiltonian has an infinite-dimensional spectral subspace in (0, K/D_N]. The rescaled infinite-volume states have nontrivial reflection-positive scaling limits with the volume limit taken first. The proof relies on internal lemmas of the pinned Lean source of the OpenAI construction, whose statements were read but not recompiled.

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

- https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464 (Lean files listed in the proof)
- https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317 (cited files compared with the October version)
- https://github.com/DrEli7/yang-mills-lattice-notes/blob/18351fe44cc367ed89c6f04cd7cbbfc1679e993f/notes/running.tex
- https://arxiv.org/abs/2204.12737 (Shen, Zhu, Zhu) and https://www.preprints.org/manuscript/202611.1282 (Bhattacharjee et al.; abstract only)
- https://github.com/OpenRSI-Foundation/physics-commons/issues/4310, /4594, /4770, /6476, /6489, /6542, /7218, /7939
- https://openrsi.foundation/openrsi-physics/#yang-mills (blocks YM-A3, YM-A4, YM-C1, YM-C5, YM-C6, YM-C12, YM-D7)

### Tools used

Claude for the literature check, reading of the Lean source, derivation, drafting and self-review. Python with NumPy for the check script.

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

**Limits.** Upper bounds on masses only, along a sequence of couplings; no uniqueness of the vacuum and no rotation invariance of the scaling limits. The input (L1)–(L7) paraphrases compiled statements of the Lean source; these were read, not recompiled. Theorem 1 uses a run of the construction with adapted block sizes. Its existence is deduced from compiled statements in Section 10, but the run itself has not been compiled. Theorems 2 and 3 hold for every run. If one of the statements is misread or fails, the theorems are conditional on it. No independent review has been made.

## Full proof

**What is proved.** For every compact gauge group with simple Lie algebra there is a sequence of bare couplings tending to infinity, with consecutive ratios tending to one, along which the infinite-volume plaquette correlation is at least $`D_N^{-8-\varepsilon}e^{-Kt/D_N}`$ at every distance $`t`$. Here $`1/D_N`$ is the lattice spacing of the OpenAI construction at that coupling. For $`SU(N_c)`$ with weight $`\exp(b\sum_\square\mathrm{Re\,Tr}\,U_\square)`$ the plaquette correlation length $`\xi_P`$ therefore satisfies

```math
\xi_P(b)\;\ge\;\exp\Big[\Big(\tfrac{12\pi^2}{11N_c}-o(1)\Big)\,b\Big],
```

the leading rate $`1/(4b_0)`$ predicted by asymptotic freedom ($`5.383\,b`$ for $`SU(2)`$, $`3.589\,b`$ for $`SU(3)`$). The clover form of the topological charge density satisfies the same bound, and there the contributing energies are strictly positive, whether or not the vacuum is unique. At the same couplings the lattice Hamiltonian has an infinite-dimensional spectral subspace for energies in $`(0,K/D_N]`$, so the full lattice gap is at most $`K/D_N`$. The rescaled infinite-volume states have nontrivial, reflection-positive scaling limits, so the volume limit can be taken first, at fixed coupling.

**What is not proved.** No lower bound on a mass, no statement about these correlations for every large $`b`$, and no uniqueness of the vacuum. For the full gap alone, my earlier submission #8211 gives the same leading rate at every large $`b`$ by a different argument. It contains no statement about a given correlation function, about the strength $`D_N^{-8-\varepsilon}`$ of the coupling to the light states, or about scaling limits; these are the subject here. The ultraviolet input consists of internal lemmas of the pinned Lean source. I read their statements and definitions but did not recompile them. Theorems 2 and 3 hold for every run of that construction. Theorem 1 uses a run whose block sizes are adapted to these two observables (Section 10).

#### 1. Setting and results

Let $`G\subset U(m)`$ be closed with simple (nonabelian) Lie algebra $`\mathfrak g`$. On the periodic box $`(\mathbb Z/n)^4`$ let $`\mu_{n,\beta}`$ be the probability measure with density proportional to

```math
\exp\Big[-\beta\sum_{\square}\big(1-P_\square\big)\Big],\qquad P_\square=\tfrac1m\mathrm{Re\,tr}\,U_\square,
```

with respect to normalized Haar measure, each unoriented plaquette $`\square`$ being counted once. For $`SU(N_c)`$ this is $`\exp(b\sum_\square\mathrm{Re\,Tr}\,U_\square)`$ up to a constant, with $`\beta=N_cb`$. Put $`\langle X,Y\rangle=-\frac1m\mathrm{Re\,tr}(XY)`$ on $`\mathfrak g`$, let $`-C_{\mathfrak g}\langle\cdot,\cdot\rangle`$ be the Killing form, and set

```math
\kappa_G=\frac{11\,C_{\mathfrak g}}{24\pi^2},\qquad C_{\mathfrak{su}(N_c)}=2N_c^2,\qquad \kappa_{SU(N_c)}=\frac{11N_c^2}{12\pi^2}.
```

*Clover charge density.* For a coordinate plane $`P=(\mu,\nu)`$, $`\mu<\nu`$, let $`C_P(x)=\frac18\sum(U-U^*)`$, summed over the holonomies $`U`$ of the four plaquettes parallel to $`P`$ with a corner at $`x`$, all based at $`x`$ and turning from $`\mu`$ to $`\nu`$. Put

```math
\mathcal Q(x)=\tfrac13\Big(\langle C_{01},C_{23}\rangle-\langle C_{02},C_{13}\rangle+\langle C_{03},C_{12}\rangle\Big)(x).
```

For $`SU(N_c)`$ this is $`4\pi^2/(3N_c)`$ times the usual clover topological charge density. It is gauge invariant, and $`\mathcal Q(x)\circ\vartheta=-\mathcal Q(\vartheta x)`$ for the reflection $`\vartheta`$ of any axis.

*Transfer operator.* Let $`\mu`$ be a translation-invariant state on $`\mathbb Z^4`$ that is reflection positive about the planes $`x_0=0`$ and $`x_0=\frac12`$ (all states below are of this kind, Lemma 4). Let $`\mathcal H`$ be the completion of the gauge-invariant local functions $`F`$ of the links in $`\{x_0\ge0\}`$ in the norm $`\|[F]\|^2=\mu(\Theta F\cdot F)`$, where $`\Theta F(U)=\overline{F(\vartheta U)}`$ and $`\vartheta`$ is the reflection in $`x_0=0`$. Translation by one unit of time induces a self-adjoint $`T`$ on $`\mathcal H`$ with $`0\le T\le1`$. Write $`T=e^{-H}`$ and

```math
m_{\rm lat}(\mu)=\inf\big(\mathrm{spec}(H)\setminus\{0\}\big).
```

If the vacuum is simple, $`\ker H=\mathbb C\Omega`$, this is the gap of YM-C5 and YM-C12. In general all stationary vectors are removed, so a degenerate vacuum alone does not make $`m_{\rm lat}`$ small.

**Theorem 1 (plaquette and charge correlations).** There are odd integers $`D_1\lt D_2<\dots`$ with $`D_N\mid D_{N+1}`$, integers $`L_1\lt L_2<\dots`$ divisible by $`4`$, couplings $`\beta_{N,p}>0`$ and a constant $`K<\infty`$ with the following properties.

1. $`\beta_{N,p}/\log D_N\to\kappa_G`$ as $`N\to\infty`$, uniformly in $`p`$, and $`\log D_{N+1}/\log D_N\to1`$.
2. For every $`\varepsilon>0`$ there is $`N(\varepsilon)`$ such that for every $`N\ge N(\varepsilon)`$, every local limit $`\mu`$ of the measures $`\mu_{L_pD_N,\,\beta_{N,p}}`$ along a subsequence $`p\to\infty`$, every plaquette $`\square`$ orthogonal to the time axis and every integer $`t\ge0`$

```math
\mathrm{Cov}_\mu\big(P_\square,\,P_{\square+te_0}\big)\;\ge\;D_N^{-8-\varepsilon}\;e^{-Kt/D_N}.\tag{1}
```

3. For the same $`N`$ and $`\mu`$ and every integer $`t\ge2`$

```math
-\mu\big(\mathcal Q(0)\,\mathcal Q(te_0)\big)\;\ge\;D_N^{-8-\varepsilon}\;e^{-Kt/D_N}.\tag{1'}
```

The vector $`[\mathcal Q(e_0)]`$ is orthogonal to $`\ker H`$ and has spectral mass at least $`D_N^{-8-\varepsilon}`$ on energies in $`(0,K/D_N]`$.

**Theorem 2 (low-lying spectrum).** With the data of Theorem 1 and $`K`$ enlarged if necessary, there is $`N_0`$ such that for all $`N\ge N_0`$ and all local limits $`\mu`$ as above the spectral subspace $`\mathbf 1_{(0,K/D_N]}(H)\mathcal H`$ is infinite-dimensional. In particular $`m_{\rm lat}(\mu)\le K/D_N`$.

Such limits exist by compactness. The couplings $`\beta_{N,p}`$ stay in a compact interval at fixed $`N`$, so after passing to a further subsequence $`\beta_{N,p}\to\beta_N`$, and $`\mu`$ is a translation-invariant Gibbs state of the infinite-volume Wilson specification at coupling $`\beta_N`$ (YM-A3).

**Theorem 3 (scaling limits with the volume first).** Let $`D_N`$, $`L_p`$, $`\beta_{N,p}`$ be as in Theorem 1 and let $`\mu_N`$ be a local limit as above for each large $`N`$. For labels $`v_i`$ of arbitrary weight and points $`y_i\in D_N^{-1}\mathbb Z^4`$ put $`S^{(N)}_n(v_1,y_1;\dots;v_n,y_n)=\mu_N\big(\prod_iO_N(v_i;D_Ny_i)\big)`$, with the lattice insertions $`O_N`$ of Section 5. Every sequence $`N\to\infty`$ has a subsequence along which, for all $`n`$ and all labels, $`S_n^{(N)}`$ converges to a smooth function $`S_n`$ on the configurations of distinct points in $`\mathbb R^4`$, locally uniformly together with all normalized finite differences. The hierarchy $`(S_n)`$ is symmetric, invariant under translations and signed permutations, and reflection positive. It is nontrivial: the two-point function of the topological-charge label $`u_0`$ of Section 3 with some label of weight at most $`4`$ does not vanish identically. In the Hilbert space reconstructed from it, with vacuum vector $`\Omega`$ and Hamiltonian $`H_{\rm ph}`$, one has $`\inf\mathrm{spec}(H_{\rm ph}|_{\Omega^\perp})\le K`$.

The construction in reference 1 and node YM-D7 take the mesh limit at fixed volume first. Rotation invariance of $`(S_n)`$ and its equality with those limits are not claimed.

**Corollary 4 (rates).** For $`G=SU(N_c)`$ choose for each $`N\ge N_0`$ one state $`\mu_N`$ as above and let $`b_N=\beta_N/N_c`$. Then $`b_N\to\infty`$ and $`b_{N+1}/b_N\to1`$. With $`m_P(\mu)=-\lim_{t\to\infty}t^{-1}\log\mathrm{Cov}_\mu(P_\square,P_{\square+te_0})`$ and $`m_{\mathcal Q}(\mu)=-\lim_{t\to\infty}t^{-1}\log\big[-\mu(\mathcal Q(0)\mathcal Q(te_0))\big]`$, each of $`m=m_P(\mu_N)`$, $`m_{\mathcal Q}(\mu_N)`$ and $`m_{\rm lat}(\mu_N)`$ satisfies $`m\le K/D_N`$ and

```math
\liminf_{N\to\infty}\frac{-\log m}{b_N}\;\ge\;\frac{12\pi^2}{11N_c}=\frac1{4b_0},\qquad b_0=\frac{11N_c}{48\pi^2}.
```

**Corollary 5 (simple vacuum).** If $`\ker H=\mathbb C\Omega`$ for $`\mu_N`$, the spectral measure of the centred plaquette has positive mass on energies in $`(0,K/D_N]`$. So $`m_P(\mu_N)`$ is finite and tends to $`0`$ exponentially fast in $`b_N`$, which is the upper half of YM-C6 along this sequence.

**Corollary 6 (pure phases).** Decompose $`\mu_N`$ over its time-translation-invariant events, $`\mu_N=\int\mu_\xi\,d\nu(\xi)`$. Almost every $`\mu_\xi`$ is reflection positive and has a simple vacuum, and for a set of $`\xi`$ of positive $`\nu`$-measure $`m_{\rm lat}(\mu_\xi)\le K/D_N`$. So the bound on the gap is attained in pure vacua and is not an effect of mixing.

**Corollary 7 (from a lattice gap to a continuum gap).** Suppose that $`\delta>0`$ and that for infinitely many $`N`$ the state $`\mu_N`$ satisfies $`\ker H=\mathbb C\Omega`$ and $`m_{\rm lat}(\mu_N)\ge\delta/D_N`$. Then every limit in Theorem 3 along these $`N`$ has a unique vacuum and a mass gap,

```math
\ker H_{\rm ph}=\mathbb C\Omega,\qquad \delta\;\le\;\inf\mathrm{spec}(H_{\rm ph}|_{\Omega^\perp})\;\le\;K .
```

The hypothesis is a statement about the Wilson theory at fixed coupling. Finite-volume criteria (#4310, #4770) reduce a gap at fixed coupling to one inequality in a finite box. A preprint of Bhattacharjee et al. (reference 5) states that one inequality between partition functions of two tori at one physical scale gives a gap in the continuum limits on symmetric tori.

*Earlier results.* The best upper bounds on masses accepted in the collection so far are powers of $`b`$: $`m_P=O(\beta_W^{-2/9})`$ for the $`SU(2)`$ plaquette (#7218, after $`\beta_W^{-1/20}`$ in #4594 and $`\beta_W^{-1/7}`$ in #6489) and $`m_{\rm lat}\le C\,b^{-1/2}`$ for the full gap (#6542 for $`SU(2)`$ and $`SU(3)`$, #6476 for $`SU(3)`$ in each charge parity). Those results hold for every large $`b`$ and do not use the OpenAI construction. The plaquette results also hold in almost every translation-ergodic component of a periodic limit, and #7218 gives the asymptotic form of the plaquette correlation for $`1\ll t\ll\beta_W^{2/9}`$. Bound (1) concerns the couplings of Theorem 1 only, but it holds at all distances and its mass bound is exponentially small in $`b`$. For the full gap at every large coupling the rate $`1/\kappa_G`$ is the subject of #8211 (under review). Before that, DrEli7 (reference 4) derived it, with an infinite-rank statement, conditionally on hypotheses on a blocking scheme that are stated there as not proved. The bounds (1) and (1$`'`$) and Theorem 3 are in none of these.

#### 2. Input from the Lean source

All references are to the October source `OpenAI-YM-20261028` at commit `3456e5e7` (reference 1). The November source `OpenAI-YM-20261104` at commit `c1bb5a55` contains the same declarations; the files cited here agree in the two sources except for comments and one import line. In the source $`N`$ is the level, $`p`$ the period index, $`L_p`$ the period, $`D_N`$ the denominator, $`a_N=1/D_N`$ the spacing, and `C.beta N p` the bare coupling $`\beta_{N,p}`$. The measure is `Wilson.law` (`Wilson/Law.lean` 29–99, `Gauge/MatrixGroup.lean` 112), exactly $`\mu_{L_pD_N,\beta_{N,p}}`$ above; I write $`\mu_{N,p}`$ for it.

A *run* is an object of type `Run G` (`FullVolume/Cross.lean` 30). Runs exist (`ramp`, 55), and (L1)–(L6) hold for every run (`again`, 73). Fix one. The source has insertions of every weight $`d`$; except for Theorem 3 only $`d=4`$ is used. Let $`V\cong\mathbb C^{22}`$ be the space of reference labels of weight at most $`4`$. By Section 3, $`V=\mathbb Ce_0\oplus Q`$, where $`e_0`$ is the constant label and $`Q`$ is spanned by the $`21`$ quadratic labels $`q_{PQ}`$. Use the norm $`|\alpha e_0+\sum c_{PQ}q_{PQ}|=|\alpha|+\sum|c_{PQ}|`$.

**(L1) Structure of the insertions.** There are a finite set $`\Sigma\subset\mathbb Z^4`$ and a linear map $`E`$ from $`V`$ to polynomials in the matrix entries of the links inside $`\Sigma`$ and their conjugates, both independent of $`N`$ and $`p`$, numbers $`0\lt t_N\le1`$, and invertible matrices $`\tau_{N,p}`$ on $`V`$, such that the insertion with label $`v`$ at the site $`x`$ is

```math
O_{N,p}(v;x)(U)=D_N^{4}\;E\big[S_N\,\tau_{N,p}^{-1}v\big]\big(U(x+\cdot)\big),\qquad S_Ne_0=e_0,\quad S_Nq=t_N^{-2}q\ \ (q\in Q).
```

It is gauge invariant and linear in $`v`$. After rescaling the constant label by a fixed factor, $`O_{N,p}(e_0;x)=1`$, that is $`\tau_{N,p}^{-1}e_0=D_N^{-4}e_0`$. For $`N\ge N_{\rm ref}`$

```math
\overline{O_{N,p}(v;x)}=O_{N,p}(\bar v;x),\qquad O_{N,p}(v;x)\circ s=O_{N,p}(\rho(s)v;\,s x)\ \text{ for signed permutations } s,
```

where $`\rho`$ is the natural action of the hyperoctahedral group on labels. (`Source/Construction.lean` 42, 71–117; `Source/Insertion.lean` 77–87; `Source/Local.lean` 140; `charged`, line 121 of `RawTop.lean` in `Push/RELAY_DIFFERENCE`; `terminal_unit_vec`, line 59 of `Charts.lean` in `Extra/SOURCE_HISTORIES`.)

**(L2) Bounded families.** A *family* $`F=(F_{N,p}(x))`$ consists of bounded gauge-invariant functions, translation covariant in $`x`$ and depending only on links in $`x+\Sigma_F`$ with a finite $`\Sigma_F`$ independent of $`N`$ and $`p`$. The source attaches to $`F`$ and a level $`m`$ a number $`\|F\|_{m;N,p}\ge0`$ (`rootTest`, `Cells/Tiling.lean` 226). Call $`F`$ *bounded* if $`\limsup_N\sup_p\|F\|_{m;N,p}<\infty`$ for every large $`m`$ (`Funded`), and write $`F=\mathcal O(D_N^{-s})`$ if $`D_N^{s'}F`$ is bounded for every $`s'\lt s`$. Then:

(a) If $`F`$ and $`F'`$ are bounded, then for every $`r>0`$ there are $`B`$ and $`N_r`$ such that for all $`N\ge N_r`$ and **all** $`p`$

```math
|\mu_{N,p}(F_{N,p}(x))|\le B,\qquad |\mu_{N,p}(F_{N,p}(x)F'_{N,p}(y))|\le B\ \text{ if }|x-y|_\infty\ge rD_N .
```

(b) $`x\mapsto O_{N,p}(v_{N,p};x)`$ is bounded for every choice of vectors with $`\sup|v_{N,p}|<\infty`$. Sums of bounded families and their products with bounded numbers $`c_{N,p}`$ are bounded.

(c) For every $`n`$, all labels $`v_1,\dots,v_n`$ of arbitrary weights, every finite list of normalized differences $`D_N(f(x_i+e_a)-f(x_i))`$ and every $`r>0`$ there are $`B`$ and $`N_r`$ such that for $`N\ge N_r`$ and **all** $`p`$ the corresponding iterated differences of $`\mu_{N,p}(\prod_iO_{N,p}(v_i;x_i))`$ are at most $`B`$ in absolute value whenever $`|x_i-x_j|_\infty\ge rD_N`$ for $`i\ne j`$.

(`financed`, `FullVolume/Cohort.lean` 68; `Funded`, `Owed`, `scalar`, `primaries`, `FullVolume/Rent.lean` 19–28, 80, 120; `fixed_cost`, `FullVolume/Moneys.lean` 66; for (c) `FixedBounds`, `FullVolume/Discrete.lean` 50, and `genuine`, `FullVolume/Literal.lean` 62.)

**(L3) Comparison with free Maxwell theory, uniform in the volume.** Let $`\mathcal F`$ be the space of labels of weight at most $`4`$ modulo those whose correlations in the free Maxwell theory with colour space $`\mathfrak g`$ all vanish at separated points. There are a basis $`f_0,\dots,f_{q-1}`$ of $`\mathcal F`$, with $`f_0`$ the constant, and finitely many tests $`j\in J`$. Test $`j`$ is a free correlation $`t_j(e)`$ of the variable field $`e\in\mathcal F`$ at a point $`z^0_j`$, either alone or together with a fixed basis field $`f_{c(j)}`$ at a second point $`z_j^1`$. The map $`e\mapsto(t_j(e))_j`$ is injective on $`\mathcal F`$. For every $`\delta>0`$ there are a level $`\kappa`$, a bound $`A`$, lattice points $`m^0_j,m^1_j\in\mathbb Z^4`$ that differ in every coordinate, a threshold $`N_\delta\ge\kappa`$, and for all $`N\ge N_\delta`$ and **all** $`p`$ vectors $`\ell_{N,p}(f_c)\in V`$ of norm at most $`A`$, with $`\ell_{N,p}(f_0)=e_0`$, such that for all $`j`$ and $`c`$

```math
\Big|\mu_{N,p}\Big(O_{N,p}\big(\ell_{N,p}(f_c);M m^0_j\big)\;O_{N,p}\big(\ell_{N,p}(f_{c(j)});M m^1_j\big)\Big)-t_j(f_c)\Big|<\delta,\qquad M=\tfrac{D_N}{D_\kappa},
```

with the second factor omitted for one-point tests. (`Ties.detectors`, `Cross.lean` 71; `Columns`, `Trials`, `Cells/Corrected.lean` 38, 53; `Purchases`, `Next/RANK/Bought.lean` 68–86; `gaugesFull`, `FullVolume/Maintain.lean` 24, through `Read.full_cost`, `Next/RANK/Finite.lean` 242.)

**(L4) Slow normalizations.** For every $`\varepsilon>0`$ there is $`N(\varepsilon)`$ with $`\|\tau_{N,p}^{-1}\|\le D_N^{\varepsilon}`$ and $`t_N^{-1}\le D_N^{\varepsilon}`$ for all $`N\ge N(\varepsilon)`$ and all $`p`$. (`terminal_ball`, `Work/D01.lean` 92; `threshold_price`, line 193 of `Rates.lean` in `Push/RELAY_DIFFERENCE`.)

**(L5) Running coupling.** For every $`\varepsilon>0`$ there is $`N(\varepsilon)`$ with $`|\beta_{N,p}/\log D_N-\kappa_G|<\varepsilon`$ for all $`N\ge N(\varepsilon)`$ and all $`p`$. (`zeroUp_bound`, `Pert/Asymptotics/RawAxis.lean` 15, at $`m=N`$; `slopeConstant`, `Gauge/Colors.lean` 180–184.)

**(L6) Schedule.** $`D_N`$ is odd and divides $`D_{N+1}`$, $`4\mid L_p`$, $`L_p`$ is strictly increasing, and $`\log(D_{N+1}/D_N)/\log D_N\to0`$. (`Lattice/Scale.lean` 28–67 and 129; `RG/History.lean` 98.)

**(L7) Clover observables as labels.** For a coordinate plane $`P`$ let

```math
S_P(x)=\tfrac14\sum_{\square\ni x,\ \square\parallel P}(1-P_\square),
```

the average over the four plaquettes parallel to $`P`$ with a corner at $`x`$. Let $`E'`$ be the linear map with $`E'[e_0]=1`$, $`E'[q_{PP}]=2S_P(0)`$ and $`E'[q_{PQ}]=\langle C_P(0),C_Q(0)\rangle`$ for $`P\ne Q`$. Write $`E'[v]_x(U)=E'[v](U(x+\cdot))`$. There is a run with the following additional property. There are a constant $`C_1`$, a level $`N_1`$ and, for all $`N\ge N_1`$ and all $`p`$, invertible linear maps $`\Pi_{N,p}`$ of $`V`$ with $`\|\Pi_{N,p}^{-1}\|\le C_1`$, such that for every bounded choice of vectors $`v_{N,p}\in V`$ the family

```math
R_{N,p}(v_{N,p};x)(U)=D_N^{4}\,E'\big[S_Nv_{N,p}\big]\big(U(x+\cdot)\big)-O_{N,p}\big(\tau_{N,p}\Pi_{N,p}v_{N,p};x\big)(U)
```

is $`\mathcal O(D_N^{-1/32})`$. (`solaris`, `MergeProof/Canopy.lean` 36; `ocean`, `FullVolume/Ocean.lean` 42; the choice of the run and the hypotheses of these lemmas for $`E'`$ are the subject of Section 10.)

The order of limits matters. The public main theorem takes $`N\to\infty`$ at fixed $`p`$ and then $`p\to\infty`$, which says nothing about a fixed lattice coupling in infinite volume. Statements (L2)–(L5) and (L7) hold for all $`p`$ once $`N`$ is large, and this is what allows $`p\to\infty`$ first.

#### 3. Labels of weight four and the free two-point matrix

Labels of weight at most $`4`$ are the $`\mathrm{Ad}(G)`$-invariant polynomials in the Taylor coefficients at the origin of a radial-gauge potential, where the coefficient of order $`j`$ has weight $`j+2`$ (`Labels/Polynomial.lean` 109). Since $`\mathfrak g`$ is simple there are no invariant linear forms on $`\mathfrak g`$, the invariant quadratic forms are the multiples of $`\langle\cdot,\cdot\rangle`$, and the only monomials left are $`e_0=1`$ and

```math
q_{PQ}=\sum_{a}F_P^aF_Q^a,\qquad P\le Q,
```

where $`P,Q`$ run over the six coordinate planes and $`F`$ is the constant curvature coefficient. Hence $`\dim V=1+21=22`$. The norm above is invariant under $`\rho`$, which permutes the $`q_{PQ}`$ up to signs.

*Parity.* The reflection $`\vartheta_a`$ of the axis $`a`$ multiplies $`F_P`$ by $`-1`$ if $`a\in P`$ and by $`+1`$ otherwise. The label of the topological charge density,

```math
u_0=\tfrac13\big(q_{01,23}-q_{02,13}+q_{03,12}\big),\qquad |u_0|=1,
```

satisfies $`\rho(\vartheta_a)u_0=-u_0`$ for **every** axis $`a`$, because in each term exactly one of the two planes contains $`a`$.

*Free correlations.* With $`G_0(x)=1/(4\pi^2|x|^2)`$ the free two-point function of the curvature is

```math
\langle F^a_{\mu\nu}(x)F^b_{\rho\sigma}(0)\rangle=\frac{\delta^{ab}}{\pi^2|x|^4}\big(I_{\mu\rho}I_{\nu\sigma}-I_{\mu\sigma}I_{\nu\rho}\big),\qquad I=1-2\frac{xx^{\rm t}}{|x|^2},
```

that is $`\delta^{ab}(\pi^2|x|^4)^{-1}\Lambda^2I`$ (`Maxwell/PotentialKernel.lean` 22, `Maxwell/Curls.lean` 20). As $`I`$ is orthogonal, the $`6\times6`$ matrix $`\mathcal K=(\pi^2|x|^4)^{-1}\Lambda^2I`$ is invertible. The $`q_{PQ}`$ are Wick ordered in the free theory, so their one-point functions vanish and

```math
\langle q_{PQ}(x)\,q_{RS}(0)\rangle=\dim\mathfrak g\,\big(\mathcal K_{PR}\mathcal K_{QS}+\mathcal K_{PS}\mathcal K_{QR}\big),
```

which is $`2\dim\mathfrak g`$ times the matrix of $`\mathrm{Sym}^2\mathcal K`$ and is invertible on $`Q`$. Therefore no nonzero label of weight at most $`4`$ is null in the free theory, and in (L3)

```math
\mathcal F=V,\qquad q=\dim\mathcal F=22 .
```

#### 4. Estimates in finite volume, uniform in the period

**Lemma 1 (labels are detected).** There are a level $`\kappa`$, finitely many pairs of lattice points $`(m_j^0,m_j^1)`$, $`j\in J`$, which differ in every coordinate, constants $`C_0\ge1`$ and $`N_2`$, and for all $`N\ge N_2`$ and all $`p`$ vectors $`w_j=w_{j;N,p}\in V`$ with $`|w_j|\le C_0`$ such that for every $`v\in V`$

```math
|v|\;\le\;C_0\max_{j\in J}\Big|\mu_{N,p}\big(O_{N,p}(v;Mm_j^0)\,O_{N,p}(w_j;Mm_j^1)\big)\Big|,\qquad M=D_N/D_\kappa .
```

*Proof.* A one-point test is a two-point test with $`w_j=e_0`$ and an arbitrary second point, because $`O(e_0;x)=1`$. Let $`\sigma=\min\{\max_j|t_j(e)|:\ e=\sum_cx_cf_c,\ \sum_c|x_c|=1\}`$, which is positive by injectivity and compactness. Apply (L3) with $`\delta=\sigma/2`$, which fixes $`\kappa`$, $`A`$ and the points, and extend $`\ell_{N,p}`$ linearly to $`\mathcal F`$. By linearity the interacting values of the tests at $`\ell_{N,p}(e)`$ satisfy $`\max_j|\cdot|\ge\frac\sigma2\sum|x_c|`$. So $`\ell_{N,p}`$ is injective, and since $`\dim\mathcal F=\dim V`$ it is bijective. As $`|\ell_{N,p}(e)|\le A\sum|x_c|`$, the claim holds with $`w_j=\ell_{N,p}(f_{c(j)})`$ or $`e_0`$ and $`C_0=\max(1,A,2A/\sigma)`$. $`\square`$

For the rest of this section take a run as in (L7) and let $`a\in Q`$ with $`|a|=1`$. The two cases needed are $`a=q_{PP}`$, where $`E'[a]_x=2S_P(x)`$, and $`a=u_0`$, where $`E'[a]_x=\mathcal Q(x)`$. Write

```math
\tau_{N,p}\Pi_{N,p}\,a=\alpha_{N,p}\,e_0+q_{N,p},\qquad q_{N,p}\in Q .
```

**Lemma 2 (size of the label).** For every $`\varepsilon>0`$ there is $`N(\varepsilon)`$ with $`|q_{N,p}|\ge D_N^{-\varepsilon}`$ for all $`a`$, all $`N\ge N(\varepsilon)`$ and all $`p`$.

*Proof.* (i) *The constant label.* Since $`\tau e_0=D_N^4e_0`$, the family in (L7) for $`v=e_0`$ is $`R(e_0;x)=O(\tau(e_0-\Pi e_0);x)`$. By (L2) its correlations with $`O(w_j;\cdot)`$ in Lemma 1 are at most $`D_N^{-1/40}`$ for large $`N`$. Hence $`|\tau(e_0-\Pi e_0)|\le C_0D_N^{-1/40}`$, and (L4) gives $`|e_0-\Pi e_0|\le D_N^{-1/50}`$ for large $`N`$ and all $`p`$.

(ii) *The label before renormalization.* Write $`\Pi a=\alpha e_0+z`$ with $`z\in Q`$. Then $`\Pi(a-\alpha e_0)=z+\alpha(e_0-\Pi e_0)`$ and $`|a-\alpha e_0|=1+|\alpha|`$, so $`(1+|\alpha|)/C_1\le|z|+|\alpha|D_N^{-1/50}`$. Once $`D_N^{-1/50}\le1/C_1`$ this gives $`|z|\ge1/C_1`$.

(iii) $`\tau^{-1}q_{N,p}=\Pi a-\alpha_{N,p}D_N^{-4}e_0`$ has the component $`z`$ in $`Q`$. So $`1/C_1\le|z|\le|\tau^{-1}q_{N,p}|\le D_N^{\varepsilon/2}|q_{N,p}|`$ by (L4). $`\square`$

**Lemma 3 (the normalized observable).** Let

```math
\Phi_{N,p}(x)=\frac{D_N^{4}}{t_N^{2}\,|q_{N,p}|}\,\Big(E'[a]_x-\mu_{N,p}\big(E'[a]_x\big)\Big).
```

Then $`\Phi`$ is a bounded family, and there are $`c_1>0`$ and $`N_3`$ such that for all $`N\ge N_3`$ and all $`p`$ there is $`j\in J`$ with

```math
\Big|\mu_{N,p}\big(\Phi_{N,p}(Mm_j^0)\,O_{N,p}(w_j;Mm_j^1)\big)\Big|\ge c_1 .
```

*Proof.* As $`S_Na=t_N^{-2}a`$, (L7) for $`v=a`$ reads

```math
D_N^4t_N^{-2}\,E'[a]_x=\alpha_{N,p}+O(q_{N,p};x)+R(a;x).
```

Subtract the expectations and divide by $`|q_{N,p}|`$. With $`\hat q=q_{N,p}/|q_{N,p}|`$ this gives

```math
\Phi(x)=O(y;x)+\hat R(x),\qquad y=\hat q-\mu_{N,p}(O(\hat q;x))\,e_0,\qquad \hat R=|q_{N,p}|^{-1}\big(R(a;\cdot)-\mu_{N,p}(R(a;\cdot))\big).
```

By (L2) $`1\le|y|\le C`$, and by Lemma 2 $`\hat R=\mathcal O(D_N^{-1/40})`$. So $`\Phi`$ is bounded. Lemma 1 applied to $`y`$ gives a $`j`$ for which $`O(y;\cdot)`$ contributes at least $`1/C_0`$ in absolute value, and $`\hat R`$ contributes at most $`D_N^{-1/50}`$ for large $`N`$. Take $`c_1=1/(2C_0)`$. $`\square`$

#### 5. The infinite-volume states

Let $`N`$ be large and let $`p_i\to\infty`$ be a sequence along which $`\mu_{N,p_i}`$ converges locally to $`\mu`$. At fixed $`N`$ the matrices $`\tau_{N,p}^{-1}`$ and the vectors $`w_j`$ are bounded uniformly in $`p`$. So we may pass to a further subsequence along which $`w_{j;N,p_i}\to w_j`$ for every $`j`$ and, for every $`v\in V`$, the functions $`O_{N,p_i}(v;x)`$ of the finitely many links in $`x+\Sigma`$ converge uniformly. Call the limits $`O(v;x)`$. They are gauge-invariant local functions on $`\mathbb Z^4`$, linear in $`v`$, translation covariant, and satisfy the reality and covariance relations of (L1). All bounds of Section 4 pass to the limit, as does the following consequence of (L2): for every $`r>0`$ there are $`B`$ and $`N_r`$ with

```math
|\mu(O(v;x)O(v';y))|\le B\,|v|\,|v'|\qquad\text{if }|x-y|_\infty\ge rD_N,\ N\ge N_r.\tag{2}
```

In the setting of Lemma 3 the numbers $`|q_{N,p_i}|`$ stay bounded at fixed $`N`$. Otherwise $`\Phi_{N,p_i}`$ would tend to $`0`$ uniformly along a subsequence while $`O_{N,p_i}(w_j;x)`$ stays bounded, against Lemma 3. So we may also assume $`|q_{N,p_i}|\to q_N\in[D_N^{-\varepsilon},\infty)`$, and $`\Phi_{N,p_i}\to\Phi`$ uniformly with

```math
\Phi(x)=\frac{D_N^4}{t_N^2\,q_N}\big(E'[a]_x-\mu(E'[a]_x)\big),\qquad |\mu(\Phi(x)\Phi(y))|\le B\ \text{ if }|x-y|_\infty\ge rD_N .\tag{3}
```

**Lemma 4 (standard).** $`\mu`$ is invariant under translations and signed permutations and is reflection positive about $`x_0=0`$ and $`x_0=\frac12`$ on gauge-invariant local functions. The transfer operator satisfies $`0\le T\le1`$. The same holds with any other axis in place of the time axis.

*Proof.* The boxes have even side, their measures are invariant, and they are reflection positive about both kinds of planes. For $`x_0=\frac12`$ this is block YM-A4 of the collection. For $`x_0=0`$ fix the links in the plane $`x_0=0`$ and in the opposite plane of the box. The action is a sum of terms from the two halves and terms of the fixed links, so the links of the two halves are conditionally independent with mirror-image laws. Hence the conditional expectation of $`\Theta F\cdot F`$ is $`|\mathbb E(F\,|\,\text{fixed links})|^2\ge0`$. These properties pass to local limits. For $`F`$ supported in $`\{x_0\ge0\}`$, $`([F],T[F])=\mu(\Theta F\cdot\tau_{1}F)`$ is the reflected square of $`\tau_1F`$ about the plane $`x_0=\frac12`$, hence $`\ge0`$. The usual iterated Schwarz inequality gives $`T\le1`$. $`\square`$

**Lemma 5.** Let $`F`$ be a gauge-invariant local function supported in $`\{x_0\ge0\}`$ that is odd under reflection in its own time plane: $`F\circ\vartheta=-\tau_{-2h}F`$ for some integer $`h`$, where $`\tau_t`$ is translation by $`t`$ in time. Then $`[F]`$ is orthogonal to $`\ker(1-T)`$, whether or not the vacuum is unique.

*Proof.* Let $`\mathcal N`$ be the projection onto $`\ker(1-T)`$ and let $`\mathcal P`$ be the projection in $`L^2(\mu)`$ onto the functions invariant under time translation. By the mean ergodic theorem, first in $`\mathcal H`$ and then in $`L^2(\mu)`$,

```math
\|\mathcal N[F]\|^2=\lim_{k\to\infty}\frac1k\sum_{t\lt k}\mu(\Theta F\cdot\tau_tF)=-\lim_{k\to\infty}\frac1k\sum_{t\lt k}\mu\big(\overline{\tau_{-2h}F}\;\tau_tF\big)=-\|\mathcal P F\|^2_{L^2(\mu)}\le0 .
```

Hence $`\mathcal N[F]=0`$. $`\square`$

#### 6. Proof of Theorem 1

Part 1 is (L5) and (L6). Let $`\mu`$ be a limit as in Section 5, for a run as in (L7).

*Part 2.* Let $`P`$ be the plane of $`\square`$, so $`0\notin P`$, and take $`a=q_{PP}`$. By Lemma 3 and Section 5 there is $`j`$ with

```math
|\mu(\Phi(Mm_j^0)\,O(w_j;Mm_j^1))|\ge c_1 .
```

The two points have time separation $`n=|m^0_{j,0}-m^1_{j,0}|\,M\ge D_N/D_\kappa`$. Since $`S_P`$ is even under $`\vartheta`$, a translation and, if necessary, $`\vartheta`$ bring this to the form, with some $`w\in V`$, $`|w|=|w_j|\le C_0`$, and some $`y'`$ with $`y'_0=0`$,

```math
|\mu(\Phi(0)\,O(w;ne_0+y'))|\ge c_1 .
```

Let $`h=\lfloor n/4\rfloor`$ and let $`N`$ be so large that $`h`$ exceeds the radius of $`\Sigma`$. Put $`\psi=[\Phi(0)]`$, a real function of time-zero links, and $`\phi=[O(w;he_0+y')]`$. The correlation equals $`(\psi,T^{\,n-h}\phi)=(T^h\psi,T^{\,n-2h}\phi)`$. By (2) and (3)

```math
\|T^h\psi\|^2=\mu(\Phi(0)\Phi(2he_0))\le B,\qquad \|\phi\|^2=\big|\mu\big(\Theta O(w;he_0+y')\cdot O(w;he_0+y')\big)\big|\le B,
```

since both are two-point functions at physical distance $`2h/D_N\ge1/(4D_\kappa)`$ for large $`N`$; $`B`$ is independent of $`N`$ and $`\mu`$.

Let $`\mathcal E=\mathbf 1_{[0,K/D_N]}(H)`$. As $`n-2h\ge n/2\ge D_N/(2D_\kappa)`$,

```math
c_1\le|(\mathcal ET^h\psi,T^{\,n-2h}\phi)|+|((1-\mathcal E)T^h\psi,T^{\,n-2h}\phi)|\le\sqrt B\,\|\mathcal E\psi\|+B\,e^{-K/(2D_\kappa)} .
```

Choose $`K`$ so large that the last term is at most $`c_1/2`$. Then $`\|\mathcal E\psi\|\ge c_2:=c_1/(2\sqrt B)`$, with $`K`$ and $`c_2`$ independent of $`N`$ and $`\mu`$.

It remains to pass from $`S_P`$ to one plaquette. Put $`\psi_\square=[P_\square-\mu(P_\square)]`$ for a plaquette $`\square\parallel P`$ in the time-zero slice. The four plaquettes in $`S_P(0)`$ are translates of $`\square`$ by spatial vectors $`y_i`$. Spatial translations act on $`\mathcal H`$ by unitary operators $`U(y)`$ that commute with $`T`$, so

```math
c_2\le\|\mathcal E\psi\|=\frac{2D_N^4}{t_N^2q_N}\Big\|\frac14\sum_{i=1}^4U(y_i)\,\mathcal E\psi_\square\Big\|\le\frac{2D_N^4}{t_N^2q_N}\,\|\mathcal E\psi_\square\| .
```

Therefore, for every $`t\ge0`$,

```math
\mathrm{Cov}_\mu(P_\square,P_{\square+te_0})=(\psi_\square,T^t\psi_\square)\ge e^{-Kt/D_N}\|\mathcal E\psi_\square\|^2\ge\frac{c_2^2}4\,q_N^2\,t_N^4\,D_N^{-8}\,e^{-Kt/D_N},
```

and $`q_N`$ and $`t_N`$ are at least $`D_N^{-\varepsilon'}`$ for every $`\varepsilon'>0`$ and large $`N`$, by Lemma 2 and (L4). This is (1).

*Part 3.* Take $`a=u_0`$. Then $`\mu(\mathcal Q(x))=0`$ and $`\Phi(x)=D_N^4(t_N^2q_N)^{-1}\mathcal Q(x)`$. As before, Lemma 3 gives $`n\ge D_N/D_\kappa`$, $`h=\lfloor n/4\rfloor`$, $`w\in V`$ with $`|w|\le C_0`$ and $`y'`$ with $`y'_0=0`$ such that

```math
|(\phi,T^{\,n-2h}\psi)|\ge c_1,\qquad\psi=[\Phi(he_0)],\quad\phi=[O(w;he_0+y')],\quad\|\psi\|^2,\|\phi\|^2\le B .
```

Since $`\Phi(he_0)\circ\vartheta=-\Phi(-he_0)`$, Lemma 5 shows $`\psi\perp\ker(1-T)`$. So with $`\mathcal E_+=\mathbf 1_{(0,K/D_N]}(H)`$ and the same $`K`$,

```math
c_1\le|(\phi,T^{\,n-2h}\mathcal E_+\psi)|+B\,e^{-K/(2D_\kappa)},\qquad\text{hence}\quad\|\mathcal E_+\psi\|\ge c_2 .
```

The function $`\mathcal Q(e_0)`$ is supported in $`\{x_0\ge0\}`$ and odd in its own time plane, and $`\psi=D_N^4(t_N^2q_N)^{-1}\,T^{h-1}[\mathcal Q(e_0)]`$. Therefore $`[\mathcal Q(e_0)]\perp\ker H`$ and $`\|\mathcal E_+[\mathcal Q(e_0)]\|\ge c_2\,q_Nt_N^2D_N^{-4}`$. For $`s\ge0`$

```math
-\mu\big(\mathcal Q(0)\mathcal Q((s+2)e_0)\big)=\big([\mathcal Q(e_0)],T^s[\mathcal Q(e_0)]\big)\ge e^{-Ks/D_N}\,\|\mathcal E_+[\mathcal Q(e_0)]\|^2 ,
```

because $`\Theta\mathcal Q(e_0)=-\mathcal Q(-e_0)`$. This is (1$`'`$). $`\square`$

#### 7. Proof of Theorem 2

This proof uses (L1)–(L6) only, so it applies to every run. Let $`N\ge N_2`$ be large and $`\mu`$ a limit as in Section 5. After passing to a subsequence, Lemma 1 for the fixed label $`v=u_0`$ gives $`j`$ with $`|\mu(O(u_0;Mm_j^0)O(w_j;Mm_j^1))|\ge c:=1/C_0`$. Let $`n\ge D_N/D_\kappa`$ be the time separation of the two points and $`h=\lfloor n/4\rfloor`$. As before, reflection, translation and conjugation bring this to the form

```math
|(\phi,T^{\,n-2h}\psi)|\ge c,\qquad \psi=[O(u_0;he_0+y)],\quad \phi=[O(w;he_0+y')],\quad y_0=y'_0=0,\quad |w|\le C_0,
```

with $`\|\psi\|^2,\|\phi\|^2\le B`$ by (2). Since $`O(u_0;he_0+y)\circ\vartheta=O(\rho(\vartheta)u_0;-he_0+y)=-O(u_0;-he_0+y)`$, Lemma 5 shows $`\psi\perp\ker(1-T)`$.

Let $`\mathcal E_+=\mathbf 1_{(0,K/D_N]}(H)`$ with $`K`$ so large that $`B\,e^{-K/(2D_\kappa)}\le c/4`$. For $`s\in\mathbb Z`$ put

```math
g(s)=(\phi,T^{\,n-2h}U(se_1)\psi).
```

$`U(se_1)`$ commutes with $`T`$, so $`U(se_1)\psi\perp\ker(1-T)`$ and

```math
\big|g(s)-(\phi,T^{\,n-2h}\mathcal E_+U(se_1)\psi)\big|\le c/4,\qquad |(\phi,T^{\,n-2h}\mathcal E_+\psi)|\ge 3c/4 .\tag{4}
```

*$`g(s)\to0`$ as $`s\to\infty`$.* $`g(s)`$ is the expectation of a function $`X`$, coming from $`O(w;\cdot)`$, times the translate by $`se_1`$ of a function $`Y`$, coming from $`O(u_0;\cdot)`$. Use the transfer operator $`T_1`$ in direction $`1`$ (Lemma 4). After a translation in direction $`1`$ the supports of $`X`$ and $`Y`$ lie in $`\{x_1\le0\}`$ and $`\{x_1\ge0\}`$, up to a fixed shift $`s_0`$, so $`g(s)=(\phi_1,T_1^{\,s-s_0}\psi_1)`$ for large $`s`$ with vectors $`\phi_1,\psi_1`$ in the corresponding Hilbert space. As $`0\le T_1\le1`$, $`g(s)`$ converges to $`(\phi_1,\mathcal N_1\psi_1)`$, where $`\mathcal N_1`$ projects onto $`\ker(1-T_1)`$. Since $`\rho(\vartheta_1)u_0=-u_0`$, Lemma 5 in direction $`1`$ gives $`\mathcal N_1\psi_1=0`$.

*Conclusion.* Suppose the range of $`\mathcal E_+`$ is finite-dimensional. The unitary $`U(e_1)`$ preserves it, so there are $`s_k\to\infty`$ with $`U(s_ke_1)\to1`$ on it. By (4), $`\liminf_k|g(s_k)|\ge3c/4-c/4=c/2`$, which contradicts $`g(s)\to0`$. $`\square`$

#### 8. Proof of Theorem 3

Structure (L1) and the bound on $`\tau_{N,p}^{-1}`$ in (L4) hold for every weight. A diagonal choice of the subsequence $`p_i`$ gives the limit functions $`O_N(v;x)`$ of Section 5 for all labels $`v`$, and (L2)(c) passes to $`\mu_N`$.

*Convergence.* By (L2)(c) the functions $`S_n^{(N)}`$ and all their normalized differences are bounded, uniformly in $`N\ge N_r`$, on configurations with mutual distances at least $`r`$. By the Arzelà–Ascoli theorem and a diagonal argument over $`n`$, a basis of labels, the order of differences and $`r=1/k`$, a subsequence converges as stated. Symmetry and invariance are inherited.

*Reflection positivity.* Let $`X=\sum_kc_k\prod_iO_N(v_{ki};D_Ny_{ki})`$ with points $`y_{ki}`$ of positive time. For large $`N`$ it is supported in $`\{x_0\ge0\}`$, and $`\Theta O_N(v;x)=O_N(\overline{\rho(\vartheta)v};\vartheta x)`$, so $`\mu_N(\Theta X\cdot X)\ge0`$ converges to the corresponding expression in the $`S_n`$. This gives a Hilbert space $`\mathcal H_{\rm ph}`$ generated by configurations of distinct points at positive times. Time translations define a semigroup on it, which is contractive by the iterated Schwarz inequality because the $`S_n`$ are bounded at given minimal distance. So it is $`e^{-tH_{\rm ph}}`$ with $`H_{\rm ph}\ge0`$.

*Nontriviality and the energy bound.* Lemma 1 for $`v=u_0`$ gives $`j\in J`$ and vectors $`w_N`$, $`|w_N|\le C_0`$, with $`|S_2^{(N)}(u_0,z_j^0;w_N,z_j^1)|\ge1/C_0`$ at the fixed points $`z_j^i=m_j^i/D_\kappa`$. Pass to a further subsequence with $`w_N\to w`$. Then $`|S_2(u_0,z_j^0;w,z_j^1)|\ge1/C_0`$. The one-point function of $`u_0`$ vanishes because $`u_0`$ is odd, so the corresponding vector is orthogonal to $`\Omega`$. As in Section 7 there are vectors $`\phi`$ and $`\psi\perp\Omega`$ with squared norms at most $`B`$ and $`|(\phi,e^{-sH_{\rm ph}}\psi)|\ge1/C_0`$ for some $`s\ge1/(2D_\kappa)`$. If $`\mathrm{spec}(H_{\rm ph}|_{\Omega^\perp})\subset[\mathcal E,\infty)`$, then $`1/C_0\le Be^{-\mathcal Es}`$, so $`\mathcal E\le2D_\kappa\log(BC_0)\le K`$ after enlarging $`K`$. $`\square`$

#### 9. Proofs of the corollaries

*Corollary 4.* By (L5) any limit coupling satisfies $`|\beta_N/\log D_N-\kappa_G|\le\varepsilon`$ for $`N\ge N(\varepsilon)`$, so $`D_N^{-1}\le\exp[-\beta_N/(\kappa_G+\varepsilon)]`$. With $`\beta_N=N_cb_N`$ and $`\kappa_G=11N_c^2/(12\pi^2)`$ this is $`D_N^{-1}\le\exp[-(12\pi^2/(11N_c)-o(1))\,b_N]`$. The limits defining $`m_P`$ and $`m_{\mathcal Q}`$ exist because both correlations are moments $`\int\lambda^t\,d\nu(\lambda)`$ of positive measures on $`[0,1]`$, and (1), (1$`'`$) give the upper bound $`K/D_N`$. The statement on $`m_{\rm lat}`$ is Theorem 2, and $`b_{N+1}/b_N\to1`$ follows from Theorem 1, part 1. $`\square`$

*Corollary 5.* If $`\ker H=\mathbb C\Omega`$, then $`\psi_\square\perp\ker H`$, so $`\mathcal E\psi_\square=\mathcal E_+\psi_\square`$ and $`\|\mathcal E_+\psi_\square\|>0`$ by the proof of Theorem 1. $`\square`$

*Corollary 6.* Let $`\mathcal I`$ be the $`\sigma`$-algebra of events invariant under time translation.

*Approximation.* Let $`\psi\in L^\infty(\mu)`$ be $`\mathcal I`$-measurable and let local functions $`\psi_k`$ converge to $`\psi`$ in $`L^2(\mu)`$. Their time translates $`\tau_t\psi_k`$ converge equally well, so $`\psi`$ is a limit of local functions supported in $`\{x_0\ge t\}`$ for every $`t`$. It follows that $`\psi`$ is unchanged by every finitely supported gauge transformation. Averaging $`\tau_t\psi_k`$ over the gauge transformations of its support, which is an $`L^2`$ contraction, we may take the approximants gauge invariant.

*Reflection invariance.* Every $`\mathcal I`$-measurable $`\psi\in L^\infty`$ satisfies $`\psi\circ\vartheta=\psi`$. It is enough to treat real $`\psi`$. The function $`\delta=\psi-\psi\circ\vartheta`$ is bounded and $`\mathcal I`$-measurable, hence in the $`L^2`$ closure of the gauge-invariant local functions of the positive half-space. Reflection positivity extends to this closure, so $`0\le\mu(\delta\circ\vartheta\cdot\delta)=-\mu(\delta^2)`$ and $`\delta=0`$. The same holds for the reflection about $`x_0=\frac12`$, which is $`\vartheta`$ followed by a time translation.

*Reflection positivity of the components.* Let $`\psi\ge0`$ be bounded and $`\mathcal I`$-measurable, and let $`F`$ be a gauge-invariant local function supported in the positive half-space of either reflection $`\Theta`$. Then $`\psi F`$ is in the closure just described and

```math
\mu(\psi^2\,\Theta F\cdot F)=\mu(\Theta(\psi F)\cdot\psi F)\ge0 .
```

Since $`\psi`$ is arbitrary, $`\mu_\xi(\Theta F\cdot F)\ge0`$ for almost every $`\xi`$, first for a countable uniformly dense set of $`F`$ and then for all $`F`$. The components are ergodic under time translation, so the mean ergodic theorem gives $`\ker(1-T_\xi)=\mathbb C\Omega_\xi`$.

*The gap.* $`\mathcal H=\int^\oplus\mathcal H_\xi\,d\nu`$ and $`T=\int^\oplus T_\xi\,d\nu`$. If $`T_\xi`$ had no spectrum in $`[e^{-K/D_N},1)`$ for almost every $`\xi`$, then $`\mathbf 1_{(0,K/D_N]}(H)=0`$, against Theorem 2. $`\square`$

Components with respect to all translations are treated in #4594 and #6489. #7939 (under review) shows for $`SU(N)`$ that almost all of them are extremal Gibbs states with a simple vacuum. The components used here need not be invariant under spatial translations. If $`\mu_N`$ is itself time-ergodic there is only one component and it has all the symmetries of the lattice.

*Corollary 7.* Let $`X`$ be as in the proof of Theorem 3, with lattice versions $`X_N`$, and let $`t>0`$. For $`s_N\in D_N^{-1}\mathbb Z`$, $`s_N\to t`$, the hypothesis gives

```math
\mu_N\big(\Theta X_N\cdot\tau_{s_ND_N}X_N\big)-|\mu_N(X_N)|^2\le e^{-\delta s_N}\Big(\mu_N\big(\Theta X_N\cdot X_N\big)-|\mu_N(X_N)|^2\Big).
```

The limit is $`(X,e^{-tH_{\rm ph}}X)-|(\Omega,X)|^2\le e^{-\delta t}\|X\|^2`$ for a dense set of $`X`$. So $`H_{\rm ph}\ge\delta`$ on $`\Omega^\perp`$ and $`\ker H_{\rm ph}=\mathbb C\Omega`$. The upper bound is Theorem 3. $`\square`$

#### 10. A run adapted to the clover observables

This section derives (L7) from the compiled statements of the source.

**The realization $`E'`$.** In the source a lattice realization of the labels is a `SectionData` with the properties `Sound` (`Source/Local.lean` 119, 140): the stencil contains $`0`$ and is stable under signed permutations; the functions are gauge invariant, equal to $`1`$ on $`e_0`$, covariant under signed permutations and compatible with complex conjugation; and for every jet $`\mathcal J`$ of a radial potential and every label $`v`$ the function $`h\mapsto E'[v]`$, evaluated on the links of the potential rescaled by $`h`$, has the same derivatives up to order $`4`$ at $`h=0`$ as the label $`v`$ evaluated on the rescaled jet. $`E`$ has these properties, and the map $`E'`$ of (L7) inherits the statements about $`e_0`$. The other values are real gauge-invariant polynomials in the matrix entries and their conjugates; for $`\langle C_P,C_Q\rangle`$ note that $`C_P(0)`$ and $`C_Q(0)`$ are conjugated by the same group element. A signed permutation $`s`$ permutes the plaquettes at the origin, so it maps $`S_P(0)`$ to $`S_{sP}(0)`$ and $`C_P(0)`$ to $`\pm C_{sP}(0)`$, with the sign by which it acts on $`F_P`$. The holonomies in $`C_P(0)`$ are $`1+h^2F_P+O(h^3)`$, all with the same orientation, so

```math
2S_P(0)=h^4\langle F_P,F_P\rangle+O(h^5),\qquad \langle C_P(0),C_Q(0)\rangle=h^4\langle F_P,F_Q\rangle+O(h^5),
```

which are the values $`h^4q_{PP}`$ and $`h^4q_{PQ}`$ of the labels up to order $`4`$. By linearity $`E'[u_0]=\mathcal Q(0)`$.

**Cost.** For an order $`k`$, a power $`P'`$ and a threshold $`0\lt t\le1`$ the source asks for a bound $`w\,t^2`$ on the quadratic components, for all configurations in which every plaquette meeting the stencil satisfies $`\|U_\square-1\|\le\sqrt m\,t`$, and for all left derivatives of order $`l\le k`$ in directions $`A`$ with $`|A(e)|\le t(1+|e|_\infty)^{P'}`$; here $`w\ge1`$ may depend on $`k`$ and $`P'`$ but not on $`t`$ (`Credit`, `Bid/Source.lean` 63; `supBounds`, `RG/Masks.lean` 164). For $`2S_P`$ the value is at most $`t^2`$, since $`2(1-P_\square)=\|U_\square-1\|^2/m`$. A first derivative of $`P_\square`$ is $`\frac1m\mathrm{Re\,tr}(\tilde A(U_\square-1))`$ with $`\tilde A`$ skew-Hermitian of size $`O(t)`$, hence $`O(t^2)`$. A derivative of order $`l\ge2`$ is $`O(t^l)`$. For $`\langle C_P,C_Q\rangle`$ one has $`\|C_P\|\le\sqrt m\,t`$, a derivative of $`C_P`$ of order $`i\ge1`$ is $`O(t^i)`$, and the product rule gives $`O(t^2)`$ for every order $`l\le k`$. So the condition holds with some $`w=w(k,P')`$.

**The run.** `solaris` (`MergeProof/Canopy.lean` 36) and `ocean` (`FullVolume/Ocean.lean` 42) give (L7) for a sound realization $`E'`$ and a run that satisfies `Braze` (`MergeProof/Canopy.lean` 24) for $`E'`$. Let $`k_N,P_N,c_N,s_N`$ be the order, power, column constant and support exponent of the run at level $`N`$, let $`\mathcal L_N`$ be the size of the last block before level $`N`$, and put $`w_N=w(k_N,P_N)`$. The three conditions are, for all large $`N`$: $`E'`$ has cost $`w_N`$ at order $`k_N`$ and power $`P_N`$; $`0\le w_N\le\hat\beta_N`$, the reference coupling at level $`N`$; and

```math
2(1+c_N)\Big(2+e^{81s_N}\big(w_N+c_N+2|\Sigma'|\big)\Big)\;\le\;\mathcal L_N^{1/8}\,\eta,
```

with $`\Sigma'`$ the union of the two stencils and $`\eta>0`$ a constant of the label space.

These conditions can be met because of two free parameters in the existence theorem `trident` (`FullVolume/Trident.lean` 24). It fixes the profile of orders, powers and constants first. It then holds for **every** function of block-size floors above some $`\tau`$ and, once the blocks are chosen, for all delays beyond a set that can be required to exceed any given delays $`T_0`$. The source takes the floors equal to $`\tau`$ and $`T_0=0`$ in the proof of `dagger` (`FullVolume/Forge.lean` 28). Take instead floors above $`\tau`$ that are large enough for the displayed inequality, which is possible because its left side depends only on the profile, and take for $`T_0`$ the delays given by `shower` (`MergeProof/Apres.lean` 47) for the cost function $`w`$, which gives $`w_N\le\hat\beta_N`$. The remaining steps of `dagger` and of `ramp` (`Cross.lean` 55) are unchanged and produce a run. The derivation of `Braze` from the two choices is the one the source carries out for its own second realization in `hearthstone` (`FullVolume/Hearth.lean` 34). (L1)–(L6) hold for the new run because they hold for every run.

This is an argument from the statements of compiled lemmas. The adapted run itself has not been compiled.

#### 11. Remarks

1. **Every large $`b`$.** The couplings $`\beta_N`$ are those of the construction, and the reference coupling at unit scale is fixed. At each cutoff the renormalization-group trajectories in the source cover an interval of bare couplings around $`\beta_{N,p}`$ (`FullVolume/Arc.lean`), and the source re-checks part of its estimates without a fixed reference coupling (`UVExtension/Orchard`). So the bounds should extend to these intervals. They do not cover all large $`b`$, because the block sizes grow without bound. Nothing of this is claimed here. For the full gap the restriction is removed in #8211.
2. **Two-loop factor.** (L5) controls $`\beta_{N,p}`$ only up to $`o(\log D_N)`$. The bound $`m\le K/D_N`$ is stronger than Corollary 4: with a two-loop law for $`\beta_N`$ it would give $`\limsup_N m(b_N)/F_{N_c}(b_N)<\infty`$, the upper bound of YM-C12 along the sequence.
3. **Box size in finite-volume tests.** A criterion that certifies $`m_{\rm lat}\ge c/R`$ from data in one box of side $`R`$ cannot apply to $`\mu_N`$ unless $`R\ge(c/K)\,D_N\ge\exp[(12\pi^2/(11N_c)-o(1))\,b_N]`$.
4. **Coupling of the boxes.** The box couplings $`\beta_{N,p}`$ depend on $`p`$ and converge to $`\beta_N`$ along the subsequence. The limit is a Gibbs state at $`\beta_N`$; I do not claim that it is a limit of boxes at the fixed coupling $`\beta_N`$.
5. **Mixed states.** If the vacuum of $`\mu_N`$ is degenerate, part of the lower bound (1) may come from different mean plaquettes in different phases. For the charge density this cannot happen, by part 3 of Theorem 1. For the plaquette itself the following would settle the point. The tests in (L3) come from a lemma (`warrant`, `FullVolume/Warrant.lean` 19) whose proof does not use the position of the test points. With two pairs of points that differ only in their time separation the zero-energy part would cancel in the difference, and (1) would follow with energies in $`(0,K/D_N]`$. The recorded statement does not give this, so I do not claim it for the plaquette.
6. **Other observables.** Lemmas 2 and 3 hold for every unit vector $`a\in Q`$, so the proof covers all clover products $`\langle C_P,C_Q\rangle`$ and their combinations, for instance the spin-two components of the clover stress tensor. It also applies to $`1-\mathrm{Re}\,\chi(U_\square)/\chi(1)`$ for every nontrivial irreducible character $`\chi`$ of $`G`$, and to finitely many of them with one run.
7. **Poincaré inequalities.** Suppose $`\mathrm{Var}_{\mu_N}(F)\le C_{\rm P}\sum_e\mu_N(|\nabla_eF|^2)`$ for all smooth local $`F`$. By finite speed of propagation of the Langevin dynamics (compare Shen, Zhu and Zhu, reference 3) correlations then decay at a rate at least $`c/\big(C_{\rm P}(1+b_N)\big)`$ with $`c`$ depending only on the group. So (1) forces $`C_{\rm P}\ge c'D_N/(1+b_N)`$: constants of the kind asked for in YM-C1 must grow exponentially in $`b`$ along the sequence.
8. **Lower bound.** The hypothesis of Corollary 7 is the open part of the mass-gap problem for this limit. Nothing here points in that direction. Finite-volume criteria reduce it to an inequality in a box, but by Theorem 2 the side of the box has to be of order $`D_N`$, where the coupling is strong.

#### 12. Checks

* The matrix $`\mathcal K`$ at $`x=(1,1,1,1)`$ was computed in exact rational arithmetic from the definitions of `Green` and `bareCurl`. It equals $`(\pi^2|x|^4)^{-1}\Lambda^2I`$.
* The script `check.py` confirms that the $`21\times21`$ free two-point matrix has rank $`21`$; that for random jets of $`SU(2)`$ and $`SU(3)`$ the ratios $`2S_P/(h^4\langle F_P,F_P\rangle)`$, $`\langle C_P,C_Q\rangle/(h^4\langle F_P,F_Q\rangle)`$ and $`\mathcal Q/(h^4u_0)`$ tend to $`1`$ as $`h\to0`$; and that these observables transform under signed permutations as stated, including $`\mathcal Q\circ s=\det(s)\,\mathcal Q`$, to machine precision.
* The left derivatives of $`2S_P`$ and $`\langle C_P,C_Q\rangle`$ up to order four, divided by $`t^2`$, were found numerically to stay bounded for $`t`$ from $`0.4`$ to $`0.05`$, as derived in Section 10.
* $`1/(4b_0)=12\pi^2/(11N_c)`$ is $`5.3834`$ for $`N_c=2`$ and $`3.5889`$ for $`N_c=3`$.
* The cited files of the October and November sources were compared after removing comments and white space. They are identical except for one added import line.

#### References

1. OpenAI, Lean sources *OpenAI-YM-20261028* and *OpenAI-YM-20261104*, at the commits\
   [3456e5e75cf8d4cd558955a5c7638fba2d68f464](https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464) and\
   [c1bb5a5566b2bad9d593980d470439f815895317](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317).
2. OpenRSI Physics Commons, submissions #4310, #4594, #4770, #6476, #6489, #6542, #7218, #7939 and #8211, and blocks YM-A3, YM-A4, YM-C1, YM-C5, YM-C6, YM-C12 and YM-D7.
3. H. Shen, R. Zhu, X. Zhu, *A stochastic analysis approach to lattice Yang–Mills at strong coupling*, arXiv:2204.12737.
4. DrEli7, *Neutral states and the size of a mass-gap test at weak coupling*, GitHub repository `yang-mills-lattice-notes`, commit `18351fe`, 24 December 2026.
5. D. Bhattacharjee et al., *Proof of the Yang–Mills Mass Gap from Finite Tori*, preprints.org 202611.1282, version 5, December 2026 (abstract only; not peer reviewed).

## Check script

<details><summary>check.py (NumPy, runs in a few seconds; consistency checks only)</summary>

```python
"""Consistency checks for Sections 3 and 10 (NumPy). They do not test the Lean input.
1) K = (pi^2|x|^4)^(-1) Lambda^2 I is invertible and the free two-point matrix of the 21 labels q_PQ has rank 21;
2) <C_P,C_Q>/(h^4 <F_P,F_Q>), 2 S_P/(h^4 <F_P,F_P>), Q/(h^4 u_0) -> 1 on the links of rescaled random radial jets;
3) covariance of <C_P,C_Q>, S_P and Q under signed permutations of random configurations."""
import itertools as it, math
import numpy as np
rng = np.random.default_rng(20261226); E = np.eye(4, dtype=int); H = lambda M: M.conj().T
planes = list(it.combinations(range(4), 2))
x = np.ones(4); I = np.eye(4)-2*np.outer(x, x)/(x@x)
L2 = np.array([[I[a, c]*I[b, d]-I[a, d]*I[b, c] for c, d in planes] for a, b in planes])
lab = list(it.combinations_with_replacement(range(6), 2))
M = np.array([[L2[p, r]*L2[q, s]+L2[p, s]*L2[q, r] for r, s in lab] for p, q in lab])
assert np.allclose(L2@L2.T, np.eye(6)) and np.linalg.matrix_rank(M) == 21; print("1) rank", np.linalg.matrix_rank(M))
pr = lambda X, Y: -np.trace(X@Y).real/len(X)

def basis(m):
    B = []
    for a, b in it.combinations(range(m), 2):
        for z, w in ((1, -1), (1j, 1j)):
            X = np.zeros((m, m), complex); X[a, b] = z; X[b, a] = w; B.append(X)
    for a in range(1, m):
        B.append(np.diag([1j]*a+[-1j*a]+[0]*(m-a-1)))
    return np.array([X/math.sqrt(pr(X, X)) for X in B])

def expm(A):                                       # A is anti-Hermitian
    w, V = np.linalg.eigh(-1j*A); return (V*np.exp(1j*w))@H(V)

def link(A, h, x, i, n=8):                         # parallel transport along a link, fourth-order Magnus steps
    d, s, u = 1/n, math.sqrt(3), 1
    for k in range(n):
        a, b = (h*A(i, h*(x+(k+0.5+c*s/6)*d*E[i])) for c in (-1, 1))
        u = u@expm(d*(a+b)/2+s/12*d*d*(a@b-b@a)) if k else expm(d*(a+b)/2+s/12*d*d*(a@b-b@a))
    return u

def leaves(g, i, j):                               # the four plaquettes at 0, based at 0 and turning from i to j
    o, a, b = 0*E[0], E[i], E[j]
    return [g(o, i)@g(a, j)@H(g(b, i))@H(g(o, j)), g(o, j)@H(g(b-a, i))@H(g(-a, j))@g(-a, i),
            H(g(-a, i))@H(g(-a-b, j))@g(-a-b, i)@g(-b, j), H(g(-b, j))@g(-b, i)@g(a-b, j)@H(g(o, i))]
C = lambda g, P: sum(U-H(U) for U in leaves(g, *P))/8
S = lambda g, P: sum(1-np.trace(U).real/len(U) for U in leaves(g, *P))/4
trip = ((1, (0, 1), (2, 3)), (-1, (0, 2), (1, 3)), (1, (0, 3), (1, 2)))
charge = lambda F: sum(s*pr(F(P), F(Q)) for s, P, Q in trip)/3

def cached(f):
    d = {}
    def g(x, k):
        key = (*map(int, x), k)
        if key not in d: d[key] = f(x, k)
        return d[key]
    return g

for m in (2, 3):
    T = basis(m); c = rng.normal(size=(4, 4, len(T))); c -= c.swapaxes(0, 1)
    d = rng.normal(size=(4, 4, 4, len(T))); d -= d.swapaxes(0, 1)
    A = lambda i, x: np.tensordot(0.5*np.einsum('ka,k->a', c[:, i], x)+np.einsum('kla,k,l->a', d[:, i], x, x), T, 1)
    F = lambda P: np.tensordot(c[P], T, 1)
    for h in (0.1, 0.05, 0.025):
        g = cached(lambda x, k: link(A, h, x, k)); r = [charge(lambda P: C(g, P))/h**4/charge(F)]
        r += [2*S(g, P)/h**4/pr(F(P), F(P)) for P in planes]
        r += [pr(C(g, P), C(g, Q))/h**4/pr(F(P), F(Q)) for P, Q in it.combinations(planes, 2)]
        print("2) SU(%d) h=%.3f  Q: %.5f  largest |ratio-1|: %.1e" % (m, h, r[0], max(abs(np.array(r)-1))))
    assert max(abs(np.array(r)-1)) < 0.05
    def haar(x, k):
        q, t = np.linalg.qr(rng.normal(size=(m, m))+1j*rng.normal(size=(m, m)))
        q = q*(np.diag(t)/abs(np.diag(t))); return q/np.linalg.det(q)**(1/m)
    U = cached(haar); worst = 0
    for _ in range(40):
        p = rng.permutation(4); s = rng.choice([-1, 1], 4)
        def pull(x, k):
            y = sum(s[q]*x[q]*E[p[q]] for q in range(4))
            return U(y, p[k]) if s[k] == 1 else H(U(y-E[p[k]], p[k]))
        for P in planes:
            a, b = p[P[0]], p[P[1]]; e = s[P[0]]*s[P[1]]*(1 if a < b else -1); R = (min(a, b), max(a, b))
            v = [pr(C(pull, P), C(pull, Q)) for Q in planes]
            for Q, z in zip(planes, v):
                a, b = p[Q[0]], p[Q[1]]; f = s[Q[0]]*s[Q[1]]*(1 if a < b else -1)
                worst = max(worst, abs(z-e*f*pr(C(U, R), C(U, (min(a, b), max(a, b))))))
            worst = max(worst, abs(S(pull, P)-S(U, R)))
        det = round(np.linalg.det(s[:, None]*E[p]))
        worst = max(worst, abs(charge(lambda P: C(pull, P))-det*charge(lambda P: C(U, P))))
    print("3) SU(%d) covariance, largest deviation %.1e" % (m, worst)); assert worst < 1e-12
```

</details>

### Confirmation

- [x] Every reference is real and was opened by me or my agent; no number, citation or quote is invented.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.