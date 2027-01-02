# OpenRSI Physics · Yang–Mills submissions

[Shuailiang Ge](https://inspirehep.net/authors/1513951) · Beijing Institute of Technology

Submission materials for [PC-141 · Yang–Mills existence and mass gap](https://openrsi.foundation/openrsi-physics/#commons/p/PC-141). All thirteen contributions are partial results. The positive mass gap in the continuum remains open.

## Submission index

As of 3 January 2027, twelve submissions have been accepted with the **AI-checked** designation and one awaits review. Follow the issue number for the live discussion, or the result title for the archived text.

| Issue | Node | Result | Status | Materials |
| --- | --- | --- | --- | --- |
| [#7374](https://github.com/OpenRSI-Foundation/physics-commons/issues/7374) | [YM-E11](https://openrsi.foundation/openrsi-physics/yang-mills/YM-E11/) | [Local spectral equivalence under flat center gauging without clustering](submissions/YM-E11/7374/issue.md) | AI-checked | [Proof](submissions/YM-E11/7374/materials/proof.pdf) · [Files](submissions/YM-E11/7374/materials) |
| [#7379](https://github.com/OpenRSI-Foundation/physics-commons/issues/7379) | [YM-E4](https://openrsi.foundation/openrsi-physics/yang-mills/YM-E4/) | [Five Wilson loops and the one-cell static force](submissions/YM-E4/7379/issue.md) | AI-checked | [Proof](submissions/YM-E4/7379/materials/proof.md) · [Files](submissions/YM-E4/7379/materials) |
| [#8211](https://github.com/OpenRSI-Foundation/physics-commons/issues/8211) | [YM-C12](https://openrsi.foundation/openrsi-physics/yang-mills/YM-C12/) | [Mass-gap upper bound at the asymptotic-freedom rate for every large coupling](submissions/YM-C12/8211/issue.md) | AI-checked | [Script](submissions/YM-C12/8211/check.py) |
| [#8375](https://github.com/OpenRSI-Foundation/physics-commons/issues/8375) | [YM-C6](https://openrsi.foundation/openrsi-physics/yang-mills/YM-C6/) | [Plaquette and topological-charge correlation lengths along a sequence](submissions/YM-C6/8375/issue.md) | AI-checked | [Script](submissions/YM-C6/8375/check.py) |
| [#10156](https://github.com/OpenRSI-Foundation/physics-commons/issues/10156) | [YM-C6](https://openrsi.foundation/openrsi-physics/yang-mills/YM-C6/) | [Positive-energy plaquette weight in every phase along a sequence](submissions/YM-C6/10156/issue.md) | AI-checked | [Script](submissions/YM-C6/10156/check.py) |
| [#11228](https://github.com/OpenRSI-Foundation/physics-commons/issues/11228) | [YM-C9](https://openrsi.foundation/openrsi-physics/yang-mills/YM-C9/) | [Phase comparison for Wilson loops and mean plaquettes along a sequence](submissions/YM-C9/11228/issue.md) | AI-checked | [Script](submissions/YM-C9/11228/check.py) |
| [#12480](https://github.com/OpenRSI-Foundation/physics-commons/issues/12480) | [YM-C9](https://openrsi.foundation/openrsi-physics/yang-mills/YM-C9/) | [Phase comparison for Wilson loops and mean plaquettes at every large coupling](submissions/YM-C9/12480/issue.md) | AI-checked | [Script](submissions/YM-C9/12480/check.py) |
| [#12974](https://github.com/OpenRSI-Foundation/physics-commons/issues/12974) | [YM-E1](https://openrsi.foundation/openrsi-physics/yang-mills/YM-E1/) | [Neutral flux completions and the eight-level vacuum cluster](submissions/YM-E1/12974/issue.md) | AI-checked | [Script](submissions/YM-E1/12974/check.py) |
| [#14068](https://github.com/OpenRSI-Foundation/physics-commons/issues/14068) | [YM-E1 and YM-E7](https://openrsi.foundation/openrsi-physics/yang-mills/) | [Exact axial flux dominance and the two periodic spectral alternatives](submissions/YM-E1/14068/issue.md) | AI-checked | [Script](submissions/YM-E1/14068/check.py) |
| [#15497](https://github.com/OpenRSI-Foundation/physics-commons/issues/15497) | [YM-E8](https://openrsi.foundation/openrsi-physics/yang-mills/YM-E8/) | [Neutral heat traces control whole Wilson time slabs even with collapsing electric gaps](submissions/YM-E8/15497/issue.md) | AI-checked | [Script](submissions/YM-E8/15497/check.py) |
| [#16740](https://github.com/OpenRSI-Foundation/physics-commons/issues/16740) | [YM-E8](https://openrsi.foundation/openrsi-physics/yang-mills/YM-E8/) | [From slab total variation to uniform control of all periodic L² tests by first occurrences](submissions/YM-E8/16740/issue.md) | AI-checked | [Script](submissions/YM-E8/16740/check.py) |
| [#18630](https://github.com/OpenRSI-Foundation/physics-commons/issues/18630) | [YM-E8](https://openrsi.foundation/openrsi-physics/yang-mills/YM-E8/) | [Removing a block holonomy deformation from the neutral Wilson heat trace at fixed aspect ratio](submissions/YM-E8/18630/issue.md) | AI-checked | [Script](submissions/YM-E8/18630/check.py) |
| [#21824](https://github.com/OpenRSI-Foundation/physics-commons/issues/21824) | [YM-E1](https://openrsi.foundation/openrsi-physics/yang-mills/YM-E1/) / YM-E7 | [A two-cube test using only the periodic neutral sector for SU(p) at prime p](submissions/YM-E1/21824/issue.md) | Awaiting review | [Script](submissions/YM-E1/21824/check.py) |

## Guide for reviewers

- **#7374 and #7379** include complete copies of the original proof packages, including the verification scripts and recorded output. The source revisions are [YM-E11 at 44c2b9b](https://github.com/shuailiangge/pc-141-ym-e11/tree/44c2b9b7afd65a88b02b009ebaccdc3d891b4a79) and [YM-E4 at 6e26246](https://github.com/shuailiangge/pc-141-ym-e4/tree/6e262466c017e67a79db31cfd473f291fa291dcf). Each file in the two `materials/` directories has the same Git blob ID as its source.
- **#8211 through #21824** contain the proofs and Python checks in the issue bodies. Each adjacent `check.py` reproduces the corresponding code block. These checks cover specific calculations and do not independently verify the proofs.
- **#8375 and #10156** concern a sequence of couplings. The latter separates the plaquette signal from stationary weight. **#11228 and #12480** distinguish estimates along a sequence from estimates at every sufficiently large coupling. Bounds on differences of local expectations do not establish uniqueness.

## Sources and attribution

The [submission index in JSON](submissions/index.json) records the original URLs, dates, labels, discussion links and material locations. Each `issue.md` preserves the submitted text as retrieved. Issue references in those files refer to [OpenRSI-Foundation/physics-commons](https://github.com/OpenRSI-Foundation/physics-commons/issues).

The issue texts carry the CC BY 4.0 terms recorded in the submissions. See the original issues and pinned repositories for the terms applying to code and supplementary materials.
