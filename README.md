# The exact piece count for relative approximation of concave costs

Köksal Berkay Denktaş · ORCID [0009-0008-9261-1007](https://orcid.org/0009-0008-9261-1007)

Preprint DOI [`10.5281/zenodo.25424493`](https://doi.org/10.5281/zenodo.25424493).

- [Manuscript PDF](paper/Denktas%20-%20The%20exact%20piece%20count%20for%20relative%20approximation%20of%20concave%20costs.pdf) and [editable LaTeX](paper/paper.tex).
- `ConcaveMinimax.lean`: four symbolic arithmetic facts and four explicit rational corner certificates, including the obstruction factor and two-sided rescaling. This is not a Lean formalization of arbitrary concavity, the hyperbolic argument or the minimax theorem.
- `verify.py`: independently replays 104 rational extremizing functions (728 sharp cells) and thousands of interval comparisons on 160 additional rational piecewise-affine profiles. It uses exact fractions, not floating-point tolerances.

The paper distinguishes the exact minimax count, an existential greedy certificate, and a finite-query construction of matching order. For the two-sided tolerance, the exact one-sided parameter is (1+epsilon)^2−1.

## Reproduce

Run `sh check.sh` with Elan and Python 3 installed. The Lean version is pinned in `lean-toolchain`; the Lean file uses only Init. Set `LEAN=/path/to/lean` to run a pinned binary directly. Compile the article from the `paper` directory using `latexmk -pdf paper.tex` or `tectonic paper.tex` with the usual AMS, Latin Modern and Hyperref packages.


## License

[Creative Commons Attribution 4.0 International](LICENSE).
