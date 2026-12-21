# CIT-004 — Registry verification of the 178 records: the propagation wave's live pass and its 50 findings

| Field | Value |
|---|---|
| **id** | `CIT-004` |
| **title** | Registry verification of the 178 records: the propagation wave's live pass and its 50 findings |
| **status** | applied |
| **date** | 2026-12-20 |
| **version** | 1.0 |
| **repository** | `02-odd-zeta` at the wave head of `wave/q7-propagation` |

**Scope.** The findings of ONE live pass of
`scripts/tasks/verify-citations.ts --live` over all 178 records of
`citation.csl.json`, run by the propagation wave that carries the
verification process from `08-sp-clock` to this repository. The report
itemises every row the pass made a FINDING (44 `MISMATCH`, 6
`NO-DOI-CANDIDATE`) with the register's own values quoted, so that the
stamped clauses of those rows read `discrepancy reported (CIT-004)`. No
record field was edited by this wave: the only change to
`citation.csl.json` is the embedded clause. The 64 `MATCH` rows carry
`fields match` and the 64 `NO-DOI-NEGATIVE` rows carry `no DOI record
(negative title search)`; neither is itemised here.

## Method

- Resolve: a `10.5281`/`10.48550` DOI at DataCite, every other `10.x` DOI
  at Crossref, a record with no DOI to the negative title search (both
  routes are the script's own; one request per 1.1 s, one retry, a 900 s
  runtime budget, every record answered — 0 blocked).
- Compare field by field: `title`, `author` family sequence, `issued`
  year, `container-title`, `volume`/`issue`/`page`, `type` through the
  closed Crossref→CSL map; case and punctuation are representation.
- The `donsetch search` second path over the no-DOI rows was NOT run by
  this wave (the tool is not available in this session); the two
  in-script routes are the ones quoted in the pass's own table, and the
  second path stays open as an open item, without affecting any clause.

## Counts

| Quantity | Value |
|---|---|
| records verified | 178 of 178 |
| records with a DOI | 108 — 64 `MATCH`, 44 `MISMATCH` |
| records without a DOI | 70 — 64 `NO-DOI-NEGATIVE`, 6 `NO-DOI-CANDIDATE` |
| `MISMATCH` (finding) | **44** |
| `NO-DOI-CANDIDATE` (finding) | **6** |
| `BLOCKED` / `UNRESOLVED` | 0 / 0 |
| records edited by this wave | 0 — report, never fix |

## The 50 findings, with the register's own values

| key | verdict | authority | finding |
|---|---|---|---|
| `gonzalez26oddzeta` | MISMATCH | https://api.datacite.org/dois/10.5281/zenodo.19492791 | title: record "Odd Zeta Values from Pentagonal 𝔽₁-Descent" vs registry "Odd Zeta Values from Pentagonal 𝔽₁-Descent: a Λ-structure on ℤ[φ], the character χ₅, and the zeta function" (one title contains the other (truncation or extension)) |
| `gonzalez26mersenne` | MISMATCH | https://api.datacite.org/dois/10.5281/zenodo.21681394 | title: record "Simultaneous Identities of the Golden Ratio and Euler's Identity, Formally Verified in Lean 4 over the Known Mersenne Prime Exponents" vs registry "Simultaneous identities of the golden ratio and Euler's identity over the known Mersenne prime exponents" (wording differs) |
| `acevedo20` | MISMATCH | https://api.crossref.org/works/10.33571/rpolitec.v16n32a10 | title: record "A complete classification of the Mersenne's primes and its implications for computing" vs registry "A complete classification of de mersenne´s primes and its iomplications for computing" (wording differs) |
| `acevedo21` | MISMATCH | https://api.crossref.org/works/10.17654/nt052010127 | author: record "acevedo agudelo" vs registry "agudelo" (names differ) |
| `acevedo23` | MISMATCH | https://api.crossref.org/works/10.33571/rpolitec.v19n37a7 | title: record "Identificación de candidatos a primos de Mersenne mediante clasificación ova-angular utilizando aprendizaje automático con regresión SVM y kernel gaussiano" vs registry "Identificación de candidatos a primos Mersenne mediante clasificación ova-angular utilizando aprendizaje automático con regresión SVM y Kernel Gaussiano" (wording differs); page: record "102-110" vs registry "103-110" |
| `odlyzko01` | MISMATCH | https://api.crossref.org/works/10.1090/conm/290/04578 | container-title: record "Dynamical, Spectral, and Arithmetic Zeta Functions" vs registry "Contemporary Mathematics" (different venue) |
| `montgomery73` | MISMATCH | https://api.crossref.org/works/10.1090/pspum/024/9944 | container-title: record "Analytic Number Theory" vs registry "Proceedings of Symposia in Pure Mathematics" (different venue) |
| `connes08` | MISMATCH | https://api.crossref.org/works/10.1016/j.jnt.2008.08.007 | title: record "Fun with 𝔽₁" vs registry "Fun with <mml:math xmlns:mml="http://www.w3.org/1998/Math/MathML" altimg="si1.gif" overflow="scroll"><mml:msub><mml:mi mathvariant="double-struck">F</mml:mi><mml:mn>1</mml:mn></mml:msub></mml:math>" (wording differs) |
| `connes14` | MISMATCH | https://api.crossref.org/works/10.1016/j.crma.2014.07.009 | container-title: record "C. R. Acad. Sci. Paris" vs registry "Comptes Rendus. Mathématique" (different venue) |
| `borger11` | MISMATCH | https://api.crossref.org/works/10.2140/ant.2011.5.231 | container-title: record "Algebra & Number Theory" vs registry "Algebra &amp; Number Theory" (different venue) |
| `manin04` | MISMATCH | https://api.crossref.org/works/10.1007/978-3-642-18908-1_23 | title: record "Real multiplication and noncommutative geometry" vs registry "Real Multiplication and Noncommutative Geometry (ein Alterstraum)" (one title contains the other (truncation or extension)) |
| `maninmarcolli20` | MISMATCH | https://api.crossref.org/works/10.1090/conm/744/14978 | title: record "Homotopy types and geometries below Spec ℤ" vs registry "Homotopy types and geometries below 𝑆𝑝𝑒𝑐(ℤ)" (wording differs); container-title: record "Dynamics: Topology and Numbers" vs registry "Contemporary Mathematics" (different venue) |
| `haran07` | MISMATCH | https://api.crossref.org/works/10.1112/S0010437X06002624 | author: record "haran" vs registry "shai haran" (names differ) |
| `toen09` | MISMATCH | https://api.crossref.org/works/10.1017/is008004027jkt048 | title: record "Au-dessous de Spec ℤ" vs registry "Au-dessous de Specℤ" (wording differs) |
| `lopezpena09torified` | MISMATCH | https://api.crossref.org/works/10.1007/s00209-009-0638-0 | title: record "Torified varieties and their geometries over 𝔽₁" vs registry "Torified varieties and their geometries over $${\mathbb{F}_1}$$" (wording differs) |
| `kurokawa03` | MISMATCH | https://api.crossref.org/works/10.4171/dms/3/15 | type: record "article-journal" vs registry "book-chapter → chapter" |
| `hasse34` | MISMATCH | https://api.crossref.org/works/10.1007/bf02940685 | title: record "Abstrakte Begründung der komplexen Multiplikation und Riemannsche Vermutung in Funktionenkörpern" vs registry "Abstrakte begründung der komplexen multiplikation und riemannsche vermutung in funktionenkörpern: Vorträge, gehalten auf Einladung des Mathematischen Seminars der Hamburgischen Universität am 5., 6., 8., 9. Februar 1934." (one title contains the other (truncation or extension)); container-title: record "Abh. Math. Sem. Univ. Hamburg" vs registry "Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg" (different venue) |
| `buzzard20` | MISMATCH | https://api.crossref.org/works/10.1145/3372885.3373830 | container-title: record "Proc. CPP 2020" vs registry "Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs" (different venue) |
| `akbiyik19` | MISMATCH | https://api.crossref.org/works/10.1002/mma.5490 | title: record "On metallic ratio in ℤₛ" vs registry "On metallic ratio in" (one title contains the other (truncation or extension)); author: record "yamaç akbıyık; yüce" vs registry "yamaç akbiyik; akbiyik; yüce" (names differ) |
| `yoshida92` | MISMATCH | https://api.crossref.org/works/10.2969/aspm/02110281 | issued: record "1992" vs registry "2018 (created)" (no registry year equals the record); container-title: record "Zeta Functions in Geometry" vs registry "Advanced Studies in Pure Mathematics" (different venue); type: record "chapter" vs registry "proceedings-article → paper-conference" |
| `connesconsani10` | MISMATCH | https://api.crossref.org/works/10.1112/S0010437X09004692 | title: record "Schemes over 𝔽₁ and zeta functions" vs registry "Schemes over 𝔽 |
| `deninger92` | MISMATCH | https://api.crossref.org/works/10.1007/bf01231885 | title: record "Local L-factors of motives and regularized determinants" vs registry "LocalL-factors of motives and regularized determinants" (wording differs) |
| `lorscheid18` | MISMATCH | https://api.crossref.org/works/10.1365/s13291-018-0177-x | title: record "𝔽₁ for everyone" vs registry "F 1 $\mathbb{F}_{1}$ for Everyone" (wording differs); container-title: record "Jahresbericht der DMV" vs registry "Jahresbericht der Deutschen Mathematiker-Vereinigung" (different venue) |
| `veneziano68` | MISMATCH | https://api.crossref.org/works/10.1007/BF02824451 | title: record "Construction of a crossing-symmetric, Regge-behaved amplitude for linearly rising trajectories" vs registry "Construction of a crossing-simmetric, Regge-behaved amplitude for linearly rising trajectories" (wording differs) |
| `laporta96` | MISMATCH | https://api.crossref.org/works/10.1016/0370-2693(96)00439-X | title: record "The analytical value of the electron (g-2) at order α³ in QED" vs registry "The analytical value of the electron (g − 2) at order α3 in QED" (wording differs) |
| `hartnollyang25` | NO-DOI-CANDIDATE | https://api.crossref.org/works?query.bibliographic=The%20conformal%20primon%20gas%20at%20the%20end%20of%20time&rows=5&select=DOI,title,author,issued,container-title,page,volume,issue ; https://api.datacite.org/dois?query=The%20conformal%20primon%20gas%20at%20the%20end%20of%20time&page[size]=5 | candidate: Crossref 10.1007/jhep07(2025)281, DataCite 10.48550/arxiv.2502.02661 — report, never auto-add |
| `declerck25` | NO-DOI-CANDIDATE | https://api.crossref.org/works?query.bibliographic=Wheeler%E2%80%93DeWitt%20wavefunctions%20for%205d%20BKL%20dynamics%2C%20automorphic%20L-functions%20and%20complex%20primon%20gases&rows=5&select=DOI,title,author,issued,container-title,page,volume,issue ; https://api.datacite.org/dois?query=Wheeler%E2%80%93DeWitt%20wavefunctions%20for%205d%20BKL%20dynamics%2C%20automorphic%20L-functions%20and%20complex%20primon%20gases&page[size]=5 | candidate: Crossref 10.1007/jhep11(2025)160, DataCite 10.48550/arxiv.2507.08788 — report, never auto-add |
| `julia90` | MISMATCH | https://api.crossref.org/works/10.1007/978-3-642-75405-0_30 | container-title: record "Number Theory and Physics" vs registry "Springer Proceedings in Physics" (different venue) |
| `cooper26` | NO-DOI-CANDIDATE | https://api.crossref.org/works?query.bibliographic=Holographic%20equidistribution&rows=5&select=DOI,title,author,issued,container-title,page,volume,issue ; https://api.datacite.org/dois?query=Holographic%20equidistribution&page[size]=5 | candidate: Crossref 10.1007/jhep08(2026)212 — report, never auto-add |
| `borgerdesmit08` | MISMATCH | https://api.crossref.org/works/10.1112/blms/bdn024 | author: record "borger; smit" vs registry "borger; de smit" (names differ) |
| `bhattscholze22` | NO-DOI-CANDIDATE | https://api.crossref.org/works?query.bibliographic=Prisms%20and%20prismatic%20cohomology&rows=5&select=DOI,title,author,issued,container-title,page,volume,issue ; https://api.datacite.org/dois?query=Prisms%20and%20prismatic%20cohomology&page[size]=5 | candidate: Crossref 10.4007/annals.2022.196.3.5 — report, never auto-add |
| `higham02` | MISMATCH | https://api.crossref.org/works/10.1137/1.9780898718027 | title: record "Accuracy and Stability of Numerical Algorithms" vs registry "Accuracy and Stability of Numerical Algorithms: Second Edition" (one title contains the other (truncation or extension)) |
| `lehmer30` | MISMATCH | https://api.crossref.org/works/10.2307/1968235 | container-title: record "Annals of Mathematics (2)" vs registry "The Annals of Mathematics" (different venue) |
| `schneider35` | MISMATCH | https://api.crossref.org/works/10.1515/crll.1935.172.65 | title: record "Transzendenzuntersuchungen periodischer Funktionen. I" vs registry "Transzendenzuntersuchungen periodischer Funktionen I. Transzendenz von Potenzen." (one title contains the other (truncation or extension)); container-title: record "Journal für die reine und angewandte Mathematik" vs registry "crll" (different venue) |
| `lawvere69` | MISMATCH | https://api.crossref.org/works/10.1007/bfb0080769 | container-title: record "Category Theory, Homology Theory and their Applications II" vs registry "Lecture Notes in Mathematics" (different venue) |
| `deninger98` | MISMATCH | https://api.crossref.org/works/10.4171/dms/1-1/2 | container-title: record "Documenta Mathematica" vs registry "Proceedings of the International Congress of Mathematicians 1998" (different venue); type: record "article-journal" vs registry "book-chapter → chapter" |
| `kervaire58` | MISMATCH | https://api.crossref.org/works/10.1073/pnas.44.3.280 | title: record "Non-parallelizability of the n-sphere for n>7" vs registry "NON-PARALLELIZABILITY OF THE n-SPHERE FOR n &gt; 7" (wording differs) |
| `lindemann1882` | MISMATCH | https://api.crossref.org/works/10.1007/bf01446522 | title: record "Über die Zahl π" vs registry "Ueber die Zahl ?.*)" (wording differs) |
| `grosskoblitz79` | MISMATCH | https://api.crossref.org/works/10.2307/1971226 | title: record "Gauss sums and the p-adic Γ-function" vs registry "Gauss Sums and the -adic Γ-function" (wording differs); container-title: record "Annals of Mathematics (2)" vs registry "The Annals of Mathematics" (different venue) |
| `patterson87` | MISMATCH | https://api.crossref.org/works/10.1112/plms/s3-54.2.193 | volume: record "54" vs registry "s3-54" |
| `berndt72` | MISMATCH | https://api.crossref.org/works/10.1216/RMJ-1972-2-1-151 | page: record "151-157" vs registry "151-158" |
| `kisin06` | MISMATCH | https://api.crossref.org/works/10.1007/978-0-8176-4532-8_7 | issued: record "2006" vs registry "2007 (created)" (no registry year equals the record); container-title: record "Algebraic Geometry and Number Theory" vs registry "Progress in Mathematics" (different venue) |
| `maninmarcolli01holo` | MISMATCH | https://api.crossref.org/works/10.4310/ATMP.2001.v5.n3.a6 | container-title: record "Adv. Theor. Math. Phys." vs registry "Advances in Theoretical and Mathematical Physics" (different venue) |
| `gubser17padic` | MISMATCH | https://api.crossref.org/works/10.1007/s00220-016-2813-6 | container-title: record "Comm. Math. Phys." vs registry "Communications in Mathematical Physics" (different venue) |
| `marcolli18codes` | NO-DOI-CANDIDATE | https://api.crossref.org/works?query.bibliographic=Holographic%20codes%20on%20Bruhat%E2%80%93Tits%20buildings%20and%20Drinfeld%20symmetric%20spaces&rows=5&select=DOI,title,author,issued,container-title,page,volume,issue ; https://api.datacite.org/dois?query=Holographic%20codes%20on%20Bruhat%E2%80%93Tits%20buildings%20and%20Drinfeld%20symmetric%20spaces&page[size]=5 | candidate: DataCite 10.48550/arxiv.1801.09623 — report, never auto-add |
| `heydeman21entropy` | MISMATCH | https://api.crossref.org/works/10.4310/atmp.2021.v25.n3.a2 | container-title: record "Adv. Theor. Math. Phys." vs registry "Advances in Theoretical and Mathematical Physics" (different venue) |
| `gonzalez26ds` | MISMATCH | https://api.datacite.org/dois/10.5281/zenodo.24635463 | title: record "One object instead of a choice of vacuum to put the observer in de Sitter space" vs registry "One object instead of a choice of vacuum to put the observer in de Sitter space: From wormholes, black holes and baby universes to the criteria for an observer in de Sitter, contrasted with the Kaluza–Klein graviton candidates and with the cosmological constant" (one title contains the other (truncation or extension)) |
| `scholzeweinstein20` | MISMATCH | https://api.crossref.org/works/10.23943/princeton/9780691202082.001.0001 | title: record "Berkeley Lectures on p-adic Geometry" vs registry "Berkeley Lectures on p-adic Geometry: (AMS-207)" (one title contains the other (truncation or extension)) |
| `argand1806` | NO-DOI-CANDIDATE | https://api.crossref.org/works?query.bibliographic=Essai%20sur%20une%20mani%C3%A8re%20de%20repr%C3%A9senter%20les%20quantit%C3%A9s%20imaginaires%20dans%20les%20constructions%20g%C3%A9om%C3%A9triques&rows=5&select=DOI,title,author,issued,container-title,page,volume,issue ; https://api.datacite.org/dois?query=Essai%20sur%20une%20mani%C3%A8re%20de%20repr%C3%A9senter%20les%20quantit%C3%A9s%20imaginaires%20dans%20les%20constructions%20g%C3%A9om%C3%A9triques&page[size]=5 | candidate: DataCite 10.3931/e-rara-61562 — report, never auto-add |
| `brown12` | MISMATCH | https://api.crossref.org/works/10.4007/annals.2012.175.2.10 | title: record "Mixed Tate motives over ℤ" vs registry "Mixed Tate motives over Z" (wording differs) |

The rows are classified as the pass classified them, and none of them is
repaired here: the record stays exactly as cited, and the fix — if the
author rules on one — is a separate, explicit act.

## Disposition

- The 50 findings are stamped `Registry check: <Authority>, 2026-12-20;
  discrepancy reported (CIT-004).`; the 64 matches carry `fields match`
  and the 64 negative rows `no DOI record (negative title search)`;
  `pnpm run csl:verify` re-checks every clause offline.
- Open: the `donsetch search` second path over the 70 no-DOI rows; the
  author's rulings on the 50 findings — a record whose title, author,
  year, venue or `type` the register disagrees with is never repaired by
  a wave, and neither is a DOI candidate that is added only by his call.

---

## Related documents

- `docs/citations.md` §4 step 1 — the process this pass executes, named
  family-wide.
- `08-sp-clock` `docs/reports/20261220_CIT-002_61_record_registry_verification.md`
  — the first application of the process.


---

## Addendum (2026-12-21) — MATERIAL fixes applied

Applied on branch `wave/cit-material` under the operator's ruling on the
triage `CIT_TRIAGE_20261221`: every MATERIAL row of that triage is applied,
the `type` rows included at the triage's medium confidence, one rejection
noted below. The rows of this report stay untouched as the snapshot of the
pass; this section records the settlement.

| key | field | before | after | authority |
|---|---|---|---|---|
| `gonzalez26mersenne` | title | `Simultaneous Identities of the Golden Ratio and Euler's Identity, Formally Verified in Lean 4 over the Known Mersenne Prime Exponents` | `Simultaneous identities of the golden ratio and Euler's identity over the known Mersenne prime exponents` | DataCite 10.5281/zenodo.21681394 + `04-mersenne-cr` `package.json` description |
| `acevedo23` | page | `102-110` | `103-110` | Crossref 10.33571/rpolitec.v19n37a7 |
| `akbiyik19` | author | 2 authors: Yamaç Akbıyık, Seda; Yüce, Salim | 3 authors: Yamaç Akbıyık, Seda; **Akbiyik, Mücahit** (added, in register order); Yüce, Salim | Crossref 10.1002/mma.5490 (creators Seda Yamaç Akbiyik, Mücahit Akbiyik, Salim Yüce) |
| `berndt72` | page | `151-157` | `151-158` | Crossref 10.1216/RMJ-1972-2-1-151 (medium; operator approved) |
| `julia90` | DOI | `10.1007/978-3-642-75405-0_30` | — | **no edit**: the record already carried the triage's proposed value at apply time (this report's own row reports only the container-title difference); the `…_3` defect lives in `06-law-instrument` `julia1990` and was fixed there |

The added creator keeps the register's family spelling `Akbiyik` while the
first author's family keeps the record's existing `Yamaç Akbıyık`; no other
field of `akbiyik19` changed.

Derived artifacts were regenerated with `pnpm run metadata`
(`src/bibliography.bib` and `CITATION.cff` follow the records; `.zenodo.json`
moves only in the reference and related-identifier lines these records drive
and is byte-identical across regeneration runs). Gates after the edit:
`csl:check`, `csl:verify`, `selfcitations:check`, `preprint-notes:check`,
`type-check`, `test:build`, `manifest:check` and `verify` — all exit 0.

`inventory:check` (inside `validate`) fails here for a cause that predates
this wave: the checkout carries another session's uncommitted
`scripts/tasks/witness-inventory.ts`, whose definition-span exclusion
re-measures the census against the committed
`docs/generated/witness-inventory.md` (`\LeanInline` 3 → 0, `\witness`
501 → 500). Proven pre-existing on the pre-wave HEAD in a clean worktree at
HEAD: `pnpm run inventory:check` exits 0 there, and exits 1 as soon as that
one uncommitted script is copied in — no file this wave touched is an input
to the census. Nothing was pushed; the work is a local `--no-ff` merge of
`wave/cit-material`.
