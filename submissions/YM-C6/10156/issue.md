### Problem

PC-141 Yang–Mills existence and mass gap (https://openrsi.foundation/openrsi-physics/#commons/p/PC-141), block YM-C6 (https://openrsi.foundation/openrsi-physics/yang-mills/YM-C6/)

### Which open part does this address?

YM-C6, along a sequence of couplings b_N → ∞ with b_{N+1}/b_N → 1 and for every extremal reflection-positive, translation-invariant state: part (i), the finiteness of m_P in part (ii), and part (iii), here with the asymptotic-freedom rate. The positivity of m_P in part (ii) is not addressed.

### Earlier submissions this builds on

- https://github.com/OpenRSI-Foundation/physics-commons/issues/8375 — my earlier bound along the same couplings. It holds for limits of the boxes of the construction and does not decide whether the plaquette bound comes from positive energies (its Remark 5). Here the bound is on strictly positive energies and holds in every translation-invariant, reflection-positive Gibbs state at the coupling, so in every such pure phase.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/7939 — extremality and simple vacuum of translation-ergodic states, used in Corollary 4.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/4594, https://github.com/OpenRSI-Foundation/physics-commons/issues/6489, https://github.com/OpenRSI-Foundation/physics-commons/issues/7218, https://github.com/OpenRSI-Foundation/physics-commons/issues/8788 and https://github.com/OpenRSI-Foundation/physics-commons/issues/9093 — power bounds on the SU(2) plaquette mass at every large coupling, also in ergodic components, without the OpenAI construction. The bound here is exponential in b, but only along b_N and with that input.

### Result

For every compact gauge group with simple Lie algebra there are couplings b_N → ∞ with b_{N+1}/b_N → 1, lengths D_N (D_N = exp[(12π²/(11N_c) + o(1)) b_N] for SU(N_c)) and a constant K such that for every ε > 0, all large N and every translation-invariant, reflection-positive infinite-volume Gibbs state ω at b_N

```math
\big\|\mathbf 1_{(0,K/D_N]}(H_\omega)\,[P_\square]\big\|^2\ \ge\ D_N^{-8-\varepsilon}.
```

So in every such extremal state for SU(N_c) the plaquette mass is finite and at most K/D_N. The same holds for the clover topological charge density. The mean plaquettes of two phases at b_N differ by at most a constant times the norm on the left (without the square) in any one state. The proof relies on internal lemmas of the pinned Lean source of the OpenAI construction, whose statements were read but not recompiled.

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
- https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317 (cited files compared with the October version)
- https://github.com/Greyyy-HJC/PC-141-C5/tree/36625635d8dd14b231e016438201739abb375f28 (proof of #7939)
- https://github.com/OpenRSI-Foundation/physics-commons/issues/8375, /8211, /7939, /8788, /9093; #4594, #6489 and #7218 through their summaries in #8788 and #9093
- https://arxiv.org/abs/math-ph/0505011 (Biskup, Kotecký; introduction and Section 2.1; the principle behind Lemma 1)
- https://openrsi.foundation/openrsi-physics/yang-mills/YM-C6/

### Tools used

Claude for the literature check, reading of the Lean source, derivation, drafting and self-review, with one separate AI review of the proof and the source readings. Python with NumPy for the check script.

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

**Limits.** Upper bounds on masses only, along a sequence of couplings. No positive lower bound, no uniqueness of the Gibbs state. The input (I1)–(I5) paraphrases compiled statements of the Lean source, in one place the proof of a compiled lemma, and uses the adapted run of #8375, which has not itself been compiled. If one of these is misread or fails, the theorems are conditional on it. There has been no human review.

## Full proof

**What is proved.** Run the OpenAI construction for a compact gauge group with simple Lie algebra, and let $`\beta_N\to\infty`$ be its bare couplings at lattice spacing $`1/D_N`$. For all large $`N`$, **every** translation-invariant, reflection-positive infinite-volume Gibbs state of the Wilson action at coupling $`\beta_N`$ has plaquette spectral weight at least $`D_N^{-8-\varepsilon}`$ on *strictly positive* energies in $`(0,K/D_N]`$, with one constant $`K`$ for all $`N`$ and all states. In particular this holds in every reflection-positive, translation-invariant pure phase. For $`SU(N_c)`$ with weight $`\exp(b\sum_\square\mathrm{Re\,Tr}\,U_\square)`$ the plaquette mass in each such phase is at most $`\exp[-(\frac{12\pi^2}{11N_c}-o(1))b_N]`$.

**What was known.** #8375 has the lower bound $`D_N^{-8-\varepsilon}e^{-Kt/D_N}`$ for the plaquette correlation, but only for local limits of the boxes of the construction, and it leaves open (its Remark 5) whether the bound comes from positive energies or only from different mean plaquettes in different phases. Power bounds $`m_P=O(\beta_W^{-\theta})`$ for $`SU(2)`$ hold at every large coupling, in periodic limits and in almost all of their translation-ergodic components (#4594, #6489, #7218, and #8788 and #9093 with $`\theta=1/4`$ and $`2/7`$).

**The new point.** The source controls more than correlation functions. It bounds the *chessboard norm* of the product of two insertions minus its value in free Maxwell theory. Lemma 1 shows that chessboard norms on the tori bound expectations in every translation-invariant Gibbs state at the limiting coupling. A small chessboard norm therefore excludes a large zero-energy part, in every state at once. The principle behind Lemma 1 is known: Biskup and Kotecký (reference 4) use chessboard estimates on tori to constrain translation-invariant Gibbs states, because all of these have the same large deviations on the scale of the volume. I prove the version needed here, for products of complex functions and for torus couplings that only converge to the coupling of the state. New is its application to the bounds in the Lean source.

**What is not proved.** No lower bound on a mass, nothing about couplings other than the $`\beta_N`$, no uniqueness of the Gibbs state. The ultraviolet input consists of statements of the pinned Lean source, which I read but did not recompile (Section 2).

#### 1. Setting and results

Notation is that of #8375. $`G\subset U(m)`$ is closed with simple nonabelian Lie algebra $`\mathfrak g`$, $`P_\square=\frac1m\mathrm{Re\,tr}\,U_\square`$, and $`\mu_{n,\beta}`$ is the probability measure on the torus $`(\mathbb Z/n)^4`$ with density proportional to $`\exp[-\beta\sum_\square(1-P_\square)]`$ relative to Haar measure. For $`SU(N_c)`$, $`\beta=N_cb`$. With $`-C_{\mathfrak g}\langle\cdot,\cdot\rangle`$ the Killing form and $`\langle X,Y\rangle=-\frac1m\mathrm{Re\,tr}(XY)`$ put $`\kappa_G=11C_{\mathfrak g}/(24\pi^2)`$, so $`\kappa_{SU(N_c)}=11N_c^2/(12\pi^2)`$. $`\mathcal Q`$ is the clover form of the topological charge density, normalized as in #8375.

A *Gibbs state* at coupling $`\beta`$ is a probability measure on the link configurations of $`\mathbb Z^4`$ that satisfies the DLR equations of the action $`\beta\sum_\square(1-P_\square)`$. A **state** is a Gibbs state that is translation invariant and reflection positive on gauge-invariant local functions about $`x_0=0`$ and $`x_0=\frac12`$. Every local limit of periodic boxes with even sides is a state. For a state $`\omega`$ let $`\mathcal H_\omega`$ be the completion of the gauge-invariant local functions of the links in $`\{x_0\ge0\}`$ in the norm $`\|[F]\|^2=\omega(\Theta F\cdot F)`$, $`\Theta F(U)=\overline{F(\vartheta U)}`$, where $`\vartheta`$ is the reflection in $`x_0=0`$. Time translation gives $`T_\omega=e^{-H_\omega}`$, $`0\le T_\omega\le1`$. Spatial translations act by unitaries that commute with $`T_\omega`$. Let $`\mathcal N_\omega=\mathbf 1_{\{0\}}(H_\omega)`$ and

```math
\mathcal E_\omega=\mathbf 1_{(0,K/D_N]}(H_\omega).
```

Constants are annihilated by $`\mathcal E_\omega`$. The vacuum is *simple* if $`\ker H_\omega=\mathbb C\Omega`$.

**Theorem 1.** Take the run of the construction used in Theorem 1 of #8375, with odd integers $`D_N`$, periods $`L_p`$ and couplings $`\beta_{N,p}`$. There is $`K<\infty`$, and for every $`\varepsilon>0`$ there is $`N(\varepsilon)`$, such that the following holds for all $`N\ge N(\varepsilon)`$, every limit point $`\beta_N`$ of $`(\beta_{N,p})_{p\ge1}`$, **every** state $`\omega`$ at coupling $`\beta_N`$ and every plaquette $`\square`$ orthogonal to the time axis in the time-zero slice:

```math
\|\mathcal E_\omega[P_\square]\|^2\ge D_N^{-8-\varepsilon},\qquad \|\mathcal E_\omega[\mathcal Q(e_0)]\|^2\ge D_N^{-8-\varepsilon}.\tag{1}
```

Consequently, for all integers $`t\ge0`$ and $`t'\ge2`$,

```math
\mathrm{Cov}_\omega(P_\square,P_{\square+te_0})\ge D_N^{-8-\varepsilon}e^{-Kt/D_N},\qquad -\omega\big(\mathcal Q(0)\mathcal Q(t'e_0)\big)\ge D_N^{-8-\varepsilon}e^{-Kt'/D_N}.\tag{2}
```

Moreover $`\beta_N/\log D_N\to\kappa_G`$ and $`\log D_{N+1}/\log D_N\to1`$.

**Theorem 2 (mean plaquettes of different phases).** With the same data there is a constant $`C`$, independent of $`N`$, such that for all large $`N`$, any two translation-invariant Gibbs states $`\omega',\omega''`$ at coupling $`\beta_N`$ and every state $`\omega`$ at coupling $`\beta_N`$

```math
|\omega'(P_\square)-\omega''(P_\square)|\;\le\;C\,\|\mathcal E_\omega[P_\square]\| .
```

So the plaquette can distinguish two phases at most by a fixed multiple of the amplitude with which it creates states of energy in $`(0,K/D_N]`$ in any one of them.

**Theorem 3 (every phase has nontrivial scaling limits).** For each large $`N`$ choose any state $`\omega_N`$ at coupling $`\beta_N`$. With the insertions $`O_N`$ of the construction, the functions $`\omega_N(\prod_iO_N(v_i;D_Ny_i))`$ have subsequential limits $`S_n`$ as in Theorem 3 of #8375: smooth at distinct points, symmetric, translation invariant and reflection positive. For each such limit the reconstructed Hamiltonian satisfies $`\mathbf 1_{(0,K]}(H_{\rm ph})\ne0`$.

**Corollary 4 (YM-C6 in pure phases).** Let $`G=SU(N_c)`$ and $`b_N=\beta_N/N_c`$, so $`b_N\to\infty`$ and $`b_{N+1}/b_N\to1`$. For $`N\ge N_0`$ let $`\omega_N`$ be any translation-ergodic state at $`b_N`$, for instance any extremal translation-invariant limit of periodic boxes at the fixed coupling $`b_N`$. Then the vacuum is simple, the centred plaquette has nonzero spectral mass on positive energies, its mass $`m_P(\omega_N)=-\lim_tt^{-1}\log\mathrm{Cov}_{\omega_N}(P_\square,P_{\square+te_0})`$ is finite, and

```math
m_P(\omega_N)\le \frac K{D_N},\qquad \liminf_{N\to\infty}\frac{-\log m_P(\omega_N)}{b_N}\ \ge\ \frac{12\pi^2}{11N_c}=\frac1{4b_0},
```

uniformly in the choice of $`\omega_N`$. The rate is $`5.383`$ for $`SU(2)`$ and $`3.589`$ for $`SU(3)`$.

For $`SU(2)`$ this is part (i), the finiteness in part (ii), and part (iii) of YM-C6 along $`b_N`$, for all extremal states. The positivity $`m_P>0`$ in part (ii) is not addressed. The boxes in Corollary 4 may have the fixed coupling $`b_N`$; #8375 had to use the $`p`$-dependent couplings of the construction (its Remark 4).

#### 2. Input

References are to the October source `OpenAI-YM-20261028` at commit `3456e5e7`. A *level* $`l`$ has denominator $`D_l`$. The measure at level $`N`$ and period index $`p`$ is $`\mu_{N,p}=\mu_{L_pD_N,\beta_{N,p}}`$. Items (I1), (I5) and the facts on $`D_N,\beta_{N,p}`$ in Theorem 1 are taken from #8375, where the source lines are listed. The new input is the use of (I2) and (I4).

**(I1) Insertions.** $`V\cong\mathbb C^{22}`$ is the space of labels of weight at most $`4`$, $`V=\mathbb Ce_0\oplus Q`$, with the $`\ell^1`$ norm $`|\cdot|`$ of #8375. The insertion $`O_{N,p}(v;x)`$ is linear in $`v`$, gauge invariant, translation covariant in $`x`$, a polynomial in the links of $`x+\Sigma`$ with a fixed finite $`\Sigma`$, and $`O_{N,p}(e_0;x)=1`$. At fixed $`N`$ the coefficients of these polynomials are bounded uniformly in $`p`$ for $`|v|\le1`$. For signed permutations $`s`$, $`O(v;x)\circ s=O(\rho(s)v;sx)`$, and $`\overline{O(v;x)}=O(\bar v;x)`$. Labels of higher weight have the same properties.

**(I2) Chessboard estimate.** For $`l\le N`$ put $`s=D_N/D_l`$ (an odd integer) and tile the torus of side $`L_pD_N`$ by cubes of side $`s`$, with the walls halfway between lattice planes. The cells are indexed by $`(\mathbb Z/L_pD_l)^4`$; the number of cells in each direction is even. For a bounded gauge-invariant function $`F`$ of the links inside cell $`0`$ and a cell $`v`$ let $`F^{(v)}`$ be its copy in $`v`$, obtained by reflecting in the walls. It is complex conjugated if the number of odd components of $`v`$ is odd. In particular, if all components of $`v`$ are even, $`F^{(v)}`$ is the translate of $`F`$. Put

```math
\|F\|_{\rm ch}=\Big|\mu_{N,p}\Big(\prod_vF^{(v)}\Big)\Big|^{1/\#\{v\}} .
```

Then for distinct cells $`v_1,\dots,v_k`$ and functions $`F_1,\dots,F_k`$ as above

```math
\Big|\mu_{N,p}\Big(\prod_{i}F_i^{(v_i)}\Big)\Big|\le\prod_i\|F_i\|_{\rm ch},\qquad \|\overline F\|_{\rm ch}=\|F\|_{\rm ch}.
```

(`copy`, `rootTest`, `Cells/Tiling.lean` 222–227; `planted`, `Cells/Embedded.lean` 25; `center`, `seamless`, `Cells/Packing.lean` 34, 81. This is the classical consequence of reflection positivity. The second relation is immediate, as the copies of $`\overline F`$ are the conjugates of those of $`F`$.)

**(I3) Bounded families.** A family $`F_{N,p}(x)`$ of gauge-invariant functions, translation covariant and depending on links in $`x+\Sigma_F`$, is *bounded* if there are constants $`c_l`$ such that for every large level $`l`$, all $`N\ge N(l)`$ and all $`p`$ the function $`F_{N,p}(0)`$ has chessboard norm at most $`c_l`$ on the cell of side $`D_N/D_l`$ centred at $`0`$ (`Affords`, `Funded`, `FullVolume/Rent.lean` 19–28). It is $`\mathcal O(D_N^{-\alpha})`$ if $`D_N^{\alpha'}F`$ is bounded for every $`\alpha'\lt\alpha`$. The families $`O_{N,p}(v_{N,p};x)`$ with $`\sup|v_{N,p}|<\infty`$ are bounded, and so are their iterated normalized differences $`D_N(F(x+e_a)-F(x))`$ (`Run.financed`, `FullVolume/Literal.lean` 24). Sums and bounded multiples of bounded families are bounded. Reflecting or conjugating a function on the centred cell does not change its norm (`center_price`, line 134 of `Placement.lean` in `Push/RELAY_DIFFERENCE`).

*Placement.* Let $`F_1,\dots,F_k`$ be bounded families, or reflections or conjugates of such, and $`r>0`$. There are constants $`c_i`$ and a level $`l`$ such that for all large $`N`$, all $`p`$ and all points with $`|x_i-x_j|_\infty\ge rD_N`$ for $`i\ne j`$ there is a tiling of side $`D_N/D_l`$ in which the $`F_i(x_i)`$ are copies in *distinct* cells of functions with chessboard norms at most $`c_i`$. If $`F_i=\mathcal O(D_N^{-\alpha})`$ then $`c_i`$ can be replaced by $`D_N^{-\alpha'}`$, $`\alpha'\lt\alpha`$. (Proof of `cohort`, `FullVolume/Cohort.lean` 39, from `staff`, line 17 there, and `fits_together`, `Cells/Proximity.lean` 53.)

**(I4) Tests with small chessboard norm.** Let $`\langle\cdot\rangle_0`$ be the free Maxwell theory with colour space $`\mathfrak g`$. There are a basis $`f_0=1,f_1,\dots,f_{21}`$ of the space of free fields of weight at most $`4`$ (which has dimension $`22`$, #8375 Section 3) and finitely many tests $`j\in J`$. Each test is one point, or a pair of points $`z_j^0,z_j^1\in\mathbb R^4`$ with an index $`c(j)`$. (The free one-point function of a field of weight at most $`4`$ is a constant, since a Wick pairing needs two different points; `different`, `Maxwell/Wick.lean` 89.) The value of a test on a field $`e`$ is $`\langle e(z_j^0)\rangle_0`$, respectively $`\langle e(z^0_j)f_{c(j)}(z^1_j)\rangle_0`$, and the values of all tests determine $`e`$. Let $`J_2`$ be the set of two-point tests, and

```math
a_c=\langle f_c\rangle_0,\qquad T_{jc}=\langle f_c(z_j^0)f_{c(j)}(z_j^1)\rangle_0-a_c\,a_{c(j)}\qquad(j\in J_2).
```

There are a sequence $`k\to\infty`$ of indices, levels $`l_k\le\kappa_k`$, points $`m^0_{j},m^1_{j}\in\mathbb Z^4`$ (depending on $`k`$) that differ in every coordinate, numbers $`\gamma_k\to0`$, $`A_k<\infty`$, $`N_k`$ and $`T^{(k)}_{jc}\to T_{jc}`$, and for all $`N\ge N_k`$ and **all** $`p`$ vectors $`\ell(f_c)=\ell^{(k)}_{N,p}(f_c)\in V`$ with $`|\ell(f_c)|\le A_k`$, $`\ell(f_0)=e_0`$, with the following property. Let $`M=D_N/D_{\kappa_k}`$. For $`j\in J_2`$ and all $`c`$ the functions

```math
\begin{aligned}
\mathsf S_{jc}&=O_{N,p}(\ell(f_c);Mm_j^0)-a_c,\qquad \mathsf S'_j=O_{N,p}(\ell(f_{c(j)});Mm_j^1)-a_{c(j)},\\
\mathsf W_{jc}&=\mathsf S_{jc}\,\mathsf S'_j-T^{(k)}_{jc}
\end{aligned}
```

are supported in the cell of side $`D_N/D_{l_k}`$ centred at $`0`$ and have chessboard norm at most $`\gamma_k`$ there.

(`Ties.detectors`, `FullVolume/Cross.lean` 71, which holds for every run by `again`, line 73; `Purchases`, `Next/RANK/Bought.lean` 68–84, where the last clause `arrays` is the bound on the norms, $`\gamma_k`$ is `gap`, and $`\kappa_k`$, $`l_k`$ are `depth`, `width`; `wake_one`, `wake_pair`, lines 47–59, identify its functions with `subtract1`, `subtract2` of `Cells/Corrected.lean` 81–92, which are $`\mathsf S_{jc},\mathsf S'_j`$ and $`\mathsf W_{jc}`$; `Columns.full`, line 43–48 there, is the statement that the tests determine $`e`$; `tuned` and smoothness of the free functions give $`T^{(k)}\to T`$. #8375 used only the consequence that the expectations of $`\mathsf W_{jc}`$ in $`\mu_{N,p}`$ are small.)

**(I5) Clover observables.** Let $`a=q_{PP}`$ for a coordinate plane $`P`$ and $`E'[a]_x=2S_P(x)`$, where $`S_P(x)`$ is the average of $`1-P_\square`$ over the four plaquettes parallel to $`P`$ with a corner at $`x`$; or $`a=u_0`$ and $`E'[a]_x=\mathcal Q(x)`$. For large $`N`$ and all $`p`$ there are numbers $`t_N\in(0,1]`$, $`\alpha_{N,p}`$ and labels $`q_{N,p}\in Q`$ with

```math
D_N^4t_N^{-2}E'[a]_x=\alpha_{N,p}+O_{N,p}(q_{N,p};x)+R_{N,p}(x),\qquad R=\mathcal O(D_N^{-1/32}),\tag{3}
```

and for every $`\varepsilon>0`$, $`t_N\ge D_N^{-\varepsilon}`$ and $`|q_{N,p}|\ge D_N^{-\varepsilon}`$ for $`N\ge N(\varepsilon)`$ and all $`p`$. (#8375, (L4), (L7) and Lemma 2, for the run with adapted block sizes of its Section 10.)

#### 3. From the tori to every Gibbs state

**Lemma 1.** Fix $`N`$ and let $`\beta_{N,p}\to\beta`$ along a sequence of $`p\to\infty`$. For these $`p`$ let $`G_p`$ be gauge-invariant functions of the links in a fixed finite set, converging uniformly to $`G`$. Suppose that for each $`p`$ there is a tiling as in (I2), with side $`s`$ independent of $`p`$, in which $`G_p=\prod_{i\le k}F_i^{(v_i)}`$ with distinct cells $`v_i`$ that stay in a fixed bounded region, and $`\prod_i\|F_i\|_{\rm ch}\le g`$ with $`g`$ independent of $`p`$. Then $`|\omega(G)|\le g`$ for **every** translation-invariant Gibbs state $`\omega`$ at coupling $`\beta`$.

*Proof.* Let $`n=L_pD_N`$ and let $`C\ge1`$ bound all $`|G_p|`$.

*(a) Comparison of measures.* Let $`\mathsf B`$ be the set of links based in a cube of side $`n`$, identified with the links of the torus. By the DLR equations the law of these links under $`\omega`$, given the other links, has density proportional to $`e^{-A}`$, where $`A`$ is $`\beta`$ times the sum of $`1-P_\square`$ over the plaquettes that meet $`\mathsf B`$. The torus action at coupling $`\beta_{N,p}`$ differs from $`A`$ by at most $`\delta_p=c\,(\beta n^3+|\beta-\beta_{N,p}|n^4)`$, because $`0\le1-P_\square\le2`$ and only $`O(n^3)`$ plaquettes are different. Hence $`\omega|_{\mathsf B}\le e^{2\delta_p}\mu_{N,p}`$.

*(b) Many copies.* Choose an even integer $`2q`$ larger than the spread of the cells $`v_i`$ in each direction, for all $`p`$, and let $`w=2qs`$. For $`u\in\mathbb Z^4`$ let $`G_{p,u}`$ be the translate of $`G_p`$ by $`wu`$. Since $`2q`$ is even, $`G_{p,u}=\prod_iF_i^{(v_i+2qu)}`$, and the cells $`v_i+2qu`$ are distinct for distinct $`(i,u)`$, as long as nothing wraps around the torus. Take a set $`\mathcal U`$ of $`\nu\ge\frac12(n/w)^4`$ such $`u`$ for which $`G_{p,u}`$ lives inside $`\mathsf B`$ away from its boundary.

*(c) Exponential moment.* Let $`\theta\in\mathbb R`$ and $`0<\lambda\le1/C`$. Since $`e^x\le1+x+x^2`$ for $`|x|\le1`$,

```math
\exp\Big(\lambda\sum_{u\in\mathcal U}\mathrm{Re}(e^{i\theta}G_{p,u})\Big)\le\prod_{u\in\mathcal U}\Big(1+\lambda^2C^2+\tfrac\lambda2e^{i\theta}G_{p,u}+\tfrac\lambda2e^{-i\theta}\overline{G_{p,u}}\Big).
```

Expand the product. Each term is a product of copies in distinct cells, and by (I2) its $`\mu_{N,p}`$-expectation is at most $`g`$ to the number of factors $`G_{p,u}`$, $`\overline{G_{p,u}}`$. So the expectation of the right side is at most $`(1+\lambda^2C^2+\lambda g)^\nu`$.

*(d) Conclusion.* By translation invariance, Jensen's inequality and (a)

```math
\lambda\nu\,\omega\big(\mathrm{Re}(e^{i\theta}G_p)\big)\le\log\omega\Big(e^{\lambda\sum_u\mathrm{Re}(e^{i\theta}G_{p,u})}\Big)\le2\delta_p+\nu\log(1+\lambda g+\lambda^2C^2).
```

Divide by $`\lambda\nu`$ and let $`p\to\infty`$. As $`N`$, $`s`$ and $`w`$ are fixed, $`\delta_p/\nu\le2cw^4(\beta/n+|\beta-\beta_{N,p}|)\to0`$. This gives $`\omega(\mathrm{Re}(e^{i\theta}G))\le g+\lambda C^2`$. Let $`\lambda\to0`$ and choose $`\theta`$. $`\square`$

For the rest of this section $`\omega`$ is a state at the limit coupling.

**Lemma 2 (zero-energy part).** Let $`F_p\to F`$ uniformly, where $`F_p`$ is a function of the links inside a cell of a tiling with side $`s`$ independent of $`p`$, with $`\|F_p\|_{\rm ch}\le g`$ for all $`p`$. Then $`|\omega(F)|\le g`$. If $`F`$ lives in $`\{x_0\ge0\}`$ then $`\|\mathcal N_\omega[F]\|\le g`$, and if $`F`$ lives in $`\{x_0\le0\}`$ then $`\|\mathcal N_\omega[\Theta F]\|\le g`$.

*Proof.* The first claim is Lemma 1 with one factor. We may take the cell to be cell $`0`$. As $`T_\omega^t\to\mathcal N_\omega`$ strongly, $`\|\mathcal N_\omega[F]\|^2=\lim_{t\to\infty}\omega(\Theta F\cdot\tau_tF)`$, where $`\tau_t`$ is translation by $`t`$ in time. The copy of $`F_p`$ in the cell $`-e_0`$ is the conjugate of its reflection in a wall, hence $`\tau_{-r_0}\Theta F_p`$ for an integer $`r_0`$, which we may assume independent of $`p`$ after passing to a subsequence. The copy in the cell $`2qe_0`$ is $`\tau_{2qs}F_p`$. By Lemma 1 $`|\omega(\Theta F\cdot\tau_{2qs+r_0}F)|\le g^2`$ for all $`q\ge1`$. Let $`q\to\infty`$. For the second claim use the copies in the cells $`0`$ and $`(2q+1)e_0`$, whose product is $`F_p\cdot\tau_{t}\Theta F_p`$ with $`t\to\infty`$ as $`q\to\infty`$, and $`\|\mathcal N_\omega[\Theta F]\|^2=\lim_t\omega(F\cdot\tau_t\Theta F)`$. $`\square`$

**Lemma 3 (products at physical distance).** Let $`F_1,\dots,F_k`$ be bounded families, or reflections or conjugates of such, whose members converge at fixed $`N`$ along the sequence of $`p`$. For every $`r>0`$ there are $`B`$ and $`N_r`$, independent of $`\omega`$, with $`|\omega(\prod_iF_i(x_i))|\le B`$ whenever $`N\ge N_r`$ and $`|x_i-x_j|_\infty\ge rD_N`$ for $`i\ne j`$. If $`F_1=\mathcal O(D_N^{-\alpha})`$, the bound is $`BD_N^{-\alpha'}`$ for each $`\alpha'\lt\alpha`$ and $`N\ge N(r,\alpha')`$.

*Proof.* (I3), placement, and Lemma 1. $`\square`$

#### 4. The plaquette in the basis of tests

*A nondegenerate matrix.* For $`x\in\mathbb C^{21}`$ write $`X=\sum_{c\ge1}|x_c|`$. There is $`\sigma>0`$ such that for all large $`k`$

```math
\max_{j\in J_2}\Big|\sum_{c\ge1}x_cT^{(k)}_{jc}\Big|\ge\sigma X\qquad\text{for all }x .\tag{4}
```

By compactness it is enough that $`\sum_{c\ge1}x_cT_{jc}=0`$ for all $`j\in J_2`$ implies $`x=0`$. Let $`e=\sum_{c\ge1}x_c(f_c-a_c)`$. Then $`\langle e\rangle_0=0`$, so all one-point tests vanish on $`e`$, and the two-point tests are $`\langle e(z_j^0)f_{c(j)}(z_j^1)\rangle_0=\sum_{c\ge1}x_cT_{jc}=0`$. By (I4) $`e=0`$, and $`x=0`$ because $`f_0=1,f_1,\dots`$ is a basis.

**Fix $`k`$ once and for all** such that (4) holds and $`\gamma:=\gamma_k\le\min(1,\sigma/8)`$. Write $`A=\max(1,A_k)`$, $`\kappa=\kappa_k`$, $`M=D_N/D_\kappa`$. From now on $`N`$ is large, depending on $`k`$, and $`B\ge1`$ denotes a constant depending on $`k`$ only, which may grow from line to line finitely often.

**Lemma 4.** For large $`N`$ and all $`p`$ the vectors $`\ell(f_0),\dots,\ell(f_{21})`$ are a basis of $`V`$, and $`v=\sum_cx_c\ell(f_c)`$ implies $`\sum_c|x_c|\le B|v|`$.

*Proof.* Put $`a(x)=\sum_cx_ca_c`$. Then $`\sum_{c\ge1}x_c\mathsf S_{jc}=O(v;Mm_j^0)-a(x)`$, since $`\mathsf S_{j0}=0`$. In $`\mu_{N,p}`$, (I2) and (I4) give $`|\mu(\mathsf S_{jc})|,|\mu(\mathsf S'_j)|,|\mu(\mathsf W_{jc})|\le\gamma`$, and (I3) gives $`|\mu(O(v;x))|\le B|v|`$ and $`|\mu(O(v;Mm_j^0)\mathsf S'_j)|\le B|v|`$. So $`|a(x)|\le B|v|+\gamma X`$, and with $`j`$ from (4)

```math
\sigma X\le\Big|\mu\Big(\sum_{c\ge1}x_c\mathsf S_{jc}\,\mathsf S'_j\Big)\Big|+\gamma X\le B|v|+\gamma(B|v|+\gamma X)+\gamma X\le2B|v|+\tfrac\sigma4X .
```

Hence $`X\le4B|v|/\sigma`$, and $`|x_0|\le|v|+AX`$. In particular the $`22`$ vectors are linearly independent. $`\square`$

*Normalization.* Let $`a`$ be as in (I5), $`\hat q=q_{N,p}/|q_{N,p}|=\sum_cx_c\ell(f_c)`$ and $`\hat R=R/|q_{N,p}|`$. By (I5) $`\hat R=\mathcal O(D_N^{-1/40})`$. Put

```math
\Phi_{N,p}(x)=\frac{D_N^4}{t_N^2|q_{N,p}|}E'[a]_x .
```

Dividing (3) by $`|q_{N,p}|`$ and evaluating at $`Mm_j^0`$ gives, with constants $`b_{N,p}`$ independent of $`j`$,

```math
\Phi_{N,p}(Mm_j^0)-b_{N,p}=\sum_{c\ge1}x_c\,\mathsf S_{jc}+\hat R(Mm_j^0),\qquad X\ge\frac1A .\tag{5}
```

The bound on $`X`$ holds because $`\hat q-x_0e_0=\sum_{c\ge1}x_c\ell(f_c)`$ has norm $`1+|x_0|\ge1`$, as $`\hat q\in Q`$.

*Limit $`p\to\infty`$.* Fix $`N`$ and a limit point $`\beta_N`$ of $`(\beta_{N,p})_p`$. Pass to a sequence of $`p`$ along which $`\beta_{N,p}\to\beta_N`$, the $`x_c`$ and $`\ell(f_c)`$ converge (Lemma 4), the coefficients of the insertions converge (I1), and $`|q_{N,p}|\to q_N\in[D_N^{-\varepsilon},\infty]`$. Then $`\Phi_{N,p}`$, $`\mathsf S_{jc}`$, $`\mathsf S_j'`$ and $`\mathsf W_{jc}`$ converge uniformly. In (5) the constants $`b_{N,p}`$ are bounded at fixed $`N`$, since all other terms have bounded expectation in $`\mu_{N,p}`$, for $`\hat R`$ by (I2) and (I3). So after passing to a further subsequence $`b_{N,p}`$ converges, and with it $`\hat R`$. I use the same letters for the limits. The choice of the sequence, the numbers $`x_c`$, $`b`$, and the index $`j`$ for which (4) holds at $`x`$ do **not** depend on any state $`\omega`$.

#### 5. Proof of Theorems 1 and 2

Let $`\omega`$ be a state at coupling $`\beta_N`$ and $`j`$ the index just chosen. Suppose that $`Mm_j^1`$ is earlier than $`Mm_j^0`$. Let $`n\ge M`$ be the time difference, $`h=\lfloor n/4\rfloor`$, and translate both points in time by the same amount so that $`Mm_j^1`$ has time $`-h`$. Move the function at $`Mm_j^0`$ back in time by $`n-2h`$, to time $`h`$. For large $`N`$, $`h`$ exceeds the diameter of all stencils. Put

```math
\phi=[\Theta\mathsf S_j'],\qquad \psi=[\Phi-b],\qquad(\phi,T_\omega^{\,n-2h}\psi)=\omega\big(\mathsf S'_j\,(\Phi(Mm_j^0)-b)\big),
```

where in $`\phi,\psi`$ the functions stand at times $`-h`$ and $`h`$.

*The full correlation.* By (5), $`\mathsf S_{jc}\mathsf S_j'=T^{(k)}_{jc}+\mathsf W_{jc}`$, Lemma 2 for $`\mathsf W_{jc}`$ and Lemma 3 for $`\hat R(Mm_j^0)\mathsf S'_j`$ (the points have distance at least $`D_N/D_\kappa`$)

```math
\Big|(\phi,T_\omega^{\,n-2h}\psi)-\sum_{c\ge1}x_cT_{jc}^{(k)}\Big|\le\gamma X+D_N^{-1/50}.
```

*Its zero-energy part.* By Lemma 2 $`\|\mathcal N_\omega\phi\|\le\gamma`$ and $`\|\mathcal N_\omega[\mathsf S_{jc}]\|\le\gamma`$. Lemma 2 for $`\hat R(0)`$ in a centred cell gives $`\|\mathcal N_\omega[\hat R]\|\le D_N^{-1/50}`$. The norms of $`\mathcal N_\omega[\cdot]`$ do not change under translations. So $`|(\mathcal N_\omega\phi,\mathcal N_\omega\psi)|\le\gamma(\gamma X+D_N^{-1/50})`$.

With (4), $`\gamma\le\min(1,\sigma/8)`$, and $`2D_N^{-1/50}\le\sigma/(4A)\le\sigma X/4`$ for large $`N`$,

```math
\big|(\phi,(1-\mathcal N_\omega)T_\omega^{\,n-2h}\psi)\big|\ge\sigma X-2\gamma X-2D_N^{-1/50}\ge\tfrac12\sigma X .\tag{6}
```

*Norms.* $`\|\phi\|^2`$ is a two-point function of $`\mathsf S'_j`$ and its reflection at distance $`2h\ge M/4`$. By Lemma 3 $`\|\phi\|^2\le B`$, and in the same way $`\|[\mathsf S_{jc}]\|^2\le B`$ and $`\|[\hat R]\|\le1/A`$ at time $`h`$ for large $`N`$, because $`\|[\hat R]\|^2`$ is a two-point function of $`\hat R`$ and its reflection and $`\hat R=\mathcal O(D_N^{-1/40})`$. So $`\|\psi\|\le\sqrt BX+1/A\le2\sqrt BX`$.

*Energies.* $`1-\mathcal N_\omega=\mathcal E_\omega+\mathbf 1_{(K/D_N,\infty]}(H_\omega)`$, and $`n-2h\ge n/2\ge D_N/(2D_\kappa)`$. So the left side of (6) is at most

```math
\sqrt B\,\|\mathcal E_\omega\psi\|+2BX\,e^{-K/(2D_\kappa)} .
```

Choose $`K=2D_\kappa\log(8B/\sigma)`$, which depends on $`k`$ only (take the larger of the values for the finitely many choices of $`a`$). Then the last term is at most $`\frac14\sigma X`$, and

```math
\|\mathcal E_\omega\psi\|\ge\frac{\sigma X}{4\sqrt B}\ge c_0:=\frac{\sigma}{4A\sqrt B}.\tag{7}
```

If $`Mm_j^1`$ is later than $`Mm^0_j`$, interchange the roles: $`\phi=[\Theta(\Phi-b)]`$ and $`\psi=[\mathsf S_j']`$. The estimates are the same and give (7) for $`[\Theta(\Phi-b)]`$. For $`a=q_{PP}`$ with $`P`$ orthogonal to the time axis, and for $`a=u_0`$, $`\Theta\Phi(x)=\pm\Phi(\vartheta x)`$, and $`\mathcal E_\omega`$ annihilates constants. So in both cases $`\|\mathcal E_\omega[\Phi(he_0+y)]\|\ge\sigma X/(4\sqrt B)`$ for some spatial $`y`$, and then for all $`y`$, because spatial translations are unitary and commute with $`H_\omega`$. This also shows $`q_N<\infty`$, since $`q_N=\infty`$ would mean $`\Phi=0`$.

*Proof of Theorem 1.* $`[\Phi(he_0)]=T_\omega^{h-1}[\Phi(e_0)]`$, so (7) gives $`\|\mathcal E_\omega[E'[a]_{e_0}]\|\ge c_0t_N^2q_ND_N^{-4}`$. For $`a=u_0`$ this is the second bound in (1), by (I5). For $`a=q_{PP}`$ the function $`S_P`$ at time $`0`$ is a function of time-zero links, and $`[S_P(0)]`$ may be used instead of $`[S_P(e_0)]`$. The four plaquettes in $`S_P(0)`$ are spatial translates of $`\square`$, hence $`\|\mathcal E_\omega[S_P(0)]\|\le\|\mathcal E_\omega[P_\square]\|`$ and

```math
\|\mathcal E_\omega[P_\square]\|\ge\tfrac12c_0\,t_N^2q_N\,D_N^{-4}.
```

With (I5) this is (1). For (2),

```math
\mathrm{Cov}_\omega(P_\square,P_{\square+te_0})=([P_\square],T_\omega^t[P_\square])-|(\Omega,[P_\square])|^2\ge([P_\square],T_\omega^t\mathcal E_\omega[P_\square])\ge e^{-Kt/D_N}\|\mathcal E_\omega[P_\square]\|^2 ,
```

because $`\|\mathcal N_\omega[P_\square]\|\ge|(\Omega,[P_\square])|`$. As $`\Theta\mathcal Q(e_0)=-\mathcal Q(-e_0)`$, for $`t\ge0`$ also $`-\omega(\mathcal Q(0)\mathcal Q((t+2)e_0))=([\mathcal Q(e_0)],T_\omega^t[\mathcal Q(e_0)])\ge e^{-Kt/D_N}\|\mathcal E_\omega[\mathcal Q(e_0)]\|^2`$. The statements on $`\beta_N`$ and $`D_N`$ are (L5) and (L6) of #8375. $`\square`$

*Proof of Theorem 2.* Lemmas 1–3 without reflection positivity (that is, the bounds on expectations) hold for every translation-invariant Gibbs state at $`\beta_N`$. By (5) and Lemma 2, for $`\omega'`$ as in the theorem

```math
|\omega'(\Phi)-b|\le\gamma X+D_N^{-1/50}\le\tfrac14\sigma X\le\sqrt B\,\|\mathcal E_\omega[\Phi(he_0)]\|\le\sqrt B\,\|\mathcal E_\omega[\Phi(0)]\| .
```

The constant $`b`$ is the same for $`\omega'`$ and $`\omega''`$. So $`|\omega'(S_P)-\omega''(S_P)|\le2\sqrt B\,\|\mathcal E_\omega[S_P(0)]\|\le2\sqrt B\,\|\mathcal E_\omega[P_\square]\|`$, and $`\omega'(S_P)=1-\omega'(P_\square)`$. $`\square`$

*Proof of Corollary 4.* The bound on the energies and the rate follow from (1) and (2) for every state. Only the simplicity of the vacuum uses more. By the proof of #7939 (reference 3) every translation-ergodic Gibbs state for $`SU(N_c)`$ is extreme among all Gibbs states and mixing. Mixing gives $`\omega(\Theta F\cdot\tau_tF)\to|\omega(F)|^2`$, so $`\mathcal N_\omega[F]=\omega(F)\Omega`$ and the vacuum is simple. The covariance of the plaquette is $`\int e^{-tE}d\rho(E)`$ with $`\rho`$ the spectral measure of $`[P_\square-\omega(P_\square)]`$, which has no mass at $`E=0`$ and mass at least $`D_N^{-8-\varepsilon}`$ on $`(0,K/D_N]`$. So $`m_P(\omega)=\inf\mathrm{supp}\,\rho\le K/D_N`$. With $`\beta_N=N_cb_N`$ and $`\log D_N=(\kappa_G^{-1}+o(1))\beta_N`$ this is the stated rate. An extremal translation-invariant Gibbs state is translation ergodic, and local limits of even periodic boxes at the fixed coupling $`b_N`$ are states. $`\square`$

#### 6. Proof of Theorem 3

For labels of all weights choose the sequence of $`p`$ diagonally, so that the functions $`O_N(v;x)=\lim_pO_{N,p}(v;x)`$ exist. By (I3) the normalized differences of the insertions are bounded families. So Lemma 3 bounds all normalized differences of $`\omega_N(\prod_iO_N(v_i;x_i))`$ at mutual distances at least $`rD_N`$, uniformly in $`N\ge N_r`$ and in the choice of $`\omega_N`$. The Arzelà–Ascoli theorem and a diagonal argument give the subsequential limits $`S_n`$. Symmetry, translation invariance and reflection positivity are inherited, and the Hilbert space and the contraction semigroup $`e^{-tH_{\rm ph}}`$ are constructed as in #8375, Section 8.

Let $`k`$ be as in Section 4 and pass to a further subsequence of $`N`$ along which the limits $`\ell_N(f_c)\in V`$ converge. By (4) there are $`j\in J_2`$ and $`c\ge1`$ with $`|T^{(k)}_{jc}|\ge\sigma`$. The functions $`\mathsf S_{jc}`$ and $`\mathsf S'_j`$ correspond in the limit to insertions at the fixed points $`m_j^0/D_\kappa`$ and $`m_j^1/D_\kappa`$ minus constants. As in Section 5 let $`\phi,\psi`$ be their vectors in the limit theory at physical distances $`h/D_N`$ from the reflection plane, which stay between two positive constants (pass to a subsequence). Then $`\|\phi\|^2,\|\psi\|^2\le B`$ and, for some $`s\ge1/(2D_\kappa)`$, $`|(\phi,e^{-sH_{\rm ph}}\psi)|\ge\sigma-\gamma`$. The bounds $`|\omega_N(\Theta F\cdot\tau_{2qs_N+r_0}F)|\le\gamma^2`$ in the proof of Lemma 2, with $`s_N=D_N/D_{l_k}`$, concern the physical times $`2q/D_{l_k}+r_0/D_N`$. They pass to the limit $`N\to\infty`$ at fixed $`q`$. Letting $`q\to\infty`$ afterwards shows that the zero-energy parts of $`\phi`$ and $`\psi`$ have norm at most $`\gamma`$. So the part of $`(\phi,e^{-sH_{\rm ph}}\psi)`$ on positive energies is at least $`\sigma-2\gamma\ge\frac34\sigma`$. Energies above $`K`$ contribute at most $`Be^{-K/(2D_\kappa)}\le\frac18\sigma`$. Hence $`\mathbf 1_{(0,K]}(H_{\rm ph})\ne0`$. $`\square`$

#### 7. Remarks

1. **Relation to #8375.** Its Remark 5 suggested to remove the zero-energy part by comparing two time separations, which is not possible with the recorded statement. The norms in (I4) make this unnecessary. The bound for $`\mathcal Q`$ was already on positive energies there; new for $`\mathcal Q`$ is that it holds in every state.
2. **Which states.** Lemma 1 needs translation invariance and the DLR equations only. So Theorem 1 covers mixtures, ergodic states, limits of boxes at couplings converging to $`\beta_N`$ or equal to $`\beta_N`$, and states with other boundary conditions provided they are translation invariant and reflection positive.
3. **Other observables.** As in #8375, Remark 6, the proof applies to all clover products $`\langle C_P,C_{P'}\rangle`$ whose labels are even or odd under time reflection.
4. **Thermodynamic meaning of Theorem 2.** The pressure is a convex function of $`\beta`$, and its one-sided derivatives at $`\beta_N`$ are given by the mean plaquette, averaged over the six orientations, in suitable translation-invariant Gibbs states. Let $`\omega`$ be a limit of cubic periodic boxes at $`\beta_N`$, which has all lattice symmetries. Every coordinate plane is orthogonal to some axis, and Theorem 2 can be applied with that axis as time. So a jump of the derivative at $`\beta_N`$, if there is one, is at most a constant times $`\|\mathcal E_\omega[P_\square]\|`$. I do not have an upper bound of the form $`D_N^{-4+\varepsilon}`$ for this norm.
5. **What is missing for YM-C6.** Strict positivity of $`m_P`$ at fixed $`b`$, and couplings outside the sequence $`b_N`$. The tests (I4) are recorded at the tuned couplings $`\beta_{N,p}`$ only, although the renormalization trajectories cover an interval around each of them.
6. **Reliance on the source.** (I1)–(I5) paraphrase statements that I read and did not recompile. The run with adapted block sizes behind (I5) is deduced in #8375, Section 10, from compiled lemmas and has not itself been compiled. "Placement" in (I3) is taken from the proof of `cohort`, not from its statement. If one of these is misread, the theorems are conditional on it. The simplicity of the vacuum in Corollary 4 is taken from #7939. Lemmas 1, 2 and 4 and Sections 5 and 6 are proved here and are not formalized. A separate AI reading of this text and of the cited source lines was made before submission. There has been no human review.

#### 8. Checks

* The script `check.py` confirms that the connected free two-point matrix of the $`21`$ quadratic labels at $`x=(1,1,1,1)`$ is invertible.
* It also tests Lemmas 1 and 2 in a solvable model with a degenerate vacuum: a chain whose transfer matrix is a direct sum of three blocks with equal top eigenvalue. In $`300`$ random cases the ratios $`|\omega(F)|/\|F\|_{\rm ch}`$, $`\|\mathcal N[F]\|/\|F\|_{\rm ch}`$ and that for two neighbouring mirror cells are at most $`1`$ in every pure phase, up to the factor $`3^{1/n}`$ expected on a ring of $`n`$ cells.
* The files cited in Section 2 were compared between the October source and the November source `OpenAI-YM-20261104` (commit `c1bb5a55`). They differ in comments and one import line only.

#### References

1. OpenAI, Lean sources *OpenAI-YM-20261028* and *OpenAI-YM-20261104*, at the commits\
   [3456e5e75cf8d4cd558955a5c7638fba2d68f464](https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464) and\
   [c1bb5a5566b2bad9d593980d470439f815895317](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317).
2. OpenRSI Physics Commons, submissions #4594, #6489, #7218, #7939, #8211, #8375, #8788 and #9093, and block YM-C6.
3. J. He, *Tail purity and the stationary projection for the Wilson measure*, repository `Greyyy-HJC/PC-141-C5`, commit `36625635`, 25 December 2026 (proof of #7939).
4. M. Biskup, R. Kotecký, *Forbidden gap argument for phase transitions proved by means of chessboard estimates*, arXiv:math-ph/0505011 (introduction and Section 2.1 read).

## Check script

<details><summary>check.py (NumPy, runs in a few seconds; consistency checks only)</summary>

```python
"""Consistency checks (NumPy). They do not test the Lean input.
1) the connected free two-point matrix of the 21 quadratic labels is invertible at x=(1,1,1,1);
2) a solvable model with degenerate vacuum: a chain whose transfer matrix is a direct sum of blocks
   with the same top eigenvalue. Chessboard norms on long rings are compared with every pure phase."""
import itertools as it, numpy as np
rng=np.random.default_rng(20261227)
# 1) free curvature two-point matrix K=(pi^2|x|^4)^-1 Lambda^2 I and Sym^2 K
x=np.ones(4); r2=x@x; I=np.eye(4)-2*np.outer(x,x)/r2; pl=list(it.combinations(range(4),2))
K=np.array([[I[m,a]*I[n,b]-I[m,b]*I[n,a] for a,b in pl] for m,n in pl])/(np.pi**2*r2**2)
pq=[(P,Q) for P in range(6) for Q in range(P,6)]
M=3*np.array([[K[P,R]*K[Q,S]+K[P,S]*K[Q,R] for R,S in pq] for P,Q in pq])   # dim su(2)=3
print("1) rank",np.linalg.matrix_rank(M),"of 21; smallest singular value",np.linalg.svd(M)[1].min())
# 2) chain with spins 1..q, positive transfer matrix T, cells of s spins, link reflections
def block(q):
    A=rng.normal(size=(q,q)); S=np.exp(.4*(A+A.T)); S=S@S            # positive entries, positive definite
    w,v=np.linalg.eigh(S); return S/w[-1], v[:,-1]*np.sign(v[0,-1])
worst=[0,0,0]
for trial in range(300):
    qs=[2,3,2]; B=[block(q) for q in qs]; q=sum(qs); T=np.zeros((q,q)); vac=[]; o=0
    for (S,v),n in zip(B,qs):
        T[o:o+n,o:o+n]=S; u=np.zeros(q); u[o:o+n]=v; vac.append(u); o+=n
    w,V=np.linalg.eigh(T); R=V@np.diag(np.sqrt(np.clip(w,0,None)))@V.T  # T^(1/2): cut through a link
    g=lambda: rng.normal(size=q)+1j*rng.normal(size=q)+rng.normal()*3
    # cell operator of F=f1(s1)f2(s2)f3(s3)-c ; the reflected conjugate copy is the adjoint
    F=lambda f,c:(R@np.diag(f[0])@T@np.diag(f[1])@T@np.diag(f[2])@R)-c*np.linalg.matrix_power(T,3)
    f=[g()*.5,g()*.5,g()*.5]; A=F(f,0); c=np.mean([u@A@u for u in vac])*rng.uniform(0,1); A=F(f,c)
    n=400000; ev=np.linalg.eigvalsh(A@A.conj().T).clip(0)               # ring of n cells, n even
    norm=np.exp((np.log((ev/ev.max())**(n/2)@np.ones(q))+n/2*np.log(ev.max())-np.log(sum(w**(3.*n))))/n)
    N=sum(np.outer(u,u) for u in vac)
    for u in vac:
        worst[0]=max(worst[0],abs(u@A@u)/norm)                        # |omega(F)| <= norm
        worst[1]=max(worst[1],np.linalg.norm(N@A@u)/norm)             # zero-energy part of [F]
        worst[2]=max(worst[2],np.linalg.norm(A@u)/norm)               # two adjacent mirror cells
print("2) largest ratios divided by 3^(1/n) (must be <= 1):",np.array(worst)/3**(1/n)); assert max(worst)<=3**(1/n)*(1+1e-9)
```

</details>

### Confirmation

- [x] Every reference is real and was opened by me or my agent; no number, citation or quote is invented.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.