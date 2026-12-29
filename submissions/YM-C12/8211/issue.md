### Problem

PC-141 Yang–Mills existence and mass gap (https://openrsi.foundation/openrsi-physics/#commons/p/PC-141), block YM-C12 (https://openrsi.foundation/openrsi-physics/yang-mills/YM-C12/)

### Which open part does this address?

YM-C12, the upper half of the leading-rate milestone −b⁻¹ log m_lat(b) → 12π²/(11N_c): liminf ≥ 12π²/(11N_c) as b → ∞ through all couplings. The lower bound on the gap and the power b^(51/121) are not addressed.

### Earlier submissions this builds on

- https://github.com/OpenRSI-Foundation/physics-commons/issues/6542 and https://github.com/OpenRSI-Foundation/physics-commons/issues/6476 — upper bounds of order b^(−1/2) on the full gap for every large b. Here the bound is exponential in b with the rate predicted by asymptotic freedom. Those results do not use the OpenAI construction; this one does.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/4310 and https://github.com/OpenRSI-Foundation/physics-commons/issues/4770 — box tests for the gap. The corollary gives the exponentially large box size that such tests need at weak coupling.

### Result

For four-dimensional Wilson lattice gauge theory with group SU(N_c) and weight exp(b Σ Re Tr U_p), and for every ε > 0, every sufficiently large b and every translation-invariant, reflection-positive infinite-volume Gibbs state satisfy

```math
m_{\rm lat}(b)\le\exp\Big[-\Big(\frac{12\pi^2}{11N_c}-\varepsilon\Big)b\Big].
```

The rate is 5.383 for SU(2) and 3.589 for SU(3). The same holds for every compact group with simple Lie algebra, and for the transfer matrix on all sufficiently large even spatial tori. The proof relies on internal lemmas of the pinned Lean source of the OpenAI construction, whose statements were read but not recompiled.

### Claim

partial result

### Checker verdict

```json
no checking program for this problem
```

### Materials

The complete proof and the check script are in this issue, in the Notes under "Full proof" and "Check script". There is no separate repository.

### AI trajectory

No full trajectory is attached.

### Sources used

- https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464 (Lean files listed in the references of the proof)
- https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317 (cited files compared with the October version; the code agrees)
- https://github.com/DrEli7/yang-mills-lattice-notes/blob/18351fe44cc367ed89c6f04cd7cbbfc1679e993f/notes/running.tex (the method of Gaussian comparison, and the same rate conditional on unproved blocking hypotheses)
- https://www.math.utoronto.ca/mccann/assignments/477/Sidak67.pdf (Šidák 1967, Corollary 1)
- https://github.com/OpenRSI-Foundation/physics-commons/issues/4310, https://github.com/OpenRSI-Foundation/physics-commons/issues/4770, https://github.com/OpenRSI-Foundation/physics-commons/issues/6476, https://github.com/OpenRSI-Foundation/physics-commons/issues/6542 (catalogue records)
- https://openrsi.foundation/openrsi-physics/#yang-mills (blocks YM-A4, YM-C5, YM-C12)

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

**Limits.** Upper bound only: no positivity of the gap, no uniqueness of the vacuum, no two-loop factor. The input (S1)–(S4) paraphrases compiled statements and definitions of the Lean source; these were read, not recompiled, and the deduction from them is not formalized. If one of these statements is misread or fails, the theorem is conditional on it. The analytic part is self-contained. No independent review has been made.

**Credit.** The Gaussian-box method and the conditional form of the rate are due to DrEli7 (reference 1). New here: the hypotheses are read off from the source, trajectories from every large bare coupling are supplied (Lemma 1), and the proof is written out for the definitions of the source.

## Full proof

**What is proved.** For $`SU(N_c)`$ with weight $`\exp(b\sum_\square\mathrm{Re\,Tr}\,U_\square)`$ and for every $`\varepsilon>0`$ there is $`b(\varepsilon)`$ such that for **every** $`b\ge b(\varepsilon)`$ and **every** translation-invariant, reflection-positive infinite-volume Gibbs state

```math
m_{\rm lat}(b)\;\le\;\exp\Big[-\Big(\frac{12\pi^2}{11N_c}-\varepsilon\Big)b\Big].
```

The rate is $`5.383`$ for $`SU(2)`$ and $`3.589`$ for $`SU(3)`$. The same holds for every compact gauge group with simple Lie algebra, with its own one-loop constant, and for the transfer matrix on all sufficiently large spatial tori.

**What is not proved.** No lower bound on the gap, no uniqueness of the vacuum, and no control of the factor $`b^{51/121}`$ in the two-loop form of YM-C12. The ultraviolet input consists of internal lemmas of the pinned Lean source of the OpenAI construction. I read their statements and definitions and did not recompile them. No continuum limit is used.

**Relation to earlier work.** The method, a comparison of a blocked lattice measure with Gaussian fields in open boxes, is that of DrEli7 [1], who derives the same rate for every large coupling *conditionally* on hypotheses about a blocking scheme; [1] states that these hypotheses are not proved there. The new point is that the hypotheses needed for the gap bound can be read off from compiled statements of the Lean source, including a renormalization trajectory that starts exactly at each prescribed large bare coupling (Section 2). The analytic part (Sections 3–6) is written out in full, in a shorter form adapted to the definitions of the source. Among the accepted entries of the collection that I found, the best upper bounds on the full gap for every large $`b`$ are powers of $`b`$ (#6542, #6476: $`m_{\rm lat}\le Cb^{-1/2}`$).

#### 1. Setting and theorem

Let $`G\subset U(\mathsf m)`$ be closed with simple nonabelian Lie algebra $`\mathfrak g`$, $`d=\dim\mathfrak g`$. For $`u\in G`$ put

```math
|u|=\|u-1\|_{HS}/\sqrt{\mathsf m}\in[0,2],\qquad 1-\tfrac1{\mathsf m}\mathrm{Re\,tr}\,u=\tfrac12|u|^2 .
```

The Wilson weight at coupling $`\beta`$ is $`\exp[-\frac\beta2\sum_\square|U_\square|^2]`$; for $`SU(N_c)`$ it is the weight above with $`\beta=N_cb`$. On $`\mathfrak g`$ use the norm $`|X|^2=-\frac1{\mathsf m}\mathrm{tr}X^2`$, let $`-C_{\mathfrak g}|X|^2`$ be the Killing form, and set

```math
\kappa=\frac{11C_{\mathfrak g}}{24\pi^2},\qquad \kappa_{SU(N_c)}=\frac{11N_c^2}{12\pi^2}.
```

A *state* is a Gibbs (DLR) measure $`\omega`$ of the Wilson action at coupling $`\beta`$, invariant under translations and reflection positive about the planes $`x_0=0`$ and $`x_0=\frac12`$, either on $`\mathbb Z^4`$ or on $`\mathbb Z\times(\mathbb Z/P)^3`$. Every local limit of periodic boxes with even sides at the fixed coupling $`\beta`$ is a state on $`\mathbb Z^4`$. (Reflection positivity of the Wilson action is block YM-A4 of the collection.) The vacuum state of the transfer matrix on an even spatial torus is a state on $`\mathbb Z\times(\mathbb Z/P)^3`$. Reconstruction from the gauge-invariant bounded local functions gives a Hilbert space $`\mathcal H`$ and the time translation $`T=e^{-H}`$, $`0\le T\le1`$. Put $`m_{\rm lat}(\omega)=\inf(\mathrm{spec}H\setminus\{0\})`$. If the vacuum is simple this is the gap of YM-C5 and YM-C12.

**Theorem.** For every $`\varepsilon>0`$ there is $`\beta(\varepsilon)`$ such that for every $`\beta\ge\beta(\varepsilon)`$:

(a) every state $`\omega`$ on $`\mathbb Z^4`$ satisfies $`m_{\rm lat}(\omega)\le\exp[-(\kappa^{-1}-\varepsilon)\beta]`$;

(b) there is $`P_0(\beta)`$ such that the vacuum state on $`\mathbb Z\times(\mathbb Z/P)^3`$ satisfies the same bound for all even $`P\ge P_0(\beta)`$.

For $`SU(N_c)`$, $`\beta/\kappa=\frac{12\pi^2}{11N_c}\,b`$.

**Corollary (size of a finite-volume test).** Suppose a criterion certifies $`m_{\rm lat}\ge c/R`$ at coupling $`b`$ from data in boxes of side $`R`$, with $`c`$ independent of $`b`$. Then for every $`\varepsilon>0`$ and all large $`b`$ the criterion can only succeed if $`R\ge\exp[(\frac{12\pi^2}{11N_c}-\varepsilon)b]`$.

This applies to the tests by ratios of partition functions in #4310 and #4770. A conditional version is in [1].

#### 2. Input from the Lean source

All names refer to the pinned October source of the OpenAI construction (commit `3456e5e7`). A *level* $`m`$ carries an odd integer $`D_m=L_0\cdots L_{m-1}`$ with odd $`L_i\ge3`$, a number $`s_m=\log D_m`$, a *stage* $`J(m)\in\mathbb N`$, and the reference coupling

```math
\hat\beta_m=\mathsf b+\kappa s_m ,\qquad \mathsf b>1 .
```

A stage $`j`$ carries constants $`c_0,c_1,\rho,\sigma,C>0`$ (`Stage`: `direct`, `linear`, `relaxation`, `width`, `paths`) and a number $`\mathrm{drift}_j`$. At level $`m`$ put

```math
M=\exp[(\log\log\hat\beta_m)^2],\qquad \mathsf t=\hat\beta_m^{-1/2}M .
```

**(S1) Choice of the schedule.** (`trident`, `Paid`, `Large`, `Wait.engine`, `Fits`.) The stage constants are fixed first. Then for every function $`B:\mathbb N\to\mathbb R`$, which may depend on them, there is a schedule with

```math
\hat\beta_m\ge B(J(m+1))\quad\text{for all }m .\tag{2.1}
```

It has the following properties: $`J`$ is nondecreasing, $`J(m+1)\le J(m)+1`$ and $`J(m)\to\infty`$; the $`L_i`$ are nondecreasing; $`\log L_m/s_m\to0`$; $`\mathrm{drift}_{J(m+1)}/\log L_m\le\delta_m:=J(m+1)^{-2}`$ and $`\le\kappa/4`$. The periods $`L_p^{\rm per}`$ include, beyond any bound, multiples of any given integer (`AsDivisors`). In `trident` the function $`B`$ is the field `betaEntry` of the delays $`T_0`$; these are chosen after the stage constants, and the final delays dominate $`T_0`$.

**(S2) Trajectories.** (`enroll`, `Arc`, `Arc.bought`.) For all $`m\le N`$ and all $`p`$ there are $`\ell\le r`$ and, for every $`x\in[\ell,r]`$, densities $`u_i`$ on the torus of side $`n_i=L^{\rm per}_pD_i`$, $`m\le i\le N`$, with couplings $`\beta_i(x)\in[\frac12\hat\beta_i,2\hat\beta_i]`$ such that

* $`u_N=\exp[-\frac x2\sum|U_\square|^2]`$ and $`\beta_N(x)=x`$: the trajectory starts at the bare coupling $`x`$;
* $`u_i`$ is the image of $`u_{i+1}`$ under a probability kernel $`\mathcal K_i`$, and $`|\beta_{i+1}-\beta_i-\kappa\log L_i|\le\mathrm{drift}_{J(i+1)}`$;
* $`\beta_m(\ell)=\frac34\mathsf b+\frac58\kappa s_m`$ and $`\beta_m(r)=\frac54\mathsf b+\frac32\kappa s_m`$;
* each $`u_i`$ has the form (S4).

**(S3) Kernel.** (`StepData.density`, `BlockControl`, `knows_site`, `knows_bond`.) Given the fine field, $`\mathcal K_i`$ draws a tag at each coarse site, then a tag at each coarse link depending on the tags of its two ends, and then the coarse link variable, all independently apart from the stated dependence. The laws at a coarse site or link depend only on fine links within distance $`10(J(i+1)+3)L_i`$ of the corresponding fine points. The kernel is covariant under gauge transformations, coarse translations and signed permutations of the axes, coarse sites being embedded by $`y\mapsto L_iy`$.

*Consequence.* Let $`\mathcal K`$ be the composite kernel from level $`N`$ to level $`m`$ and $`D=D_N/D_m`$. If $`Y`$ depends on the coarse links of one plaquette at $`y`$, then $`\mathcal K^*Y`$ depends only on fine links within distance $`KD`$ of $`Dy`$, where

```math
K=2+\sum_{k\ge0}3^{-k}\big(10(J(m)+k+4)+3\big)\le15J(m)+80 ,
```

since $`D_{m+k}/D_m\ge3^k`$. If $`y,y'`$ are more than $`2K`$ apart, the random choices behind $`Y`$ and $`Y'`$ are disjoint, so $`\mathcal K^*(YY')=\mathcal K^*(Y)\,\mathcal K^*(Y')`$.

**(S4) Form of the density.** (`Rep.eval`, `Lawful`, `PathData`, `Activities`.) Fix level $`m`$, write $`\beta'=\beta_m(x)`$, $`J(m)=j`$, let $`V`$ be the number of sites, and call a plaquette *good* if $`|U_f|\le\mathsf t`$. Then

```math
u_m(U)=\exp\big[vV-A(U)-E(U)\big]\cdot\mathrm{gas}(U).
```

Here $`A`$ is the average over the $`384`$ signed permutations $`s`$ of the axes of $`A_0(s\cdot U)`$, with

```math
A_0(U)=\beta'\sum_f\Big[\mathrm{cl}(|U_f|)+\tfrac12\chi_f(U)|\ell_f(U)|^2\Big]+\text{(cubic, quartic and quadratic loop terms)},
```

```math
\mathrm{cl}(s)=\tfrac12c_0s^2\ (s\le\mathsf t),\quad \mathrm{cl}(s)=c_1\mathsf ts\ (s>\mathsf t),\qquad
\ell_f(U)=\sum_ia_i\,\mathrm{Ad}(U_{\gamma_i})\,k(U_{f_i}).
```

$`k(u)\in\mathfrak g`$ is the projection of $`\frac12(u-u^*)`$, so $`|k(u)|\le|u|`$ and $`k(e^X)=X+O(|X|^3)`$. The rows $`(a_i,\gamma_i,f_i)`$ depend on the orientation of $`f`$ only, $`\gamma_i`$ is a path from the site of $`f`$ to that of $`f_i`$, and $`\sum_i|a_i|e^{\sigma|\gamma_i|}\le C`$. The selector $`\chi_f\in\{0,1\}`$ equals $`1`$ iff $`|U_{f'}|\le\mathsf t\,e^{\mathrm{dist}(f,f')/\rho}`$ for all $`f'`$. With $`\Lambda_{PP'}=\sum_{i:f_i\parallel P'}a_i`$ for a face of orientation $`P`$, the normalization `metric_zero` is

```math
c_0\,\mathbf 1+\Lambda^{\mathsf T}\Lambda=\mathbf 1 .\tag{2.2}
```

The loop terms of order $`k=2,3,4`$ vanish unless all plaquettes they contain are good, and are then bounded per site by $`\Lambda_2\mathsf t^2`$, $`\beta'C\mathsf t^3`$, $`\beta'C\mathsf t^4`$ with $`\Lambda_2\le2M`$. Moreover $`|E|\le\hat\beta_m^{-11/10}V`$ and $`|\mathrm{gas}|\le\exp(e^{-M^{1/5}}V)`$, while $`\mathrm{gas}=1`$ if all plaquettes are good.

**Lemma 1 (every large coupling is reached).** Let $`0<\varepsilon<\frac18`$ and fix a schedule as in (S1). For all large $`N`$ there is $`m=m(N)\le N`$ with $`m(N)\to\infty`$ and

```math
\varepsilon s_N\le s_m\le2\varepsilon s_N,\qquad[\kappa s_N,\kappa s_{N+1}]\subset[\ell,r]\ \text{ for every }p .
```

*Proof.* By (S2) and (S1), for every $`x\in[\ell,r]`$, $`|x-\beta_m(x)-\kappa(s_N-s_m)|\le\delta_m(s_N-s_m)`$, because $`\delta_i`$ is nonincreasing. Hence

```math
\ell\le\tfrac34\mathsf b+\tfrac58\kappa s_m+(\kappa+\delta_m)(s_N-s_m),\qquad r\ge\tfrac54\mathsf b+\tfrac32\kappa s_m+(\kappa-\delta_m)(s_N-s_m).
```

Fix $`m_1`$ with $`\delta_{m_1}\le\kappa\varepsilon/8`$ and let $`m`$ be the least integer $`\ge m_1`$ with $`s_m\ge\varepsilon s_N`$. For large $`N`$ we have $`\log L_N\le\frac\varepsilon4s_N`$, so $`s_m\le2\varepsilon s_N`$. Then $`\ell\le\kappa s_N`$ follows from $`\frac34\mathsf b+\delta_ms_N\le\frac38\kappa s_m`$, and $`r\ge\kappa s_{N+1}`$ from $`\kappa\log L_N+\delta_ms_N\le\frac12\kappa s_m`$. Both hold for large $`N`$. $`\square`$

#### 3. The coarse law and its reference measure

Fix a stage $`j`$. In Sections 3–5 "$`o(1)`$" means a quantity bounded by a function of $`\hat\beta=\hat\beta_m`$ that tends to $`0`$ as $`\hat\beta\to\infty`$ and depends only on $`j`$ and $`G`$. Constants $`C',c`$ depend only on $`j`$ and $`G`$. Let $`g=\beta'^{-1/2}`$, so $`g\le\sqrt2\,\hat\beta^{-1/2}`$, and

```math
w=\lceil(\log\hat\beta)^2\rceil,\qquad h=\lceil(\log\hat\beta)^8\rceil .
```

Powers of $`h`$ are $`o(M)`$ and $`gh^k=o(1)`$ for every $`k`$. Let $`\Lambda=(\mathbb Z/n)^4`$, $`n=n_m=L_p^{\rm per}D_m`$, $`V=n^4`$, with $`p`$ such that $`h\mid n`$. Put

```math
S(U)=\beta'\sum_f\mathrm{cl}(|U_f|)+\frac{\beta'}2\cdot\frac1{384}\sum_a\chi_a(U)|\ell_a(U)|^2 ,
```

where $`a`$ runs over all pairs (face, signed permutation) and $`\ell_a,\chi_a`$ are the transformed rows and selectors. By (S4)

```math
u_m\le e^{(v+o(1))V-S}\ \text{ everywhere},\qquad u_m\ge e^{(v-o(1))V-S}\ \text{ if all plaquettes are good},\tag{3.1}
```

because $`\beta'\mathsf t^3`$, $`\beta'\mathsf t^4`$ and $`M\mathsf t^2`$ are $`o(1)`$. Also $`u_m\ge0`$ everywhere, being the image of a positive density.

**Boxes.** Divide $`\Lambda`$ into boxes $`Q`$ of side $`h`$. A link or plaquette is internal if all its corners lie in one box. For a box let $`Q^\circ`$ be its sites at distance $`>2w`$ from the complement, let $`\ell_a^Q`$ contain only the terms of $`\ell_a`$ with $`|\gamma_i|\le w`$, and put

```math
S_Q=\beta'\sum_{f\subset Q}\mathrm{cl}(|U_f|)+\frac{\beta'}{768}\sum_{a\text{ at }Q^\circ}\chi_a|\ell_a^Q|^2,\qquad d\nu_Q=e^{-S_Q}dU_Q/Z_Q .
```

Since $`|U_{f'}|\le2\le\mathsf te^{\mathrm{dist}/\rho}`$ at distances above $`\rho\log(2/\mathsf t)\le w-4`$, the selectors in $`S_Q`$ depend on internal links only. The truncation changes $`\beta'|\ell_a|^2`$ by at most $`C'\hat\beta e^{-\sigma w}=o(1)`$. Dropping nonnegative terms,

```math
S\ge\sum_QS_Q-o(1)V .\tag{3.2}
```

**Comb gauge.** In $`Q`$ join the root corner to $`x`$ by moving first along axis $`0`$, then $`1`$, $`2`$, $`3`$. These paths form a tree. Let $`\tilde U_e`$ be the gauge-fixed field, equal to $`1`$ on the tree. The loop belonging to a link $`e`$ in direction $`\mu`$ bounds strips in the planes $`(\mu,\nu)`$, $`\nu>\mu`$, with at most $`3h`$ plaquettes, so

```math
|\tilde U_e|\le3h\max_{f\subset Q}|U_f| .\tag{3.3}
```

The variables on the links outside the tree are independent and Haar distributed under product Haar measure. Write $`\tilde U_e=\exp(gA_e)`$ near $`1`$ and $`F=d_1A`$ for the linear curl on internal plaquettes. Then $`A_e`$ is a sum of at most $`3h`$ of the values $`\pm F_f`$. Let $`\Gamma_Q`$ be the centered Gaussian law of $`A`$ with density proportional to $`e^{-\mathcal E_Q(A)}`$,

```math
\mathcal E_Q(A)=\frac{c_0}2\sum_{f\subset Q}|F_f|^2+\frac1{768}\sum_{a\text{ at }Q^\circ}|\lambda_a(F)|^2,\qquad\lambda_a(F)=\sum_{|\gamma_i|\le w}a_iF_{f_i}.
```

Under $`\Gamma_Q`$ the vector $`F`$ has covariance $`\le1/c_0`$, and each component of $`A_e`$ has variance $`\le9h^2/c_0`$.

**Lemma 2 (one box).** Let $`\mathcal B_Q=\{|U_f|\le gh^3\text{ for all }f\subset Q\}`$. Then $`\nu_Q(\mathcal B_Q^c)\le e^{-ch^6}`$, and for every gauge-invariant function $`\psi`$ of the links in $`Q`$ with $`0\le\psi\le e^{h^4}`$

```math
\int\psi\,d\nu_Q=e^{o(1)}\int_{\mathcal B_Q}\psi(e^{gA})\,d\Gamma_Q+O(e^{-ch^6}).
```

*Proof.* If $`|\tilde U_e|\le g`$ for all links outside the tree, then $`S_Q\le C'h^4`$; the Haar probability of this event is at least $`(cg)^{4dh^4}`$. So $`Z_Q\ge e^{-C'h^4\log\hat\beta}`$. If some $`|U_f|>gh^3`$, then $`S_Q\ge\frac{c_0}2h^6`$ when $`|U_f|\le\mathsf t`$, and $`S_Q\ge\beta'c_1\mathsf t^2\ge\frac{c_1}2M^2\ge h^6`$ otherwise. Since $`h^6\gg h^4\log\hat\beta`$, the first claim follows, also with the factor $`\psi\le e^{h^4}`$. On $`\mathcal B_Q`$ all internal plaquettes are good, because $`gh^3\le\mathsf t`$, so all selectors are $`1`$. By (3.3) $`|A_e|\le4h^4`$. Taylor expansion gives $`g^{-1}k(U_f)=F_f+O(gh^{8})`$, $`g^{-2}|U_f|^2=|F_f|^2+O(gh^{20})`$ and $`g^{-1}|\mathrm{Ad}(U_\gamma)k(U_f)-k(U_f)|=O(gwh^{8})`$ for $`|\gamma|\le w`$. Hence $`S_Q=\mathcal E_Q(A)+O(gh^{40})`$. The Haar density in the exponential chart is constant up to the factor $`\exp O(h^4g^2h^8)`$. The image of $`\mathcal B_Q`$ contains $`\{|F_f|\le\frac12h^3\ \forall f\}`$, whose complement has $`\Gamma_Q`$-probability at most $`e^{-ch^6}`$. Comparing the integrals of $`1`$ and of $`\psi`$ gives the claim. $`\square`$

**Lemma 3 (gluing).** $`\displaystyle\int_{\text{all plaquettes good}}e^{-S}dU\ \ge\ e^{-o(1)V}\prod_QZ_Q`$.

*Proof.* Consider the event that (i) every box lies in $`\mathcal B_Q`$, (ii) $`|A_e|\le1`$ for all links of $`Q`$ within distance $`5w`$ of the boundary of $`Q`$, and (iii) every link between two boxes satisfies $`|\tilde U_e|\le g`$ in the comb gauges of both boxes. Plaquettes that are not internal have $`|U_f|\le8g`$, so all plaquettes are good. On this event $`S-\sum_QS_Q\le o(1)V+C'(V/h^4)h^3w`$: the extra direct terms are at most $`32c_0`$ each. The extra rows sit within $`2w`$ of a box boundary; their terms with $`|\gamma_i|\le w`$ use only links within $`5w`$ of a boundary, where $`|k|\le8g`$, and the other terms are $`\le2Ce^{-\sigma w}\le g`$.

Given the internal fields, (iii) has Haar probability at least $`(cg^d)^{4h^3}`$ per box. By Lemma 2 and Šidák's inequality for centered Gaussian vectors, (i) and (ii) have $`\nu_Q`$-probability at least

```math
e^{o(1)}\big[(c/h)^{C'h^3w}-e^{-ch^6}\big]\ge e^{-C'h^3w\log h}.
```

The total loss per site is at most $`C'(w\log h+\log\hat\beta)/h+o(1)=o(1)`$. $`\square`$

**Lemma 4 (upper bound for the coarse law).** Let $`\omega`$ be a state at coupling $`\beta=x\in[\ell,r]`$, on $`\mathbb Z^4`$ or with $`P\ge2nD`$, and let $`\omega_{\mathsf B}`$ be its restriction to the links based in a cube $`\mathsf B`$ of side $`nD=n_N`$, regarded as a law on the torus of that side. Let $`\mathcal P=\omega_{\mathsf B}\mathcal K`$ and $`\mathcal P_{\rm ref}=\prod_Q\nu_Q\otimes(\text{Haar on links between boxes})`$. Then

```math
\mathcal P\le\exp\big[\big(o(1)+C_G\,\beta D^3/n\big)V\big]\;\mathcal P_{\rm ref}.
```

*Proof.* By the DLR equations the conditional law of the links in $`\mathsf B`$ given the others has a density $`\propto\exp[-\frac\beta2\sum|U_\square|^2]`$ over the plaquettes that meet them. It differs from the periodic Wilson density on the torus of side $`nD`$ only in $`O((nD)^3)`$ plaquettes, each bounded by $`2\beta`$. So $`\omega_{\mathsf B}\le e^{C_G\beta(nD)^3}\mu^{\rm per}`$ and $`\mathcal P\le e^{C_G\beta(nD)^3}\mu^{\rm per}\mathcal K`$. The law $`\mu^{\rm per}\mathcal K`$ has density $`u_m/\int u_m`$. By (3.1), (3.2) and Lemma 3 this is at most $`e^{o(1)V}\prod_Qe^{-S_Q}/Z_Q`$. Finally $`(nD)^3/V=D^3/n`$. $`\square`$

#### 4. Coarse two-point functions

Let $`f_y=(y,(1,2))`$ be the spatial plaquette of orientation $`(1,2)`$ at the coarse site $`y`$, and

```math
Y_y=\exp\big(-\beta'|k(U_{f_y})|^2\big)\in[0,1],\qquad \phi_y=\mathcal K^*Y_y .
```

Away from the seam, $`\phi_y`$ is a gauge-invariant local function of the fine field, $`\phi_y=\phi_0\circ(\text{translation by }Dy)`$, and $`\phi_y\circ\vartheta=\phi_{\vartheta y}`$ for the time reflection. For $`\zeta\in\mathbb Z^4`$ with $`|\zeta|>2K`$ put $`G_\omega(\zeta)=\omega(\phi_0\phi_\zeta)`$.

Let $`v_x=\mathrm{Var}_{\Gamma_Q}(F^c_{f_x})`$ and $`c_{x,x'}=\mathrm{Cov}_{\Gamma_Q}(F^c_{f_x},F^c_{f_{x'}})`$ for one color component $`c`$; the $`d`$ components are independent and identically distributed. Then

```math
\bar e_x(\zeta):=E_{\Gamma_Q}\big[e^{-|F_{f_x}|^2-|F_{f_{x+\zeta}}|^2}\big]=\big[(1+2v_x)(1+2v_{x+\zeta})-4c_{x,x+\zeta}^2\big]^{-d/2}.\tag{4.1}
```

**Lemma 5.** For fixed $`\zeta`$, as $`\hat\beta\to\infty`$ and $`\beta D^3/n\to0`$, $`G_\omega(\zeta)`$ minus the average of $`\bar e_x(\zeta)`$ over all $`x`$ with $`f_x,f_{x+\zeta}`$ in the same box tends to $`0`$, uniformly in all other data.

*Proof.* Let $`\psi_Q=\sum_x(Y_xY_{x+\zeta}-\bar e_x(\zeta))`$, summed over the $`x`$ with both plaquettes in $`Q`$. Under $`\mathcal P_{\rm ref}`$ the $`\psi_Q`$ are independent and $`|\psi_Q|\le h^4`$. On $`\mathcal B_Q`$, $`\psi_Q=\Psi(F)-E_{\Gamma_Q}\Psi+O(gh^{20})`$ with $`\Psi(F)=\sum_xe^{-|F_{f_x}|^2-|F_{f_{x+\zeta}}|^2}`$. Every $`F_f`$ occurs in at most two terms and $`|\partial_re^{-r^2}|\le1`$, so $`|\nabla\Psi|^2\le4h^4`$. Gaussian concentration with covariance $`\le1/c_0`$ and Lemma 2 give, for $`0<\tau\le1`$ and both signs,

```math
\log E_{\nu_Q}e^{\pm\tau\psi_Q}\le o(1)+2\tau^2h^4/c_0 .
```

With Lemma 4 and Jensen's inequality,

```math
\pm\frac\tau V E_{\mathcal P}\sum_Q\psi_Q\le\frac1V\log E_{\mathcal P}e^{\pm\tau\sum\psi_Q}\le o(1)+C_G\frac{\beta D^3}n+\frac{2\tau^2}{c_0}.
```

Choosing $`\tau`$ as the square root of the first two terms shows $`\frac1VE_{\mathcal P}\sum_Q\psi_Q\to0`$. All but a fraction $`O(|\zeta|/h)`$ of the $`x`$ occur. For all $`x`$ except a fraction $`O((K+|\zeta|)/n)`$ near the seam, (S3) and translation invariance of $`\omega`$ give $`E_{\mathcal P}[Y_xY_{x+\zeta}]=\omega(\phi_x\phi_{x+\zeta})=G_\omega(\zeta)`$. $`\square`$

**Infinite-lattice covariance.** The flat rows are finite measures $`\lambda_a`$ on (offset, orientation) with $`\sum|\lambda_a|e^{\sigma|z|}\le C`$. This set is compact in $`\ell^1`$. For a limit point let $`\mathsf H(q)`$, $`q\in\mathbb T^4`$, be the symbol on $`\mathbb C^6`$ (the coordinate planes) of $`c_0+\frac1{384}\sum_a\lambda_a^*\lambda_a`$. It is continuous, $`c_0\le\mathsf H\le C'`$, and by (2.2), which is preserved by the average over signed permutations, $`\mathsf H(0)=\mathbf 1`$. Let $`\Pi_q`$ be the orthogonal projection onto $`\{\eta(q)\wedge a:a\in\mathbb C^4\}`$, $`\eta_\mu(q)=e^{iq_\mu}-1`$, and define

```math
\hat c(q)=\big\langle e_{12},\Pi_q(\Pi_q\mathsf H(q)\Pi_q)^{-1}\Pi_qe_{12}\big\rangle,\qquad c(\zeta)=\int_{\mathbb T^4}\hat c(q)e^{iq\cdot\zeta}\frac{d^4q}{(2\pi)^4},\qquad v=c(0).
```

**Lemma 6.** If $`\hat\beta\to\infty`$ along a sequence for which the flat rows converge, then $`v_x\to v`$ and $`c_{x,x+\zeta}\to c(\zeta)`$, uniformly in $`x`$ at distance $`\ge\sqrt h`$ from the boundary of its box. Hence, if also $`\beta D^3/n\to0`$,

```math
G_\omega(\zeta)\to\big[(1+2v)^2-4c(\zeta)^2\big]^{-d/2}\qquad(|\zeta|>2K).\tag{4.2}
```

*Proof.* Let $`x`$ depend on $`\hat\beta`$ with distance $`\ge\sqrt h`$ from the boundary, and translate $`x`$ to $`0`$. Let $`\mathsf H_Q`$ be the quadratic form with $`\mathcal E_Q=\frac12\langle F,\mathsf H_QF\rangle`$ and let $`u=\delta_{f_0}`$. The function $`F_Q=\mathrm{Cov}(F_\cdot,F_{f_0})`$ is the unique maximizer of $`2\langle u,F\rangle-\langle F,\mathsf H_QF\rangle`$ among curls on $`Q`$. As $`\mathsf H_Q\ge c_0`$, $`\|F_Q\|_2\le1/c_0`$. Let $`F_*`$ be a weak limit in $`\ell^2`$ of the $`F_Q`$ extended by $`0`$. It is closed on $`\mathbb Z^4`$. A closed $`\ell^2`$ two-form is an $`\ell^2`$ limit of curls of finitely supported fields, because the kernel of $`\eta(q)\wedge`$ on two-forms is $`\eta(q)\wedge\mathbb C^4`$ for $`q\ne0`$. Since $`w\ll\sqrt h`$ and the rows converge in $`\ell^1`$, each fixed row applied to $`F_Q`$ converges to the row applied to $`F_*`$. By Fatou's lemma $`\langle F_*,\mathsf HF_*\rangle\le\liminf\langle F_Q,\mathsf H_QF_Q\rangle`$. Testing with a fixed finitely supported curl gives the opposite inequality for the maxima. So $`F_*`$ is the unique maximizer of the limiting problem, whose components are $`v`$ and $`c(\zeta)`$. As every subsequence has the same limit, the convergence follows. The points $`x`$ closer than $`\sqrt h`$ to the boundary are a fraction $`O(h^{-1/2})`$ and $`0\le\bar e_x\le1`$. Now use Lemma 5 and (4.1). $`\square`$

**Lemma 7.** For every $`l_0`$ there are $`y\in\mathbb Z^3`$ and $`l>l_0`$ with $`c(l,y)\ne0`$.

*Proof.* Since $`\mathsf H(0)=\mathbf 1`$ and $`\eta(q)/|\eta(q)|\to i\,n`$ when $`q\to0`$ in the direction $`n`$, $`\hat c(q)\to|\iota_ne_{12}|^2=n_1^2+n_2^2`$. Suppose $`c(l,y)=0`$ for all $`y`$ and all $`l>l_0`$. As $`c(-\zeta)=c(\zeta)`$, this also holds for $`l<-l_0`$. Hence for almost every spatial momentum $`\vec q`$ the function $`q_0\mapsto\hat c(q_0,\vec q)`$ is a trigonometric polynomial of degree at most $`l_0`$. As $`\hat c`$ is continuous away from $`q=0`$, this holds for all $`\vec q\ne0`$, with coefficients bounded by $`1/c_0`$. Take $`\vec q=(\epsilon,0,0)`$, $`\epsilon\to0`$. Along a subsequence the polynomials converge uniformly in $`q_0`$ to a trigonometric polynomial $`R`$. At $`q_0=0`$ the approach is in the spatial direction $`1`$, so $`R(0)=1`$. For $`q_0\ne0`$, $`R(q_0)=\hat c(q_0,0,0,0)`$, which tends to $`0`$ as $`q_0\to0`$, because the approach is then in the time direction. This contradicts the continuity of $`R`$. $`\square`$

#### 5. The gap bound at a fixed stage

**Proposition.** For every stage $`j`$ there are $`B_0(j)`$, $`\eta(j)>0`$ and $`\mathsf A(j)<\infty`$ with the following property. Let $`J(m)=j`$, $`\hat\beta_m\ge B_0(j)`$, $`D=D_N/D_m`$, and let $`\beta\in[\ell,r]`$ for all $`p`$. By (S1) there is $`p`$ for which $`n=L_p^{\rm per}D_m`$ is a multiple of $`h`$ and $`\beta D^3/n\le\eta(j)`$; fix one. Then every state $`\omega`$ on $`\mathbb Z^4`$ at coupling $`\beta`$, and the vacuum state for every even $`P\ge2nD`$, satisfies $`m_{\rm lat}(\omega)\le\mathsf A(j)/D`$.

*Proof.* Let $`K=15j+80`$. *Claim:* there are $`B_0`$, $`\eta>0`$, $`l_1`$ and $`c_*>0`$, depending on $`j`$ only, such that in all these cases there are $`y\in\mathbb Z^3`$ and $`2K+2<l<l'\le l_1`$ with

```math
|G_\omega(l,y)-G_\omega(l',y)|\ge c_* .\tag{5.1}
```

Otherwise there is for every $`i`$ a case with $`\hat\beta\ge i`$ and $`\beta D^3/n\le1/i`$ in which $`|G_\omega(l,y)-G_\omega(l',y)|<1/i`$ whenever $`2K+2<l<l'\le i`$ and $`|y|\le i`$. Pass to a subsequence along which the flat rows converge. By (4.2) $`|c(l,y)|=|c(l',y)|`$ for all $`y`$ and all $`l,l'>2K+2`$. As $`\hat c`$ is integrable, $`c(l',y)\to0`$ for $`l'\to\infty`$. So $`c(l,y)=0`$ for all $`y`$ and $`l>2K+2`$, contrary to Lemma 7.

Now let $`k=K+1`$. The function $`\phi_{(k,y)}`$ is supported at positive times. Let $`\psi_y\in\mathcal H`$ be its vector; $`\|\psi_y\|\le1`$. By reflection covariance and translation invariance

```math
G_\omega(l,y)=\omega\big(\phi_{(-k,0)}\,\phi_{(l-k,y)}\big)=\big\langle\psi_0,T^{(l-2k)D}\psi_y\big\rangle .
```

If $`m_{\rm lat}(\omega)\ge\mathcal M`$, then $`T`$ has no spectrum in $`(e^{-\mathcal M},1)`$, so $`\|T^r-T^{r'}\|\le e^{-\mathcal Mr}`$ for $`1\le r\le r'`$. With (5.1) and $`l-2k\ge1`$, $`c_*\le e^{-\mathcal MD}`$. So $`\mathcal M\le D^{-1}\log(1/c_*)`$, and $`\mathsf A(j)=1+\log(1/c_*)`$ suffices. $`\square`$

#### 6. Proof of the Theorem

The numbers $`B_0(j)`$ and $`\mathsf A(j)`$ depend only on the stage constants. By (S1) there is a schedule satisfying (2.1) with

```math
B(j)=\max_{i\le j}\big(B_0(i)+\log\mathsf A(i)\big).
```

As $`J(m)\le J(m+1)`$, this gives $`\hat\beta_m\ge B_0(J(m))`$ and $`\log\mathsf A(J(m))\le\hat\beta_m=\mathsf b+\kappa s_m`$ for all $`m`$. Let $`0<\varepsilon'<\frac18`$, let $`\beta`$ be large, and let $`N`$ be determined by $`\kappa s_N\le\beta<\kappa s_{N+1}`$. With $`m=m(N)`$ from Lemma 1 for $`\varepsilon'`$, $`\beta\in[\ell,r]`$ for every $`p`$. The numbers $`N`$, $`m`$ and the chosen $`n`$ depend on $`\beta`$ only, and $`P_0(\beta)=2nD`$. The Proposition gives

```math
-\log m_{\rm lat}(\omega)\ge s_N-s_m-\log\mathsf A(J(m))\ge s_N-(1+\kappa)s_m-\mathsf b\ge\big(1-2(1+\kappa)\varepsilon'\big)s_N-\mathsf b .
```

Since $`s_{N+1}/s_N\to1`$, $`s_N\ge(1-\varepsilon')\beta/\kappa`$ for large $`\beta`$. As $`\varepsilon'`$ is arbitrary, the Theorem follows. The schedule does not appear in the statement; it only serves to analyse the Wilson measure at the given $`\beta`$. For the Corollary combine $`c/R\le m_{\rm lat}`$ with the Theorem. $`\square`$

#### 7. Remarks and checks

1. **Why every coupling.** One run of the construction has growing block sizes, and its couplings leave growing gaps. For a coupling in a gap the trajectory is followed only down to the level $`m(N)`$, where it is still inside the band and weakly coupled. The distance $`D_N/D_{m(N)}=D_N^{1-O(\varepsilon)}`$ is enough for the leading rate, but not for the two-loop factor.
2. **What would be needed for the other half.** A lower bound of the same rate is the lattice form of the mass-gap problem and is open.
3. **Numerical checks.** (i) The strip bound behind (3.3) holds for random $`SU(2)`$ fields on boxes of side $`3`$ and $`4`$. (ii) For a sample symbol satisfying (2.2) with $`c_0=0.05`$ and shifted and mixed rows, $`\hat c\to1`$ and $`\to0`$ for $`q\to0`$ in the directions $`1`$ and $`0`$. The covariances at the centre of open boxes of side $`8,12,16`$ are $`v=1.0907,\,0.9954,\,0.9946`$, against $`0.9945`$ from the symbol on a momentum grid with $`24^4`$ points; $`c(1,0)=0.0594,\,0.0498,\,0.0496`$, against $`0.0496`$. (iii) The inclusion of Lemma 1 holds in 200 simulated schedules with random drifts. These are consistency checks and not part of the proof.
4. **Reliance on the source.** (S1)–(S4) are statements and definitions of the source as I read them. The consequence in (S3), Lemma 1 and everything after it are proved here and are not formalized.

#### References

1. DrEli7, *Neutral states and the size of a mass-gap test at weak coupling*, GitHub repository `yang-mills-lattice-notes`, file `running.tex` in `notes`, commit `18351fe`, 24 December 2026.
2. OpenAI, Lean source of the construction of continuum Yang–Mills theory, October 2026, commit `3456e5e7`. Files used, under `YM/`: `FullVolume/{Trident,Rods,Arc}.lean`, `Shoot/{Criteria,Reach}.lean`, `Price/{Intent,Length}.lean`, `Lattice/Scale.lean`, `RG/{History,PathActions,Masks,Activities,ActivityBounds,Patch,Block,Push}.lean`, `Push/GRID_APPROXIMATION/Cone.lean`, `PhysicalNext/RG_NEXT_COMPLETE_REPEATABLE_NONLINEAR_STEP/Pane/Divisors.lean`, `AnalyticBridge/LOCAL_GAUSSIAN_MULTIPLIER/Hard.lean`.
3. OpenRSI Physics Commons, issues #4310, #4770, #6476, #6542.
4. Z. Šidák, *Rectangular confidence regions for the means of multivariate normal distributions*, J. Amer. Statist. Assoc. 62 (1967) 626–633.

## Check script

<details><summary>check.py (NumPy, runs in a few seconds; consistency checks only)</summary>

```python
import numpy as np, itertools
rng=np.random.default_rng(1); PL=[(m,n) for m in range(4) for n in range(m+1,4)]
# (i) strip bound behind (3.3), random SU(2) fields as unit quaternions
def rq(s):
    v=rng.normal(size=3)*s; a=np.linalg.norm(v); return np.r_[np.cos(a),np.sin(a)/a*v]
mul=lambda a,b: np.r_[a[0]*b[0]-a[1:]@b[1:],a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]
inv=lambda a: np.r_[a[0],-a[1:]]
ch=lambda a: np.sqrt((1-a[0])**2+a[1:]@a[1:])
def st(x,m): y=list(x); y[m]+=1; return tuple(y)
for H,s in [(3,.2),(4,.05),(4,.6)]:
    sites=list(itertools.product(range(H),repeat=4)); U={(x,m):rq(s) for x in sites for m in range(4) if x[m]<H-1}; h={}
    for x in sites:
        p=np.array([1.,0,0,0]); y=(0,0,0,0)
        for m in range(4):
            for _ in range(x[m]): p=mul(p,U[y,m]); y=st(y,m)
        h[x]=p
    pl=lambda x,m,n: mul(mul(U[x,m],U[st(x,m),n]),mul(inv(U[st(x,n),m]),inv(U[x,n])))
    for (x,m),u in U.items():
        strip=[pl(tuple([x[i] if i<n else 0 for i in range(n)]+[k]+[0]*(3-n)),m,n) for n in range(m+1,4) for k in range(x[n])]
        assert len(strip)<=3*H and ch(mul(mul(h[x],u),inv(h[st(x,m)])))<=sum(map(ch,strip))+1e-10
print("(i) strip bound holds")
# (ii) sample rows satisfying (2.2): symbol, infinite lattice, open boxes
c0,a,b=.05,.3,.25; r=np.sqrt(1-c0); nx=[1,2,3,4,5,0]; i12=PL.index((1,2)); E=np.eye(4,dtype=int)
zs=[(1,0,0,0),(0,1,0,1),(0,0,1,0),(1,0,0,1),(0,1,0,0),(0,0,0,1)]; ee=[(0,1,0,0),(1,0,0,0),(0,0,0,1),(0,0,1,0),(1,0,0,0),(0,1,0,0)]
def sym(p):
    e=lambda z: np.exp(1j*(p@np.array(z))); lam=np.zeros((len(p),6,6),complex); d1=np.zeros((len(p),6,4),complex); q=np.exp(1j*p)-1
    for i,(m,n) in enumerate(PL):
        lam[:,i,i]+=r*(1-a+a*e(zs[i])); lam[:,i,nx[i]]+=b*(e(ee[i])-1); d1[:,i,n]+=q[:,m]; d1[:,i,m]-=q[:,n]
    dh=np.conj(np.swapaxes(d1,1,2)); Hm=c0*np.eye(6)+np.conj(np.swapaxes(lam,1,2))@lam
    return (d1@np.linalg.solve(dh@Hm@d1+q[:,:,None]*np.conj(q)[:,None,:],dh))[:,i12,i12].real
k=2*np.pi*(np.arange(24)+.5)/24; P=np.stack(np.meshgrid(k,k,k,k,indexing='ij'),-1).reshape(-1,4)
chat=np.concatenate([sym(P[j:j+20000]) for j in range(0,len(P),20000)])
print("(ii) symbol near 0, direction 1 and 0:",sym(np.array([[0,1e-3,0,0],[1e-3,0,0,0]])).round(5))
print("     grid: v, c(1,0) =",chat.mean().round(4),np.mean(chat*np.cos(P[:,0])).round(4))
def sh(F,z,t=False):
    G=np.zeros_like(F); A=tuple(slice(0,F.shape[m]-z[m]) for m in range(4)); B=tuple(slice(z[m],None) for m in range(4))
    if t: G[B]=F[A]
    else: G[A]=F[B]
    return G
def box(S):
    I=np.indices((S,)*4); em=[(I[m]<S-1)*1. for m in range(4)]; fm=[em[m]*em[n] for m,n in PL]
    an=np.prod([(I[m]>=1)&(I[m]<S-2) for m in range(4)],axis=0); Z=lambda n: [np.zeros((S,)*4) for _ in range(n)]
    d=lambda A:[fm[i]*(A[m]+sh(A[n],E[m])-sh(A[m],E[n])-A[n]) for i,(m,n) in enumerate(PL)]
    def dT(F):
        A=Z(4)
        for i,(m,n) in enumerate(PL): f=fm[i]*F[i]; A[m]+=f-sh(f,E[n],1); A[n]+=sh(f,E[m],1)-f
        return [em[m]*A[m] for m in range(4)]
    def Hop(F):
        o=[c0*fm[i]*F[i] for i in range(6)]
        for i in range(6):
            w=an*(r*((1-a)*F[i]+a*sh(F[i],zs[i]))+b*(sh(F[nx[i]],ee[i])-F[nx[i]])); o[i]+=r*((1-a)*w+a*sh(w,zs[i],1)); o[nx[i]]+=b*(sh(w,ee[i],1)-w)
        return [fm[i]*o[i] for i in range(6)]
    x=(S//2-1,)+(S//2,)*3; u=Z(6); u[i12][x]=1; dot=lambda X,Y: sum((s*t).sum() for s,t in zip(X,Y))
    A=Z(4); R=dT(u); p=R; rr=dot(R,R)
    while rr>1e-16:
        q=dT(Hop(d(p))); al=rr/dot(p,q); A=[s+al*t for s,t in zip(A,p)]; R=[s-al*t for s,t in zip(R,q)]; rn=dot(R,R); p=[s+rn/rr*t for s,t in zip(R,p)]; rr=rn
    f=d(A)[i12]; return f[x].round(4),f[(x[0]+1,)+x[1:]].round(4)
for S in (8,12,16): print("     box",S,box(S))
# (iii) inclusion of Lemma 1 for random drifts
kap,bar,ep,n=.6,50.,.12,6000; J=4+np.arange(n)//25; L=np.log(2*np.floor(np.exp(3+.003*J))+1); s=np.r_[0,np.cumsum(L)]; dm=np.minimum(kap/4,1/J**2.); N=n-2
m=next(i for i in range(n) if s[i]>=ep*s[N] and dm[i]<=kap*ep/8); ok=s[m]<=2*ep*s[N]
for t in range(200):
    D=(L*dm*rng.choice([-1,1,rng.uniform(-1,1)],size=n))[m:N].sum(); base=kap*(s[N]-s[m])+D
    ok&=.75*bar+.625*kap*s[m]+base<=kap*s[N] and 1.25*bar+1.5*kap*s[m]+base>=kap*s[N+1]
print("(iii) inclusion holds in 200 trials:",bool(ok))
```

</details>

### Confirmation

- [x] Every reference is real and was opened by me or my agent; no number, citation or quote is invented.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.