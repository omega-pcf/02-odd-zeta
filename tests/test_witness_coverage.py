"""Census of the ids the manuscript puts inside a ``\\witness[...]`` bracket.

``docs/witness-contract.md`` gives the two classes one meaning each: ``P``
names a declaration of the project's Lean module, checked by that module's
kernel, and ``N`` names a test of this suite.  ``test_witness_census.py``
pins the ``\\testref`` half of that contract -- the cited set, its
resolvability and the citation-key rule.  This module closes the other half:

* every id inside any tag bracket resolves -- to a test of this suite when it
  is written ``\\testref{...}``, to a declaration of
  ``lean/F1_pentagonal_descent_UNIFIED.lean`` when it is written bare
  (``namespace.leaf`` or a bare leaf the file declares);
* an ``N`` mark names its test: a bare ``\\witness{N}`` is not a mark, because
  it points at no evidence and cannot be checked.  A ``P`` mark keeps the
  licence of the bare form, since the contract reads it as "proved in Lean"
  and the text says which result it is about in prose.

The protocol statements of ``01-introduction.tex`` -- the two sentences that
*define* what the two marks mean, and their restatement in
``sec:protocol`` -- are not claims: they print the macro to explain it, and
they are the one documented exemption of the bare-``N`` rule.

The Lean side is read from the source, never from a list: a declaration that
leaves the file fails here without an edit to the test, and the comment
stripper keeps a name quoted in a docstring from counting as a declaration.
"""

from __future__ import annotations

import re
from functools import lru_cache
from pathlib import Path

import pytest

from oddzeta.harness import REPO_ROOT, TEX_SOURCES

from test_witness_census import (
    _read_group,
    _read_optional,
    node_ids,
    split_on_top_level_commas,
)

LEAN_SOURCE = REPO_ROOT / "lean" / "F1_pentagonal_descent_UNIFIED.lean"

# The two sentences of 01-introduction that define the protocol, and their
# restatement: they print the mark to explain it, so they carry no evidence.
PROTOCOL_SITES = {
    ("01-introduction.tex", 104),
    ("01-introduction.tex", 255),
}

_TAG = re.compile(r"\\witness\s*(?=[\[{])")
_TESTREF_ARG = re.compile(r"^\\testref\{(.*)\}$", re.DOTALL)
_DECL = re.compile(
    r"^[ \t]*(?:@\S+[ \t]+)*"
    r"(?:private[ \t]+|protected[ \t]+|noncomputable[ \t]+|noncommutative[ \t]+|partial[ \t]+)*"
    r"(?:theorem|lemma|def|abbrev|structure|inductive|instance|class|opaque)[ \t]+([^\s:(\[{]+)",
    re.MULTILINE,
)
_NAMESPACE = re.compile(r"^\s*(?:namespace|end)\s+([\w.'₀-₉]+)", re.MULTILINE)


def strip_lean_comments(source: str) -> str:
    """Drop ``--`` line comments and nested ``/- ... -/`` blocks."""
    out: list[str] = []
    depth = 0
    index = 0
    length = len(source)
    while index < length:
        if depth == 0:
            if source.startswith("--", index):
                newline = source.find("\n", index)
                index = length if newline < 0 else newline
                continue
            if source.startswith("/-", index):
                depth = 1
                index += 2
                continue
            out.append(source[index])
            index += 1
        else:
            if source.startswith("/-", index):
                depth += 1
                index += 2
            elif source.startswith("-/", index):
                depth -= 1
                index += 2
            else:
                index += 1
    return "".join(out)


@lru_cache(maxsize=1)
def lean_declarations() -> frozenset[str]:
    """Every declaration name the unified Lean file introduces."""
    code = strip_lean_comments(LEAN_SOURCE.read_text(encoding="utf-8"))
    return frozenset(match.group(1) for match in _DECL.finditer(code))


@lru_cache(maxsize=1)
def lean_namespaces() -> frozenset[str]:
    """The namespaces (and the closed ones) the file names."""
    code = strip_lean_comments(LEAN_SOURCE.read_text(encoding="utf-8"))
    return frozenset(match.group(1) for match in _NAMESPACE.finditer(code))


@lru_cache(maxsize=1)
def suite_ids() -> frozenset[str]:
    """The tail of every collected node id of this suite."""
    return frozenset(node.split("::", 1)[1].split("[", 1)[0] for node in node_ids())


def mark_sites() -> list[tuple[str, int, str | None, str]]:
    """``(file, line, bracket, class)`` for every ``\\witness`` of the manuscript.

    The bracket is ``None`` for a bare mark.  A site commented out with a ``%``
    before it on its line is not part of the manuscript and is not read here;
    the macro's own definition in ``main.tex`` never matches, since no ``[`` or
    ``{`` follows the name there.
    """
    sites: list[tuple[str, int, str | None, str]] = []
    for source in TEX_SOURCES:
        text = source.read_text(encoding="utf-8")
        for match in _TAG.finditer(text):
            line_start = text.rfind("\n", 0, match.start()) + 1
            if "%" in text[line_start : match.start()]:
                continue
            line = text.count("\n", 0, match.start()) + 1
            index = match.end()
            bracket: str | None = None
            if text[index] == "[":
                optional = _read_optional(text, index)
                if optional is None:
                    continue
                bracket, index = optional
                while index < len(text) and text[index].isspace():
                    index += 1
            group = _read_group(text, index)
            if group is None:
                continue
            sites.append((source.name, line, bracket, group[0].strip()))
    return sites


def id_parts(bracket: str | None) -> list[tuple[str, str]]:
    """``(kind, id)`` for each id of a bracket: ``test`` or ``decl``.

    A ``\\testref{a, b}`` argument is split into its ids -- the macro carries
    one per line break, and the census reads them apart -- so a packed
    citation is measured as the citations it names.
    """
    parts: list[tuple[str, str]] = []
    if not bracket:
        return parts
    for raw in split_on_top_level_commas(bracket):
        candidate = raw.strip()
        if not candidate:
            continue
        wrapped = _TESTREF_ARG.match(candidate)
        if wrapped:
            for inner in wrapped.group(1).split(","):
                ident = inner.strip().replace(r"\_", "_")
                if ident:
                    parts.append(("test", ident))
        else:
            parts.append(("decl", candidate.replace(r"\_", "_")))
    return parts


def resolves(kind: str, ident: str) -> bool:
    """Does the id name a test of the suite (``test``) or a Lean declaration?"""
    if kind == "test":
        return ident in suite_ids()
    if ident in lean_declarations():
        return True
    if "." in ident:
        # a qualified id is also resolved when its root namespace is declared:
        # the leaf may be inherited from an open namespace of the same file.
        return ident.split(".", 1)[0] in lean_namespaces()
    return False


@pytest.mark.witness
def test_every_tag_id_resolves() -> None:
    """Every id in a tag bracket names a test of the suite or a Lean declaration."""
    offenders: list[str] = []
    measured = 0
    for name, line, bracket, _class in mark_sites():
        for kind, ident in id_parts(bracket):
            measured += 1
            if not resolves(kind, ident):
                offenders.append(f"{name}:{line} {kind} id {ident!r} resolves to nothing")
    assert measured > 1000, f"the extractor found {measured} ids: the bracket parser broke"
    assert not offenders, (
        "a witness id names neither a test of this suite nor a declaration of "
        f"{LEAN_SOURCE.name}: an external statement is prose with its \\cite, and "
        "its name never enters the bracket: " + "; ".join(offenders)
    )


@pytest.mark.witness
def test_every_n_mark_names_its_test() -> None:
    """No bare ``N``: a mark of class N carries the ``\\testref`` of its test."""
    offenders = [
        f"{name}:{line}"
        for name, line, bracket, klass in mark_sites()
        if klass == "N"
        and (name, line) not in PROTOCOL_SITES
        and (bracket is None or "\\testref" not in bracket)
    ]
    assert not offenders, (
        "a bare \\witness{N} points at no evidence: cite the test with "
        "\\testref{...}, or drop the mark if no test checks the claim: "
        + ", ".join(offenders)
    )


@pytest.mark.witness
def test_the_coverage_rule_catches_a_synthetic_bracket() -> None:
    """The rule is not vacuous: ids that resolve nothing fail the same check.

    The names are the ones the manuscript used to carry for the companion
    paper's declarations, and the two that the camelCase sweep renamed.
    """
    assert not resolves("decl", "fibre_reflection_order_two")
    assert not resolves("decl", "PaperMobius.fibre_monodromy")
    assert not resolves("decl", "faceLine_apex")
    assert not resolves("test", "test_no_such_test_of_the_suite")
    # the forms the manuscript does carry resolve
    assert resolves("decl", "F1PaperCorrected.same_def_1")
    assert resolves("decl", "face_apex")
    assert resolves("test", "test_zeta_two_pi_squared_over_six")
    assert id_parts(r"\testref{test\_a, test\_b}") == [("test", "test_a"), ("test", "test_b")]