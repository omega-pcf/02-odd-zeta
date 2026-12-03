# HANDOFF-002 — the decisions that are the principal author's (02-odd-zeta)

| Field | Value |
|---|---|
| **id** | `HANDOFF-002` |
| **title** | One page of open decisions for 02: the β decorations, the version-DOI cross-citations, four sites of the manuscript, the scripts never delivered, the two build items, and the witness wording as diffs |
| **status** | `for-the-principal-author` — every row waits on the principal author (Jorge Armando González García) or on the operator |
| **date** | 2026-11-28 |
| **version** | 1.0 |
| **repository** | `02-odd-zeta` at `b3cd7ce` (`chore: release v2.0.2`), tree clean, `origin/main` in sync |
| **companion** | deconvolution of the process reports of `scratch/wit_std/` and of this repository's `docs/reports/` (§9); those keep the audit trail, this page carries only what a decision would change |

> **Superseded (2026-12-02):** the DOI convention argued in §D2 ("Concept DOI; cited in its version …") was retired; the live rule is docs/citations.md. This page is kept as a dated snapshot and is not a source of doctrine.

**Scope.** Each row states one decision, quotes the text it would change
verbatim, lists the options, and gives the condition that closes it. Nothing
here is applied: this page edits no manuscript, no contract, no test. Line
numbers are the manuscript as written at the commit of the header and move
with concurrent editing; the sentence tail identifies each site.

---

## 0. State

1. Family gates green: `pnpm run validate` exit 0 in the five repositories, re-run live for `RELEASE-READINESS-001` (2026-11-27); `pytest` 228 in 02; `lake` sorry 0 / axioms 0 / theorems 5712.
2. This repository: `git status --porcelain` empty, `origin/main..HEAD = 0`, HEAD `b3cd7ce` (`chore: release v2.0.2`).
3. Releases `v2.0.0`, `v2.0.1` (and the follow-up `v2.0.2`) were cut by the operator; tags stay gated on the author's GO.
4. The mark coverage is adjudicated: `BANNED-SYNTAX-002` re-measured the render (737 PDF lines with a pattern, **0 offending**, 0 unmatched), the bare marks were adjudicated in `41875ef`, `\tier` = 0 in the body.
5. The contract is one file again: `docs/witness-contract.md` byte-identical in the five repositories (md5 `e7470a57c45da434694d04d857e6ea2f`, measured for this page); `manifest:check` runs inside `validate`.
6. The witness inventory is generated (`docs/generated/witness-inventory.md`) and checked by `inventory:check`.
7. The citation layer is consistent except for one identity question: `citation.csl.json` (179 records) drives `src/bibliography.bib`, `CITATION.cff` and `.zenodo.json` — the open point is §2 (D2).
8. The numerical tracker `docs/numerical-port.md` carries five rows *Still open with the author*; two of them are §4 (D7, D8).
9. Exactly one `pending(D7)` marker lives in the manuscript: `04-bridges:107`.
10. `05-kk-golden-throat` is in the provenance merge, so its rows are §8 and are not decided here.

---

## 1. The β decorations `\LeanCW` / `\LeanTally` (D1)

**The apparatus.** `main.tex:369` and `main.tex:372`:

```latex
\newcommand{\LeanTally}[1]{\LeanInline{#1}$^{\circ}$}
\newcommand{\LeanCW}[1]{\LeanInline{#1}$^{\dagger}$}
```

with an explanation at each first use, `02-foundations:137-139`:

> "… be unconditional (`\LeanTally{four_requirements}`). A name marked $^{\circ}$
> is a tally: a classification of the text recorded in Lean as an enumerated
> type whose count is checked by decision, which certifies the count and not
> the classification."

and `02-foundations:851-853`:

> "`\witness{P}` (`\LeanCW{bulkBoundary_isometry}`). A name marked $^{\dagger}$
> belongs to the Lean development of that paper."

**The coverage measured.** 44 `\LeanCW` sites (39 in `05-categorical`, 3 in
`03-mechanisms`, 2 in `02-foundations`) and 17 `\LeanTally` (11 / 5 / 1) —
recounted for this page and equal to the 1:1 render check of
`BANNED-SYNTAX-002` (44 `]†` in the PDF = 44 macros in the source; 17 `]◦` =
17; **54 `†` total** = 44 marks + 2 glosses + 8 mathematical adjoints; **17
`°`** from the macro). Of the 44, **43/44 companion declarations are not
ported into this repository's Lean file by design** (`RELEASE-READINESS-001`,
blocker 1: *"externo `gonzalez26cw`, 43/44 declaraciones no portadas por
diseño"*), and **3/12 groups carry a citation** (the β coverage pass; not
re-derived here — see §10).

**The rule that already exists.** `docs/witness-contract.md` §6.9:

> "- **The decorations `°` and `†` are held**: not adopted while their use
>   stays marginal, and nothing in this contract certifies them."

and `docs/witness-decisions.md` WD-28: *"**Held:** not adopted while their use
stays marginal; nothing certifies them; raw duplicates of the macros are
noted, not removed."* The label itself was questioned by the operator —
`THREAD-AUDIT` D4 recovers *"con respecto a mrg001 las decisiones me dejan
perplejo, tanto alpha como beta… no tiene nada que ver con inline"* — so this
row is an alphabet question, not a placement one.

**Options.**

- **A — run the rule that already exists.** Every `°` becomes
  `\witness[id]{P}` (the count is a claim of this note's module, the
  declaration named) and every `†` becomes `\witness{P} in~\cite{gonzalez26cw}`
  (the external form of §6.5). ~85 edits, **no change of alphabet**: §6.9's
  `P`/`N` stays as it is and the decorations simply stop being printed. Cost:
  the greppable dagger leaves the body and the companion citation moves into
  every one of the 44 sentences.
- **B — give the decorations their own class in §6.9.** Sanction them as
  decorations of provenance with their census declared (the P4-A proposal of
  `WIT-CONTRAST-001`: *"`°`/`†` enter §8.1/8.3 as decorations of provenance
  (not as evidence classes) with their declared census (21 sites/12 ids; †
  44+1)"*) and amend the family contract — a pinned file, byte-identical in
  the five repositories, so the amendment lands ×5 with a manifest repin.
  Cost: the alphabet question reopens family-wide.
- **C — namespace the external id inside the tag.** Write the companion
  declarations as `P[cw/x]` instead of a glyph: a namespace-qualified id of
  the cited module inside the tag, with the preamble that validates the
  optional argument extended to accept it. Cost: the preamble is edited in
  all five repositories, and an unknown namespace must error rather than
  print.

**Close condition.** A, B or C recorded in `docs/witness-decisions.md` —
WD-28 changes from *Held* to *Ruled*, with the date. If A or C, the 44+17
sites are edited in one wave with the before/after count. Until then §6.9
holds and the decorations stay.

---

## 2. The cross-citations carry version DOIs (D2)

**The text.** Four files of this repository carry the **version** DOI of 04
for the cross-citation `gonzalez26mersenne`:

| file | site |
|---|---|
| `src/bibliography.bib:27` | `doi = {10.5281/zenodo.21731878},` |
| `citation.csl.json:127` | `"DOI": "10.5281/zenodo.21731878",` |
| `CITATION.cff:132,135` | `doi: 10.5281/zenodo.21731878` + its `identifiers` value |
| `.zenodo.json:121,247` | the deposited reference string and the `identifier` |

03 carries the same DOI in the same four files; 05 carries the version DOI of
01 for its cross-citation — `05 citation.csl.json:3048`
`"DOI": "10.5281/zenodo.21712308",` with `"note": "Preprint, version 2.5.4"`.

The rest of the family already states the concept DOI and names the version
read in a note: `src/bibliography.bib` `gonzalez26cw` —
`note = {Concept DOI (all versions); cited in its version 1.0.4}`;`gonzalez25hp` — `doi = {10.5281/zenodo.17619486}` with
`note = {Concept DOI; this-version 10.5281/zenodo.19562532}`; and 04
`docs/usage.md:96` — ``fix(metadata): cite the Zenodo concept DOI
10.5281/zenodo.21681394``.

**Why it cannot be edited casually.** `docs/citations.md` §1:

> "`citation.csl.json` (a CSL JSON array of **179 records**) is the ONLY place
> where citation metadata is edited. … Editing any derived file by hand is a
> data-loss bug: the next build silently overwrites it."

So the change is one edit plus a rebuild (`src/bibliography.bib`,
`CITATION.cff`, `.zenodo.json` all follow), but the record is the frozen
identity layer of a released paper.

**Options.**

- **(i) Unify on the concept DOI** — the family rule as written: cite the
  concept / all-versions DOI and name the version read in a note. Cost: the
  DOI we print changes with every release of the *cited* repository, with no
  fetch on our side to tell us it moved, so every release of a sibling
  re-opens a citation we already verified.
- **(ii) Keep the version DOI in cross-citations** — the scholarly practice:
  cite the version actually read, which is what `gonzalez26mersenne` and 05's
  record do today. Cost: two conventions live in one bibliography (concept
  for `gonzalez26cw`/`gonzalez25hp`, version for `gonzalez26mersenne`/05→01),
  and the rule and the practice disagree.

**Correction (2026-11-29, research DOI-PIPELINE-001).** The framing of options (i)/(ii) above was **incorrect and partial** on three points; the ruling (concept/all-versions DOI) stands, but the reasoning around it changes:

1. **The sync is live and post-facto by design — not a limitation of our setup.** The repository is connected to Zenodo's GitHub integration (webhook `active` on `omega-pcf/01-hilbert-polya`). Zenodo documents: "new releases from the repository will be automatically ingested and archived" ([enable a repository](https://help.zenodo.org/docs/github/enable-repository/)), with the DOI minted only afterwards — "**Wait for the release to be processed. This could take some time**" ([archive a release](https://help.zenodo.org/docs/github/archive-software/github-upload/)). The integration documentation is explicit: "**It is impossible to reserve a DOI for a GitHub release or to get informed about the DOI before it is being minted upon the GitHub release**" ([Limitations](https://rue-a.github.io/github-zenodo-integration/documentation/)), and the official FAQ: "**It is not possible to pre-reserve DOIs before using GitHub integration with Zenodo**" ([support FAQ](https://support.zenodo.org/help/en-gb/24-github-integration/73-can-i-pre-reserved-a-doi-before-a-github-release)). So *no* release of the family carries its own version DOI at publication time, and the concept DOI never changes — what changes under option (i) is only **which version the concept resolves to**, which is why the `note = {Concept DOI; cited in its version …}` convention (already used for `gonzalez25hp`/`gonzalez26cw`) is the correct complement, not a stopgap.
2. **There *is* a documented path to a version DOI inside the release — the REST API `prereserve_doi` — but it costs the sync.** "Set [`prereserve_doi`] to `true`, to reserve a DOI … **The DOI is not registered with DataCite until you publish your deposition**" ([developers.zenodo.org](https://developers.zenodo.org/)): `POST /api/deposit/depositions` → `PUT` metadata/files → `POST …/actions/publish`. Reserve-then-embed is real (the deleted `docs/zenodo-github-actions-migration.md` §3.5 specified it; `kykrueger/zenodo-new-version` and `nemarOrg/nemar-cli#86` implement it). **However**: (a) the GitHub integration cannot target a pre-existing record — "**It is not possible to link a GitHub repository with an existing Zenodo record**" ([Limitations](https://rue-a.github.io/github-zenodo-integration/documentation/)) — so API and sync would mint **competing concept DOIs**; every API-based tooling README states the sync "**must stay disabled** when you use this tool" ([virtualcell/zenodo-maint](https://github.com/virtualcell/zenodo-maint)). Zenodo's own docs never state this exclusivity in one sentence — it is a functional consequence, not a quoted rule. (b) It breaks "one keystroke": the release must be issued *by* the pipeline, since "the downside is this has to be done *before* the release … we can't use the GitHub release web interface" ([nf-core/tools#365](https://github.com/nf-core/tools/issues/365)). (c) The family already attempted it: `.github/workflows/zenodo-upload.yml` (commits `798a819`→`c495aed`) was reverted on 2026-07-29 (`89a0bc6`) because it "**proved unreliable**". **Not recommended** as part of this ruling; it is a separate CI project with a non-seamless migration (disable sync → sandbox rehearsal → token secret → downtime risk), and it buys only a cosmetic DOI-in-badge, not citation stability.
3. **What the sync does *not* give us — the actual residual gap.** The Zenodo agent archives the auto-generated source zipball only; it **ignores release assets** (PDF, checksums) — "creating the release triggers archiving of the Source code files, but **not** the extra assets" ([zenodo/zenodo#1728](https://github.com/zenodo/zenodo/issues/1728); [#1235](https://github.com/zenodo/zenodo#1235)). So no version DOI will ever be *inside* the PDF under option (i) *or* (ii) while the sync runs — the PDF cites the concept DOI + the version note, which is precisely the family rule. The earlier bug report (`Record … has no file …`, all four repos, 2026-07-29) was a sync-side ingestion failure, not a metadata-convention problem.

**Net:** option (i) (concept DOI + version note) remains the ruling; option (ii)'s stated cost ("the DOI we print changes with every release of the cited repository") is **misworded** — the printed concept DOI is immutable; only the resolved version moves, and the note already pins the version read. The two conventions living in one bibliography (point (ii)'s real objection) is closed by making the concept-DOI-with-note the single rule across `citation.csl.json`. **Verdict: A + C (concept DOI / status quo), not B.**

**Close condition.** The ruling must be the principal author's: touching
`citation.csl.json` regenerates `src/bibliography.bib`, `CITATION.cff` and
`.zenodo.json`, and option (i) changes what every future release prints.

---

## 3. Four sites of the manuscript (D3–D6)

### D3 — two marks for one claim (`04-bridges:1582+1585`, `1921+1923`)

**The text.**

```latex
that of \cite{gonzalez25hp}.  \witness{P}%                 % :1582
\end{corollary}

\witness[F1PaperClosure.the\_line\_from\_exact\_closure, …]{P}   % :1585
```

```latex
the strip has real part $\tfrac12$.  \witness{P}%          % :1921
\end{theorem}
{\raggedright \leavevmode\witness[F1PaperTorus.the\_line\_from\_W4\_explicit,
F1PaperTorus.chi5WeilOrbit]{P}; (W4), \code{F1PaperTorus.W4Chi5}, open; …\par}   % :1923
```

The bare tag closes the sentence and the own-line block three lines later
carries the ids of the same corollary / same theorem: two marks for one
claim. `docs/witness-contract.md` §6.5 rule 1: *"**One claim, one tag.** No
two tags are ever adjacent — `\witness{P} \witness{N}` is a bug, not a
summary."* and §6.10 decides between the inline tag and the own-line block.

**Options.** (a) **merge, keeping the block** — delete the bare
`\witness{P}%`; the block already carries the ids and is §6.12's own-line
form. (b) **merge, keeping the tag** — fold the ids into the sentence-close
tag `\witness[ids]{P}` and delete the block, only if §6.10's four gates pass
for those two sentences. (c) **keep both** only if the two marks denote
different claims — measured: they do not (one corollary, one theorem).

**Close condition.** one tag per claim: the sites edited in one wave, and the
count of a bare `\witness{P}%` followed within three lines by a
`\witness[…]{P}` block taken to 0 (measured today: 2).

### D4 — the sentence cut at `05-categorical:798-799`

**The text.**

```latex
and proved in the injectivity of the scale (\witness[scale\_injective\_in\_conductor]{P}); (ii) the kernel
\end{proposition}
```

The proposition stops mid-clause, at "the kernel". `INV-WIT-001` lists the
site among the five with no exit: *"`sin-salida` (5): `03:3353`, `03:3755`,
`05:799`, `05:1223`, `appendix:104`."*

**Options.** (a) the author completes the clause — what the kernel does with
(ii) — and the sentence closes before `\end{proposition}`. (b) the fragment
is dropped and (ii) is left to the proof that follows, which already opens
"`(ii) is` …". No third option: a proposition may not end mid-clause, and
the prose of the completion is the author's.

**Close condition.** the three lines parse as prose and `05:799` leaves the
`sin-salida` list.

### D5 — the legacy star at `appendix:445`

**The text.**

```latex
cited inside a group of \witness{P}\ names they carry the mark $^{*}$.
```

The star is retired: §6.6 gate 2 is *"**Zero stars** at release"*, §5 says
*"a `P*` printed in a released text is a defect of that text (§6.6), not a
third class"*, and the body carries **0** `\LeanStar` invocations — the only
star printed anywhere in `src/chapters/*.tex` is this literal `$^{*}$`
(`main.tex:366` merely defines the macro).

**Options.** (a) delete the clause, keeping *"cited inside a group of
`\witness{P}` names"*; (b) restate the sentence as prose with no retired
symbol (*"the declarations of a group are cited together"*). Keeping it is
not an option under §5.

**Close condition.** no `$^{*}$` in the released text; the zero-stars gate
stays true without an exception.

### D6 — `05-categorical:433` names neither fact

**The text** as it now stands:

```latex
This last reading joins facts, one proved in Lean (\witness{P}) and one verified numerically (\witness{N}).
```

The earlier form — *"This last reading joins facts that are `\witness{P}`
and `\witness{N}`"* (quoted as E1 of `MARKS-AS-VERBS-001`, the mark as the
nominative predicate of "are") — has already been reformed. What is still
missing is the naming: two bare tags, no ids, and the reader cannot tell
which fact is which. §6.5 rule 3: *"**A bare tag needs a witness in its
sentence."*; rule 5 fixes where the name goes.

**Options.** (a) the author names the two facts — the Lean declaration and
the test — and both tags take their ids (`\witness[name]{P}`,
`\witness[\testref{…}]{N}`); (b) if the reading does not depend on *which*
two facts, the sentence is retired to the reading the paragraph already
states.

**Close condition.** both tags carry ids (rules 3 and 5) or the sentence is
gone; a search for `joins facts` returns no sentence with bare tags.

---

## 4. The scripts never delivered (D7–D8)

Both rows are quoted from `docs/numerical-port.md`, §*Still open with the
author*, which is the tracker `validate` reads.

### D7 — `retro65.py` never delivered; `retro66.py` does not run

**The text.**

> | `retro65.py` | `blocked:never-delivered; ask-the-author-or-declare-unavailable` |
> | `retro66.py` | `blocked:retro65-never-delivered` — `retro66.py:99-101` `exec`s `retro65.py`, which no delivery contains (not zip1, not zip2, not the repo, not the MANIFEST's unavailable list), so the script does not run as it stands |

Manuscript sites: `04-bridges:1490-1491` — *"…at $e^L=10^6$ the sieve
returns the $78\,508$ prime ideals and the prime side summed level by level
equals the direct sum, `\code{retro66.py}`"* — and the table row at
`appendix:263`. `BANNED-SYNTAX-002` measured the state: no `retro66.py` in
the tree, 0 tests mentioning `retro66` or `78.?508` → *"pending-port (script
+ afirmación)"* — the claim itself has no test either.

**Options.** (a) **the author delivers `retro65.py`** — then `retro66.py`
executes and the 78 508 figure can be ported to a test; (b) **`retro66.py`
is declared unavailable in the text** — the two sites are rewritten to name
the artefact that does exist (`CierrePorAltura.closure_support` is the sieve)
and the number is either restated as what the existing test asserts or
withdrawn.

**Close condition.** the `retro66.py` row of `docs/numerical-port.md` no
longer reads `blocked:*`, and either a test exists for the 78 508 figure or
the figure is not asserted.

### D8 — `comun_pruebas.py` orphaned; `unfold_by_conductor.txt` never delivered

**The text.**

> | `comun_pruebas.py` | `orphan-no-cited` — 0 citations in the manuscript, no artefact of its own, no reader; the author's cite-or-drop call stays open |
> | `unfold_by_conductor.txt` | `blocked:not delivered by the author` — cited at `04-bridges:107`, in neither zip; the one `pending(D7)` marker still open |

Manuscript site for the second: `04-bridges:106-107` — *"…and the value
closest to $1$ is $1.008$, at $q=5$ only (`\witness{N}`,
`\texttt{unfold_by_conductor.txt}`). The conductor, derived in `% pending(D7)`"*.
`SCRIPTS-RECON-003` places `comun_pruebas.py` among the three true orphans:
*"huérfanos de verdad (3): `ceros_chi5_500.py`, `comun_pruebas.py`,
`cuintica.py` — los tres vienen de zip2"*.

**Options.** (a) **cite or drop** — the author points to the place
`comun_pruebas.py` serves and the citation is added there, or the file is
declared unavailable and disappears from the zip description (measured today:
0 citations, so "cite" needs him to say where); (b) **deliver or reword**
`unfold_by_conductor.txt` — the file arrives and the `pending(D7)` marker
goes, or the site is rewritten to the test that computes the `1.008`.

**Close condition.** 0 `pending(D7)` markers in `src/chapters/*.tex` (today:
1), and every row of `docs/numerical-port.md` §*Still open with the author*
either closed or explicitly declared unavailable.

---

## 5. The Lean build (D9–D10)

### D9 — the 9 unused hypotheses

**The text** (`RELEASE-READINESS-001`, blocker 3, verbatim):

> "**9 unused-hypothesis** | **autor** | en el build vivo de 02: **9 avisos
> `linter.unusedDecidableInType`** + 1 `unusedSectionVars` (`02 F1…lean:85320`);
> sin errores"

**Options.** (a) **discharge them** — each unused hypothesis is removed or
used in the declaration it belongs to, and the build carries no warning of
that lint; (b) **accept them as declared** — the statement guard of the build
records that `linter.unusedDecidableInType` is tolerated in this file with
the count pinned at 9, so a tenth one fails the gate.

**Close condition.** either the count is 0, or the tolerance with its pinned
count is written into the build standard. The guard's strictness is the
author's decision, because it decides what the gate rejects.

### D10 — the corpus rename needs a plan

**The text.** `docs/witness-decisions.md` WD-23, verbatim in part:

> "**Open work item:** measured 2026-11-25 over `src/chapters/*.tex` — the
> `\tier[…]` id parts that are neither a `\testref`, a snake_case id nor a
> namespace-qualified declaration (the Lean declaration names, protected by
> the statement guard that every Lean id cited must exist in the Lean file,
> …) are work items and are rewritten to snake_case ids."

and `DOCS-CONSOLIDATION-001` row C7: *"**snake_case vs camelCase** |
`standard:58` (snake_case) vs `contract:423` (`F1PaperTorus.chi5WeilOrbit`) vs
`02/witness-inventory.md:47-104` (lista camelCase como defecto) …"* — the
canonical rule and the contract's own example disagree.

**The measured scope.** 353 + 6 ids of Lean declarations in Spanish/camelCase
and 43 namespaces (the corpus-name audit). Recounted for this page over the
ids *cited* in the manuscript: 42 distinct namespaces — `AlcanceZeta`,
`DosCarasFibonacci`, `TodoEnLean`, `IndiceComoDegeneracion`, `F1PaperTorus`,
… — and 268 non-snake leaves among 1015 distinct cited ids: same order,
different scope (cited ids vs corpus declarations).

**Options.** (a) **rename the corpus** — every Spanish/camelCase declaration
and namespace becomes snake_case English. Mechanical, but it breaks every
external reference to those names: the ids are printed in this manuscript,
quoted in sibling repositories' documents and in the deposited code, so the
statement guard must run before and after and no cited id may be left
dangling. (b) **accept them as names of the corpus** — the naming rule applies
to new ids only, the guard keeps the existing contract (every cited id must
exist in the Lean file), and WD-23 closes as *accepted*, with the convention
amended in `docs/witness-standard.md` (a family file: ×5 plus manifest
repin).

**Close condition.** one of the two recorded in `docs/witness-decisions.md`
(WD-23 changes state); if (a), the rename runs as its own wave with
before/after counts, in the layering order of `WIT-SPEC-002` (mechanical
renames, then the semantic pass).

---

## 6. The witness wording — applied as diffs, and what is reserved (D11)

The revision of the shared contract was applied in `33cb523`
(*articulate the manuscript-first stance*, 13:25) and then carried forward by
`2a6141c` (*carry the applied witness-semantics revision*, 17:53). What
follows is the wording that now stands — and, for the three items added in
`33cb523`, the fact that `2a6141c` **removed** them the same day. The full
diffs are `git show 33cb523 -- docs/witness-contract.md` and
`git show 2a6141c -- docs/witness-contract.md`.

### D11.1 — the external declaration form (applied; §6.5, stands)

```diff
-inside a \witness{} block, and an external name (a theorem of a sibling
-repository) is never printed at all: the claim keeps its citation,
-`in~\cite{key}`.
+inside a \witness{} block; an external name (a declaration of a sibling
+repository) is printed in the same tag and set beside the citation of the work
+that carries it — `\witness[name]{P}~in~\cite{key}`, printing `P[name] in [12]`,
+or the citation preceding the mark in the same clause when the sentence
+quotes the theorem it names — the citation identifies the module, not an
+unwritten convention.
```

### D11.2 — §5, the manuscript-first paragraph (applied in `33cb523`, **withdrawn** in `2a6141c`)

```diff
-**The witness serves the manuscript's own claim.** The statement a mark
-attaches to is a mathematical statement whose origin is the manuscript
-itself: the manuscript as a whole makes claims, and each claim is one
-claim. The machine-verified proof behind a mark stands as a *witness* —
-it tries to replicate exactly what is in the paper and, in replicating
-it, sustains that claim. The direction does not reverse: the proof is in
-the manuscript, not the manuscript in the proof. A mark therefore never
-originates a statement and never upgrades one; it points at the evidence
-that sustains a claim the text already made, and where the two disagree
-§6.0 reads the text first.
```

The current §5 carries no such paragraph; the stance now lives in §6.0
(*"The manuscript is king. … A mark is a pointer to evidence, never a
verdict"* plus the added *"The pointer is exact: a mark names a pair
(artefact, check) by an id that resolves in the repository at the stated
revision"*).

### D11.3 — §6.2, *never a verb* / *"proven in Lean" banned* (applied in `33cb523`, **withdrawn** in `2a6141c`)

```diff
-- **A mark is never a verb, and never a synonym of *proven*.** The tags
-  are not conjugated — a sentence never turns `N` or `P` into a verb —
-  and they are not read as interchangeable with *proved*. The phrase
-  "proven in Lean" is banned: it makes the verification the source of a
-  statement whose origin is the manuscript (§5), mixing cause and
-  effect. Where such a use appears, it is replaced by literal prose
-  that states the position: a witness of a claim the paper already
-  makes.
```

The current §6.2 carries instead: *"The word *proved* is predicated of the
sentence; a mark is predicated of the pair. Naming a class *proved* would
move the certificate across the reading that the paper declares and the
machine does not check, and would leave `P` and `P*` indistinguishable."*

### D11.4 — §6.5 writing rule 9, the filename (applied in `33cb523`, **withdrawn** in `2a6141c`)

```diff
-9. **A script filename is provenance, not witness.** A tag with an id
-   never carries a filename: the id routes the reader to the test, and
-   the deposit is the repository's own snapshot, where a search finds
-   that id. An appendix route stays only where the table lists the
-   deposit.
```

The writing rules now stop at rule 8.

**The author's word on D11.2–D11.4.** Three wordings were applied and then
withdrawn within the same day, and `2a6141c`'s message does not mention the
withdrawal. Either the fold into §6.0/§6.2 is accepted as the final state
(the three rows close as *withdrawn, accepted*), or the three are restored in
a follow-up commit. The prose of all three is the author's.

### D11.5 — the reserved items (unchanged; not decided here)

1. **The glossary heading *Evidence tags*.** §6.5 rule 6 reads *"**The
   gloss** (the *Evidence tags* paragraph, before the first mark of the body)
   defines the classes and nothing else"* — measured for this page: 02's body
   has no such paragraph (`Evidence` returns nothing in `main.tex` or
   `src/chapters/*.tex`); its first-use explanations are the two per-site
   glosses quoted in §1. Either 02 adopts the family paragraph (its wording is
   the author's) or rule 6 is amended to describe what 02 actually prints.
2. **Admission of a future class.** §6.9: *"Until a gate is passed, the
   alphabet does not grow."* A symbol for a third kind of artefact (another
   prover's certificate, a replayed computation log) needs a gate first.
3. **`\witness{P}` with no id.** Admitted by §6.5 rule 5 and routed by
   §6.10's four gates; D3 and D6 above are the two sites where the question is
   concrete today. The id remains the whole of the mark's traceability.
4. **The Background sentence.** 02's `§sec:background` carries no sentence of
   the kind reserved in `HANDOFF-001` D11.3 (measured: no `formal proof in
   Lean` / `formal derivation in Lean` in `src/chapters/*.tex`); that row
   belongs to 05 and lands post-merge (§8).

---

## 7. Deliberately out of scope of this page

- **The Spanish translation by blocks (~19k).** Not located as an artefact in
  any repository or in `scratch/` (`RELEASE-READINESS-001` laguna L1: only the
  order-of-magnitude proxy of Spanish characters in the Lean files). It has no
  owner and no artifact, so it is not a decision on this page.
- **The 84 flexible-tactic notices.** `grep -c 'which was modified by the
  flexible tactic' scratch/rr02_validate.log` = **84** — declared debt of the
  Lean build, handled by a style pass, not an author decision.
- **The 228 `style.longLine` notices.** A lint already neutralised by
  `set_option linter.style.longLine false` (carried in the validate logs) —
  world-class style pass, no decision.
- **Push and release mechanics.** The operator's (`RELEASE-READINESS-001`
  §(c), tags gated on the author's GO).
- **`chore(build)` refreshes.** The tracked `build/document-v*.pdf` files are
  regenerated by convention; a refresh is not a report and not a decision.

---

## 8. The scope of 05 (post-merge)

`05-kk-golden-throat` is in the provenance merge. Three of its rows are
**not** decided here and land after it:

1. the **L/R gloss** (`05 main:264-266`: *"`\tier{L}` cited; `\tier{R}` a
   reading: a comparison of form, not an identification and not a contrast"*)
   — read-only diagnosis in `MARKS-AS-VERBS-001` §(f);
2. **05's `\Lean{}` uses** (161 lines / 195 occurrences measured family-wide;
   02 has none) — the form `2a6141c` retired in the contract;
3. **WD-23**, the naming-standard work item with its statement guard — the
   same question D10 poses for 02, measured over `src/chapters/*.tex`.

---

## 9. The reports this page deconvolutes

One synthesis, no copies: each source below contributed its facts to the row
that uses it, and nothing else was carried over.

| source (`scratch/wit_std/`) | absorbed into |
|---|---|
| `MARKS-AS-VERBS-001` | D6 (example E1, the predicate defect), the dagger diagnosis behind D1 (`plan β`) |
| `BANNED-SYNTAX-001` | the verdict classes (`fix:macro` / `legit` / `judgment`) that mark the sites of §3 |
| `BANNED-SYNTAX-002` | D1's 1:1 render coverage (44 `]†`, 17 `]◦`, 54 `†`), D7/D8's pending-port list |
| `NUMTAG-001` | the class definitions of the old `.py` references behind D7/D8 |
| `RELEASE-READINESS-001` | §0's gates, D1's blocker row, D7's queue, D9, §7's exclusions |
| `SCRIPTS-RECON-003` | D7 and D8 (retro65/retro66/comun_pruebas/unfold rows, the three true orphans) |
| `INV-COVERAGE-002` | the family mark census and the `git log -S` origin of the daggers (D1) |
| `THREAD-AUDIT` | the operator's α/β instruction history quoted in D1 |
| `DOCS-CONSOLIDATION-001` | the naming-canon conflict (C6/C7 → D10) and the pinned-file map |
| `WIT-SPEC-002_clean` | the settled/open split this page follows, the decoration censuses |
| `OWNLINE-PROBE-REPORT` | the own-line format measurements behind D3's options |
| `W-MACRO-RESEARCH` | the internal-id vs citation-key rule behind D1 option C and D2 |
| `INV-WIT-001` | the per-site inventory (D4's `sin-salida` list, the `\LeanCW`/`\LeanTally` census) |

from this repository's `docs/reports/`: `CIT-003` (the citation audit → D2),
`F8-001`/`FTI-001`/`MRG-001` (the open rows of the witness waves → §6),
`PROBE-001`, `SCRIPTS-RECON-003`, `INV-WIT-001`, `WIT-SPEC-002`,
`WIT-001`, and `README.md` (the index this page is entered in). Four of the
scratch reports have a twin in `docs/reports/`; each pair was read once.

---

## 10. Gates and provenance notes

- `pnpm run validate` run for this page: exit 0 (the report touches only
  `docs/reports/`; the gate re-checks the manifest, the counts and the
  generated inventory). Recorded in the commit that carries this file.
- Recounted for this page and equal to the reports: `\LeanCW` = 44,
  `\LeanTally` = 17, one `pending(D7)` marker, `$^{*}$` = 1 site, contracts
  byte-identical ×5 (`e7470a57c45da434694d04d857e6ea2f`).
- **Not re-derived here:** the *"3/12 groups carry a citation"* figure of D1
  and the *"353 + 6 ids / 43 namespaces"* scope of D10 are the operator's
  coverage passes; the independent recounts of §1 and §10 bound them (42
  namespaces and 268 non-snake leaves among the *cited* ids) but use a
  different scope. Both figures are labelled as they stand in the rows.

---

## Related documents

- `docs/witness-contract.md` §5, §6.2, §6.5, §6.9, §6.10 — the rules every row above defers to.
- `docs/witness-decisions.md` — where D1, D10 and the §6 rows close (WD-28, WD-23).
- `docs/numerical-port.md` §*Still open with the author* — the tracker D7 and D8 act on.
- `docs/reports/README.md` — the index of this repository's reports.
