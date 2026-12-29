### Problem

PC-141 Yang–Mills existence and mass gap (https://openrsi.foundation/openrsi-physics/#commons/p/PC-141), block YM-E4 (https://openrsi.foundation/openrsi-physics/yang-mills/YM-E4/)

### Which open part does this address?

YM-E4, first half: control of the factor a⁻² and existence of the limits defining F(R,T) (cutoff at fixed torus, then volume). The limit T → ∞ and positivity of the force are not addressed.

### Earlier submissions this builds on

- https://github.com/OpenRSI-Foundation/physics-commons/issues/4733 — derived the cutoff limit from convergence of normalised loop values to positive finite limits on a dense set of the whole region. We need only an upper bound on the region and convergence on one open window. The five-loop bound needs no convergence at all. The proof of the passage to the mixed quotient is different and non-quantitative. Our Lemma 1 is essentially its §2.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/6817 — used only as a consistency check.

### Result

Unconditional, for periodic Wilson lattice gauge theory with any compact matrix group, representation, positive couplings and spacings a → 0:

1. In a box of rectangles, an upper bound on the double ratio of the four corner loops and a lower bound on one interior loop, relative to affine interpolation, bound the one-cell quotient of YM-E4 and all higher mixed difference quotients on compact subsets, uniformly in the cutoff. Subsequential limits are smooth. Examples show that neither condition can be dropped from the kinematic statement.
2. If, after affine subtraction, the log loops are bounded above on a connected region and converge on one open window, the quotient converges on the whole region along the full sequence. The same holds for the infinite-volume limit taken afterwards.

Conditional on the unverified manuscripts of MathePhysics/4D_Wilson_Loop_RG (commit 8cef7b6): the double limit exists along an SU(3) trajectory for rectangles of bounded aspect ratio.

### Claim

partial result

### Checker verdict

```json
no checking program for this problem
```

### Materials

https://github.com/shuailiangge/openrsi-ym/tree/0333c6d6164a9c081a42e0d2458952ee9b2b4abf/submissions/YM-E4/7379/materials

### AI trajectory

Work log: https://github.com/shuailiangge/openrsi-ym/blob/0333c6d6164a9c081a42e0d2458952ee9b2b4abf/submissions/YM-E4/7379/materials/log.md. No full trajectory is attached.

### Sources used

- https://github.com/MathePhysics/4D_Wilson_Loop_RG/tree/8cef7b689f3ec11f4187972bb2c69917176cac7c (WILSON_LOOPS_CONTINUUM_LIMIT.tex, INFINITE_VOLUME.tex, README)
- https://github.com/OpenRSI-Foundation/physics-commons/issues/4733 and its proof.md
- https://github.com/OpenRSI-Foundation/physics-commons/issues/6817 (catalogue record)
- https://github.com/OpenRSI-Foundation/physics-commons/issues/7276 (issue text)
- https://doi.org/10.1103/PhysRevD.33.2723 (abstract only)

### Tools used

Claude for the literature check, derivation, drafting and self-review. Python 3 standard library for verify.py.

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

Sections 1–4 are unconditional. Section 5 is conditional on LLM-written manuscripts whose maintainers say they have yet to verify most of the work directly, and whose main theorem in Lean depends on `sorryAx`. We did not verify them. If they fail, Sections 1–4 are unaffected. The hypotheses of the unconditional theorems are not proved for any four-dimensional trajectory. F ≡ 0 is not excluded, and no sign, area law or T → ∞ limit is claimed. No independent review has been made.

### Confirmation

- [x] Every reference is real and was opened by me or my agent; no number, citation or quote is invented.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.