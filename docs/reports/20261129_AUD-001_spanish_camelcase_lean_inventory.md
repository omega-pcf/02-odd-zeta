# The Spanish and camelCase leftovers of the Lean corpus, inventoried and renamed

| Field | Value |
|---|---|
| **id** | `AUD-001` |
| **title** | The Spanish and camelCase leftovers of the Lean corpus, inventoried and renamed |
| **status** | applied — the renames and the tag retargets are in `lean/` and `src/`; the prose-cited names are held for the author |
| **date** | 2026-11-29 |
| **version** | 1.0 |

**Scope.** `02-odd-zeta`, measured on the tree at `aaf4b04` (the commit before the wave) and applied in `6d4e12d` (Lean), `56f0e1b` (the tags) and `32076f1` (the render). The corpus is `lean/F1_pentagonal_descent_UNIFIED.lean`, 7 235 declarations; the manuscript is `main.tex` + `src/chapters/*.tex`. This report does not touch the statements: every line number below refers to the file **before** the wave, and the snapshot rule of `docs/reports/README.md` applies.

## 1. The criterion

An id is **cited** when it appears in the manuscript *outside* an argument of `\witness[…]` — the statement guard, the prose that names the Lean development. A TeX comment (`%`) counts as a citation: it is text of the manuscript. Inside a `\witness[…]` bracket the id is a *pointer*, so a name cited only there is renamed together with the bracket that points at it; a name cited nowhere is renamed alone.

Two leftovers are not declarations and are reported, not renamed: the `section`/`namespace` labels of §9, and the Spanish comments and docstrings of the file (a separate census, not this one).

## 2. Summary

| state | declarations |
|---|--:|
| renamed (uncited) | 1082 |
| KEPT — prose-cited (statement guard) | 172 |
| kept (other) | 57 |
| renamed + tag retargeted | 42 |
| skipped | 25 |
| Spanish namespace renamed (no prose citation) | 2 |
| Spanish leaf renamed (no citation) | 1 |
| **camelCase leaves inventoried** | **1378** |

The rename is mechanical: an internal capital becomes `_` + lowercase (`normForm` → `norm_form`, `ZtwentyStar` → `z_twenty_star`, `yDiag` → `y_diag`), Greek letters and subscript digits transliterate (`IsUnitZφ` → `is_unit_z_phi`, `ChainInjective₆` → `chain_injective6`). Every target was checked against the declarations of its own namespace before the rewrite.

## 3. The Spanish namespaces

`Cited in prose` counts the occurrences outside a `\witness[…]`; `only in tags` counts the bracketed ones. A namespace cited in prose is never renamed: its qualified names are statements of the manuscript.

| namespace | cited in prose | only in tags | disposition |
|---|--:|--:|---|
| `AlcanceZeta` | 2 | 1 | **held** — statement guard |
| `CapasDelPoligono` | 0 | 0 | `polygon_layers` — renamed (no prose citation) |
| `CierrePorAltura` | 3 | 0 | **held** — statement guard |
| `ComponentesInvoluciones` | 1 | 2 | **held** — statement guard |
| `CramerConteo` | 1 | 1 | **held** — statement guard |
| `DosCarasFibonacci` | 3 | 8 | **held** — statement guard |
| `EstructuraEnGUE` | 3 | 4 | **held** — statement guard |
| `FibraYReloj` | 2 | 7 | **held** — statement guard |
| `FibrasPorNivel` | 2 | 5 | **held** — statement guard |
| `FormulaExplicita` | 1 | 1 | **held** — statement guard |
| `FrobeniusUnico` | 6 | 27 | **held** — statement guard |
| `GeometriaDelPoligono` | 1 | 2 | **held** — statement guard |
| `HiperbolaRelojTamano` | 1 | 3 | **held** — statement guard |
| `IndiceComoDegeneracion` | 3 | 2 | **held** — statement guard |
| `LadoAnalitico` | 3 | 10 | **held** — statement guard |
| `LeyDeLaCola` | 0 | 0 | `tail_law` — renamed (no citation at all) |
| `MasaDelReloj` | 1 | 0 | **held** — statement guard |
| `MateSinG` | 2 | 1 | **held** — statement guard |
| `MedioPeriodo` | 2 | 3 | **held** — statement guard |
| `NivelesYOrientacion` | 1 | 0 | **held** — statement guard |
| `ObservablesDelNivel` | 2 | 3 | **held** — statement guard |
| `OrbitaLibre` | 2 | 4 | **held** — statement guard |
| `ParidadesJuntas` | 2 | 1 | **held** — statement guard |
| `PasosDelTexto` | 12 | 20 | **held** — statement guard |
| `PeriodicasSol` | 2 | 6 | **held** — statement guard |
| `PhiCelda` | 1 | 0 | **held** — statement guard |
| `ReduccionAlReloj` | 1 | 3 | **held** — statement guard |
| `RelojCiclotomico` | 1 | 8 | **held** — statement guard |
| `RelojTres` | 3 | 4 | **held** — statement guard |
| `TodoEnLean` | 2 | 21 | **held** — statement guard |
| `UnOperador` | 5 | 5 | **held** — statement guard |
| `W4Isometria` | 19 | 48 | **held** — statement guard |
| `ZetaPentagonal` | 1 | 1 | **held** — statement guard |
| `F1Pendientes` | 2 | 0 | **held** — statement guard |
| `F1PrimonSpace` | 0 | 0 | no citation |

The two renamed namespaces are the whole of the namespace-level work: `CapasDelPoligono` had no prose occurrence (its two bracketed ids are retargeted in `56f0e1b`) and `LeyDeLaCola` had none at all.

## 4. Renamed with their tags retargeted (42)

42 declarations.

| line | kind | before | after |
|--:|---|---|---|
| 5090 | def | `F1PrimonSpace.twistedTrace` | `F1PrimonSpace.twisted_trace` |
| 10277 | theorem | `F1PCFUnified.liMap_sq` | `F1PCFUnified.li_map_sq` |
| 10392 | theorem | `F1PCFUnified.liMap_pair_reciprocal` | `F1PCFUnified.li_map_pair_reciprocal` |
| 16117 | theorem | `F1PCFUnified.liFix_abs_one` | `F1PCFUnified.li_fix_abs_one` |
| 22374 | theorem | `F1PCFUnified.GDS_gives_premiseA` | `F1PCFUnified.gds_gives_premise_a` |
| 33641 | def | `F1PCFUnified.phiUnit` | `F1PCFUnified.phi_unit` |
| 33648 | def | `F1PCFUnified.zeroModulusUnit` | `F1PCFUnified.zero_modulus_unit` |
| 34130 | def | `F1PCFUnified.spectralPoly` | `F1PCFUnified.spectral_poly` |
| 34136 | theorem | `F1PCFUnified.mem_target_iff_spectralPoly_zero` | `F1PCFUnified.mem_target_iff_spectral_poly_zero` |
| 34399 | theorem | `F1PCFUnified.liMap_sq_defect` | `F1PCFUnified.li_map_sq_defect` |
| 34465 | theorem | `F1PCFUnified.discBound_of_high_gamma` | `F1PCFUnified.disc_bound_of_high_gamma` |
| 35391 | theorem | `F1PCFUnified.monomial_iff_valPhi_int` | `F1PCFUnified.monomial_iff_val_phi_int` |
| 36644 | theorem | `F1PCFUnified.unconditional_valPhi_bound` | `F1PCFUnified.unconditional_val_phi_bound` |
| 37207 | theorem | `F1PCFUnified.minSpacing_on_the_spectrum` | `F1PCFUnified.min_spacing_on_the_spectrum` |
| 37966 | theorem | `F1PCFUnified.isMonomial_inv` | `F1PCFUnified.is_monomial_inv` |
| 39126 | theorem | `F1PCFUnified.noLowZeros_forces_a_small_defect` | `F1PCFUnified.no_low_zeros_forces_a_small_defect` |
| 39364 | theorem | `F1PCFUnified.route_C_needs_only_noLowZeros_and_the_action` | `F1PCFUnified.route_c_needs_only_no_low_zeros_and_the_action` |
| 40333 | theorem | `F1PCFUnified.the_zero_pair_in_valPhi_has_opposite_signs` | `F1PCFUnified.the_zero_pair_in_val_phi_has_opposite_signs` |
| 49553 | theorem | `trZeta_not_integer_of_ge_seven` | `tr_zeta_not_integer_of_ge_seven` |
| 69103 | theorem | `F1Lawvere.reflection_fixedPointFree_Zω` | `F1Lawvere.reflection_fixed_point_free_zomega` |
| 69991 | theorem | `F1PaperTorus.flucTorus_on_line` | `F1PaperTorus.fluc_torus_on_line` |
| 70054 | def | `F1PaperTorus.partialChi` | `F1PaperTorus.partial_chi` |
| 70061 | theorem | `F1PaperTorus.partialChi_eq` | `F1PaperTorus.partial_chi_eq` |
| 70077 | theorem | `F1PaperTorus.partialChi_bounded` | `F1PaperTorus.partial_chi_bounded` |
| 72343 | theorem | `F1PaperClosure.exactClosure_of_assembled` | `F1PaperClosure.exact_closure_of_assembled` |
| 72383 | theorem | `F1PaperClosure.exactClosure_of_assembledLim` | `F1PaperClosure.exact_closure_of_assembled_lim` |
| 79844 | def | `W4Isometria.specLam` | `W4Isometria.spec_lam` |
| 79855 | theorem | `W4Isometria.specLam_on_circle_iff` | `W4Isometria.spec_lam_on_circle_iff` |
| 85724 | theorem | `F1PaperClosureClock.assembledLim_of_throughClock` | `F1PaperClosureClock.assembled_lim_of_through_clock` |
| 87020 | def | `FibraYReloj.yDiag` | `FibraYReloj.y_diag` |
| 87039 | theorem | `FibraYReloj.yDiag_pow_three` | `FibraYReloj.y_diag_pow_three` |
| 87048 | theorem | `FibraYReloj.yDiag_pow_four` | `FibraYReloj.y_diag_pow_four` |
| 87056 | theorem | `FibraYReloj.yDiag_injective` | `FibraYReloj.y_diag_injective` |
| 87957 | theorem | `FrobeniusUnico.hasRoot_iff_sq` | `FrobeniusUnico.has_root_iff_sq` |
| 87975 | theorem | `FrobeniusUnico.hasRoot_iff_mod5` | `FrobeniusUnico.has_root_iff_mod5` |
| 88053 | theorem | `UnOperador.norm_yDiag` | `UnOperador.norm_y_diag` |
| 88242 | theorem | `ZetaPentagonal.riemannZeta_pentagonal_points` | `ZetaPentagonal.riemann_zeta_pentagonal_points` |
| 88370 | theorem | `TodoEnLean.yDiag_order_six` | `TodoEnLean.y_diag_order_six` |
| 88513 | def | `TodoEnLean.fDed` | `TodoEnLean.f_ded` |
| 88517 | theorem | `TodoEnLean.fDed_shapes` | `TodoEnLean.f_ded_shapes` |
| 88541 | theorem | `TodoEnLean.same_logDeriv_proportional` | `TodoEnLean.same_log_deriv_proportional` |
| 88591 | theorem | `TodoEnLean.zetaK_tendsto_one` | `TodoEnLean.zeta_k_tendsto_one` |

## 5. Renamed, no citation in the manuscript (1082)

1082 declarations.

| line | kind | before | after |
|--:|---|---|---|
| 807 | def | `F1PCFUnified.ZtwentyStar` | `F1PCFUnified.ztwenty_star` |
| 809 | theorem | `F1PCFUnified.ZtwentyStar_card` | `F1PCFUnified.ztwenty_star_card` |
| 827 | theorem | `F1PCFUnified.primes_land_in_ZtwentyStar` | `F1PCFUnified.primes_land_in_ztwenty_star` |
| 1599 | def | `F1PCFUnified.normForm` | `F1PCFUnified.norm_form` |
| 1601 | theorem | `F1PCFUnified.normForm_bound` | `F1PCFUnified.norm_form_bound` |
| 1624 | def | `F1PCFUnified.eulerFactor` | `F1PCFUnified.euler_factor` |
| 1674 | structure | `F1PCFUnified.F1MonoidObject` | `F1PCFUnified.f1_monoid_object` |
| 1732 | inductive | `F1PCFUnified.ArithFragment` | `F1PCFUnified.arith_fragment` |
| 3057 | structure | `F1SpectraAnchorG.F1MonoidObject` | `F1SpectraAnchorG.f1_monoid_object` |
| 3090 | def | `F1SpectraAnchorG.ZtwentyStar` | `F1SpectraAnchorG.ztwenty_star` |
| 3092 | theorem | `F1SpectraAnchorG.ZtwentyStar_card` | `F1SpectraAnchorG.ztwenty_star_card` |
| 3104 | theorem | `F1SpectraAnchorG.primes_land_in_ZtwentyStar` | `F1SpectraAnchorG.primes_land_in_ztwenty_star` |
| 3403 | theorem | `F1SpectraAnchorG.red4_natCast` | `F1SpectraAnchorG.red4_nat_cast` |
| 3406 | theorem | `F1SpectraAnchorG.red5_natCast` | `F1SpectraAnchorG.red5_nat_cast` |
| 3626 | theorem | `F1SpectraAnchorG.isSquare_zmod5_iff` | `F1SpectraAnchorG.is_square_zmod5_iff` |
| 4334 | theorem | `F1Pendientes.mk_intCast_eq_zero` | `F1Pendientes.mk_int_cast_eq_zero` |
| 4341 | theorem | `F1Pendientes.mk_natCast_eq` | `F1Pendientes.mk_nat_cast_eq` |
| 4350 | theorem | `F1Pendientes.mk_intCast_pow` | `F1Pendientes.mk_int_cast_pow` |
| 4874 | def | `F1WeilFunctional.primeCoeff` | `F1WeilFunctional.prime_coeff` |
| 4880 | theorem | `F1WeilFunctional.vonMangoldt_prime_pow` | `F1WeilFunctional.von_mangoldt_prime_pow` |
| 4934 | def | `F1WeilFunctional.WeilPositivityChi5` | `F1WeilFunctional.weil_positivity_chi5` |
| 5096 | theorem | `F1PrimonSpace.twistedTrace_succ` | `F1PrimonSpace.twisted_trace_succ` |
| 5235 | theorem | `F1PCFUnified.admissible_subset_ZtwentyStar` | `F1PCFUnified.admissible_subset_ztwenty_star` |
| 5386 | theorem | `F1PCFUnified.ZtwentyStar_crt_injective` | `F1PCFUnified.ztwenty_star_crt_injective` |
| 5528 | theorem | `F1PCFUnified.ZtwentyStar_shift_invariant` | `F1PCFUnified.ztwenty_star_shift_invariant` |
| 6177 | def | `F1PCFUnified.dofCount` | `F1PCFUnified.dof_count` |
| 6181 | def | `F1PCFUnified.zeroCount` | `F1PCFUnified.zero_count` |
| 6845 | inductive | `F1PCFUnified.PlaceType` | `F1PCFUnified.place_type` |
| 6852 | def | `F1PCFUnified.placeOf` | `F1PCFUnified.place_of` |
| 6869 | def | `F1PCFUnified.normOf` | `F1PCFUnified.norm_of` |
| 6884 | def | `F1PCFUnified.multOf` | `F1PCFUnified.mult_of` |
| 6985 | def | `F1PCFUnified.localScale` | `F1PCFUnified.local_scale` |
| 7135 | def | `F1PCFUnified.spacingScale` | `F1PCFUnified.spacing_scale` |
| 7282 | def | `F1PCFUnified.totalVariation` | `F1PCFUnified.total_variation` |
| 7294 | theorem | `F1PCFUnified.totalVariation_comm` | `F1PCFUnified.total_variation_comm` |
| 7301 | theorem | `F1PCFUnified.totalVariation_eq_zero` | `F1PCFUnified.total_variation_eq_zero` |
| 7325 | structure | `F1PCFUnified.StatisticalTransport` | `F1PCFUnified.statistical_transport` |
| 7366 | def | `F1PCFUnified.StableProperty` | `F1PCFUnified.stable_property` |
| 7607 | structure | `F1PCFUnified.RealQuadUnit` | `F1PCFUnified.real_quad_unit` |
| 8067 | def | `F1PCFUnified.EulerEvenValues` | `F1PCFUnified.euler_even_values` |
| 8110 | def | `F1PCFUnified.LiCriterion` | `F1PCFUnified.li_criterion` |
| 8157 | def | `F1PCFUnified.psiK` | `F1PCFUnified.psi_k` |
| 8170 | def | `F1PCFUnified.SixthForm` | `F1PCFUnified.sixth_form` |
| 8563 | def | `F1PCFUnified.critTerm` | `F1PCFUnified.crit_term` |
| 8567 | def | `F1PCFUnified.critRho` | `F1PCFUnified.crit_rho` |
| 8570 | theorem | `F1PCFUnified.critRho_ne_zero` | `F1PCFUnified.crit_rho_ne_zero` |
| 8867 | def | `F1PCFUnified.kleinPartner` | `F1PCFUnified.klein_partner` |
| 8872 | theorem | `F1PCFUnified.kleinPartner_im` | `F1PCFUnified.klein_partner_im` |
| 8877 | theorem | `F1PCFUnified.kleinPartner_re` | `F1PCFUnified.klein_partner_re` |
| 8884 | theorem | `F1PCFUnified.kleinPartner_ne_iff` | `F1PCFUnified.klein_partner_ne_iff` |
| 8930 | def | `F1PCFUnified.radialSeparation` | `F1PCFUnified.radial_separation` |
| 8934 | theorem | `F1PCFUnified.radialSeparation_eq` | `F1PCFUnified.radial_separation_eq` |
| 9193 | def | `F1PCFUnified.GaussDigammaQuarter` | `F1PCFUnified.gauss_digamma_quarter` |
| 10090 | def | `F1PCFUnified.MertensSecond` | `F1PCFUnified.mertens_second` |
| 10095 | def | `F1PCFUnified.ChebyshevBound` | `F1PCFUnified.chebyshev_bound` |
| 10287 | theorem | `F1PCFUnified.liMap_cube` | `F1PCFUnified.li_map_cube` |
| 10296 | theorem | `F1PCFUnified.liMap_fixed_iff` | `F1PCFUnified.li_map_fixed_iff` |
| 10311 | theorem | `F1PCFUnified.liMap_fixed_points` | `F1PCFUnified.li_map_fixed_points` |
| 11318 | def | `F1PCFUnified.FourthLevel` | `F1PCFUnified.fourth_level` |
| 12124 | def | `F1PCFUnified.AnchorSecondSum` | `F1PCFUnified.anchor_second_sum` |
| 12130 | def | `F1PCFUnified.RatioBoundedByQuarter` | `F1PCFUnified.ratio_bounded_by_quarter` |
| 12185 | def | `F1PCFUnified.ModulusNearOne` | `F1PCFUnified.modulus_near_one` |
| 12586 | def | `F1PCFUnified.WindowMargin` | `F1PCFUnified.window_margin` |
| 13184 | def | `F1PCFUnified.ArgumentWinds` | `F1PCFUnified.argument_winds` |
| 13191 | def | `F1PCFUnified.IntegerCount` | `F1PCFUnified.integer_count` |
| 13200 | def | `F1PCFUnified.CountingPhase` | `F1PCFUnified.counting_phase` |
| 13393 | def | `F1PCFUnified.PhaseInjectiveInConductor` | `F1PCFUnified.phase_injective_in_conductor` |
| 13637 | def | `F1PCFUnified.DeviationHasChiFourType` | `F1PCFUnified.deviation_has_chi_four_type` |
| 14383 | def | `F1PCFUnified.SpectralEmbedding` | `F1PCFUnified.spectral_embedding` |
| 14772 | def | `F1PCFUnified.HadamardAnchor` | `F1PCFUnified.hadamard_anchor` |
| 14782 | def | `F1PCFUnified.WeilExplicitFormula` | `F1PCFUnified.weil_explicit_formula` |
| 14792 | def | `F1PCFUnified.UnconditionalWindow` | `F1PCFUnified.unconditional_window` |
| 14797 | def | `F1PCFUnified.WeilCriterion` | `F1PCFUnified.weil_criterion` |
| 14805 | def | `F1PCFUnified.NoUniformMargin` | `F1PCFUnified.no_uniform_margin` |
| 14819 | def | `F1PCFUnified.AnchorZeroFreeRegion` | `F1PCFUnified.anchor_zero_free_region` |
| 14827 | def | `F1PCFUnified.GlobalProductIsOne` | `F1PCFUnified.global_product_is_one` |
| 14837 | def | `F1PCFUnified.TheSandwichHolds` | `F1PCFUnified.the_sandwich_holds` |
| 14847 | def | `F1PCFUnified.OverDetermined` | `F1PCFUnified.over_determined` |
| 14903 | def | `F1PCFUnified.DerivedUnit` | `F1PCFUnified.derived_unit` |
| 14949 | def | `F1PCFUnified.AdditionForgottenButGoldenSurvives` | `F1PCFUnified.addition_forgotten_but_golden_survives` |
| 14980 | def | `F1PCFUnified.ProvenAboutTheZeroSet` | `F1PCFUnified.proven_about_the_zero_set` |
| 15062 | def | `F1PCFUnified.MeasurementRegister` | `F1PCFUnified.measurement_register` |
| 15651 | def | `F1PCFUnified.uRadial` | `F1PCFUnified.u_radial` |
| 15804 | theorem | `F1PCFUnified.normSq_shift_eq_iff` | `F1PCFUnified.norm_sq_shift_eq_iff` |
| 16086 | theorem | `F1PCFUnified.invariant_is_normSq` | `F1PCFUnified.invariant_is_norm_sq` |
| 16094 | def | `F1PCFUnified.PentagonCosines` | `F1PCFUnified.pentagon_cosines` |
| 16149 | theorem | `F1PCFUnified.liFix_pair_is_reflection_and_reciprocal` | `F1PCFUnified.li_fix_pair_is_reflection_and_reciprocal` |
| 16315 | def | `F1PCFUnified.TailMonotone` | `F1PCFUnified.tail_monotone` |
| 16414 | def | `F1PCFUnified.kleinOrbit` | `F1PCFUnified.klein_orbit` |
| 16771 | def | `F1PCFUnified.TwoTraces` | `F1PCFUnified.two_traces` |
| 17010 | def | `F1PCFUnified.PrimitiveTwentieth` | `F1PCFUnified.primitive_twentieth` |
| 17114 | def | `F1PCFUnified.ApexBothFaces` | `F1PCFUnified.apex_both_faces` |
| 17309 | def | `F1PCFUnified.FibSplit` | `F1PCFUnified.fib_split` |
| 17344 | def | `F1PCFUnified.WeilPositive` | `F1PCFUnified.weil_positive` |
| 17347 | def | `F1PCFUnified.WeilPositiveOnWindow` | `F1PCFUnified.weil_positive_on_window` |
| 17351 | def | `F1PCFUnified.LiPositive` | `F1PCFUnified.li_positive` |
| 17397 | def | `F1PCFUnified.gaussSeq` | `F1PCFUnified.gauss_seq` |
| 17437 | def | `F1PCFUnified.GaussSplit` | `F1PCFUnified.gauss_split` |
| 17528 | def | `F1PCFUnified.crossSeq` | `F1PCFUnified.cross_seq` |
| 17563 | def | `F1PCFUnified.JointResidue` | `F1PCFUnified.joint_residue` |
| 17866 | def | `F1PCFUnified.cosTernary` | `F1PCFUnified.cos_ternary` |
| 18077 | def | `F1PCFUnified.unitsTwenty` | `F1PCFUnified.units_twenty` |
| 18154 | def | `F1PCFUnified.EulerDichotomy` | `F1PCFUnified.euler_dichotomy` |
| 18184 | def | `F1PCFUnified.ClassNumberFormula` | `F1PCFUnified.class_number_formula` |
| 18299 | def | `F1PCFUnified.unitsTwentyF` | `F1PCFUnified.units_twenty_f` |
| 18358 | def | `F1PCFUnified.EulerRoute` | `F1PCFUnified.euler_route` |
| 18504 | def | `F1PCFUnified.AnchorSideB` | `F1PCFUnified.anchor_side_b` |
| 18555 | def | `F1PCFUnified.RouteFourteen` | `F1PCFUnified.route_fourteen` |
| 18604 | def | `F1PCFUnified.ChainInjective` | `F1PCFUnified.chain_injective` |
| 18756 | def | `F1PCFUnified.FreeTarget` | `F1PCFUnified.free_target` |
| 18763 | def | `F1PCFUnified.DeterminedTarget` | `F1PCFUnified.determined_target` |
| 18899 | def | `F1PCFUnified.oneIndexFamily` | `F1PCFUnified.one_index_family` |
| 18947 | def | `F1PCFUnified.TwoIndexDense` | `F1PCFUnified.two_index_dense` |
| 18994 | def | `F1PCFUnified.muFamily` | `F1PCFUnified.mu_family` |
| 19027 | def | `F1PCFUnified.specSum` | `F1PCFUnified.spec_sum` |
| 19030 | def | `F1PCFUnified.specProd` | `F1PCFUnified.spec_prod` |
| 19143 | def | `F1PCFUnified.ComposedBound` | `F1PCFUnified.composed_bound` |
| 19169 | def | `F1PCFUnified.MeasuredRange` | `F1PCFUnified.measured_range` |
| 19323 | def | `F1PCFUnified.UpstairsRadial` | `F1PCFUnified.upstairs_radial` |
| 19451 | def | `F1PCFUnified.HasGapAtOne` | `F1PCFUnified.has_gap_at_one` |
| 19474 | def | `F1PCFUnified.CurrentInterval` | `F1PCFUnified.current_interval` |
| 19671 | def | `F1PCFUnified.HadamardFromAnchor` | `F1PCFUnified.hadamard_from_anchor` |
| 19689 | def | `F1PCFUnified.TraceForm` | `F1PCFUnified.trace_form` |
| 19785 | def | `F1PCFUnified.famTerm` | `F1PCFUnified.fam_term` |
| 19792 | def | `F1PCFUnified.ProducedByPhi` | `F1PCFUnified.produced_by_phi` |
| 19805 | def | `F1PCFUnified.ChainInjective₆` | `F1PCFUnified.chain_injective6` |
| 19824 | def | `F1PCFUnified.DecidedRange` | `F1PCFUnified.decided_range` |
| 19989 | def | `F1PCFUnified.MeasuredRepulsion` | `F1PCFUnified.measured_repulsion` |
| 20175 | def | `F1PCFUnified.RepulsionOn` | `F1PCFUnified.repulsion_on` |
| 20232 | structure | `F1PCFUnified.ThreeRegimes` | `F1PCFUnified.three_regimes` |
| 20240 | def | `F1PCFUnified.corpusRegimes` | `F1PCFUnified.corpus_regimes` |
| 20325 | def | `F1PCFUnified.kleinMate` | `F1PCFUnified.klein_mate` |
| 20348 | def | `F1PCFUnified.radialDeviation` | `F1PCFUnified.radial_deviation` |
| 20369 | def | `F1PCFUnified.ModulusOnLine` | `F1PCFUnified.modulus_on_line` |
| 20387 | def | `F1PCFUnified.NoRepeatedOrdinates` | `F1PCFUnified.no_repeated_ordinates` |
| 20558 | def | `F1PCFUnified.ObjectBijection` | `F1PCFUnified.object_bijection` |
| 20636 | def | `F1PCFUnified.unitsT` | `F1PCFUnified.units_t` |
| 20639 | def | `F1PCFUnified.baseTenDigits` | `F1PCFUnified.base_ten_digits` |
| 20650 | structure | `F1PCFUnified.ModTwoStructure` | `F1PCFUnified.mod_two_structure` |
| 20716 | def | `F1PCFUnified.BaseReach` | `F1PCFUnified.base_reach` |
| 20890 | def | `F1PCFUnified.ModOnLine₇` | `F1PCFUnified.mod_on_line7` |
| 20915 | def | `F1PCFUnified.JointDensity` | `F1PCFUnified.joint_density` |
| 20920 | def | `F1PCFUnified.MinSpacingBound` | `F1PCFUnified.min_spacing_bound` |
| 21029 | def | `F1PCFUnified.ClosedUnderMate` | `F1PCFUnified.closed_under_mate` |
| 21049 | def | `F1PCFUnified.OnTheLine` | `F1PCFUnified.on_the_line` |
| 21052 | def | `F1PCFUnified.SharesOrdinate` | `F1PCFUnified.shares_ordinate` |
| 21183 | def | `F1PCFUnified.FunctionalEquation` | `F1PCFUnified.functional_equation` |
| 21189 | def | `F1PCFUnified.RealCoefficients` | `F1PCFUnified.real_coefficients` |
| 21316 | def | `F1PCFUnified.radSep` | `F1PCFUnified.rad_sep` |
| 21323 | theorem | `F1PCFUnified.radSep_eq_two_dev` | `F1PCFUnified.rad_sep_eq_two_dev` |
| 21329 | theorem | `F1PCFUnified.radSep_zero_iff` | `F1PCFUnified.rad_sep_zero_iff` |
| 21396 | def | `F1PCFUnified.MeasuredRate` | `F1PCFUnified.measured_rate` |
| 21492 | def | `F1PCFUnified.ternaryOrder` | `F1PCFUnified.ternary_order` |
| 21506 | def | `F1PCFUnified.specFromG` | `F1PCFUnified.spec_from_g` |
| 21685 | def | `F1PCFUnified.corpusThr` | `F1PCFUnified.corpus_thr` |
| 21688 | def | `F1PCFUnified.statusAt` | `F1PCFUnified.status_at` |
| 21814 | def | `F1PCFUnified.LiCoordDecay` | `F1PCFUnified.li_coord_decay` |
| 21839 | def | `F1PCFUnified.fejerEnv` | `F1PCFUnified.fejer_env` |
| 22027 | def | `F1PCFUnified.FourOtherFaces` | `F1PCFUnified.four_other_faces` |
| 22117 | def | `F1PCFUnified.liTerm` | `F1PCFUnified.li_term` |
| 22181 | def | `F1PCFUnified.LiPositive₈` | `F1PCFUnified.li_positive8` |
| 22185 | def | `F1PCFUnified.ProductFixed` | `F1PCFUnified.product_fixed` |
| 22287 | def | `F1PCFUnified.specPos` | `F1PCFUnified.spec_pos` |
| 22335 | def | `F1PCFUnified.MemExact` | `F1PCFUnified.mem_exact` |
| 22336 | def | `F1PCFUnified.MemTwoValues` | `F1PCFUnified.mem_two_values` |
| 22337 | def | `F1PCFUnified.MemSpectral` | `F1PCFUnified.mem_spectral` |
| 22369 | def | `F1PCFUnified.PremiseA` | `F1PCFUnified.premise_a` |
| 22450 | inductive | `F1PCFUnified.ZeroSetStatus` | `F1PCFUnified.zero_set_status` |
| 22475 | def | `F1PCFUnified.cutoffAt` | `F1PCFUnified.cutoff_at` |
| 22504 | def | `F1PCFUnified.WeilMargin` | `F1PCFUnified.weil_margin` |
| 22513 | def | `F1PCFUnified.SandwichBounds` | `F1PCFUnified.sandwich_bounds` |
| 22623 | def | `F1PCFUnified.TowerIntegral` | `F1PCFUnified.tower_integral` |
| 22628 | def | `F1PCFUnified.FibSplitAdditive` | `F1PCFUnified.fib_split_additive` |
| 22689 | def | `F1PCFUnified.excessGap` | `F1PCFUnified.excess_gap` |
| 22803 | structure | `F1PCFUnified.ZeroSideResults` | `F1PCFUnified.zero_side_results` |
| 22813 | def | `F1PCFUnified.corpusZeroSide` | `F1PCFUnified.corpus_zero_side` |
| 22825 | def | `F1PCFUnified.DecidedRange₂` | `F1PCFUnified.decided_range2` |
| 22974 | inductive | `F1PCFUnified.MyCollapse` | `F1PCFUnified.my_collapse` |
| 23007 | def | `F1PCFUnified.levelIndex` | `F1PCFUnified.level_index` |
| 23096 | def | `F1PCFUnified.discOf` | `F1PCFUnified.disc_of` |
| 23131 | def | `F1PCFUnified.chainE` | `F1PCFUnified.chain_e` |
| 23293 | def | `F1PCFUnified.discP` | `F1PCFUnified.disc_p` |
| 23318 | def | `F1PCFUnified.inChain` | `F1PCFUnified.in_chain` |
| 23339 | def | `F1PCFUnified.IntegralityConjecture` | `F1PCFUnified.integrality_conjecture` |
| 23344 | def | `F1PCFUnified.DiscBound` | `F1PCFUnified.disc_bound` |
| 23463 | def | `F1PCFUnified.LiOneClosedForm` | `F1PCFUnified.li_one_closed_form` |
| 23484 | def | `F1PCFUnified.CountingPhaseValue` | `F1PCFUnified.counting_phase_value` |
| 23507 | def | `F1PCFUnified.IsBound` | `F1PCFUnified.is_bound` |
| 23510 | def | `F1PCFUnified.IsValue` | `F1PCFUnified.is_value` |
| 23887 | def | `F1PCFUnified.DiscBoundGolden` | `F1PCFUnified.disc_bound_golden` |
| 24085 | def | `F1PCFUnified.HadamardAtAnchor` | `F1PCFUnified.hadamard_at_anchor` |
| 24107 | def | `F1PCFUnified.AggregateDatum` | `F1PCFUnified.aggregate_datum` |
| 24114 | def | `F1PCFUnified.IndividualQuantisation` | `F1PCFUnified.individual_quantisation` |
| 24431 | def | `F1PCFUnified.SignHalf` | `F1PCFUnified.sign_half` |
| 24812 | def | `F1PCFUnified.PhiExpansion` | `F1PCFUnified.phi_expansion` |
| 24816 | def | `F1PCFUnified.IsMonomial` | `F1PCFUnified.is_monomial` |
| 24844 | def | `F1PCFUnified.HasExpansion` | `F1PCFUnified.has_expansion` |
| 25122 | def | `F1PCFUnified.InvariantConjecture` | `F1PCFUnified.invariant_conjecture` |
| 25286 | def | `F1PCFUnified.orbitCard` | `F1PCFUnified.orbit_card` |
| 26401 | def | `F1PCFUnified.PerZero` | `F1PCFUnified.per_zero` |
| 26405 | def | `F1PCFUnified.HeightIndependent` | `F1PCFUnified.height_independent` |
| 26414 | def | `F1PCFUnified.orbitCardOf` | `F1PCFUnified.orbit_card_of` |
| 27109 | def | `F1PCFUnified.PositivityRoute` | `F1PCFUnified.positivity_route` |
| 27492 | def | `F1PCFUnified.LineToCircle` | `F1PCFUnified.line_to_circle` |
| 27510 | inductive | `F1PCFUnified.HalfSlot` | `F1PCFUnified.half_slot` |
| 27691 | def | `F1PCFUnified.muIdx` | `F1PCFUnified.mu_idx` |
| 27723 | def | `F1PCFUnified.ReInMuFamily` | `F1PCFUnified.re_in_mu_family` |
| 28076 | def | `F1PCFUnified.LiActsOnZeros` | `F1PCFUnified.li_acts_on_zeros` |
| 28120 | def | `F1PCFUnified.ZerosInFixedLocus` | `F1PCFUnified.zeros_in_fixed_locus` |
| 28312 | def | `F1PCFUnified.ZeroSetDeterminedByPhi` | `F1PCFUnified.zero_set_determined_by_phi` |
| 28494 | def | `F1PCFUnified.RadiusBound` | `F1PCFUnified.radius_bound` |
| 28522 | def | `F1PCFUnified.InGoldenFamily` | `F1PCFUnified.in_golden_family` |
| 28727 | def | `F1PCFUnified.SpacingsRepel` | `F1PCFUnified.spacings_repel` |
| 28927 | def | `F1PCFUnified.LineCircleIdentity` | `F1PCFUnified.line_circle_identity` |
| 28944 | def | `F1PCFUnified.OperatorNormIsApex` | `F1PCFUnified.operator_norm_is_apex` |
| 28961 | def | `F1PCFUnified.ZerosOnTheLeg` | `F1PCFUnified.zeros_on_the_leg` |
| 29198 | def | `F1PCFUnified.isDiscrete` | `F1PCFUnified.is_discrete` |
| 29382 | def | `F1PCFUnified.LiOneIsLogDerivative` | `F1PCFUnified.li_one_is_log_derivative` |
| 29392 | def | `F1PCFUnified.LambdaLogDerivativeAtOne` | `F1PCFUnified.lambda_log_derivative_at_one` |
| 29418 | def | `F1PCFUnified.HadamardAnchorValue` | `F1PCFUnified.hadamard_anchor_value` |
| 29573 | def | `F1PCFUnified.HadamardLogDerivative` | `F1PCFUnified.hadamard_log_derivative` |
| 29578 | def | `F1PCFUnified.FunctionalSymmetry` | `F1PCFUnified.functional_symmetry` |
| 29582 | def | `F1PCFUnified.AnchorValue` | `F1PCFUnified.anchor_value` |
| 29636 | def | `F1PCFUnified.TailEstimate` | `F1PCFUnified.tail_estimate` |
| 29859 | def | `F1PCFUnified.UnconfinedFamily` | `F1PCFUnified.unconfined_family` |
| 30048 | def | `F1PCFUnified.InInterval` | `F1PCFUnified.in_interval` |
| 30184 | def | `F1PCFUnified.WeilCriterion₃` | `F1PCFUnified.weil_criterion3` |
| 30189 | def | `F1PCFUnified.WindowProven` | `F1PCFUnified.window_proven` |
| 30462 | inductive | `F1PCFUnified.OrderTwoSource` | `F1PCFUnified.order_two_source` |
| 30494 | def | `F1PCFUnified.OnlyDatum` | `F1PCFUnified.only_datum` |
| 30608 | def | `F1PCFUnified.sameValue` | `F1PCFUnified.same_value` |
| 30725 | def | `F1PCFUnified.IsIsometry` | `F1PCFUnified.is_isometry` |
| 30915 | def | `F1PCFUnified.ProducedByTheIdentity` | `F1PCFUnified.produced_by_the_identity` |
| 31110 | def | `F1PCFUnified.HasIndex` | `F1PCFUnified.has_index` |
| 31131 | def | `F1PCFUnified.MemExact₇` | `F1PCFUnified.mem_exact7` |
| 31132 | def | `F1PCFUnified.MemTwoValues₇` | `F1PCFUnified.mem_two_values7` |
| 31313 | def | `F1PCFUnified.WindowMargin₈` | `F1PCFUnified.window_margin8` |
| 31506 | def | `F1PCFUnified.WindowUpTo` | `F1PCFUnified.window_up_to` |
| 31510 | def | `F1PCFUnified.WeilNeedsAll` | `F1PCFUnified.weil_needs_all` |
| 31683 | def | `F1PCFUnified.SelfAdjointRealSpectrum` | `F1PCFUnified.self_adjoint_real_spectrum` |
| 31689 | def | `F1PCFUnified.SpectrumIsTheZeros` | `F1PCFUnified.spectrum_is_the_zeros` |
| 31749 | inductive | `F1PCFUnified.OperatorRequirement` | `F1PCFUnified.operator_requirement` |
| 31764 | def | `F1PCFUnified.hppsMeets` | `F1PCFUnified.hpps_meets` |
| 31919 | def | `F1PCFUnified.PhiFaceIsHalf` | `F1PCFUnified.phi_face_is_half` |
| 31980 | inductive | `F1PCFUnified.OmegaRequirement` | `F1PCFUnified.omega_requirement` |
| 31992 | def | `F1PCFUnified.omegaMeets` | `F1PCFUnified.omega_meets` |
| 32134 | def | `F1PCFUnified.ComponentsAreInvolutions` | `F1PCFUnified.components_are_involutions` |
| 32174 | def | `F1PCFUnified.OperatorNormIsTheInvariant` | `F1PCFUnified.operator_norm_is_the_invariant` |
| 32336 | def | `F1PCFUnified.LineIsLegSix` | `F1PCFUnified.line_is_leg_six` |
| 32339 | def | `F1PCFUnified.SpectralPositionIsApex` | `F1PCFUnified.spectral_position_is_apex` |
| 32365 | def | `F1PCFUnified.ModulusCoordinate` | `F1PCFUnified.modulus_coordinate` |
| 32369 | def | `F1PCFUnified.SpectralCoordinate` | `F1PCFUnified.spectral_coordinate` |
| 32525 | def | `F1PCFUnified.AnchorOnLambda` | `F1PCFUnified.anchor_on_lambda` |
| 32536 | def | `F1PCFUnified.ZIsAVSet` | `F1PCFUnified.z_is_av_set` |
| 32565 | def | `F1PCFUnified.ModulusIsPhiPower` | `F1PCFUnified.modulus_is_phi_power` |
| 32580 | def | `F1PCFUnified.SpectrumLevel` | `F1PCFUnified.spectrum_level` |
| 32800 | def | `F1PCFUnified.PositiveSpectralPosition` | `F1PCFUnified.positive_spectral_position` |
| 33151 | def | `F1PCFUnified.stripZeros` | `F1PCFUnified.strip_zeros` |
| 33154 | theorem | `F1PCFUnified.mem_stripZeros` | `F1PCFUnified.mem_strip_zeros` |
| 33186 | theorem | `F1PCFUnified.realCoefficients_of_conj_comm` | `F1PCFUnified.real_coefficients_of_conj_comm` |
| 33226 | theorem | `F1PCFUnified.minSpacingBound_iff_minSpacing` | `F1PCFUnified.min_spacing_bound_iff_min_spacing` |
| 33381 | def | `F1PCFUnified.lucasN` | `F1PCFUnified.lucas_n` |
| 33386 | theorem | `F1PCFUnified.lucasN_pos` | `F1PCFUnified.lucas_n_pos` |
| 33394 | theorem | `F1PCFUnified.lucasN_even_ge_two` | `F1PCFUnified.lucas_n_even_ge_two` |
| 33666 | theorem | `F1PCFUnified.inChain_iff_zero_of_lt_one` | `F1PCFUnified.in_chain_iff_zero_of_lt_one` |
| 33919 | theorem | `F1PCFUnified.liMap_abs_eq_one_iff_half` | `F1PCFUnified.li_map_abs_eq_one_iff_half` |
| 33950 | def | `F1PCFUnified.chi5ZeroRealParts` | `F1PCFUnified.chi5_zero_real_parts` |
| 34007 | theorem | `F1PCFUnified.routeB_iff_premiseA` | `F1PCFUnified.route_b_iff_premise_a` |
| 34033 | theorem | `F1PCFUnified.routeA_needs_no_conjugation` | `F1PCFUnified.route_a_needs_no_conjugation` |
| 34037 | theorem | `F1PCFUnified.zeroSetDeterminedByPhi_is_vacuous` | `F1PCFUnified.zero_set_determined_by_phi_is_vacuous` |
| 34041 | def | `F1PCFUnified.ZeroSetGenuinelyDeterminedByPhi` | `F1PCFUnified.zero_set_genuinely_determined_by_phi` |
| 34132 | theorem | `F1PCFUnified.spectralPoly_factors` | `F1PCFUnified.spectral_poly_factors` |
| 34273 | def | `F1PCFUnified.symmetryLocus` | `F1PCFUnified.symmetry_locus` |
| 34275 | theorem | `F1PCFUnified.mem_symmetryLocus_iff` | `F1PCFUnified.mem_symmetry_locus_iff` |
| 34307 | theorem | `F1PCFUnified.zeroCoord_pos_on_zeros` | `F1PCFUnified.zero_coord_pos_on_zeros` |
| 34431 | def | `F1PCFUnified.gammaThreshold` | `F1PCFUnified.gamma_threshold` |
| 34511 | theorem | `F1PCFUnified.discBound_of_noLowZeros` | `F1PCFUnified.disc_bound_of_no_low_zeros` |
| 34550 | theorem | `F1PCFUnified.noLowZeros_is_what_remains_of_the_bound` | `F1PCFUnified.no_low_zeros_is_what_remains_of_the_bound` |
| 34843 | theorem | `F1PCFUnified.phiUnit_is_genuine` | `F1PCFUnified.phi_unit_is_genuine` |
| 35379 | theorem | `F1PCFUnified.valPhi_realise` | `F1PCFUnified.val_phi_realise` |
| 35386 | theorem | `F1PCFUnified.valPhi_mul` | `F1PCFUnified.val_phi_mul` |
| 35406 | theorem | `F1PCFUnified.valPhi_small_under_confinement` | `F1PCFUnified.val_phi_small_under_confinement` |
| 35430 | def | `F1PCFUnified.HasDegree` | `F1PCFUnified.has_degree` |
| 35444 | theorem | `F1PCFUnified.hasDegree_gives_indexing` | `F1PCFUnified.has_degree_gives_indexing` |
| 35449 | theorem | `F1PCFUnified.hasDegree_gives_chain_injective` | `F1PCFUnified.has_degree_gives_chain_injective` |
| 35685 | def | `F1PCFUnified.OmegaZ` | `F1PCFUnified.omega_z` |
| 35687 | theorem | `F1PCFUnified.omegaZ_exponent_add` | `F1PCFUnified.omega_z_exponent_add` |
| 35699 | theorem | `F1PCFUnified.omegaZ_factors_mod_three` | `F1PCFUnified.omega_z_factors_mod_three` |
| 35795 | theorem | `F1PCFUnified.valPhi_conjugates_power_with_psi` | `F1PCFUnified.val_phi_conjugates_power_with_psi` |
| 35938 | theorem | `F1PCFUnified.tower_level_is_valPhi` | `F1PCFUnified.tower_level_is_val_phi` |
| 36178 | theorem | `F1PCFUnified.realDegree_explicit` | `F1PCFUnified.real_degree_explicit` |
| 36187 | def | `F1PCFUnified.RealDegreeIsIntegral` | `F1PCFUnified.real_degree_is_integral` |
| 36190 | theorem | `F1PCFUnified.hasDegree_iff_integral` | `F1PCFUnified.has_degree_iff_integral` |
| 36228 | theorem | `F1PCFUnified.E_gives_realDegree_zero` | `F1PCFUnified.e_gives_real_degree_zero` |
| 36234 | theorem | `F1PCFUnified.E_gives_realDegree_integrality` | `F1PCFUnified.e_gives_real_degree_integrality` |
| 36293 | theorem | `F1PCFUnified.spectralEmbedding_iff_integrality` | `F1PCFUnified.spectral_embedding_iff_integrality` |
| 36318 | def | `F1PCFUnified.apexPoly` | `F1PCFUnified.apex_poly` |
| 36320 | theorem | `F1PCFUnified.apexPoly_roots` | `F1PCFUnified.apex_poly_roots` |
| 36343 | def | `F1PCFUnified.degreeModThree` | `F1PCFUnified.degree_mod_three` |
| 36346 | theorem | `F1PCFUnified.degreeModThree_has_finite_target` | `F1PCFUnified.degree_mod_three_has_finite_target` |
| 36471 | theorem | `F1PCFUnified.valPhi_two_pow` | `F1PCFUnified.val_phi_two_pow` |
| 36497 | theorem | `F1PCFUnified.phiSq_is_quad_unit` | `F1PCFUnified.phi_sq_is_quad_unit` |
| 36506 | theorem | `F1PCFUnified.twoPlusSqrtThree_is_quad_unit` | `F1PCFUnified.two_plus_sqrt_three_is_quad_unit` |
| 36538 | theorem | `F1PCFUnified.minSpacing_exists_on_finite_windows` | `F1PCFUnified.min_spacing_exists_on_finite_windows` |
| 36591 | theorem | `F1PCFUnified.valPhi_on_family_unconditional` | `F1PCFUnified.val_phi_on_family_unconditional` |
| 36595 | theorem | `F1PCFUnified.discBound_is_a_theorem` | `F1PCFUnified.disc_bound_is_a_theorem` |
| 36600 | theorem | `F1PCFUnified.minSpacing_is_a_theorem_on_windows` | `F1PCFUnified.min_spacing_is_a_theorem_on_windows` |
| 36605 | theorem | `F1PCFUnified.hasDegree_is_exactly_E` | `F1PCFUnified.has_degree_is_exactly_e` |
| 36999 | theorem | `F1PCFUnified.valPhi_is_the_morphism` | `F1PCFUnified.val_phi_is_the_morphism` |
| 37495 | theorem | `F1PCFUnified.hasDegree_gives_the_fibre_model` | `F1PCFUnified.has_degree_gives_the_fibre_model` |
| 37514 | theorem | `F1PCFUnified.li_term_is_liMap` | `F1PCFUnified.li_term_is_li_map` |
| 37546 | def | `F1PCFUnified.liCoeffZ` | `F1PCFUnified.li_coeff_z` |
| 37549 | theorem | `F1PCFUnified.liCoeffZ_is_indexed_by_zeros` | `F1PCFUnified.li_coeff_z_is_indexed_by_zeros` |
| 37561 | def | `F1PCFUnified.liTermChi` | `F1PCFUnified.li_term_chi` |
| 37563 | theorem | `F1PCFUnified.liTerm_re_nonneg_on_line` | `F1PCFUnified.li_term_re_nonneg_on_line` |
| 37572 | theorem | `F1PCFUnified.liCoeffZ_re_nonneg_of_E` | `F1PCFUnified.li_coeff_z_re_nonneg_of_e` |
| 37585 | theorem | `F1PCFUnified.liTerm_modulus_escapes` | `F1PCFUnified.li_term_modulus_escapes` |
| 37590 | theorem | `F1PCFUnified.liCoeffZ_is_liCoeff_on_the_image` | `F1PCFUnified.li_coeff_z_is_li_coeff_on_the_image` |
| 37737 | def | `F1PCFUnified.OrdinatesBoundedAway` | `F1PCFUnified.ordinates_bounded_away` |
| 37740 | def | `F1PCFUnified.NoRealZero` | `F1PCFUnified.no_real_zero` |
| 37754 | def | `F1PCFUnified.OrdinatesDiscreteAtZero` | `F1PCFUnified.ordinates_discrete_at_zero` |
| 37771 | def | `F1PCFUnified.ClassNumberFormulaChi5` | `F1PCFUnified.class_number_formula_chi5` |
| 37774 | theorem | `F1PCFUnified.classNumber_gives_nonvanishing` | `F1PCFUnified.class_number_gives_nonvanishing` |
| 37782 | theorem | `F1PCFUnified.classNumber_is_the_phi_face` | `F1PCFUnified.class_number_is_the_phi_face` |
| 37860 | theorem | `F1PCFUnified.conjectureE_unfolds` | `F1PCFUnified.conjecture_e_unfolds` |
| 37878 | theorem | `F1PCFUnified.chi5Zero_mem_stripZeros` | `F1PCFUnified.chi5_zero_mem_strip_zeros` |
| 37933 | theorem | `F1PCFUnified.ZtwentyStar_all_odd` | `F1PCFUnified.ztwenty_star_all_odd` |
| 37940 | theorem | `F1PCFUnified.ZtwentyStar_odd_kills_additive` | `F1PCFUnified.ztwenty_star_odd_kills_additive` |
| 37944 | def | `F1PCFUnified.TraceIntegral` | `F1PCFUnified.trace_integral` |
| 37947 | theorem | `F1PCFUnified.traceIntegral_iff_E` | `F1PCFUnified.trace_integral_iff_e` |
| 37952 | theorem | `F1PCFUnified.traceIntegral_of_E` | `F1PCFUnified.trace_integral_of_e` |
| 37957 | theorem | `F1PCFUnified.isMonomial_one` | `F1PCFUnified.is_monomial_one` |
| 37960 | theorem | `F1PCFUnified.isMonomial_mul` | `F1PCFUnified.is_monomial_mul` |
| 37970 | theorem | `F1PCFUnified.isMonomial_pos` | `F1PCFUnified.is_monomial_pos` |
| 37984 | theorem | `F1PCFUnified.valPhi_leftInverse` | `F1PCFUnified.val_phi_left_inverse` |
| 38060 | theorem | `F1PCFUnified.premiseA_gives_upper_bound` | `F1PCFUnified.premise_a_gives_upper_bound` |
| 38068 | theorem | `F1PCFUnified.premiseA_is_the_positivity_slot` | `F1PCFUnified.premise_a_is_the_positivity_slot` |
| 38147 | theorem | `F1PCFUnified.minSpacing_forces_the_contraction` | `F1PCFUnified.min_spacing_forces_the_contraction` |
| 38407 | theorem | `F1PCFUnified.realCoefficients_is_what_the_kmate_costs` | `F1PCFUnified.real_coefficients_is_what_the_kmate_costs` |
| 38445 | theorem | `F1PCFUnified.conj_commutes_gives_realCoefficients` | `F1PCFUnified.conj_commutes_gives_real_coefficients` |
| 38450 | theorem | `F1PCFUnified.what_remains_for_realCoefficients` | `F1PCFUnified.what_remains_for_real_coefficients` |
| 38461 | def | `F1PCFUnified.conjReflect` | `F1PCFUnified.conj_reflect` |
| 38464 | theorem | `F1PCFUnified.conjReflect_apply` | `F1PCFUnified.conj_reflect_apply` |
| 38467 | theorem | `F1PCFUnified.conjReflect_involutive` | `F1PCFUnified.conj_reflect_involutive` |
| 38471 | theorem | `F1PCFUnified.conjReflect_eq_iff_conj_commutes` | `F1PCFUnified.conj_reflect_eq_iff_conj_commutes` |
| 38484 | theorem | `F1PCFUnified.conjReflect_of_real_series_term` | `F1PCFUnified.conj_reflect_of_real_series_term` |
| 38497 | theorem | `F1PCFUnified.realCoefficients_from_schwarz` | `F1PCFUnified.real_coefficients_from_schwarz` |
| 38520 | theorem | `F1PCFUnified.discBound_holds_for_chi5_zeros` | `F1PCFUnified.disc_bound_holds_for_chi5_zeros` |
| 38524 | theorem | `F1PCFUnified.functionalEquation_is_discharged_for_chi5` | `F1PCFUnified.functional_equation_is_discharged_for_chi5` |
| 38528 | theorem | `F1PCFUnified.closedUnderMate_for_chi5_given_conj` | `F1PCFUnified.closed_under_mate_for_chi5_given_conj` |
| 38602 | theorem | `F1PCFUnified.embedding_and_strip_give_E_without_minSpacing` | `F1PCFUnified.embedding_and_strip_give_e_without_min_spacing` |
| 38665 | theorem | `F1PCFUnified.route_B_uses_minSpacing_and_the_mate` | `F1PCFUnified.route_b_uses_min_spacing_and_the_mate` |
| 38752 | theorem | `F1PCFUnified.carriers_give_both_beta0_and_premiseA` | `F1PCFUnified.carriers_give_both_beta0_and_premise_a` |
| 38774 | theorem | `F1PCFUnified.valPhi_conjugates_the_action` | `F1PCFUnified.val_phi_conjugates_the_action` |
| 39084 | theorem | `F1PCFUnified.phi_coordinate_incompatible_with_NoLowZeros` | `F1PCFUnified.phi_coordinate_incompatible_with_no_low_zeros` |
| 39356 | theorem | `F1PCFUnified.route_B_needs_only_conj_and_minSpacing` | `F1PCFUnified.route_b_needs_only_conj_and_min_spacing` |
| 39369 | theorem | `F1PCFUnified.discBound_is_not_an_entry` | `F1PCFUnified.disc_bound_is_not_an_entry` |
| 39394 | theorem | `F1PCFUnified.gds_is_spectralEmbedding_instantiated` | `F1PCFUnified.gds_is_spectral_embedding_instantiated` |
| 39399 | theorem | `F1PCFUnified.spectralEmbedding_gives_gds_shape` | `F1PCFUnified.spectral_embedding_gives_gds_shape` |
| 39413 | theorem | `F1PCFUnified.noLowZeros_alone_does_not_give_E` | `F1PCFUnified.no_low_zeros_alone_does_not_give_e` |
| 39440 | theorem | `F1PCFUnified.minSpacing_is_proved_on_the_spectrum` | `F1PCFUnified.min_spacing_is_proved_on_the_spectrum` |
| 39609 | theorem | `F1PCFUnified.orbitCardOf_is_defined_by_the_conclusion` | `F1PCFUnified.orbit_card_of_is_defined_by_the_conclusion` |
| 39862 | def | `F1PCFUnified.LandsOnSpectrum` | `F1PCFUnified.lands_on_spectrum` |
| 40381 | theorem | `F1PCFUnified.the_pair_degenerates_iff_valPhi_zero` | `F1PCFUnified.the_pair_degenerates_iff_val_phi_zero` |
| 40483 | theorem | `F1PCFUnified.valPhi_is_the_log_base_phi` | `F1PCFUnified.val_phi_is_the_log_base_phi` |
| 41240 | def | `F1PCFUnified.TheStructuralPosition` | `F1PCFUnified.the_structural_position` |
| 41553 | theorem | `F1PCFUnified.hasDegree_is_pointwise_monomial` | `F1PCFUnified.has_degree_is_pointwise_monomial` |
| 41557 | theorem | `F1PCFUnified.hasDegree_gives_E` | `F1PCFUnified.has_degree_gives_e` |
| 41562 | theorem | `F1PCFUnified.hasDegree_forces_the_degree_to_vanish` | `F1PCFUnified.has_degree_forces_the_degree_to_vanish` |
| 41574 | theorem | `F1PCFUnified.hasDegree_is_the_descent_hypothesis` | `F1PCFUnified.has_degree_is_the_descent_hypothesis` |
| 41672 | theorem | `F1PCFUnified.noLowZeros_weakens_to_any_epsilon` | `F1PCFUnified.no_low_zeros_weakens_to_any_epsilon` |
| 41955 | theorem | `F1PCFUnified.GUE_is_SharesOrdinate_measured` | `F1PCFUnified.gue_is_shares_ordinate_measured` |
| 42165 | def | `F1PCFUnified.SpectralEmbeddingOnZeros` | `F1PCFUnified.spectral_embedding_on_zeros` |
| 42321 | theorem | `F1PCFUnified.discP_is_the_quadratic_discriminant` | `F1PCFUnified.disc_p_is_the_quadratic_discriminant` |
| 42443 | theorem | `F1PCFUnified.liMap_is_the_ratio` | `F1PCFUnified.li_map_is_the_ratio` |
| 44260 | theorem | `F1PCFUnified.D16_hL` | `F1PCFUnified.d16_h_l` |
| 44264 | theorem | `F1PCFUnified.D16_hR` | `F1PCFUnified.d16_h_r` |
| 44349 | theorem | `F1PCFUnified.route_repulsion_needs_only_minSpacing` | `F1PCFUnified.route_repulsion_needs_only_min_spacing` |
| 44480 | theorem | `PCFGranularity.MsubI_mul_M` | `PCFGranularity.msub_i_mul_m` |
| 44483 | theorem | `PCFGranularity.M_mul_MsubI` | `PCFGranularity.m_mul_msub_i` |
| 44487 | theorem | `PCFGranularity.det_MsubI` | `PCFGranularity.det_msub_i` |
| 44546 | def | `PCFGranularity.phiCoef` | `PCFGranularity.phi_coef` |
| 44550 | theorem | `PCFGranularity.phiCoef_succ` | `PCFGranularity.phi_coef_succ` |
| 44554 | theorem | `PCFGranularity.phiCoef_eq_fib` | `PCFGranularity.phi_coef_eq_fib` |
| 44567 | theorem | `PCFGranularity.phiCoef_snd_pos` | `PCFGranularity.phi_coef_snd_pos` |
| 44699 | def | `PCFGranularity.stepIter` | `PCFGranularity.step_iter` |
| 44721 | abbrev | `PCFGranularity.JointIdx` | `PCFGranularity.joint_idx` |
| 44724 | def | `PCFGranularity.forgetFibre` | `PCFGranularity.forget_fibre` |
| 44727 | def | `PCFGranularity.fibreList` | `PCFGranularity.fibre_list` |
| 44835 | def | `PCFGranularity.symH` | `PCFGranularity.sym_h` |
| 44838 | def | `PCFGranularity.symC` | `PCFGranularity.sym_c` |
| 44841 | def | `PCFGranularity.symO` | `PCFGranularity.sym_o` |
| 48242 | def | `ChainInjective₉` | `chain_injective9` |
| 48287 | def | `UpstairsOrbits` | `upstairs_orbits` |
| 48303 | def | `TheVerdict` | `the_verdict` |
| 48475 | def | `AngularDeviation` | `angular_deviation` |
| 48670 | def | `AggregateVanishes` | `aggregate_vanishes` |
| 48674 | def | `IndividualVanishes` | `individual_vanishes` |
| 48796 | def | `F1CW.lambdaLog` | `F1CW.lambda_log` |
| 48908 | inductive | `F1CW.SplitTypeK` | `F1CW.split_type_k` |
| 48911 | def | `F1CW.numAboveK` | `F1CW.num_above_k` |
| 48912 | def | `F1CW.ramIndexK` | `F1CW.ram_index_k` |
| 48913 | def | `F1CW.resDegreeK` | `F1CW.res_degree_k` |
| 48929 | def | `F1CW.vonMangoldtK` | `F1CW.von_mangoldt_k` |
| 48942 | def | `F1CW.eulerFactorK` | `F1CW.euler_factor_k` |
| 48945 | def | `F1CW.eulerFactorZ` | `F1CW.euler_factor_z` |
| 48946 | def | `F1CW.eulerFactorL` | `F1CW.euler_factor_l` |
| 48980 | def | `F1CW.SmoothK` | `F1CW.smooth_k` |
| 48983 | def | `F1CW.partialEK` | `F1CW.partial_ek` |
| 49040 | def | `F1CW.sDuality` | `F1CW.s_duality` |
| 49090 | def | `F1CW.kappaQ` | `F1CW.kappa_q` |
| 49120 | def | `F1CW.towerHam` | `F1CW.tower_ham` |
| 49253 | def | `discP` | `disc_p` |
| 49503 | def | `PentagonTraces` | `pentagon_traces` |
| 49531 | def | `CosineWindow` | `cosine_window` |
| 49536 | theorem | `trZeta_strictly_between` | `tr_zeta_strictly_between` |
| 49575 | def | `fourGates` | `four_gates` |
| 49733 | structure | `DirichletRanks` | `dirichlet_ranks` |
| 49904 | def | `traceDegree` | `trace_degree` |
| 50010 | def | `liW` | `li_w` |
| 50013 | theorem | `liW_one` | `li_w_one` |
| 50055 | def | `ellA` | `ell_a` |
| 50058 | def | `ellB` | `ell_b` |
| 50170 | def | `PentagonNodes` | `pentagon_nodes` |
| 50275 | def | `trR` | `tr_r` |
| 50278 | theorem | `trR_ge_two` | `tr_r_ge_two` |
| 50299 | def | `lucasSmall` | `lucas_small` |
| 50341 | def | `TraceOfAlgebraicIntegerIsRational` | `trace_of_algebraic_integer_is_rational` |
| 50379 | def | `traceExcess` | `trace_excess` |
| 50384 | theorem | `traceExcess_eq_corpus_form` | `trace_excess_eq_corpus_form` |
| 50389 | theorem | `traceExcess_eq_sq_over_r` | `trace_excess_eq_sq_over_r` |
| 50394 | theorem | `traceExcess_nonneg` | `trace_excess_nonneg` |
| 50399 | theorem | `traceExcess_zero_iff` | `trace_excess_zero_iff` |
| 50497 | def | `NameA` | `name_a` |
| 50502 | def | `NameB` | `name_b` |
| 50507 | theorem | `NameB_gives_NameA` | `name_b_gives_name_a` |
| 50571 | def | `TheOpenArrow` | `the_open_arrow` |
| 50629 | def | `discTN` | `disc_tn` |
| 50883 | def | `TheOnlyOpenStatement` | `the_only_open_statement` |
| 50974 | def | `excessBG` | `excess_bg` |
| 50988 | def | `ExcessDecay` | `excess_decay` |
| 51012 | def | `KroneckerWeyl` | `kronecker_weyl` |
| 51022 | def | `CrystallographicRestriction` | `crystallographic_restriction` |
| 51033 | def | `KroneckerConjugates` | `kronecker_conjugates` |
| 51128 | def | `alphaW` | `alpha_w` |
| 51131 | theorem | `alphaW_boundary` | `alpha_w_boundary` |
| 51140 | theorem | `alphaW_unique` | `alpha_w_unique` |
| 51152 | theorem | `alphaW_nonneg` | `alpha_w_nonneg` |
| 51155 | theorem | `alphaW_zero_iff` | `alpha_w_zero_iff` |
| 51312 | def | `dirichletRank` | `dirichlet_rank` |
| 51337 | def | `muFour` | `mu_four` |
| 51379 | theorem | `muFour_card` | `mu_four_card` |
| 51443 | theorem | `rSq_le_of_strip` | `r_sq_le_of_strip` |
| 51473 | def | `BoundAtFirstZero` | `bound_at_first_zero` |
| 51601 | theorem | `trZeta_le_two` | `tr_zeta_le_two` |
| 51805 | def | `BoundValue` | `bound_value` |
| 51851 | def | `ricciScalar` | `ricci_scalar` |
| 51909 | def | `IsUnit_r` | `is_unit_r` |
| 52065 | def | `lucasM` | `lucas_m` |
| 52121 | def | `discTrace` | `disc_trace` |
| 52164 | def | `IsSL2Eigenvalue` | `is_sl2_eigenvalue` |
| 52217 | def | `LefschetzShape` | `lefschetz_shape` |
| 52320 | def | `trL` | `tr_l` |
| 52322 | def | `detL` | `det_l` |
| 52379 | def | `BinetDifference` | `binet_difference` |
| 52473 | def | `TheRemainingBridge` | `the_remaining_bridge` |
| 52526 | def | `IntegralityConj` | `integrality_conj` |
| 52538 | def | `TraceIsAlgInt` | `trace_is_alg_int` |
| 52573 | def | `BinetTrace` | `binet_trace` |
| 52579 | theorem | `MonomialHalf_gives_algebraic_trace` | `monomial_half_gives_algebraic_trace` |
| 52614 | def | `trK` | `tr_k` |
| 52616 | def | `detK` | `det_k` |
| 52669 | def | `RingIsDense` | `ring_is_dense` |
| 52706 | def | `BoundInLog` | `bound_in_log` |
| 52738 | def | `SectionOneTwentyEightMeasuresK` | `section_one_twenty_eight_measures_k` |
| 52807 | def | `yieldOf` | `yield_of` |
| 52816 | def | `scopeOf` | `scope_of` |
| 52821 | def | `natureOf` | `nature_of` |
| 52995 | def | `towerEig` | `tower_eig` |
| 53025 | def | `RatioSet` | `ratio_set` |
| 53126 | def | `TowerSpectrum` | `tower_spectrum` |
| 53151 | def | `TheOpenStatementWithoutScale` | `the_open_statement_without_scale` |
| 53199 | def | `nP` | `n_p` |
| 53224 | def | `omegaHatRe` | `omega_hat_re` |
| 53230 | theorem | `omega_hat_is_specFromG` | `omega_hat_is_spec_from_g` |
| 53246 | def | `towerEigen` | `tower_eigen` |
| 53272 | def | `apexVal` | `apex_val` |
| 53314 | def | `SixRoutesToTheApex` | `six_routes_to_the_apex` |
| 53331 | def | `ThreeLandOnTheApex` | `three_land_on_the_apex` |
| 53353 | def | `UniqueMorphismToApex` | `unique_morphism_to_apex` |
| 53400 | def | `muP` | `mu_p` |
| 53403 | def | `sigP` | `sig_p` |
| 53406 | def | `betaP` | `beta_p` |
| 53450 | def | `alphaP` | `alpha_p` |
| 53454 | def | `cSpec` | `c_spec` |
| 53547 | def | `TwoIsNotTheSameTwo` | `two_is_not_the_same_two` |
| 53640 | def | `muH` | `mu_h` |
| 53642 | def | `sigH` | `sig_h` |
| 53644 | def | `alphaH` | `alpha_h` |
| 53646 | def | `betaH` | `beta_h` |
| 53661 | def | `ChainIsInjective` | `chain_is_injective` |
| 53686 | def | `SameIndexSet` | `same_index_set` |
| 53713 | def | `IsIsometryOn` | `is_isometry_on` |
| 53774 | def | `TstarH` | `tstar_h` |
| 53796 | def | `TheMissingEquation` | `the_missing_equation` |
| 53831 | def | `lamP` | `lam_p` |
| 53860 | def | `muQ` | `mu_q` |
| 53862 | def | `sigQ` | `sig_q` |
| 53864 | def | `alphaQ` | `alpha_q` |
| 53866 | def | `betaQ` | `beta_q` |
| 53918 | def | `TstarQ` | `tstar_q` |
| 53921 | def | `TstarPhi` | `tstar_phi` |
| 53945 | def | `towerQ` | `tower_q` |
| 53996 | def | `cGen` | `c_gen` |
| 53999 | theorem | `cQ_is_cGen` | `c_q_is_c_gen` |
| 54002 | def | `TstarDisplay` | `tstar_display` |
| 54079 | def | `condN` | `cond_n` |
| 54082 | def | `kerN` | `ker_n` |
| 54085 | def | `ternD` | `tern_d` |
| 54099 | theorem | `numerator_is_dN_minus_one` | `numerator_is_d_n_minus_one` |
| 54157 | def | `chiFour` | `chi_four` |
| 54160 | def | `chiFive` | `chi_five` |
| 54179 | def | `lamR` | `lam_r` |
| 54182 | def | `ApexIsPhiPow` | `apex_is_phi_pow` |
| 54185 | def | `PentagonLinksPiAndPhi` | `pentagon_links_pi_and_phi` |
| 54203 | def | `TstarChain` | `tstar_chain` |
| 54272 | def | `radApo` | `rad_apo` |
| 54276 | def | `alphaW₈` | `alpha_w8` |
| 54296 | theorem | `alphaW_zero_on_the_line` | `alpha_w_zero_on_the_line` |
| 54346 | def | `ReachableTraceBound` | `reachable_trace_bound` |
| 54364 | def | `discOne` | `disc_one` |
| 54387 | def | `nodeSeg` | `node_seg` |
| 54575 | def | `muS` | `mu_s` |
| 54577 | def | `sigS` | `sig_s` |
| 54579 | def | `alphaS` | `alpha_s` |
| 54581 | def | `betaS` | `beta_s` |
| 54584 | def | `cS` | `c_s` |
| 54652 | def | `lamC` | `lam_c` |
| 54655 | def | `MtwoC` | `mtwo_c` |
| 54658 | def | `UnitsC` | `units_c` |
| 54661 | def | `NcondC` | `ncond_c` |
| 54665 | def | `ClauseFour` | `clause_four` |
| 54668 | def | `ClauseThree` | `clause_three` |
| 54672 | def | `ClauseFive` | `clause_five` |
| 54738 | def | `TstarClauses` | `tstar_clauses` |
| 54745 | def | `TstarNum` | `tstar_num` |
| 54856 | def | `wCoord` | `w_coord` |
| 54859 | def | `radW` | `rad_w` |
| 54862 | def | `argW` | `arg_w` |
| 54987 | def | `RadiusIsOne` | `radius_is_one` |
| 55081 | def | `PentagonTracesAreGolden` | `pentagon_traces_are_golden` |
| 55100 | def | `GammaFace` | `gamma_face` |
| 55103 | def | `PhiFace` | `phi_face` |
| 55117 | def | `UnitGroupIsProduct` | `unit_group_is_product` |
| 55149 | def | `RealPartIsZPhi` | `real_part_is_z_phi` |
| 55325 | def | `EachFaceAloneLeavesAContinuum` | `each_face_alone_leaves_a_continuum` |
| 55330 | def | `dscQ` | `dsc_q` |
| 55380 | inductive | `ClassicalEntry` | `classical_entry` |
| 55389 | def | `statusOf` | `status_of` |
| 55485 | def | `unitOf` | `unit_of` |
| 55488 | def | `conjOf` | `conj_of` |
| 55506 | def | `IsUnitCoord` | `is_unit_coord` |
| 55662 | def | `FreePartComesFromRealSubfield` | `free_part_comes_from_real_subfield` |
| 55773 | def | `TrivialZerosAtEvenNegatives` | `trivial_zeros_at_even_negatives` |
| 55876 | def | `BothActionsFromChiFive` | `both_actions_from_chi_five` |
| 56133 | def | `LambdaIsGammaTimesZeta` | `lambda_is_gamma_times_zeta` |
| 56138 | def | `GammaRIsMellinOfSelfDual` | `gamma_r_is_mellin_of_self_dual` |
| 56166 | def | `ChiFiveEvenSelectsGammaHalf` | `chi_five_even_selects_gamma_half` |
| 56198 | def | `divisionAlgebraDims` | `division_algebra_dims` |
| 56203 | def | `FrobeniusTheorem` | `frobenius_theorem` |
| 56239 | inductive | `ThreeAppearsAs` | `three_appears_as` |
| 56252 | inductive | `ThreeOccurrence` | `three_occurrence` |
| 56260 | def | `howThreeAppears` | `how_three_appears` |
| 56364 | def | `IsometryVersusDilation` | `isometry_versus_dilation` |
| 56369 | inductive | `DimLevel` | `dim_level` |
| 56390 | def | `isProved` | `is_proved` |
| 56473 | def | `closureOf` | `closure_of` |
| 56536 | def | `LambdaClosed` | `lambda_closed` |
| 56540 | theorem | `gammaR_fixed_point` | `gamma_r_fixed_point` |
| 56685 | inductive | `ReadingStatus` | `reading_status` |
| 56694 | def | `statusOfReading` | `status_of_reading` |
| 56755 | def | `LTwoClosedForm` | `l_two_closed_form` |
| 56760 | def | `LFourClosedForm` | `l_four_closed_form` |
| 56796 | inductive | `FormOfE` | `form_of_e` |
| 56832 | def | `ItemFiveRemains` | `item_five_remains` |
| 56842 | inductive | `ItemStatus` | `item_status` |
| 56901 | def | `basisK` | `basis_k` |
| 56969 | def | `IndexDoesNotMatter` | `index_does_not_matter` |
| 56983 | def | `QuadraticRingOfIntegers` | `quadratic_ring_of_integers` |
| 57055 | inductive | `RemainingC` | `remaining_c` |
| 57084 | def | `StateAfter160` | `state_after160` |
| 57093 | def | `trQ` | `tr_q` |
| 57096 | def | `nmNum` | `nm_num` |
| 57259 | def | `lucasN` | `lucas_n` |
| 57262 | def | `fibN` | `fib_n` |
| 57353 | def | `ZeroSetReflective` | `zero_set_reflective` |
| 57392 | def | `AIsUnit` | `a_is_unit` |
| 57395 | def | `AIsInteger` | `a_is_integer` |
| 57467 | def | `AIsEquivalentToE` | `a_is_equivalent_to_e` |
| 57480 | def | `FiveReductionsNoProof` | `five_reductions_no_proof` |
| 57536 | def | `cancelsOf` | `cancels_of` |
| 57552 | def | `LambdaGenerates` | `lambda_generates` |
| 57563 | def | `fejerE` | `fejer_e` |
| 57576 | def | `towerEg` | `tower_eg` |
| 57601 | def | `RatioSetG` | `ratio_set_g` |
| 57604 | def | `MonomialG` | `monomial_g` |
| 57638 | def | `lockIsInOperator` | `lock_is_in_operator` |
| 57682 | def | `TheOneOpenStatement` | `the_one_open_statement` |
| 57748 | inductive | `FormOfA` | `form_of_a` |
| 57773 | def | `IsBiconditionalHalf` | `is_biconditional_half` |
| 57783 | def | `IsDefinitional` | `is_definitional` |
| 57794 | inductive | `ChainToE` | `chain_to_e` |
| 57826 | inductive | `AboutA` | `about_a` |
| 57848 | def | `ClosedAnEntry` | `closed_an_entry` |
| 57865 | inductive | `NegativeResult` | `negative_result` |
| 57943 | def | `MonHalf` | `mon_half` |
| 57946 | def | `RatSet` | `rat_set` |
| 57949 | def | `realiseM` | `realise_m` |
| 57952 | def | `InPowerSet` | `in_power_set` |
| 57977 | def | `PremiseA_M` | `premise_a_m` |
| 57983 | def | `IntegConj` | `integ_conj` |
| 57991 | def | `trM` | `tr_m` |
| 57994 | def | `TrIsInt` | `tr_is_int` |
| 58004 | def | `BinTr` | `bin_tr` |
| 58091 | def | `MembershipIsE` | `membership_is_e` |
| 58207 | def | `lucasF` | `lucas_f` |
| 58210 | def | `fibF` | `fib_f` |
| 58252 | def | `PentagonLink` | `pentagon_link` |
| 58355 | def | `CorrectionToSection165` | `correction_to_section165` |
| 58386 | def | `FloorLogExists` | `floor_log_exists` |
| 58401 | def | `UnitsAreAGroup` | `units_are_a_group` |
| 58462 | def | `needsDirichlet` | `needs_dirichlet` |
| 58486 | def | `UnitStr167` | `unit_str167` |
| 58516 | def | `OneLessClassicalEntry` | `one_less_classical_entry` |
| 58668 | def | `unitCoord` | `unit_coord` |
| 58671 | def | `unitConj` | `unit_conj` |
| 58722 | inductive | `NowClosed` | `now_closed` |
| 58735 | inductive | `StillClassical` | `still_classical` |
| 58755 | def | `SixthTimeSamePattern` | `sixth_time_same_pattern` |
| 58800 | inductive | `ArrowStep` | `arrow_step` |
| 58812 | def | `stepIsClassical` | `step_is_classical` |
| 58831 | def | `traceOf` | `trace_of` |
| 58836 | def | `TraceIsInteger` | `trace_is_integer` |
| 58857 | def | `lucasT` | `lucas_t` |
| 58922 | def | `E206_MisnamedTheOpenStatement` | `e206_misnamed_the_open_statement` |
| 58982 | def | `TraceIntegralityIsDetOne` | `trace_integrality_is_det_one` |
| 59014 | def | `lucasP` | `lucas_p` |
| 59053 | inductive | `OpenForm` | `open_form` |
| 59073 | def | `TheOpenIsTheParity` | `the_open_is_the_parity` |
| 59098 | def | `E207_TargetSetIsDerived` | `e207_target_set_is_derived` |
| 59137 | def | `lamT` | `lam_t` |
| 59191 | def | `lucasQ` | `lucas_q` |
| 59238 | def | `PentagonFaceT` | `pentagon_face_t` |
| 59270 | def | `E208_TheTwoHadFourIdentities` | `e208_the_two_had_four_identities` |
| 59316 | def | `tCoord` | `t_coord` |
| 59356 | def | `tMax` | `t_max` |
| 59363 | def | `BandBound` | `band_bound` |
| 59415 | def | `tierOf172` | `tier_of172` |
| 59463 | inductive | `OpenAs` | `open_as` |
| 59508 | def | `zCoord` | `z_coord` |
| 59622 | def | `ExcessTable` | `excess_table` |
| 59667 | def | `E209_TheStructuralRouteExists` | `e209_the_structural_route_exists` |
| 59825 | def | `BlindnessIsStructural` | `blindness_is_structural` |
| 59831 | def | `SecondSumSeesTheContact` | `second_sum_sees_the_contact` |
| 59836 | inductive | `WhichFactor` | `which_factor` |
| 59845 | def | `measuresTheAngle` | `measures_the_angle` |
| 59914 | def | `OpenLivesInTheFreeFactor` | `open_lives_in_the_free_factor` |
| 59949 | def | `LogBound` | `log_bound` |
| 59980 | inductive | `WhatItAsks` | `what_it_asks` |
| 59988 | def | `isStillOpen` | `is_still_open` |
| 60017 | def | `ItIsNatureNotPrecision` | `it_is_nature_not_precision` |
| 60032 | def | `SumHidesMembership` | `sum_hides_membership` |
| 60074 | def | `towerLam` | `tower_lam` |
| 60089 | def | `IndexIsIntegerByConstruction` | `index_is_integer_by_construction` |
| 60093 | def | `lucasS` | `lucas_s` |
| 60158 | def | `kerG` | `ker_g` |
| 60163 | theorem | `kerG_card` | `ker_g_card` |
| 60184 | inductive | `StructLink` | `struct_link` |
| 60198 | def | `startsFromAZero` | `starts_from_a_zero` |
| 60271 | def | `IntegralityFreeMembershipOpen` | `integrality_free_membership_open` |
| 60316 | def | `IsIsometry177` | `is_isometry177` |
| 60322 | def | `muC` | `mu_c` |
| 60324 | def | `sigC` | `sig_c` |
| 60328 | def | `beC` | `be_c` |
| 60422 | def | `dimensionIsClosed` | `dimension_is_closed` |
| 60485 | def | `lamE` | `lam_e` |
| 60505 | def | `CTendsToSigmaPlusMu` | `c_tends_to_sigma_plus_mu` |
| 60558 | inductive | `ThreeAreOne` | `three_are_one` |
| 60593 | def | `EdgeClosesTheConstants` | `edge_closes_the_constants` |
| 60606 | def | `SameConstantNotSameFunction` | `same_constant_not_same_function` |
| 60658 | def | `lamLog` | `lam_log` |
| 60678 | def | `LambdaLogIsTranscendental` | `lambda_log_is_transcendental` |
| 60683 | def | `sigmaIdx` | `sigma_idx` |
| 60793 | def | `PentagonBridge` | `pentagon_bridge` |
| 60888 | inductive | `TowerRung` | `tower_rung` |
| 60971 | def | `signOfExponent` | `sign_of_exponent` |
| 61051 | inductive | `PartitionSide` | `partition_side` |
| 61060 | def | `sideOfTheTwo` | `side_of_the_two` |
| 61115 | def | `cMod` | `c_mod` |
| 61155 | def | `TwoDescentsOneDestination` | `two_descents_one_destination` |
| 61186 | def | `TheZeroCrossesTheBridge` | `the_zero_crosses_the_bridge` |
| 61262 | def | `E213_IdentityIsNotDifference` | `e213_identity_is_not_difference` |
| 61267 | def | `ellAP` | `ell_ap` |
| 61270 | def | `ellBP` | `ell_bp` |
| 61307 | inductive | `ConfocalStep` | `confocal_step` |
| 61317 | def | `mentionsTheLine` | `mentions_the_line` |
| 61343 | inductive | `CoordRSource` | `coord_r_source` |
| 61351 | def | `valueOfCoordR` | `value_of_coord_r` |
| 61360 | theorem | `coordR_has_two_definers` | `coord_r_has_two_definers` |
| 61378 | def | `definersOf` | `definers_of` |
| 61406 | def | `ColimitPatternExists` | `colimit_pattern_exists` |
| 61451 | def | `OptCompatA` | `opt_compat_a` |
| 61453 | theorem | `optCompatA_refl` | `opt_compat_a_refl` |
| 61465 | structure | `ApexData` | `apex_data` |
| 61487 | def | `projectsToA` | `projects_to_a` |
| 61497 | def | `lamA` | `lam_a` |
| 61507 | def | `RouteHpps` | `route_hpps` |
| 61513 | def | `RouteTower` | `route_tower` |
| 61517 | def | `RouteOmega` | `route_omega` |
| 61521 | def | `RouteGrisales` | `route_grisales` |
| 61525 | def | `RouteFieldK` | `route_field_k` |
| 61528 | def | `RouteIdentity` | `route_identity` |
| 61533 | def | `RouteLine` | `route_line` |
| 61538 | def | `RouteConfocal` | `route_confocal` |
| 61593 | inductive | `CoordRDefiner` | `coord_r_definer` |
| 61609 | theorem | `coordR_forced_by_confocal` | `coord_r_forced_by_confocal` |
| 61635 | def | `MembershipIsBeingInTheDiagram` | `membership_is_being_in_the_diagram` |
| 61666 | inductive | `OperatorFace` | `operator_face` |
| 61678 | def | `landsOnTheFocus` | `lands_on_the_focus` |
| 61705 | def | `TowerContributesCoordR` | `tower_contributes_coord_r` |
| 61709 | def | `muF` | `mu_f` |
| 61711 | def | `sigF` | `sig_f` |
| 61736 | def | `TstarPhiBridgesBoth` | `tstar_phi_bridges_both` |
| 61773 | inductive | `CoordRDefiner3` | `coord_r_definer3` |
| 61782 | def | `usesTheLine` | `uses_the_line` |
| 61805 | def | `E214_OperatorWasImpoverished` | `e214_operator_was_impoverished` |
| 61850 | structure | `ApexData2` | `apex_data2` |
| 61872 | def | `projectsTo2` | `projects_to2` |
| 61900 | def | `R2TstarPhi` | `r2_tstar_phi` |
| 61903 | def | `R2TstarHPPS` | `r2_tstar_hpps` |
| 61912 | def | `R2FieldK` | `r2_field_k` |
| 61996 | theorem | `coordR_forced_by_the_operator` | `coord_r_forced_by_the_operator` |
| 62014 | def | `isOperatorFace` | `is_operator_face` |
| 62057 | def | `wC` | `w_c` |
| 62080 | def | `primitiveExps` | `primitive_exps` |
| 62139 | def | `SameCircle` | `same_circle` |
| 62217 | def | `E215_UnboundedInTheTowerNotTheData` | `e215_unbounded_in_the_tower_not_the_data` |
| 62235 | def | `wasHypothesis` | `was_hypothesis` |
| 62327 | def | `UnboundednessIsTheMechanism` | `unboundedness_is_the_mechanism` |
| 62488 | def | `OnlyPhiGivesIntegerTrace` | `only_phi_gives_integer_trace` |
| 62492 | inductive | `NewCondition` | `new_condition` |
| 62504 | def | `holdsForGenericBase` | `holds_for_generic_base` |
| 62531 | def | `Base20IsBijective` | `base20_is_bijective` |
| 62544 | def | `DecorationIsTheDigit` | `decoration_is_the_digit` |
| 62548 | inductive | `ExtraStructure` | `extra_structure` |
| 62575 | def | `E218_RouteVersusDeployment` | `e218_route_versus_deployment` |
| 62693 | def | `TowerIsBasePhi` | `tower_is_base_phi` |
| 62700 | def | `TwoKAreOne` | `two_k_are_one` |
| 62705 | def | `Base20CarriesG` | `base20_carries_g` |
| 62708 | inductive | `NumberBase` | `number_base` |
| 62726 | inductive | `PrimeLink` | `prime_link` |
| 62739 | def | `linkIsProved` | `link_is_proved` |
| 62759 | def | `E219_DeniedANamedConnection` | `e219_denied_a_named_connection` |
| 62798 | inductive | `ClaimedGap` | `claimed_gap` |
| 62812 | def | `wasARealGap` | `was_a_real_gap` |
| 62852 | def | `SquareTwoAtZeta10` | `square_two_at_zeta10` |
| 62902 | def | `vertexIsTwo` | `vertex_is_two` |
| 62926 | def | `VertexHasFiveNames` | `vertex_has_five_names` |
| 62989 | inductive | `MetaEdge` | `meta_edge` |
| 63001 | def | `predatesS183` | `predates_s183` |
| 63014 | inductive | `UntouchedRole` | `untouched_role` |
| 63119 | inductive | `SpecValue` | `spec_value` |
| 63127 | def | `valueOf` | `value_of` |
| 63161 | def | `Step4NeedsTwoClassical` | `step4_needs_two_classical` |
| 63175 | def | `isPureLean` | `is_pure_lean` |
| 63196 | def | `E221_DeniedTheRoute` | `e221_denied_the_route` |
| 63248 | def | `HeckeCompanion` | `hecke_companion` |
| 63251 | def | `InTheStrip` | `in_the_strip` |
| 63281 | def | `MonHalf193` | `mon_half193` |
| 63329 | def | `isProvedInLean` | `is_proved_in_lean` |
| 63353 | def | `StructureToZeros` | `structure_to_zeros` |
| 63361 | inductive | `DischargeStatus` | `discharge_status` |
| 63370 | def | `formerAxiom` | `former_axiom` |
| 63450 | def | `F4InversePattern` | `f4_inverse_pattern` |
| 63485 | def | `SynthesisHasZeroAxioms` | `synthesis_has_zero_axioms` |
| 63511 | def | `E222_ReadTheTexNotTheLean` | `e222_read_the_tex_not_the_lean` |
| 63550 | inductive | `SameStatement` | `same_statement` |
| 63559 | def | `saysZeroIsInDiagram` | `says_zero_is_in_diagram` |
| 63574 | theorem | `receiving_tower_gives_coordR` | `receiving_tower_gives_coord_r` |
| 63583 | inductive | `InputNow` | `input_now` |
| 63593 | def | `isSubstantive` | `is_substantive` |
| 63634 | def | `ColimitDoesNotProveItsAntecedent` | `colimit_does_not_prove_its_antecedent` |
| 63638 | inductive | `WhatChanged` | `what_changed` |
| 63717 | def | `LatticeExists` | `lattice_exists` |
| 63720 | def | `TheBridge196` | `the_bridge196` |
| 63737 | def | `fromThisSession` | `from_this_session` |
| 63805 | def | `isUnconditional` | `is_unconditional` |
| 63833 | def | `isDone` | `is_done` |
| 63860 | def | `TheExactRemainingItem` | `the_exact_remaining_item` |
| 63925 | def | `StripBound` | `strip_bound` |
| 63956 | def | `E225_CompanionConstructsIt` | `e225_companion_constructs_it` |
| 63975 | def | `discTr197` | `disc_tr197` |
| 64014 | def | `stillHypothesis` | `still_hypothesis` |
| 64051 | def | `E226_BoundWasNotAnInput` | `e226_bound_was_not_an_input` |
| 64097 | def | `lucasR` | `lucas_r` |
| 64145 | def | `PhiPowIsSL2Eigenvalue` | `phi_pow_is_sl2_eigenvalue` |
| 64150 | def | `RatioSet198` | `ratio_set198` |
| 64182 | inductive | `SeventhName` | `seventh_name` |
| 64195 | def | `isTheSameStatement` | `is_the_same_statement` |
| 64214 | def | `E227_HypothesisMovesNotShrinks` | `e227_hypothesis_moves_not_shrinks` |
| 64259 | def | `indexOf` | `index_of` |
| 64277 | def | `witnessOf` | `witness_of` |
| 64295 | def | `towerE199` | `tower_e199` |
| 64359 | def | `WhatRemainsIsKInteger` | `what_remains_is_k_integer` |
| 64366 | def | `E228_AskedToBuildISearched` | `e228_asked_to_build_i_searched` |
| 64406 | structure | `ApexData3` | `apex_data3` |
| 64416 | def | `projectsTo3` | `projects_to3` |
| 64502 | def | `ZeroDataIsAsymmetric` | `zero_data_is_asymmetric` |
| 64505 | theorem | `defined_coordR_forces_one` | `defined_coord_r_forces_one` |
| 64523 | def | `E229_CoherenceIsNotDefinition` | `e229_coherence_is_not_definition` |
| 64585 | def | `kOf` | `k_of` |
| 64627 | def | `EightZerosVerified` | `eight_zeros_verified` |
| 64642 | def | `E232_CitedANonZero` | `e232_cited_a_non_zero` |
| 64653 | def | `holdsThere` | `holds_there` |
| 64696 | def | `NoContentBeyondE` | `no_content_beyond_e` |
| 64750 | def | `tierBefore` | `tier_before` |
| 64755 | def | `tierNow` | `tier_now` |
| 64787 | def | `LinkSixIsProved` | `link_six_is_proved` |
| 64831 | def | `WhatTheSessionDidToTheChain` | `what_the_session_did_to_the_chain` |
| 64873 | inductive | `TwoObject` | `two_object` |
| 64882 | def | `whatTraceMeasures` | `what_trace_measures` |
| 64903 | def | `E235_NumericalCoincidenceIsNotIdentity` | `e235_numerical_coincidence_is_not_identity` |
| 64907 | def | `trM203` | `tr_m203` |
| 64909 | def | `detM203` | `det_m203` |
| 64938 | def | `IntegralityFromTheLattice` | `integrality_from_the_lattice` |
| 64957 | def | `comesFromZero` | `comes_from_zero` |
| 64959 | def | `comesFromE` | `comes_from_e` |
| 64998 | def | `E233_TruthValueIsNotSource` | `e233_truth_value_is_not_source` |
| 65044 | def | `sourceIsG` | `source_is_g` |
| 65123 | def | `SpanIsWeilSurface` | `span_is_weil_surface` |
| 65135 | def | `ThreeResultsDischargeTheBridge` | `three_results_discharge_the_bridge` |
| 65243 | def | `EtaAtI` | `eta_at_i` |
| 65269 | def | `BothFacesFromTauI` | `both_faces_from_tau_i` |
| 65283 | def | `isFormalized` | `is_formalized` |
| 67955 | def | `F1v2.normZ` | `F1v2.norm_z` |
| 67985 | theorem | `F1v2.normZ_mul` | `F1v2.norm_z_mul` |
| 67990 | def | `F1v2.IsUnitZφ` | `F1v2.is_unit_zphi` |
| 68027 | theorem | `F1v2.quotZφ` | `F1v2.quot_zphi` |
| 68620 | def | `F1v2.evalQ` | `F1v2.eval_q` |
| 68624 | theorem | `F1v2.symF_is_pullback` | `F1v2.sym_f_is_pullback` |
| 68639 | theorem | `F1v2.symF_charpoly` | `F1v2.sym_f_charpoly` |
| 68995 | theorem | `F1Lawvere.ringHom_not_fixedPointFree` | `F1Lawvere.ring_hom_not_fixed_point_free` |
| 69002 | theorem | `F1Lawvere.powMonoidHom_fixes_one` | `F1Lawvere.pow_monoid_hom_fixes_one` |
| 69005 | theorem | `F1Lawvere.monoidHom_not_fixedPointFree` | `F1Lawvere.monoid_hom_not_fixed_point_free` |
| 69157 | def | `F1PaperNew.InQSqrt5` | `F1PaperNew.in_q_sqrt5` |
| 69161 | def | `F1PaperNew.UnitStructureK` | `F1PaperNew.unit_structure_k` |
| 69180 | theorem | `F1PaperNew.pentagonFaceT_holds` | `F1PaperNew.pentagon_face_t_holds` |
| 69181 | theorem | `F1PaperNew.pentagonLink_holds` | `F1PaperNew.pentagon_link_holds` |
| 69182 | theorem | `F1PaperNew.pentagonLinksPiAndPhi_holds` | `F1PaperNew.pentagon_links_pi_and_phi_holds` |
| 69197 | theorem | `F1PaperNew.phiFace_holds` | `F1PaperNew.phi_face_holds` |
| 69208 | theorem | `F1PaperNew.lineCircleIdentity_holds` | `F1PaperNew.line_circle_identity_holds` |
| 69211 | theorem | `F1PaperNew.lineToCircle_holds` | `F1PaperNew.line_to_circle_holds` |
| 69312 | theorem | `F1PaperNew.modOnLine₇_holds` | `F1PaperNew.mod_on_line7_holds` |
| 69337 | theorem | `F1PaperNew.operatorNormIsTheInvariant_holds` | `F1PaperNew.operator_norm_is_the_invariant_holds` |
| 69346 | theorem | `F1PaperNew.spectralPositionIsApex_holds` | `F1PaperNew.spectral_position_is_apex_holds` |
| 69349 | theorem | `F1PaperNew.phiFaceIsHalf_holds` | `F1PaperNew.phi_face_is_half_holds` |
| 69579 | theorem | `F1PaperNew.lucasS_ge_three_from_two` | `F1PaperNew.lucas_s_ge_three_from_two` |
| 69754 | structure | `F1PaperHyp.ZeroEnumeration` | `F1PaperHyp.zero_enumeration` |
| 69761 | def | `F1PaperHyp.HypAIndex` | `F1PaperHyp.hyp_a_index` |
| 69765 | theorem | `F1PaperHyp.hypAIndex_gives_corpus_action` | `F1PaperHyp.hyp_a_index_gives_corpus_action` |
| 69774 | theorem | `F1PaperHyp.hypAIndex_gives_line` | `F1PaperHyp.hyp_a_index_gives_line` |
| 69791 | structure | `F1PaperHyp.EnvelopeInv` | `F1PaperHyp.envelope_inv` |
| 70057 | def | `F1PaperTorus.chiPattern` | `F1PaperTorus.chi_pattern` |
| 70109 | theorem | `F1PaperTorus.logTransport_gives_typical` | `F1PaperTorus.log_transport_gives_typical` |
| 70151 | def | `F1PaperTorus.kernelValue` | `F1PaperTorus.kernel_value` |
| 70204 | def | `F1PaperTorus.archAtZero` | `F1PaperTorus.arch_at_zero` |
| 70433 | def | `F1PaperTorus.orbitSum` | `F1PaperTorus.orbit_sum` |
| 70598 | def | `F1PaperTorus.quadForm` | `F1PaperTorus.quad_form` |
| 70914 | def | `F1PaperTorus.FirstWindowCertified` | `F1PaperTorus.first_window_certified` |
| 70924 | def | `F1PaperTorus.NextWindowsMeasured` | `F1PaperTorus.next_windows_measured` |
| 70933 | def | `F1PaperTorus.KatoTempleWindows` | `F1PaperTorus.kato_temple_windows` |
| 70948 | def | `F1PaperTorus.ExactOperatorWindows` | `F1PaperTorus.exact_operator_windows` |
| 70968 | def | `F1PaperTorus.ClosedChainWindows` | `F1PaperTorus.closed_chain_windows` |
| 71109 | def | `F1PaperTorus.conjG` | `F1PaperTorus.conj_g` |
| 71216 | def | `F1PaperTorus.symS` | `F1PaperTorus.sym_s` |
| 71219 | def | `F1PaperTorus.symU` | `F1PaperTorus.sym_u` |
| 71223 | theorem | `F1PaperTorus.symS_preserves_disc` | `F1PaperTorus.sym_s_preserves_disc` |
| 71226 | theorem | `F1PaperTorus.symU_preserves_disc` | `F1PaperTorus.sym_u_preserves_disc` |
| 71243 | theorem | `F1PaperTorus.symU_order_three` | `F1PaperTorus.sym_u_order_three` |
| 71256 | def | `F1PaperTorus.WeilOrbitsMeasured` | `F1PaperTorus.weil_orbits_measured` |
| 71265 | def | `F1PaperTorus.ChainEntanglement` | `F1PaperTorus.chain_entanglement` |
| 71280 | def | `F1PaperTorus.formOfTrace` | `F1PaperTorus.form_of_trace` |
| 71284 | theorem | `F1PaperTorus.discQ_formOfTrace` | `F1PaperTorus.disc_q_form_of_trace` |
| 71324 | def | `F1PaperTorus.IntegralLatticeOfZeros` | `F1PaperTorus.integral_lattice_of_zeros` |
| 71336 | def | `F1PaperTorus.IsIntegralForm` | `F1PaperTorus.is_integral_form` |
| 71391 | def | `F1PaperTorus.ExponentialSumSeparation` | `F1PaperTorus.exponential_sum_separation` |
| 71436 | def | `F1PaperTorus.PhasedSeparation` | `F1PaperTorus.phased_separation` |
| 71461 | def | `F1PaperTorus.OrbitGrowthBound` | `F1PaperTorus.orbit_growth_bound` |
| 71494 | def | `F1PaperTorus.W4ByClasses` | `F1PaperTorus.w4_by_classes` |
| 71506 | structure | `F1PaperTorus.OrbitData` | `F1PaperTorus.orbit_data` |
| 71603 | def | `F1PaperTorus.W4OnTheCircle` | `F1PaperTorus.w4_on_the_circle` |
| 71623 | def | `F1PaperTorus.archChi5` | `F1PaperTorus.arch_chi5` |
| 71630 | def | `F1PaperTorus.primesChi5` | `F1PaperTorus.primes_chi5` |
| 71635 | def | `F1PaperTorus.weilChi5` | `F1PaperTorus.weil_chi5` |
| 71719 | def | `F1PaperTorus.ClassicalInputPrecise` | `F1PaperTorus.classical_input_precise` |
| 72051 | def | `F1PaperClosure.classChebyshev` | `F1PaperClosure.class_chebyshev` |
| 72073 | structure | `F1PaperClosure.ClassResidualLaw` | `F1PaperClosure.class_residual_law` |
| 72079 | structure | `F1PaperClosure.LZeroEnumeration` | `F1PaperClosure.l_zero_enumeration` |
| 72215 | theorem | `F1PaperClosure.ellAP_pos` | `F1PaperClosure.ell_ap_pos` |
| 72363 | def | `F1PaperClosure.assembledPartial` | `F1PaperClosure.assembled_partial` |
| 73051 | theorem | `F1PaperSixty.riemannZeta_neg_one` | `F1PaperSixty.riemann_zeta_neg_one` |
| 73308 | def | `F1PaperSixty.lucasS` | `F1PaperSixty.lucas_s` |
| 73750 | abbrev | `F1PaperSixty.PowCong` | `F1PaperSixty.pow_cong` |
| 73752 | theorem | `F1PaperSixty.powCong_zero` | `F1PaperSixty.pow_cong_zero` |
| 73755 | theorem | `F1PaperSixty.powCong_add` | `F1PaperSixty.pow_cong_add` |
| 73763 | theorem | `F1PaperSixty.powCong_mul` | `F1PaperSixty.pow_cong_mul` |
| 73770 | theorem | `F1PaperSixty.powCong_sub` | `F1PaperSixty.pow_cong_sub` |
| 73779 | theorem | `F1PaperSixty.powCong_mod` | `F1PaperSixty.pow_cong_mod` |
| 73786 | theorem | `F1PaperSixty.powCong_gcd` | `F1PaperSixty.pow_cong_gcd` |
| 73881 | theorem | `F1PaperSixty.powCong_four_five_pow` | `F1PaperSixty.pow_cong_four_five_pow` |
| 74053 | def | `F1PaperSixty.gmulI` | `F1PaperSixty.gmul_i` |
| 74054 | def | `F1PaperSixty.gconjI` | `F1PaperSixty.gconj_i` |
| 74098 | def | `F1PaperSixty.clockBound` | `F1PaperSixty.clock_bound` |
| 76447 | def | `F1PaperSixtyWeil.OrbitHodgeIndex` | `F1PaperSixtyWeil.orbit_hodge_index` |
| 76485 | structure | `F1PaperSixtyWeil.OrbitExpansion` | `F1PaperSixtyWeil.orbit_expansion` |
| 76644 | def | `F1PaperSixtyWeil.DominantResidue` | `F1PaperSixtyWeil.dominant_residue` |
| 76674 | def | `F1PaperSixtyWeil.toeplitzForm` | `F1PaperSixtyWeil.toeplitz_form` |
| 76677 | theorem | `F1PaperSixtyWeil.toeplitzForm_single` | `F1PaperSixtyWeil.toeplitz_form_single` |
| 76683 | def | `F1PaperSixtyWeil.ToeplitzPSD` | `F1PaperSixtyWeil.toeplitz_psd` |
| 76686 | def | `F1PaperSixtyWeil.PreRealization` | `F1PaperSixtyWeil.pre_realization` |
| 76692 | def | `F1PaperSixtyWeil.shiftFS` | `F1PaperSixtyWeil.shift_fs` |
| 76694 | theorem | `F1PaperSixtyWeil.shiftFS_single` | `F1PaperSixtyWeil.shift_fs_single` |
| 76697 | theorem | `F1PaperSixtyWeil.shiftFS_pow_single` | `F1PaperSixtyWeil.shift_fs_pow_single` |
| 76919 | def | `M12F1Circle.IsPushout` | `M12F1Circle.is_pushout` |
| 76926 | def | `M12F1Circle.IsPullback` | `M12F1Circle.is_pullback` |
| 76934 | def | `M12F1Circle.DivCat` | `M12F1Circle.div_cat` |
| 76948 | def | `M12F1Circle.bndOf` | `M12F1Circle.bnd_of` |
| 76951 | def | `M12F1Circle.dIdx` | `M12F1Circle.d_idx` |
| 76958 | theorem | `M12F1Circle.dIdx_reflect_isometry` | `M12F1Circle.d_idx_reflect_isometry` |
| 77053 | def | `M12F1Circle.sigmaIdx` | `M12F1Circle.sigma_idx` |
| 77268 | def | `M12F1Circle.fibStep` | `M12F1Circle.fib_step` |
| 77271 | def | `M12F1Circle.fibPair` | `M12F1Circle.fib_pair` |
| 77274 | def | `M12F1Circle.PisanoIs` | `M12F1Circle.pisano_is` |
| 77305 | def | `M12F1Circle.eulerMap` | `M12F1Circle.euler_map` |
| 77309 | theorem | `M12F1Circle.eulerMap_add` | `M12F1Circle.euler_map_add` |
| 77318 | theorem | `M12F1Circle.eulerMap_psi` | `M12F1Circle.euler_map_psi` |
| 77327 | theorem | `M12F1Circle.eulerMap_period` | `M12F1Circle.euler_map_period` |
| 77339 | theorem | `M12F1Circle.eulerMap_half_turn` | `M12F1Circle.euler_map_half_turn` |
| 77607 | def | `M12F1Circle.FourierB2Input` | `M12F1Circle.fourier_b2_input` |
| 77613 | def | `M12F1Circle.BaselInput` | `M12F1Circle.basel_input` |
| 77636 | def | `M12F1Circle.ZetaNegOneInput` | `M12F1Circle.zeta_neg_one_input` |
| 77705 | def | `M12F1Circle.orbiChar` | `M12F1Circle.orbi_char` |
| 77709 | theorem | `M12F1Circle.orbiChar_M12_square` | `M12F1Circle.orbi_char_m12_square` |
| 77718 | def | `M12F1Circle.amalgamAb` | `M12F1Circle.amalgam_ab` |
| 77832 | def | `M12F1Circle.CosPiFifth` | `M12F1Circle.cos_pi_fifth` |
| 77883 | theorem | `M12F1Circle.zetaK_neg_one` | `M12F1Circle.zeta_k_neg_one` |
| 77957 | def | `M12F1Circle.pairOf` | `M12F1Circle.pair_of` |
| 78218 | def | `M12F1Circle.mersenneLightness` | `M12F1Circle.mersenne_lightness` |
| 78250 | def | `M12F1Circle.axisCoord` | `M12F1Circle.axis_coord` |
| 78364 | def | `M12F1Circle.inE3` | `M12F1Circle.in_e3` |
| 78367 | def | `M12F1Circle.cellRot` | `M12F1Circle.cell_rot` |
| 78403 | def | `M12F1Circle.iotaScaled` | `M12F1Circle.iota_scaled` |
| 78451 | theorem | `M12F1Circle.kerG_fixes_pentagon_pairs` | `M12F1Circle.ker_g_fixes_pentagon_pairs` |
| 78599 | def | `M12F1Circle.chiGauss` | `M12F1Circle.chi_gauss` |
| 78601 | def | `M12F1Circle.chiEis` | `M12F1Circle.chi_eis` |
| 78603 | def | `M12F1Circle.chiGold` | `M12F1Circle.chi_gold` |
| 78702 | theorem | `M12F1Circle.cosPiFifth_holds` | `M12F1Circle.cos_pi_fifth_holds` |
| 78708 | theorem | `M12F1Circle.zetaNegOne_holds` | `M12F1Circle.zeta_neg_one_holds` |
| 78817 | theorem | `M12F1Circle.eulerMap_norm` | `M12F1Circle.euler_map_norm` |
| 78855 | def | `M12F1Circle.dFifths` | `M12F1Circle.d_fifths` |
| 79128 | def | `PhiCelda.cellRot` | `PhiCelda.cell_rot` |
| 79131 | def | `PhiCelda.cellMirror` | `PhiCelda.cell_mirror` |
| 79134 | def | `PhiCelda.cellComp` | `PhiCelda.cell_comp` |
| 79140 | def | `PhiCelda.axisCoord` | `PhiCelda.axis_coord` |
| 79193 | def | `PhiCelda.inE3` | `PhiCelda.in_e3` |
| 79225 | def | `PhiCelda.iotaScaled` | `PhiCelda.iota_scaled` |
| 79287 | def | `PhiCelda.chiGauss` | `PhiCelda.chi_gauss` |
| 79291 | def | `PhiCelda.chiEis` | `PhiCelda.chi_eis` |
| 79295 | def | `PhiCelda.chiGold` | `PhiCelda.chi_gold` |
| 79351 | def | `PhiCelda.pairOf` | `PhiCelda.pair_of` |
| 79354 | theorem | `PhiCelda.kerG_fixes_pentagon_pairs` | `PhiCelda.ker_g_fixes_pentagon_pairs` |
| 79397 | def | `PhiCelda.MinusFifteenTwoAdicSquare` | `PhiCelda.minus_fifteen_two_adic_square` |
| 79495 | def | `PhiCelda.kSigma` | `PhiCelda.k_sigma` |
| 79496 | def | `PhiCelda.kTau` | `PhiCelda.k_tau` |
| 79497 | def | `PhiCelda.kSigmaTau` | `PhiCelda.k_sigma_tau` |
| 79511 | theorem | `PhiCelda.kSigma_fixed` | `PhiCelda.k_sigma_fixed` |
| 79524 | theorem | `PhiCelda.kTau_fixed` | `PhiCelda.k_tau_fixed` |
| 79533 | theorem | `PhiCelda.kSigmaTau_fixed` | `PhiCelda.k_sigma_tau_fixed` |
| 79633 | def | `PhiCelda.rhoCell` | `PhiCelda.rho_cell` |
| 79637 | theorem | `PhiCelda.rhoCell_mirror` | `PhiCelda.rho_cell_mirror` |
| 79647 | theorem | `PhiCelda.rhoCell_comp` | `PhiCelda.rho_cell_comp` |
| 79656 | theorem | `PhiCelda.rhoCell_mirror_comp` | `PhiCelda.rho_cell_mirror_comp` |
| 79664 | theorem | `PhiCelda.rhoCell_critical_iff` | `PhiCelda.rho_cell_critical_iff` |
| 79669 | theorem | `PhiCelda.rhoCell_critical_line` | `PhiCelda.rho_cell_critical_line` |
| 79683 | def | `PhiCelda.rhoAlt` | `PhiCelda.rho_alt` |
| 79687 | theorem | `PhiCelda.rhoAlt_mirror` | `PhiCelda.rho_alt_mirror` |
| 79694 | theorem | `PhiCelda.rhoAlt_comp` | `PhiCelda.rho_alt_comp` |
| 79847 | theorem | `W4Isometria.norm_specLam` | `W4Isometria.norm_spec_lam` |
| 79982 | def | `W4Isometria.lamPhi` | `W4Isometria.lam_phi` |
| 80142 | def | `W4Isometria.toeplitzForm` | `W4Isometria.toeplitz_form` |
| 80147 | def | `W4Isometria.fourierSum` | `W4Isometria.fourier_sum` |
| 80225 | def | `W4Isometria.OrbitsMatch` | `W4Isometria.orbits_match` |
| 80298 | structure | `W4Isometria.WeilOrbitByClass` | `W4Isometria.weil_orbit_by_class` |
| 80306 | def | `W4Isometria.ClassLaw` | `W4Isometria.class_law` |
| 80311 | def | `W4Isometria.StructuralForm` | `W4Isometria.structural_form` |
| 80496 | def | `W4Isometria.gaussF` | `W4Isometria.gauss_f` |
| 80497 | def | `W4Isometria.eisF` | `W4Isometria.eis_f` |
| 80498 | def | `W4Isometria.goldF` | `W4Isometria.gold_f` |
| 80500 | def | `W4Isometria.chiG60` | `W4Isometria.chi_g60` |
| 80501 | def | `W4Isometria.chiE60` | `W4Isometria.chi_e60` |
| 80502 | def | `W4Isometria.chiF60` | `W4Isometria.chi_f60` |
| 80508 | def | `W4Isometria.AnisotropyCriterion` | `W4Isometria.anisotropy_criterion` |
| 80755 | def | `W4Isometria.restrictClass` | `W4Isometria.restrict_class` |
| 80782 | def | `W4Isometria.RadialPositivity` | `W4Isometria.radial_positivity` |
| 80843 | def | `W4Isometria.gpowP` | `W4Isometria.gpow_p` |
| 80933 | def | `W4Isometria.KummerChebotarev` | `W4Isometria.kummer_chebotarev` |
| 80959 | def | `W4Isometria.deltaIdx` | `W4Isometria.delta_idx` |
| 80969 | theorem | `W4Isometria.deltaIdx_prohibitions` | `W4Isometria.delta_idx_prohibitions` |
| 80980 | theorem | `W4Isometria.deltaIdx_first_values` | `W4Isometria.delta_idx_first_values` |
| 80990 | def | `W4Isometria.StructuralIndexLaw` | `W4Isometria.structural_index_law` |
| 80998 | def | `W4Isometria.UniformIndexError` | `W4Isometria.uniform_index_error` |
| 81092 | def | `W4Isometria.lucasZ` | `W4Isometria.lucas_z` |
| 81167 | def | `W4Isometria.HodgeSource` | `W4Isometria.hodge_source` |
| 81252 | def | `W4Isometria.OperatorPairsByOrigin` | `W4Isometria.operator_pairs_by_origin` |
| 81309 | def | `W4Isometria.pairCenter` | `W4Isometria.pair_center` |
| 81359 | def | `W4Isometria.LocalToGlobalCenter` | `W4Isometria.local_to_global_center` |
| 81406 | def | `W4Isometria.KleinOrbitsDegenerate` | `W4Isometria.klein_orbits_degenerate` |
| 81572 | def | `W4Isometria.Psi5ClassLaw` | `W4Isometria.psi5_class_law` |
| 81618 | def | `W4Isometria.ClassFluctuationBounded` | `W4Isometria.class_fluctuation_bounded` |
| 81704 | def | `W4Isometria.jointErr` | `W4Isometria.joint_err` |
| 81709 | def | `W4Isometria.JointLawWeak` | `W4Isometria.joint_law_weak` |
| 81714 | def | `W4Isometria.JointLawSqrt` | `W4Isometria.joint_law_sqrt` |
| 81746 | def | `W4Isometria.EvenIndexDecomp` | `W4Isometria.even_index_decomp` |
| 81751 | def | `W4Isometria.primeSum7` | `W4Isometria.prime_sum7` |
| 81773 | def | `W4Isometria.K2SqrtCancellation` | `W4Isometria.k2_sqrt_cancellation` |
| 81806 | def | `W4Isometria.CubicIndexDecomp` | `W4Isometria.cubic_index_decomp` |
| 81821 | def | `W4Isometria.K3SqrtCancellation` | `W4Isometria.k3_sqrt_cancellation` |
| 81863 | def | `W4Isometria.KummerUniformSqrt` | `W4Isometria.kummer_uniform_sqrt` |
| 81900 | def | `W4Isometria.tailOrd` | `W4Isometria.tail_ord` |
| 81905 | def | `W4Isometria.OrderTailBound` | `W4Isometria.order_tail_bound` |
| 81910 | def | `W4Isometria.MiddleRangeSqrt` | `W4Isometria.middle_range_sqrt` |
| 81964 | def | `W4Isometria.KummerBVSqrt` | `W4Isometria.kummer_bv_sqrt` |
| 82050 | def | `W4Isometria.PhiPowOne` | `W4Isometria.phi_pow_one` |
| 82057 | def | `W4Isometria.normPhiPow` | `W4Isometria.norm_phi_pow` |
| 82087 | theorem | `W4Isometria.normPhiPow_eq` | `W4Isometria.norm_phi_pow_eq` |
| 82110 | theorem | `W4Isometria.normPhiPow_neg` | `W4Isometria.norm_phi_pow_neg` |
| 82123 | theorem | `W4Isometria.normPhiPow_ne_zero` | `W4Isometria.norm_phi_pow_ne_zero` |
| 82126 | theorem | `W4Isometria.natAbs_normPhiPow_le` | `W4Isometria.nat_abs_norm_phi_pow_le` |
| 82146 | theorem | `W4Isometria.dvd_normPhiPow` | `W4Isometria.dvd_norm_phi_pow` |
| 82156 | def | `W4Isometria.primesPhiOne` | `W4Isometria.primes_phi_one` |
| 82159 | theorem | `W4Isometria.prod_primesPhiOne_dvd` | `W4Isometria.prod_primes_phi_one_dvd` |
| 82195 | theorem | `W4Isometria.sum_biUnion_le_of_nonneg` | `W4Isometria.sum_bi_union_le_of_nonneg` |
| 82207 | def | `W4Isometria.primesSmallOrder` | `W4Isometria.primes_small_order` |
| 82517 | def | `W4Isometria.LayerSqrt` | `W4Isometria.layer_sqrt` |
| 82933 | def | `W4Isometria.symbolSum` | `W4Isometria.symbol_sum` |
| 84046 | theorem | `LandauPlancherel.normSq_trig` | `LandauPlancherel.norm_sq_trig` |
| 84057 | theorem | `LandauPlancherel.integral_normSq_trig` | `LandauPlancherel.integral_norm_sq_trig` |
| 84959 | def | `RelojCiclotomico.epsT` | `RelojCiclotomico.eps_t` |
| 85104 | theorem | `HiperbolaRelojTamano.normPhiPow_real` | `HiperbolaRelojTamano.norm_phi_pow_real` |
| 85589 | def | `StructuralIndexLawPrime` | `structural_index_law_prime` |
| 85595 | def | `UniformIndexErrorPrime` | `uniform_index_error_prime` |
| 85612 | theorem | `deltaIdx_four_is_not_the_frequency` | `delta_idx_four_is_not_the_frequency` |
| 85731 | theorem | `F1PaperClosureClock.exactClosure_of_throughClock` | `F1PaperClosureClock.exact_closure_of_through_clock` |
| 86292 | def | `CierrePorAltura.AdmSplit` | `CierrePorAltura.adm_split` |
| 86295 | theorem | `CierrePorAltura.admSplit_of_ten` | `CierrePorAltura.adm_split_of_ten` |
| 86741 | def | `PeriodicasSol.fixedPoints` | `PeriodicasSol.fixed_points` |
| 86745 | def | `PeriodicasSol.lucasL` | `PeriodicasSol.lucas_l` |
| 86784 | def | `PeriodicasSol.fixCount` | `PeriodicasSol.fix_count` |
| 86801 | def | `PeriodicasSol.fibPair` | `PeriodicasSol.fib_pair` |
| 86804 | def | `PeriodicasSol.PisanoIs` | `PeriodicasSol.pisano_is` |
| 86826 | def | `PeriodicasSol.WallLaw` | `PeriodicasSol.wall_law` |
| 86987 | def | `FibraYReloj.permM` | `FibraYReloj.perm_m` |
| 87023 | theorem | `FibraYReloj.yDiag_deck` | `FibraYReloj.y_diag_deck` |
| 87445 | lemma | `FrobeniusUnico.Q.natCast_a` | `FrobeniusUnico.Q.nat_cast_a` |
| 87446 | lemma | `FrobeniusUnico.Q.natCast_b` | `FrobeniusUnico.Q.nat_cast_b` |
| 87447 | lemma | `FrobeniusUnico.Q.intCast_a` | `FrobeniusUnico.Q.int_cast_a` |
| 87448 | lemma | `FrobeniusUnico.Q.intCast_b` | `FrobeniusUnico.Q.int_cast_b` |
| 87771 | def | `FrobeniusUnico.HasRoot` | `FrobeniusUnico.has_root` |
| 88291 | def | `AlcanceZeta.RiemannZetaZerosOnLine` | `AlcanceZeta.riemann_zeta_zeros_on_line` |
| 88295 | def | `AlcanceZeta.DirichletLZerosOnLine` | `AlcanceZeta.dirichlet_l_zeros_on_line` |
| 88773 | theorem | `F1OZ.normSq_one_sub_exp` | `F1OZ.norm_sq_one_sub_exp` |
| 88882 | theorem | `F1OZ.sqrt5_isAlgebraic` | `F1OZ.sqrt5_is_algebraic` |

## 6. Held — cited in prose (statement guard, 172)

These keep their name. The Spanish ones of this list are the ones that print in a tag and are therefore the author's decision: renaming them would desync the prose that names them, so only the tag can change, and only if the author rules it.

| line | kind | name |
|--:|---|---|
| 1942 | structure | `F1PCFUnified.TernaryLZero` |
| 1954 | def | `F1PCFUnified.ofChi5Zero` |
| 4927 | def | `F1WeilFunctional.ExplicitFormulaChi5` |
| 8089 | def | `F1PCFUnified.liCoeff` |
| 10100 | def | `F1PCFUnified.CharacterBlockConverges` |
| 10274 | def | `F1PCFUnified.liMap` |
| 10380 | theorem | `F1PCFUnified.liMap_on_unit_circle_iff` |
| 12932 | def | `F1PCFUnified.DoubleCount` |
| 14896 | def | `F1PCFUnified.CountingLaw` |
| 16114 | def | `F1PCFUnified.liFix` |
| 16124 | theorem | `F1PCFUnified.liFix_root` |
| 16178 | theorem | `F1PCFUnified.liFix_re_is_half` |
| 21103 | def | `F1PCFUnified.MinSpacing` |
| 24445 | def | `F1PCFUnified.MonomialHalf` |
| 33192 | theorem | `F1PCFUnified.functionalEquation_chi5` |
| 33952 | def | `F1PCFUnified.zeroCoord` |
| 34013 | theorem | `F1PCFUnified.GDS_gives_routeB` |
| 34029 | theorem | `F1PCFUnified.functionalEquation_chi5_discharged` |
| 34493 | theorem | `F1PCFUnified.discBound_discharged_high` |
| 34508 | def | `F1PCFUnified.NoLowZeros` |
| 34961 | def | `F1PCFUnified.ZeroCoordsCarryPowerAction` |
| 35371 | theorem | `F1PCFUnified.realise_strictMono` |
| 35377 | def | `F1PCFUnified.valPhi` |
| 35433 | theorem | `F1PCFUnified.hasDegree_gives_monomial` |
| 35695 | theorem | `F1PCFUnified.omegaZ_kernel_three` |
| 35804 | theorem | `F1PCFUnified.valPhi_is_the_bridge_to_psi` |
| 36176 | def | `F1PCFUnified.realDegree` |
| 36248 | theorem | `F1PCFUnified.E_iff_realDegree_integral` |
| 36477 | theorem | `F1PCFUnified.valPhi_phi_pow` |
| 37003 | theorem | `F1PCFUnified.valPhi_inversion_is_negation` |
| 37288 | theorem | `F1PCFUnified.zeroCoord_is_a_distance_ratio` |
| 37857 | def | `F1PCFUnified.ConjectureE` |
| 39349 | theorem | `F1PCFUnified.closedUnderMate_needs_only_conj_now` |
| 44323 | theorem | `F1PCFUnified.closedUnderMate_chi5` |
| 44328 | theorem | `F1PCFUnified.realCoefficients_chi5` |
| 45719 | def | `PCFGranularity.phiSig` |
| 45727 | theorem | `PCFGranularity.phiSig_period_six` |
| 45735 | theorem | `PCFGranularity.phiSig_six_are_distinct` |
| 45819 | def | `PCFGranularity.toMu6` |
| 45831 | theorem | `PCFGranularity.toMu6_bijective` |
| 45864 | theorem | `PCFGranularity.toMu6_additive` |
| 46424 | def | `PCFGranularity.realC` |
| 49026 | def | `F1CW.regulatorK` |
| 49027 | def | `F1CW.periodK` |
| 49068 | def | `F1CW.sineKernel` |
| 49071 | theorem | `F1CW.sineKernel_at_nonzero_integer` |
| 49093 | def | `F1CW.kappaK` |
| 49480 | def | `trZeta` |
| 49489 | theorem | `trZeta_crystallographic_values` |
| 51438 | def | `rSq` |
| 51791 | theorem | `rSq_le_in_strip` |
| 52507 | def | `MonomialHalfP` |
| 52510 | def | `realiseP` |
| 52514 | theorem | `monomial_is_in_image_of_realiseP` |
| 52555 | def | `UnitStructure` |
| 52561 | theorem | `algebraic_integer_gives_MonomialHalf` |
| 53201 | def | `nC` |
| 53203 | def | `nF` |
| 53609 | def | `discQ` |
| 53771 | def | `cH` |
| 53777 | def | `towerH` |
| 53915 | def | `cQ` |
| 55066 | def | `trZ` |
| 56751 | def | `LOneIsTheAnchor` |
| 57336 | def | `rC` |
| 57999 | def | `UnitStr` |
| 60258 | def | `MembershipStillOpen` |
| 60326 | def | `alC` |
| 61987 | theorem | `tstarPhi_is_the_bridge` |
| 62669 | def | `GLandsInTheTower` |
| 63244 | def | `BridgeAxiom` |
| 65144 | def | `TheSpanIdentifiesThem` |
| 65307 | def | `BridgeIsCToP` |
| 67994 | theorem | `F1v2.unitsZφ_group` |
| 68034 | theorem | `F1v2.noUnitBelowφ0` |
| 68047 | theorem | `F1v2.floorLogφ0` |
| 68073 | theorem | `F1v2.arrowB` |
| 68278 | theorem | `F1v2.arrowB_Q` |
| 68334 | theorem | `F1v2.arrowB_full` |
| 68621 | def | `F1v2.discQ` |
| 68622 | def | `F1v2.symF` |
| 68628 | theorem | `F1v2.discQ_signature` |
| 68632 | theorem | `F1v2.symF_preserves_disc` |
| 68842 | theorem | `F1v2.cosineWindow_holds` |
| 68862 | theorem | `F1v2.trZeta_not_integer_unconditional` |
| 68867 | theorem | `F1v2.trZeta_crystallographic_unconditional` |
| 68904 | theorem | `F1v2.pentagonNodes_holds` |
| 68979 | theorem | `F1Lawvere.no_surjection_of_fixedPointFree` |
| 68992 | theorem | `F1Lawvere.ringHom_fixes_intCast` |
| 69013 | theorem | `F1Lawvere.reflection_fixedPointFree_int` |
| 69179 | theorem | `F1PaperNew.pentagonBridge_holds` |
| 69186 | theorem | `F1PaperNew.clauseFour_holds` |
| 69191 | theorem | `F1PaperNew.apexIsPhiPow_holds` |
| 69205 | theorem | `F1PaperNew.liActsOnZeros_holds` |
| 69218 | theorem | `F1PaperNew.zIsAVSet_chi5` |
| 69277 | theorem | `F1PaperNew.pentagonCosines_holds` |
| 69285 | theorem | `F1PaperNew.binetDifference_holds` |
| 69302 | theorem | `F1PaperNew.modulusOnLine_holds` |
| 69318 | theorem | `F1PaperNew.gCardinals_of_G` |
| 69326 | theorem | `F1PaperNew.gaussSplit_holds` |
| 69333 | theorem | `F1PaperNew.operatorNormIsApex_holds` |
| 69342 | theorem | `F1PaperNew.positiveSpectralPosition_holds` |
| 69840 | def | `F1PaperHyp.FluctuationIsFibreData` |
| 69849 | def | `F1PaperHyp.RealPartIsStructural` |
| 69905 | def | `F1PaperTorus.torusFactor` |
| 69913 | theorem | `F1PaperTorus.torusFactor_on_line` |
| 69983 | def | `F1PaperTorus.flucTorus` |
| 70003 | def | `F1PaperTorus.KroneckerTwoPrimes` |
| 70011 | def | `F1PaperTorus.WeylLaw` |
| 70020 | def | `F1PaperTorus.TorusNonvanishing` |
| 70025 | def | `F1PaperTorus.BagchiEquivalence` |
| 70034 | def | `F1PaperTorus.LineIsTypical` |
| 70086 | def | `F1PaperTorus.AdditiveSeriesConverges` |
| 70093 | def | `F1PaperTorus.NonvanishingFromOne` |
| 70105 | def | `F1PaperTorus.LogTransport` |
| 70140 | def | `F1PaperTorus.TransportIsTheCharacterBlock` |
| 70162 | def | `F1PaperTorus.forcedLimit` |
| 70167 | def | `F1PaperTorus.CharacterBlockToForcedLimit` |
| 70209 | def | `F1PaperTorus.fejerKernel` |
| 70212 | theorem | `F1PaperTorus.fejerKernel_nonneg` |
| 70232 | def | `F1PaperTorus.FejerDecay` |
| 70294 | def | `F1PaperTorus.InverseStructureBound` |
| 70302 | def | `F1PaperTorus.InverseRepresentation` |
| 70368 | def | `F1PaperTorus.PeriodicBoundedIsNotEnough` |
| 70417 | def | `F1PaperTorus.MertensPositivity` |
| 70445 | def | `F1PaperTorus.KleinOrbitBalance` |
| 70513 | def | `F1PaperTorus.FourFibreBalance` |
| 70555 | def | `F1PaperTorus.FieldFejerDecay` |
| 70574 | def | `F1PaperTorus.PositivityDetectsOffLineZeros` |
| 70582 | def | `F1PaperTorus.FieldFejerPositivity` |
| 70655 | def | `F1PaperTorus.ArithmeticHodgeIndex` |
| 70721 | def | `F1PaperTorus.FrobeniusActsByRotations` |
| 70749 | def | `F1PaperTorus.MirrorSignatures` |
| 70783 | def | `F1PaperTorus.GoldenFieldHodgeIndex` |
| 70826 | def | `F1PaperTorus.RemainderDominated` |
| 70849 | def | `F1PaperTorus.GoldenArchimedeanWindow` |
| 70877 | def | `F1PaperTorus.GoldenArchimedeanHodge` |
| 70896 | def | `F1PaperTorus.KatoTemple` |
| 70939 | def | `F1PaperTorus.LehmannBounds` |
| 70955 | def | `F1PaperTorus.LowFrequencyFraction` |
| 70958 | theorem | `F1PaperTorus.lowFrequencyFraction_nonneg` |
| 71081 | def | `F1PaperTorus.PointwiseLowFrequencyBound` |
| 71122 | def | `F1PaperTorus.LagariasCriterion` |
| 71132 | def | `F1PaperTorus.EightClassGlobalCriterion` |
| 71140 | def | `F1PaperTorus.JensenHyperbolic` |
| 71368 | def | `F1PaperTorus.OrbitCastelnuovoSeveri` |
| 71529 | def | `F1PaperTorus.OrbitDetectsOffLine` |
| 71619 | def | `F1PaperTorus.crossCorr` |
| 71661 | def | `F1PaperTorus.crossCorrPair` |
| 71665 | theorem | `F1PaperTorus.crossCorrPair_eq` |
| 71749 | def | `F1PaperTorus.IsometricRealization` |
| 71806 | def | `F1PaperTorus.OperatorRealization` |
| 71864 | def | `F1PaperPending.ExplicitFormulaOnTheOrbit` |
| 72055 | def | `F1PaperClosure.trueResidual` |
| 72059 | def | `F1PaperClosure.HalfScale` |
| 72067 | def | `F1PaperClosure.ClassicalHalfScale` |
| 72091 | def | `F1PaperClosure.ExactClosure` |
| 72325 | def | `F1PaperClosure.assembledCorrection` |
| 72334 | def | `F1PaperClosure.ExactClosureAssembled` |
| 72370 | def | `F1PaperClosure.CorrectionIsLimit` |
| 72374 | def | `F1PaperClosure.ExactClosureAssembledLim` |
| 76289 | def | `F1PaperSixtyWeil.DetectsOffLine` |
| 77890 | def | `M12F1Circle.rA` |
| 80677 | def | `W4Isometria.KernelLaw` |
| 82939 | def | `W4Isometria.UnifiedLaw60` |
| 83428 | def | `W4Isometria.symEnergy` |
| 83433 | theorem | `W4Isometria.symEnergy_le` |
| 83460 | def | `W4Isometria.PythagorasLaw` |
| 85719 | def | `F1PaperClosureClock.ExactClosureThroughClock` |
| 85765 | def | `F1PaperClosureClock.ClockLayerEnergyBounded` |
| 88793 | theorem | `F1OZ.normSq_one_sub_zeta5` |
| 88798 | theorem | `F1OZ.normSq_one_sub_zeta5_sq` |

## 7. Kept for another reason (57)

Declared in the corpus, carrying an internal capital, and not renamed: they were cited in the prose when the wave measured them (the parallel witness pass later moved some of those citations into a bracket), or they are `example`s and `instance`s outside the tag-cited set. Conservative by construction — the statement guard was evaluated on the tree as it stood.

57 declarations.

| line | kind | name |
|--:|---|---|
| 7925 | theorem | `F1PCFUnified.abs_exp_ofReal_mul_I` |
| 7929 | theorem | `F1PCFUnified.abs_ofReal` |
| 44926 | def | `PCFGranularity.deckStep` |
| 44929 | def | `PCFGranularity.deckIter` |
| 44931 | theorem | `PCFGranularity.deckIter_succ` |
| 44935 | theorem | `PCFGranularity.deckStep_level` |
| 45034 | def | `PCFGranularity.zOne` |
| 45035 | def | `PCFGranularity.zPhi` |
| 45038 | def | `PCFGranularity.mulPhi` |
| 45060 | def | `PCFGranularity.normFormMul` |
| 45063 | theorem | `PCFGranularity.znorm_eq_normFormMul` |
| 45066 | theorem | `PCFGranularity.normFormMul_phi` |
| 45071 | theorem | `PCFGranularity.det_M_eq_normFormMul` |
| 45162 | def | `PCFGranularity.colourToF4` |
| 45167 | theorem | `PCFGranularity.colourToF4_inj` |
| 45198 | theorem | `PCFGranularity.MsubI_surjective` |
| 45490 | theorem | `PCFGranularity.normFormMul_eq_zero` |
| 45811 | def | `PCFGranularity.colourIdx` |
| 45812 | def | `PCFGranularity.orientIdx` |
| 45824 | def | `PCFGranularity.ofMu6` |
| 45851 | def | `PCFGranularity.colourAdd` |
| 45856 | def | `PCFGranularity.orientAdd` |
| 45860 | def | `PCFGranularity.deckAdd` |
| 46090 | def | `PCFGranularity.raiseIter` |
| 46094 | theorem | `PCFGranularity.raiseIter_deck_commute` |
| 46106 | def | `PCFGranularity.IsIsotypic` |
| 46421 | def | `PCFGranularity.realE` |
| 46428 | def | `PCFGranularity.realO` |
| 46433 | theorem | `PCFGranularity.realE_inj` |
| 46436 | theorem | `PCFGranularity.realC_inj` |
| 46439 | theorem | `PCFGranularity.realO_inj` |
| 46532 | def | `PCFGranularity.IsLevelHom` |
| 46536 | theorem | `PCFGranularity.levelHom_at_zero` |
| 46546 | theorem | `PCFGranularity.levelHom_trivial` |
| 46571 | theorem | `PCFGranularity.levelHom_vanishes` |
| 46647 | theorem | `PCFGranularity.normFormMul_neg_snd` |
| 46764 | def | `PCFGranularity.polyVal` |
| 46768 | def | `PCFGranularity.hasRootMod` |
| 46796 | def | `PCFGranularity.phiBar` |
| 46803 | theorem | `PCFGranularity.ord_phiBar_mod_two` |
| 46809 | theorem | `PCFGranularity.ord_phiBar_mod_three` |
| 46818 | def | `PCFGranularity.deckOrd` |
| 46859 | def | `PCFGranularity.genPolyVal` |
| 46962 | def | `PCFGranularity.inExactClass` |
| 46995 | theorem | `PCFGranularity.deckOrd_of_even` |
| 47131 | def | `PCFGranularity.killedBy` |
| 47202 | def | `PCFGranularity.fibreIdx` |
| 47205 | theorem | `PCFGranularity.toMu6_inj` |
| 47863 | theorem | `PCFGranularity.normForm_eq_product` |
| 47884 | theorem | `PCFGranularity.normForm_golden` |
| 49267 | theorem | `abs_exp_ofReal_mul_I` |
| 49271 | theorem | `abs_ofReal` |
| 49301 | theorem | `ofNat_re` |
| 49304 | theorem | `ofNat_im` |
| 83170 | theorem | `W4Isometria.primeCounting_mul_log_ge` |
| 83427 | def | `W4Isometria.symSum` |
| 83694 | def | `W4Isometria.kleinClass` |

## 8. Skipped (25)

| line | kind | name | reason |
|--:|---|---|---|
| 1021 | inductive | `F1PCFUnified.EulerFactorType` | snake_case target `euler_factor_type` already exists as another declaration of the same namespace |
| 8235 | structure | `F1PCFUnified.DigitDecoration` | snake_case target `digit_decoration` already exists as another declaration of the same namespace |
| 20010 | def | `F1PCFUnified.EnvelopeSplits` | snake_case target `envelope_splits` already exists as another declaration of the same namespace |
| 22534 | def | `F1PCFUnified.BridgeComponents` | snake_case target `bridge_components` already exists as another declaration of the same namespace |
| 49751 | def | `UnitRankSplitsBranches` | snake_case target `unit_rank_splits_branches` already exists as another declaration of the same namespace |
| 51331 | def | `TorsionIsMuFour` | snake_case target `torsion_is_mu_four` already exists as another declaration of the same namespace |
| 52265 | def | `TheCountMustBeTwo` | snake_case target `the_count_must_be_two` already exists as another declaration of the same namespace |
| 53511 | def | `WindowThreshold` | snake_case target `window_threshold` already exists as another declaration of the same namespace |
| 53575 | def | `AlphaDiscrepancy` | snake_case target `alpha_discrepancy` already exists as another declaration of the same namespace |
| 54924 | def | `WickRotation` | snake_case target `wick_rotation` already exists as another declaration of the same namespace |
| 55046 | def | `UnitsIsProduct` | snake_case target `units_is_product` already exists as another declaration of the same namespace |
| 55143 | def | `RankIsFour` | snake_case target `rank_is_four` already exists as another declaration of the same namespace |
| 55780 | def | `RationalAtOddNegatives` | snake_case target `rational_at_odd_negatives` already exists as another declaration of the same namespace |
| 56332 | def | `ThirdIsAGrading` | snake_case target `third_is_a_grading` already exists as another declaration of the same namespace |
| 56848 | def | `itemStatus` | `item_status` maps to the same target as `ItemStatus` |
| 57932 | def | `OneOpenThirtyNineAround` | snake_case target `one_open_thirty_nine_around` already exists as another declaration of the same namespace |
| 58148 | def | `WhereTheContentIs` | snake_case target `where_the_content_is` already exists as another declaration of the same namespace |
| 58396 | def | `NoUnitBelowPhi` | snake_case target `no_unit_below_phi` already exists as another declaration of the same namespace |
| 58535 | def | `QuadrantsIncomplete` | snake_case target `quadrants_incomplete` already exists as another declaration of the same namespace |
| 59454 | def | `MarginIsNotTheObstacle` | snake_case target `margin_is_not_the_obstacle` already exists as another declaration of the same namespace |
| 71638 | def | `F1PaperTorus.chi5WeilOrbit` | the worked example of the bracket character test in the TeX comment at main.tex:281 |
| 76277 | structure | `F1PaperSixtyWeil.CharZero` | homonym of Mathlib's `CharZero` class: the token rename also rewrote the Mathlib references and broke `PasosDelTexto.algebraic_scale` (unknown identifier `char_zero` at 87255); reverted, and a PascalCase structure is idiomatic anyway |
| 78185 | def | `M12F1Circle.LambdaIrrational` | snake_case target `lambda_irrational` already exists as another declaration of the same namespace |
| 85600 | theorem | `structuralIndexLaw_prime` | `structural_index_law_prime` maps to the same target as `StructuralIndexLawPrime` |
| 85604 | theorem | `uniformIndexError_prime` | `uniform_index_error_prime` maps to the same target as `UniformIndexErrorPrime` |

## 9. Spanish `section`/`namespace` labels (not declarations, not renamed)

- `namespace F1Pendientes`
- `namespace F1Pendientes`
- `namespace F1PrimonSpace`
- `section Observables`
- `section PhiCeldaBlock`
- `namespace PhiCelda`
- `section W4IsometriaBlock`
- `namespace W4Isometria`
- `section SumacionPorPartes`
- `section RaizDeX`
- `section FasePorClases`
- `section LeyDeAmplitud`
- `section FamiliaNivel135`
- `section PotenciasDePrimos`
- `section Finita`
- `namespace CramerConteo`
- `namespace FormulaExplicita`
- `namespace RelojCiclotomico`
- `namespace HiperbolaRelojTamano`
- `namespace LeyDeLaCola`
- `namespace GeometriaDelPoligono`
- `namespace CapasDelPoligono`
- `namespace ReduccionAlReloj`
- `section Coeficientes`
- `section RelojCiclotomico`
- `section MedioPeriodoBlock`
- `namespace MedioPeriodo`
- `section FibrasPorNivelBlock`
- `namespace FibrasPorNivel`
- `section ObservablesDelNivelBlock`
- `namespace ObservablesDelNivel`
- `section EstructuraEnGUEBlock`
- `namespace EstructuraEnGUE`
- `section IndiceComoDegeneracionBlock`
- `namespace IndiceComoDegeneracion`
- `section CierrePorAlturaBlock`
- `namespace CierrePorAltura`
- `section MasaDelRelojBlock`
- `namespace MasaDelReloj`
- `section NivelesYOrientacionBlock`
- `namespace NivelesYOrientacion`
- `section PeriodicasSolBlock`
- `namespace PeriodicasSol`
- `section DosCarasFibonacciBlock`
- `namespace DosCarasFibonacci`
- `section FibraYRelojBlock`
- `namespace FibraYReloj`
- `section PasosDelTextoBlock`
- `namespace PasosDelTexto`
- `section FrobeniusUnicoBlock`
- `namespace FrobeniusUnico`
- `section UnOperadorBlock`
- `namespace UnOperador`
- `section RelojTresBlock`
- `namespace RelojTres`
- `section LadoAnaliticoBlock`
- `namespace LadoAnalitico`
- `section ZetaPentagonalBlock`
- `namespace ZetaPentagonal`
- `section AlcanceZetaBlock`
- `namespace AlcanceZeta`
- `section ComponentesInvolucionesBlock`
- `namespace ComponentesInvoluciones`
- `section OZTraidosBlock`
- `section OZCierresBlock`

## 10. Gates

| gate | result |
|---|---|
| `lake build` | **exit 0**, 18 248 jobs, `lean.sorry` 0, `lean.axioms` 0, `lean.theorems` 5 712 |
| `uv run pytest` | **228 passed** (709 s) |
| `pnpm run validate` | **exit 0** — selfcitations, parity, counts, inventory, manifest, `pytest -m 'not slow'` 215 passed, `lake build`, `tsc` |
| `pnpm run build` | **exit 0** — 173 pages, final pass **0 undefined references / 0 undefined citations**, 97 warnings (96 hyperref + 1 enumitem) |
| `pdftotext` | 613 635 characters / 108 633 words, title, byline and abstract intact; the retargeted ids print and no old spelling remains |
| `inventory:check` | ✓ census regenerated from the working tree |
| statement guard | 0 renamed-away names left in `lean/`, 0 in prose, 0 in tags; no tag id newly dangles (the 41 unresolvable ids are external names of the sibling repository) |

---

## Related documents

- `docs/witness-contract.md` §6 — the mark whose bracket holds a Lean id, and why the external name prints plain.
- `docs/witness-decisions.md` WD-23 — the open corpus-rename question this wave answers for the *uncited* part only.
- `docs/reports/20261128_HANDOFF-002_author_decisions.md` D10 — option (a), run here in its safe subset.
