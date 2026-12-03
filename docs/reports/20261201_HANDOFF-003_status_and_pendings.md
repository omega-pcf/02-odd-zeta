# HANDOFF-003 — what closed since HANDOFF-002 and what still waits on the author (02-odd-zeta)

| Field | Value |
|---|---|
| **id** | `HANDOFF-003` |
| **title** | Status of 02 one release later: the nine closures since `HANDOFF-002`, the rows that still wait on the principal author, and the scope of 05 |
| **status** | `for-the-principal-author` — §1 is applied and recorded; every row of §2 waits on the principal author (Jorge Armando González García) or on the operator |
| **date** | 2026-12-01 |
| **version** | 1.0 |
| **repository** | `02-odd-zeta` at `ef14b95` (`chore(build): regenerate the artifacts of the audit's retirement`), version `2.0.2`, `origin/main..HEAD = 0` |
| **companion** | `HANDOFF-002` (the decision page: it carries the options and the close conditions) and `AUD-001` (the Spanish/camelCase inventory). This page carries state: what the last three days applied, and what is still a decision |

**Scope.** `HANDOFF-002` listed eleven decisions and said nothing would be
applied. Nine of the items around them were applied in the meantime, several
without waiting for the ruling — the decorations, the contract wording, the
Spanish names, the script references, the loose ids. This page states, with
the commit that carries each, what is now closed, then lists the rows that are
still open, each with the state measured today. It edits no manuscript and no
contract; the line numbers are the manuscript at `ef14b95`.

---

## 0. State

1. **Gates.** `pnpm run validate` exit 0, re-run live for this page
   (2026-12-01): selfcitations, parity, counts, inventory, manifest, pytest
   232 collected (219 not-slow), `lake` build 18 248 jobs, `tsc --noEmit`.
2. **This repository.** `git status --porcelain` empty at `ef14b95` when the
   measurement started; `origin/main..HEAD = 0`. (During the composition one
   file was edited in the working tree by a concurrent pass —
   `src/chapters/02-foundations.tex`, the E2 sentence of §2 — and is not part
   of this page.)
3. **Marks.** 50 `\testref` marks, 107 citations, 84 distinct test ids — the
   pinned census of `tests/test_witness_census.py`, unchanged and green. The
   generated inventory counts 424 `P` marks (119 own-line, 281 inline, 24
   bare) and 53 `N` marks (51 inline with ids, 2 bare — the protocol
   statements), for 477 marks over 480 `\witness` occurrences (the difference
   is the definition and the protocol lines).
4. **Decorations.** `\LeanCW` = 0, `\LeanTally` = 0, `\LeanStar` = 0 in the
   manuscript; `\LeanInline` = 3 (definitions plus protocol).
5. **Script references.** 0 occurrences of `.py` in `main.tex` and
   `src/chapters/*.tex` (was 119 across the corpus; §1.6).
6. **Loose ids.** 0 `\witness[...]` ids that name neither a test of the suite
   nor a declaration of `lean/F1_pentagonal_descent_UNIFIED.lean` —
   `tests/test_witness_coverage.py` passes 3/3.
7. **Manuscript size.** `src/chapters/appendix.tex` = 631 lines (was 708
   before `1e3fc32`); chapters total 9 849 lines.
8. **Lean.** 5 712 theorems, 0 axioms, 0 `sorry`; 9
   `linter.unusedDecidableInType` warnings + 1 `unusedSectionVars` (§2.9).
9. **Citations.** `citation.csl.json` = 178 records driving
   `src/bibliography.bib`, `CITATION.cff` and `.zenodo.json`; 0 records of
   type `posted-content` (§2.8). The one identity question is still §2.1.
10. **Contract.** `docs/witness-contract.md` (1 207 lines, md5
    `a64d12a0803a520132ab73dc84a4f268`) byte-identical in the five
    repositories — `manifest:check` runs inside `validate`.
11. **Numerical tracker.** Four rows remain *Still open with the author* in
    `docs/numerical-port.md` (`retro65.py`, `retro66.py`, `comun_pruebas.py`,
    `unfold_by_conductor.txt`), plus the ten `datos/` files; one
    `pending(D7)` marker in the manuscript (`04-bridges:107`).

---

## 1. What closed since HANDOFF-002

### 1.1 β, option A — executed (`2488719`)

The decorations print nowhere. Every `°` became `\witness[id]{P}` — the 17
`\LeanTally` sites, the 5 raw `°` of four ledger rows — and every `†`
companion site became `\witness{P} in~\cite{gonzalez26cw}` — the 44 `\LeanCW`
sites, the raw `†` of the ledger row, both first-use glosses. The companion
name left the bracket and lives in prose as `\code` where the sentence names
it. Only the seven mathematical `V†V` adjoints remain in the text. WD-19 and
WD-28 close as *Ruled*, option A, byte-identical in 01/02/03/04, with the
census regenerated. `HANDOFF-002` §1's options B and C are moot.

### 1.2 Contract: §5, §6.4 S2 and §4.1 now say the same thing (`49d5293`, `fb53b06`)

The printed external name was the open inconsistency of `HANDOFF-002` §6:
§6.5 admitted `\witness[name]{P} in~\cite{key}` while §5's paragraph still
described the name as never printed. `49d5293` reconciled §5 and §6.4 S2 with
the printed form; `fb53b06` aligned §4.1 with the argument admission.
Measured today: the companion declaration is printed **in the tag** or as
prose beside it — never inside `\code` as a substitute for the mark, and never
dropped from a bracket that points at a declaration of another module
(`ea054b4`, thirty-seven companion ids and four foreign namespaces retargeted;
two duplicates in `02-foundations` dropped).

### 1.3 The Spanish and camelCase migration is complete (`6d4e12d`, `56f0e1b`, `32076f1`, `8b075a9`)

`AUD-001` inventoried 1 378 camelCase leaves: 1 082 renamed uncited, 42
renamed with their tag retargeted, 172 held by the statement guard (the names
the prose cites), 25 skipped, the two uncited Spanish namespaces and one
Spanish leaf renamed. The last Spanish witness names — 173 lines of
`lean/F1_pentagonal_descent_UNIFIED.lean` — were translated in `8b075a9`
(*translate the remaining spanish witness names*). The prose-cited names stay
Spanish/camelCase by design: they are statements of the manuscript, and the
guard requires every cited id to exist. That residue is §2.7, not a defect.

### 1.4 The angle readings sit at the protocol declaration (`5fa8d88`, `01b8869`)

Variant A of the protocol angle, applied at `01-introduction` §Protocol:
`P` is stated as checked in Lean 4, each mark names a *reading* of that
evidence and the place where it was checked, never a statement of its own;
`proved → checked`. Provenance `F1_v168.tex:492–499`; gloss `103–105`
untouched (§6.5 rule 6). WD-20 is *Ruled* for the gloss/protocol block
rewrite; its other patterns remain open (WD-20, second sentence).

### 1.5 The migration archaeology left the appendix (`1e3fc32`)

*Files and roles*, *Build order*, *the Axiom report* and the census of
numerical scripts described how the Lean development was assembled, not what
it proves. The audit keeps the ontology (196 `same_def` groups, 99 `True`
markers, 159 proved statements) and one sentence naming the single file and
the suite that fixes the figures. 26 insertions / 103 deletions; the stale
counts 80/277/294/26/21 and the *ported into tests/* tail went with their
sentences. `appendix.tex` is 631 lines.

### 1.6 Script references: 119 → 0 (`8fdfc59`, `226c06e`)

No file the manuscript named exists. Fifty-two sites that used a script name
as evidence now cite the test of the suite that fixes the same figures; three
marks that already carried a `\testref` dropped the redundant name; the
twelve lines of the retired census, the superseded double-precision replay at
`04-bridges:516` and the provenance row of `appendix:701` went with the
archaeology. `226c06e` then retargeted the eleven tests that located their
claim by the script name — the figure capture, recomputation and tolerances
untouched. Measured: 0 `.py` in the manuscript.

### 1.7 The coverage half of the contract has a test (`9109f88`)

`test_witness_census.py` measured only the `\testref` half: the 1 113 ids of
class `P` and the forty-two loose ones passed through no test at all.
`test_witness_coverage.py` closes it — every id inside a `\witness[...]`
bracket must name a test of the suite (as `\testref`) or a declaration of the
unified Lean file (read from the source, comments stripped); an `N` mark must
carry its `\testref`. Making the rule true decided the marks that named
nothing: twelve bare `\witness{N}` dropped (the claims keep their text and
their figures keep their own marks), the one whose figures a test pins now
cites it, and two `N` marks that named Lean theorems became the `P` they are.
The protocol statements of `01-introduction` are the one documented
exemption. 3 tests, green.

### 1.8 Chapter four: four of the five zones marked (`057a0db`)

The two window theorems, the semilocal proposition, the Ritz/Lehmann table
and its citation line now name the test that pins their figures: the 41 pairs
and Lipschitz constant (`test_certificate_json_declares_the_manuscript_pairs_and_lipschitz`),
the three margins (`test_operator_replay_validates_the_three_window_margins`),
the window test for `prop:semilocal`, and the rigorous-chain and rho-interval
tests for the table. The fifth zone — the ceiling of windows, §2.3 — stays
unmarked on purpose.

### 1.9 Counts, README and the generated artifacts are coherent (`ef14b95`)

`counts:check` passes with `pytest.collected=232`, `pytest.not_slow=219`,
`lean.theorems=5712`, `lean.axioms=0`, `lean.sorry=0`, `images.files=0`.
`docs/reports/README.md` is the index and carries every report; the PDF was
regenerated after the last textual change (`ef14b95`).

---

## 2. Still waiting on the author

Each row states the state measured today, what would close it, and where it
lives. The options and close conditions are in `HANDOFF-002` where the row is
the same one.

### 2.1 The cross-citation DOI (D2 of HANDOFF-002)

Unchanged: `src/bibliography.bib:27`, `citation.csl.json:127`,
`CITATION.cff:132,135` and `.zenodo.json:121,247` still carry 04's **version**
DOI for `gonzalez26mersenne`, while `gonzalez26cw` and `gonzalez25hp` carry the
concept DOI with the version in a note. The research correction of
2026-11-29 (`44ddaf4`) closed the reasoning — concept DOI + version note
(option i), not the version DOI — but the edit itself is the author's ruling:
it regenerates four files and changes what every future release prints. 05
already cites 02 by its concept DOI (`05 .zenodo.json:128`,
`10.5281/zenodo.19492791`), which is evidence that the family practice is
converging on (i).

### 2.2 E2 — the wording of *certificate of derivation*

`0c9dc9e` replaced the tally sentence with the derivation wording: *"a
certificate of derivation: the Lean declaration named in the mark, elaborated
and checked by its module's kernel against the hypotheses the module
declares, which certifies a derivation of that statement and not a
classification of the text."* The sentence is being revised again in the
working tree at composition time (a shorter *"the Lean declaration elaborates,
and its module's kernel checks it…"*). Which register the paper keeps — the
long certificate sentence or the plain one — is the author's prose; it is also
the sentence 05 is rewriting in the same wave, so the two should be decided
together.

### 2.3 The ceiling of the windows has no mark

`6e-9` at `S=2.5` and `3e-13` at `S=3.0` name no test and no committed
artifact can reproduce them (measured: no test recomputes those two figures).
The sentence is applied and correct as prose; the zone is the fifth of
chapter four and stays outside the mark system until either a test exists or
the figures are restated. Closing it is the author's call on the artefact, not
a wording fix.

### 2.4 `retro66` is declared, and the row is still blocked

`8fdfc59` rewrote `04-bridges` to keep the Lean statement
(`CierrePorAltura.closure_support` is the sieve), drop the 78 508 count and
say in one sentence that the deliverable never arrived. That closes the
*claim*; the tracker row does not move: `docs/numerical-port.md` still reads
`retro66.py | blocked:retro65-never-delivered` and `retro65.py |
blocked:never-delivered`. Delivering `retro65.py` would let `retro66.py` run
and the figure return as a test; declaring both unavailable closes the row
without it. Either is the author's.

### 2.5 The twelve retired `N` marks

`9109f88` dropped twelve bare `\witness{N}` that pointed at no test and that
no docstring named. The claims keep their text and their figures keep their
own marks, so nothing is unsupported — but the author may want a mark back on
any of the twelve, and that needs a test that computes the figure. The census
(50 marks, 107 citations, 84 ids) is the record of the state after the drop.

### 2.6 The packaged `\testref` — 10 marks, 22 ids

Ten marks in the manuscript carry several test ids inside one `\testref` (the
Castelnuovo triplets, the Mersenne bridge pair, the circle-and-detect pair,
and others). Recounted for this page: **11 marks, 24 ids** — the small excess
over the operator's figure is one mark that carries two `\testref{…}`
arguments instead of one. The contract admits the form (§6.5), the census
splits the ids per test, and no gate distinguishes a packaged mark from a
single one. Whether the paper keeps packaging or writes one id per mark is a
style decision; the author's.

### 2.7 The 141 id parts the naming gate flags

The generated census lists **141 occurrences (104 distinct)** `\witness[...]`
id parts that are neither a `\testref`, a snake_case id nor a
namespace-qualified declaration — `G\_hom` ×5, `G\_kernel` ×5,
`G\_pi2\_is\_chi5` ×4, `Tstar\_rewritten\_in\_phi` ×4, and so on. They are
capitalised formula-style ids of the corpus, not camelCase leftovers of
`AUD-001` (that sweep is closed, §1.3). Two policies: extend the naming
standard to admit a capital-initial formula id as a fourth form (a family
file, ×5 plus repin), or rename the 104 to snake_case (a wave with the
statement guard before and after). WD-23 is the register row.

### 2.8 The CSL type `posted-content`

`docs/citations.md` §1 admits `posted-content` for a preprint, and the record
that should carry it is under verification: measured today, `citation.csl.json`
has 111 `article-journal`, 27 `document`, 21 `book`, 17 `chapter`, 2
`paper-conference`, 1 `thesis`, and **0 `posted-content`**. The question is
whether a preprint record currently typed as an article keeps that type or
moves to `posted-content` — a metadata edit in the only editable file,
followed by a rebuild.

### 2.9 The nine unused hypotheses (D9)

Unchanged and still 9: the live build reports 9
`linter.unusedDecidableInType` warnings plus 1 `unusedSectionVars`
(`F1_pentagonal_descent_UNIFIED.lean:85320`), no errors. Discharge them, or
pin the count as a tolerated lint in the build standard — the strictness of
the gate is the author's decision.

### 2.10 The Spanish translation (~19k)

Still no artefact: not in any repository, not in `scratch/`; only the
order-of-magnitude proxy of Spanish characters in the Lean files. It has no
owner and no file, so it is not a decision that can close today.

### 2.11 05 after the merge (see §3)

The three rows of `HANDOFF-002` §8 stand, plus the two items 05 is applying
in its own working tree (§3.4–§3.5).

### 2.12 04's cover subtitle drops the certification clause (recorded)

Victor, 2026-12-02 — the cover subtitle of 04 drops the certification clause;
the title ends at "known Mersenne prime exponents". Rationale: for a formal
paper the verification note in the title adds no information and risks
overclaiming. Applied in `04-mersenne-cr` at `33b49dd` (title, package
description, Lean header), with the regenerated artifacts at `4c5421a`. This
row is a record of the ruling, not an open decision.

### 2.13 `granularity` carries no verifiable public deposit (recorded)

`granularity` carries no verifiable public deposit: the CSL entry was retired (no DOI, no record; four search routes exhausted). If a deposit appears, re-add with its concept DOI and "Preprint". Retired in `50c24e0` (`fix(citations): retire the unverifiable granularity entry`), which removed `gonzalez26granularity` from `citation.csl.json` and regenerated `src/bibliography.bib`, `CITATION.cff` and `.zenodo.json`; no `\cite` key named it (the only occurrences were the generated `.bib` and the allow-list of `scripts/tasks/preprint-notes.ts`). This row records the retirement, not an open decision.

---

## 3. The scope of 05

`05-kk-golden-throat` is at `v0.4.0` (`9a6a75a`, 2026-11-28) with four
commits after the tag, and `HANDOFF-05` (its own repository,
`docs/reports/20261201_HANDOFF-05_status.md`) carries its state. What belongs
here is what a merged 05 would change in this repository's rows:

1. **The L/R gloss.** 05 no longer prints a `\tier{L}`/`\tier{R}` gloss: the
   *reading* is stated in prose (*"…is a reading"*) and `R` is retired from
   the alphabet, as WD-20's pattern requires. When 05 merges, its protocol
   paragraph and `01-introduction` §Protocol must be read against each other
   once — the wording of the reading clause is shared.
2. **`\Lean{}`.** 05 has 0 occurrences in `main.tex` today (measured); the
   form `2a6141c` retired in the contract is gone from both repositories. The
   row closes by measurement, not by decision.
3. **WD-23.** The naming-standard work item is the same question as §2.7,
   measured over 05's `main.tex`; one ruling covers both.
4. **The `[P]`/`[N]` declaration.** 05 is rewriting its *Evidence tags*
   paragraph in the working tree: `P` as a derivation certificate and `N` as
   *a statement verified numerically, the test named in the mark*. That is the
   wording 02's §2.2 is also revising; the family should print one text.
5. **The mark-as-verb pass.** The same working-tree edit removes *"those
   marked `\witness{P}`"* in favour of *"one that carries `\witness{P}`"* —
   02 already executed this pass (`4c26698`), and the contract's §6.2 wording
   is the one both should follow.

---

## 4. Sources

- `HANDOFF-002` — the options and close conditions behind every row of §2.
- `AUD-001` — the Spanish/camelCase inventory (§1.3, §2.7).
- `INV-WIT-001`, `PROBE-001`, `SCRIPTS-RECON-003`, `WIT-001` — the censuses
  and the script reconciliation the closures of §1 rest on.
- `docs/counts.md`, `docs/generated/witness-inventory.md`,
  `docs/numerical-port.md`, `docs/witness-decisions.md` (WD-19, WD-20,
  WD-23, WD-28) — measured state as of `ef14b95`.
- `docs/reports/README.md` — the index this page is entered in.

## Related documents

- `docs/witness-contract.md` §5, §6.2, §6.5, §6.9, §6.10, §6.12 — the rules
  §1 and §2 refer to.
- `docs/witness-decisions.md` — where WD-19, WD-20, WD-23 and WD-28 close.
- `docs/numerical-port.md` §*Still open with the author* — the tracker §2.4
  acts on.
- `05-kk-golden-throat/docs/reports/20261201_HANDOFF-05_status.md` — the
  sibling state page.