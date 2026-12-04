# Tests for the note (package `oddzeta`)

The suite lives in `tests/`; its support code lives in the importable
package `tests/src/oddzeta` — `oddzeta.constants` (the closed forms the
manuscript derives from: `PHI`, `T`, `LAMBDA_LOG`, `L_ONE_CHI5`, the
regulator, and `DEFAULT_TOL`) and `oddzeta.harness` (the characters `chi5`
and `chi4`, the Dirichlet L-values, the Euler products, the ONE tolerance
assertion, and the readers for the committed artifacts). There is no
computation module: each claim test owns the code that produces its numbers
and asserts them directly — values, never printed stdout.

`main.tex` and the chapters it inputs cite the tests that check their
numbers with `\testref{...}` (fifty `N` marks, 107 citations over
eighty-four ids), which
`tests/test_witness_census.py` parses to prove that every reference the
manuscript makes exists in the suite, that the cited set equals the pinned
set, and that every id is snake_case.  `tests/test_witness_coverage.py`
closes the other half of the contract: every id of every `\witness[...]`
bracket -- the `P` ids too -- must name a test of this suite or a
declaration of `lean/F1_pentagonal_descent_UNIFIED.lean`, and no `N` mark
may print without the `\testref` of its test. `test_witness_census.py` also holds the guard that
closes the port of the self-baked verification script: the script must not
exist, and no module of `tests/` or `scripts/` may import it (AST sweep).

```bash
# counts:begin id="commands"
uv run pytest tests/ -q                 # whole suite   (246 tests)
uv run pytest tests/ -q -m 'not slow'   # without >10 s (233 tests)
# counts:end id="commands"
pnpm run verify:py                      # the same gate through package.json
```

The pytest configuration lives in `pyproject.toml` under
`[tool.pytest.ini_options]` (`testpaths`, `pythonpath`, `markers`,
`addopts`), so a bare `uv run pytest` collects the same
<!-- counts:begin id="suite-total" -->246<!-- counts:end id="suite-total" -->
tests as `uv run pytest tests/ -q`, and
<!-- counts:begin id="suite-not-slow" -->233<!-- counts:end id="suite-not-slow" -->
of them carry no `slow` mark. The numbers in those two spans are generated
from a real run by `pnpm run counts`; `pnpm run counts:check` (inside
`validate`) fails when they drift.

## Layout

```
tests/
├── conftest.py                     # headless suite (Agg), no fixtures
├── src/oddzeta/
│   ├── __init__.py                 # re-exports of the shared constants
│   ├── constants.py                # PHI, PHI_BAR, LOG_PHI, T, LAMBDA_LOG,
│   │                               # M_PCF, L_ONE_CHI5, R_REGULATOR, DEFAULT_TOL
│   └── harness.py                  # chi5/chi4/fib, L-values, Euler products,
│                                   # assert_close, figure asserts, readers, REPO_ROOT
├── fixtures/                       # the committed artifacts the suite pins
│   ├── salidas/                    # the 35 committed outputs (F10 golden corpus)
│   ├── datos/                      # the input caches of the v-layer claims
│   └── weil_certificates/          # certificates and replay outputs of the family
├── test_pcf_ring_definitions.py    # sections 2, 2.1, 3.6.1
├── test_frobenius_lifts.py         # section 2.2 (+ Lambda-ring, Borger criterion 3)
├── test_mersenne_bridge.py         # sections 2.3, 3.6
├── test_euler_products.py          # sections 3.1, 3.2
├── test_l_function_values.py       # sections 3.3, 3.4, 3.5 (pentagon)
├── test_odd_zeta_determination.py  # section 3.5 (odd values), section 6
├── test_regulator_invariant.py     # sections 4, 4.3 (Props A, B, C)
├── test_spectral_structure.py      # section 4.7
├── test_weil_analogy.py            # section 5.8
├── test_categorical_formalism.py   # section 5 (+ F1-descent functoriality)
├── test_polylog_circuit.py         # section 5.9
├── test_golden_observations.py     # the four committed observation outputs
├── test_golden_n_marks.py          # the bare `N` marks whose backing is a committed output
├── test_arch_window.py             # arch_window.py: the archimedean crossings
├── test_envelope_bounds.py         # envelope.py, zeroside_check.py, tstar.py, x_sweep.py:
│                                   # the envelope claims, the T* agreement and the X sweep
├── test_bridge_boosts.py           # bridge.py: the boost figures + its committed output
├── test_v_layer_claims.py          # the five v-layer scripts: their claim tests
├── test_retro_sprints.py           # the sixteen retro sprint scripts: their claim tests
├── test_weil_certificates.py       # the weil_certificates family: LP certificates,
│                                   # rigorous W bounds, the three replays, and the
│                                   # window scripts (semilocal form, first-window constants)
├── test_closures_and_sweeps.py     # classes_test, dh_logderiv, orbita_cert, oz_carried,
│                                   # rho_interval, rigorous_chain, sweep,
│                                   # W3_orbita_lado_primos, w4exact: their claim tests
├── test_witness_census.py          # \testref <-> suite contract, port guard
└── test_witness_coverage.py        # every \witness id resolves; no bare `N`
```

## Markers

| marker | meaning |
|---|---|
| `slow` | takes more than ~10 s; `verify:py` runs `-m 'not slow'`, the full run is `uv run pytest tests/ -q` |
| `golden` | compares a committed output of `tests/fixtures/` (`salidas/`, `datos/` or the script's own directory) against the manuscript figures (pinned artifact, nothing recomputed) |
| `witness` | contract test between the manuscript's `\testref` tags, its `\witness` ids and the suite |

## Tolerances

Every comparison inherits the tolerance of the check it ports: `DEFAULT_TOL`
(`1e-45` at the working precision of 50 digits) unless the call site says
otherwise, with `1e-48` wherever the Mersenne exponent appears, `1e-50` /
`1e-49` for the logarithmic and digamma sums, `1e-44` for the Bernoulli,
Gauss and Fourier comparisons, `1e-30` for the eta product and the polylog
series, the per-`s` Euler tolerances `5e-4 … 1e-12`, and `1e-5` for the
Euler quotients. A number that fails is reported with its gap; a tolerance
is never loosened to make it pass. The golden artifacts pin their committed
digits at `1e-12` (far below the four decimals the files print), and the
manuscript figures are reconciled at the precision those sentences claim:
half of their last printed digit, one unit of it for a certified bound the
manuscript prints truncated (`assert_lower_bound_figure`) or rounded up
(`assert_upper_bound_figure`), and one unit in either direction where two
methods bound the same figure with different error terms
(`assert_within_last_digit`). Two figures of the closure/sweep family take
the rules their sentences declare: `$\sim10^{-6}$` is an order of magnitude,
asserted within half a decade, and a certified bound the manuscript prints
*below* the computation (the `0.248`/`0.506` eigenvalues of
`orbita_cert.py`) is asserted as `value >= figure`.

## The golden artifacts

`tests/test_golden_observations.py` reads the four observation outputs the
manuscript cites by script name — `castelnuovo.txt`,
`corrected_operator.txt`, `law_resolution.txt`, `circle_and_detect.txt` —
pins their numbers, and checks them against the figures of
`src/chapters/04-bridges.tex`. The heavy scripts behind those files are not
re-run: the committed output is the record of the run, so a regenerated or
edited artifact fails the gate instead of drifting the paper.

`tests/test_golden_n_marks.py` does the same for the rest of the corpus
behind the manuscript's bare `N` marks (W6 Fase2): fifteen
tests over the twenty-four sites whose backing is a committed output, one
family per commit, each test naming in its docstring the `file:line` sites
it covers and reconciling the printed figures against the artifact's own
`articulo:` line. The sites with no backing stay untouched: each test's
docstring names the `file:line` sites it covers, so a site absent from
every docstring is a site with no committed backing.

`tests/test_arch_window.py` does the same for `arch_window.py`, the
archimedean form of `ζ_K`: the two crossings of the paragraph of
04-bridges (without the pole the form is negative from support length
`0.453`, the criterion `λ₂(D) > |C₀|` holds up to `1.647`, beyond the
prime-free range `[0, log 4]`), the basis the sentence declares for them,
and the row at `S = log 4` that carries the two window statements.

`tests/test_weil_certificates.py` does the same for the two committed
replays under `tests/fixtures/weil_certificates/` (the outputs lived
beside the script, not in `salidas/`): `op_rig_validated_output.json` — the
three validated margins against the figures of 04-bridges:541-543 and 555
plus the artefact's exact `lambda_upper = lambda_float + 1e-8 +
chol_bound` — and `verify_iv_L1.0_output.txt` — the six chunk minima, `M`,
`loss` and the `K=6000` tail against 04-bridges:514-516. The claim tests
beside them recompute each number from the committed certificates
(`cert_L1.0.json`, which the same module pins against 04-bridges:506-511).

Its window section covers the three remaining scripts of the family:
`verify_weil_chi5.py` (the explicit formula against the 40 committed zeros
of `zeros.txt`, both sides below `1e-18`), `weil_window_chi5.py` (the
archimedean threshold `L_c`, the three floors of the semilocal form and the
counterfactual with `chi_5(2)=+1`) and `weil_window_rigorous_check.py`
(`kappa`, `L*`, the margin at `log 2` and the integral identity behind
`kappa`).

`tests/test_closures_and_sweeps.py` does the same for the six committed
outputs of the closure and sweep family — `classes_test.txt`,
`orbita_cert.txt`, `rho_interval.txt`, `rigorous_chain.txt`, `sweep.txt`
and `w4exact.txt` — each pinned at `1e-12` beside the claim test that
recomputes it: the eight leave-one-out errors of the classes, the certified
orbit bounds of chi_5 and of the quintic layer, the five maxima of
`rho(R)`, the Ritz and Lehmann columns of the golden-field table, the
sweep's 2208 orbit values and its smallest Toeplitz eigenvalue, and the
twelve orbit planes of prop:W4-from-W3 (i). The other three scripts of the
family (`dh_logderiv.py`, `oz_carried.py`, `W3_orbita_lado_primos.py`) have
no committed output and are recomputed outright; the Bernoulli, Gauss--Lerch
and digamma claims of `oz_carried.py` stay with
`test_l_function_values.py`, which already asserts them.

## Shared TypeScript harness

`pnpm run test:build` runs the TypeScript property tests that are not manuscript
claims. `scripts/tests/preprint-notes.test.ts` — a family-shared file, pinned in
`scripts/shared-files.json` — runs the release hook against synthetic fixtures:
the concept DOI decides whatever the key is called, the key list is the fallback
only when `package.json` has no `metadata.doi`, and a second pass is
byte-identical (`--check` then reports `up to date`).
