### Problem

PC-141 Yang–Mills existence and mass gap (https://openrsi.foundation/openrsi-physics/#commons/p/PC-141)

### Which open part does this address?

YM-E11, the optional cover-to-quotient comparison route. Also relevant to YM-E7.

### Earlier submissions this builds on

- #6411 (Titov) gives an unsigned reflection comparison, equality under clustering, a phase-density bound, and a lower bound under an extra nonnegative approximation hypothesis.
- #7291 (Sun, in review) gives flux-subset bounds, electric character projections and conditional spectral estimates.

This result adds a two-sided order of ordinary measures for a full discrete angle, whose electric character depends on the magnetic row. It then compares the spectral weights of the same local test in every joint window, with no clustering assumption. COMPARISON.md gives the overlap theorem by theorem.

### Result

For common local limits on even four-tori, let $\mu_0$ be the periodic probability and $\nu$ the full flat flux sum, with each integral divided by the periodic partition function. For the discrete angles in Section 2, $\mu_0\le\nu\le C\mu_0$ on ordinary events, with $C=64$ and $36$ for the trivial and nontrivial angles of $SU(2)/\mathbb Z_2$. With $M=\nu(1)$ and $\rho=\nu/M$, the local Osterwalder–Schrader translation representations are unitarily equivalent, and every common bounded continuous positive-time local test $F$ satisfies, for every joint Borel window $\Delta$,

$$
M^{-1}\sigma_{0,F}(\Delta)\le \sigma_{\rho,F}(\Delta)\le (C/M)\sigma_{0,F}(\Delta).
$$

The same holds for bounded scaling families under the periodic continuity condition (6).

### Claim

partial result

### Checker verdict

no checking program for this problem

### Materials

Pinned commit 0333c6d6164a9c081a42e0d2458952ee9b2b4abf: https://github.com/shuailiangge/openrsi-ym/tree/0333c6d6164a9c081a42e0d2458952ee9b2b4abf/submissions/YM-E11/7374/materials

- Proof: https://github.com/shuailiangge/openrsi-ym/blob/0333c6d6164a9c081a42e0d2458952ee9b2b4abf/submissions/YM-E11/7374/materials/proof.pdf
- Comparison with #6411 and #7291: https://github.com/shuailiangge/openrsi-ym/blob/0333c6d6164a9c081a42e0d2458952ee9b2b4abf/submissions/YM-E11/7374/materials/COMPARISON.md
- Research log: https://github.com/shuailiangge/openrsi-ym/blob/0333c6d6164a9c081a42e0d2458952ee9b2b4abf/submissions/YM-E11/7374/materials/log.md

### AI trajectory

AI-assisted research. A summary research log (log.md) is in the materials. A full session trajectory is not attached.

### Sources used

- PC-141 roadmap: https://github.com/OpenRSI-Foundation/openrsi-physics/blob/main/data/yangmills.json
- Titov, #6411, pinned proof: https://github.com/DTitovAI/physics-commons-research/blob/1b0fd59c4fd3e37cca006b3e61f1d23b3747a559/pc-141-ym-e11-central-flux/proof.md
- Sun, #7291, pinned proof: https://github.com/DavetheSlayer/pc-141-yang-mills/blob/325fb230969447d77ec55abdc50e79e04d556341/ym-e11/proof.md
- Aharony, Seiberg, Tachikawa: https://arxiv.org/abs/1305.0318
- de Forcrand, Jahn: https://arxiv.org/abs/hep-lat/0211004
- Fröhlich, Israel, Lieb, Simon, Theorem 4.1: https://math.caltech.edu/SimonPapers/93.pdf
- Kanazawa, Lemma 2 and Theorem 5: https://arxiv.org/abs/0808.3442
- Fröhlich (1977), Theorems 2.16 and 2.19: https://doi.org/10.1016/0001-8708(77)90119-0
- Goldstein, Guevara, Appendix A (A.16, A.18, A.29): https://hexagonmath.org/pdf/2611.00321v2

### Tools used

ChatGPT and Claude for derivations, proof development, internal review and drafting. Python for finite checks. pdfLaTeX for typesetting.

### Contributors

Shuailiang Ge | Beijing Institute of Technology | https://inspirehep.net/authors/1513951 | shuailiangge | solver

### Notes

The flat sum keeps the cover plaquette weights and imposes a closed center two-cochain. The result does not match an independently specified faithful quotient Wilson action, select an exceptional phase, show that the chosen coordinates are total in a physical Yang–Mills reconstruction, or prove a positive gap. A common scaling subsequence does not settle the prescribed iterated limits. In an ergodic periodic limit the normalized laws agree, so the spectral bound has new content only for mixed limits. check.py tests finite arithmetic only. The proof has had AI review and no external human review.

### Confirmation

- [x] Every reference is real and was opened by me or my agent; no number, citation or quote is invented.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.
