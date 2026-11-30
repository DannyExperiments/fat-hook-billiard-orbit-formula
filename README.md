# A Fibonacci-polynomial formula for fat-hook billiards

[![Exact diagnostic](https://github.com/DannyExperiments/fat-hook-billiard-orbit-formula/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/fat-hook-billiard-orbit-formula/actions/workflows/diagnostics.yml) [![Partial Lean verification](https://github.com/DannyExperiments/fat-hook-billiard-orbit-formula/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/fat-hook-billiard-orbit-formula/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/fat-hook-billiard-orbit-formula/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/fat-hook-billiard-orbit-formula/actions/workflows/pdf.yml) [![Repository verification](https://github.com/DannyExperiments/fat-hook-billiard-orbit-formula/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/fat-hook-billiard-orbit-formula/actions/workflows/verify.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24666139-blue)](https://doi.org/10.5281/zenodo.24666139)

The number of diagonal billiard orbits in a fat-hook Young diagram is one plus the nullity of the trimmed diagram’s adjacency matrix over the binary field. This manuscript uses Fibonacci polynomials to compress that computation to the two-rectangle interface. It gives a two-gcd expression in one regime and a smaller explicit binary matrix in the remaining regime. [Hemmer’s Problem 7.3](https://arxiv.org/pdf/2609.16533v1#page=24)

For the illustrated hook (6^4, 3^3), the trimmed widths are 5 and 2. The interface matrix has columns (1,0,1), (0,1,0), and (0,0,0), so its rank is 2. The formula gives 1 + 3 − 2 = 2 orbits.

![Rotating diagram of the wide and narrow row interface](figures/guide.gif)

- [Interactive guide](figures/guide.html)
- [Manuscript PDF](paper/main.pdf), [TeX](paper/main.tex) and [bibliography](paper/references.bib)
- [Verbatim primary proof](proof/FAT_HOOK.md) and [row-period companion](proof/ROW_RUNS.md)
- [Literature audit](audits/LITERATURE.md), [proof audit](audits/REFEREE.md) and [reproduction](REPRODUCIBILITY.md)

The uncounted companion studies row-period moves and partial enumeration toward Problems 7.1 and 7.4. The full proofs are analytic. Lean verifies two supporting row-recurrence facts. Priority remains unverified.
