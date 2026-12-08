# Odd Zeta Values from Pentagonal 𝔽₁-Descent: a Λ-structure on ℤ[φ], the character χ₅, and the zeta function

<!-- selfcite:begin id="badge" -->
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.19492791.svg)](https://doi.org/10.5281/zenodo.19492791)
<!-- selfcite:end id="badge" -->

[![Project Page](https://img.shields.io/badge/Project%20Page-omega--pcf.com-blue)](https://omega-pcf.com/odd-zeta)

## Authors

**Jorge Armando González García**¹, **Víctor Manuel González García**¹, **Itzel Marion Dressler Pérez**², **Luz María García Ordóñez**¹

¹ *TTAMAYO PUNTO COM, S.A.P.I. de C.V., Research & Development Division, Mexico*
² *Independent Researcher*

---

## Abstract

We demonstrate that the odd values $\zeta(2k+1)$ of the Riemann zeta function are structurally determined by $\varphi=(1+\sqrt{5})/2$ and $\pi$. The Euler product of $\zeta$ is built from local factors $f_p(s)$, one for each prime. We prove that the Frobenius lift at each prime $p\ne5$, congruent modulo $p$ to $\varphi^p = F_p\varphi + F_{p-1}$—where $F_n$ is the $n$-th Fibonacci number—determines the splitting type of $p$ in $\mathbb{Z}[\varphi]$, and hence, with the ramified prime $5$, which admits no lift, every $f_p(s)$. These lifts constitute $\mathbb{F}_1$-descent data in the sense of Borger away from $5$. Through the Dedekind factorisation $\zeta(s) = \zeta_{\mathbb{Q}(\sqrt{5})}(s)/L(s,\chi_5)$, this determines $\zeta(s)$ completely: the Frobenius structure implies the Euler product at every level (primes, splitting types, local factors, $L$-function), each implication proved, anchored by the base case $L(1,\chi_5) = 2\log\varphi/\sqrt{5}$ (the class-number formula for $\mathbb{Q}(\sqrt{5})$), which expresses the $L$-function value entirely in terms of $\varphi$; and the factorisation is a natural isomorphism over $\mathbb{Q}$ and the quadratic fields of discriminant dividing $20$. The determination fixes the odd values through the pentagonal arithmetic without evaluating them, and by itself it does not decide their arithmetic nature. The arithmetic is formalised in Lean 4 with Mathlib, and every statement carries the identifier of the check that supports it.

**Keywords:** Riemann Hypothesis, Odd zeta values, 𝔽₁ (field with one element), Elliptic curves, Lambda-rings, String theory, Category theory, Golden ratio, Mersenne primes, Formal verification.

<!-- selfcite:begin id="citation" -->
## Citation

González García, J. A., González García, V. M., Dressler Pérez, I. M., & García Ordóñez, L. M. (2026). *Odd Zeta Values from Pentagonal 𝔽₁-Descent: a Λ-structure on ℤ[φ], the character χ₅, and the zeta function*. Preprint. DOI: [10.5281/zenodo.19492791](https://doi.org/10.5281/zenodo.19492791).

```bibtex
@article{Gonzalez2026OddZeta,
  author  = {González García, J. A. and González García, V. M. and Dressler Pérez, I. M. and García Ordóñez, L. M.},
  title   = {Odd Zeta Values from Pentagonal 𝔽₁-Descent: a Λ-structure on ℤ[φ], the character χ₅, and the zeta function},
  journal = {Preprint},
  year    = {2026},
  doi     = {10.5281/zenodo.19492791},
  url     = {https://doi.org/10.5281/zenodo.19492791}
}
```
<!-- selfcite:end id="citation" -->

## Structure

- `/src`: LaTeX manuscript sources.
- `/lean`: Formal verification of the arithmetic structures.
- `/scripts`: Verification and pipeline tooling (no figure generator is registered — this manuscript generates no figures).
- `/tests`: Numerical analysis and spectral validation (Python).
- `/docs`: Detailed environment setup and requirement guides.

## Verification

This project uses a rigorous dual-verification approach (formal proofs in Lean 4 and numerical analysis in Python). To run the complete suite:

```bash
pnpm run validate
```

> [!NOTE]
> `pnpm run verify` is also available as an alias for the validation suite.

## Build and Compilation

The project uses a Docker-based LaTeX environment (`kjarosh/latex:2024.4-full`) to ensure consistent results across different systems. The pipeline orchestrates metadata synchronization from `package.json` and `citation.csl.json` and runs LaTeX passes to produce the production-ready manuscript.

```bash
pnpm build
pnpm metadata      # metadata only: re-render CITATION.cff + .zenodo.json, no LaTeX
```

> [!IMPORTANT]
> - **Metadata Flow**: `package.json` (identity) and `citation.csl.json` (references) are the two hand-edited metadata sources; the build derives `CITATION.cff` and `.zenodo.json` from both, and `src/bibliography.bib` from `citation.csl.json`.
> - **Figures**: none — this manuscript generates no figures (see [`docs/figures.md`](docs/figures.md)); `pnpm run generate:figures` has nothing to regenerate.
> - **Verification**: While `build` produces the documentation artifacts, formal proof verification must be executed via `pnpm run validate`.

## Release

To automate a new versioned release (updates Zenodo deposition, Changelog, Tags, and GitHub Release):

```bash
pnpm run release
```

This triggers a full build, asset regeneration, and metadata synchronization before publishing, ensuring a deterministic and fully auditable release state.

For comprehensive environment setup instructions—including Node.js/pnpm, Python/uv, Lean 4, and the Dockerized LaTeX compilation suite—please refer to the **[Installation & Requirements Guide](docs/installation.md)**.

