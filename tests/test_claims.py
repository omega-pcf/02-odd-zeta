"""Contract test for ``omega-pcf/claims@1`` (SPEC-002 §7, sibling side).

Four claims, one test each:

  * **schema validity** — the committed ``claims.json`` validates against the
    family schema (vendored at ``tests/fixtures/claims_v1.schema.json``,
    byte-identical to the contract home: 11-ledger's
    ``docs/specs/20261221_claims_v1.schema.json``) through ajv, the validator
    this repository already vendors for ``citation.csl.json``; a mutated
    document must FAIL, so the gate cannot pass vacuously;
  * **id stability** — two in-memory builds yield the same id list; every id
    is unique and carries the ``<repository>:`` registry prefix (the ledger's
    artifact id stays ``W<n>:<etiqueta>``, SPEC-002 §3);
  * **counts** — ``counts`` equals a fresh, independent recount of the
    manuscript sources: a second implementation of SPEC-001 §2's counting
    rules that reads the very files ``header.inputs`` declares as its inputs;
  * **determinism** — two runs serialize byte-identical and reproduce the
    committed bytes (``pnpm run generate:claims`` currency).

No network, no writes: ``build()`` runs in memory; the ajv subprocess only
reads the schema and the instance it is handed.
"""
from __future__ import annotations

import importlib.util
import json
import os
import re
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
CLAIMS_PY = REPO_ROOT / "scripts" / "generate" / "claims.py"
SCHEMA = Path(__file__).resolve().parent / "fixtures" / "claims_v1.schema.json"
CLAIMS_JSON = REPO_ROOT / "claims.json"

# ajv over `node -e` — the same offline validator path csl-validate.ts uses.
AJV = """
const fs = require('fs');
const Ajv = require('ajv');
const schema = JSON.parse(fs.readFileSync(process.argv[1], 'utf8'));
const instance = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const validate = new Ajv({ allErrors: true }).compile(schema);
if (!validate(instance)) {
  console.error(JSON.stringify(validate.errors, null, 2));
  process.exit(1);
}
console.log('valid');
"""


def _claims_module():
    """Import ``scripts/generate/claims.py`` by path (it is not a package)."""
    spec = importlib.util.spec_from_file_location("sibling_claims", CLAIMS_PY)
    assert spec is not None and spec.loader is not None, CLAIMS_PY
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


CLAIMS = _claims_module()


def _committed() -> dict:
    return json.loads(CLAIMS_JSON.read_text(encoding="utf-8"))


def _ajv(instance_path: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["node", "-e", AJV, str(SCHEMA), str(instance_path)],
        cwd=REPO_ROOT, capture_output=True, text=True,
        stdin=subprocess.DEVNULL, timeout=120)


def test_the_committed_claims_validate_against_the_v1_schema(tmp_path: Path) -> None:
    """The artifact the ledger pins must satisfy the family contract, and a
    document that breaks it must be rejected (anti-vacuity)."""
    result = _ajv(CLAIMS_JSON)
    assert result.returncode == 0, result.stdout + result.stderr
    assert "valid" in result.stdout

    broken = dict(_committed(), invented_field="not in the contract")
    path = tmp_path / "claims.json"
    path.write_text(json.dumps(broken), encoding="utf-8")
    rejected = _ajv(path)
    assert rejected.returncode != 0, rejected.stdout
    assert "invented_field" in (rejected.stdout + rejected.stderr)


def test_ids_are_stable_across_double_runs() -> None:
    """Two builds return the same ids in the same order; each id is unique
    and is the registry id ``<repository>:<etiqueta>``."""
    first = [node["id"] for node in CLAIMS.build()["nodes"]]
    second = [node["id"] for node in CLAIMS.build()["nodes"]]
    assert first == second, "ids moved between runs"
    assert len(first) == len(set(first)), "duplicated registry id"
    repository = CLAIMS.repository_name()
    for node in CLAIMS.build()["nodes"]:
        assert node["id"] == "%s:%s" % (repository, node["etiqueta"]), node["id"]


# ------------------------------------------------- the independent recount
TOKEN = re.compile(r"\\(begin|end|input|label)\{([^{}]*)\}")
COMMENT = re.compile(r"(?<!\\)%[^\n]*")
STMT = frozenset({"definition", "lemma", "proposition", "theorem", "corollary",
                  "conjecture", "imported", "assumption", "definicion", "lema",
                  "proposicion", "teorema", "corolario", "conjetura",
                  "importado", "supuesto"})
EQ = frozenset({"equation", "align", "gather", "eqnarray", "multline"})

# SPEC-001 §8's table, restated here so the test never imports the
# generator's own constants to judge the generator.
MARK_MAP = {"P": "lean", "P*": "lean", "N": "numerico", "Nc": "numerico",
            "T": "literatura", "C": "abierto", "O": "abierto"}
TIER = {"tierP": "P", "tierPnew": "P*", "tierC": "C", "tierN": "N",
        "tierNc": "Nc", "tierO": "O", "tierT": "T"}
MARK_PATTERNS = (
    (re.compile(r"\\(tierPnew|tierNc|tierP|tierC|tierN|tierO|tierT)(?![a-zA-Z])"),
     lambda m: TIER[m.group(1)]),
    (re.compile(r"\\tier\{([^{}]*)\}"), lambda m: m.group(1).strip()),
    (re.compile(r"\\witness(?:\[[^\]]*\])?\{([^{}]*)\}"), lambda m: m.group(1).strip()),
)


_LINE_CACHE: dict = {}


def _read(rel: str) -> list:
    """Comment-stripped lines of one declared input (read once)."""
    if rel not in _LINE_CACHE:
        text = COMMENT.sub("", (REPO_ROOT / rel).read_text(encoding="utf-8"))
        _LINE_CACHE[rel] = text.split("\n")
    return _LINE_CACHE[rel]


def _recount(claims: dict) -> dict:
    """Every number of ``counts``, recomputed from the sources by this file.

    A second implementation of SPEC-001 §2's rules: an env stack over the
    ``\\begin``/``\\end``/``\\label`` tokens of each declared input (following
    ``\\input`` from ``root``, skipping ``build/``), counting statement
    ENVS that carry a label and equation LABELS outside any statement; the
    state of each node is re-derived from its own source lines, never read
    back from ``claims.json``.
    """
    declared = set(claims["header"]["inputs"])
    stack, nodes, sin_etiqueta = [], [], 0

    def resolve(cur: str, target: str) -> str | None:
        parts = [p for p in target.replace("\\", "/").split("/") if p not in ("", ".")]
        if not parts or parts[0] == "build":
            return None
        base = Path(*parts)
        names = [str(base) if base.suffix == ".tex" else str(base) + ".tex", str(base)]
        curdir = Path(cur).parent
        names += [str(curdir / n) for n in list(names)]
        for name in names:
            norm = os.path.normpath(name).replace(os.sep, "/")
            if norm in declared and (REPO_ROOT / norm).is_file():
                return norm
        return None

    def close(frame: dict) -> None:
        nonlocal sin_etiqueta
        env, labels = frame["env"], frame["labels"]
        loc = (frame["archivo"], frame["start"], frame["end"])
        if env in STMT:
            if labels:
                nodes.append(("stmt", env, labels[0][0], loc))
            else:
                sin_etiqueta += 1
        elif env in EQ:
            owner = next((f for f in reversed(stack) if f["env"] in STMT), None)
            if owner is not None:
                owner["labels"].extend(labels)     # belongs to the statement
            else:
                nodes.extend(("eq", env, label[0], loc) for label in labels)

    def walk(rel: str) -> None:
        for line_no, line in enumerate(_read(rel), 1):
            for match in TOKEN.finditer(line):
                kind, name = match.group(1), match.group(2)
                if kind == "input":
                    target = resolve(rel, name)
                    if target:
                        walk(target)
                elif kind == "label":
                    if stack:
                        stack[-1]["labels"].append((name, rel, line_no))
                elif kind == "begin":
                    stack.append({"env": name.lower(), "labels": [], "archivo": rel,
                                  "start": line_no, "end": line_no})
                else:
                    index = None
                    for pos in range(len(stack) - 1, -1, -1):
                        if stack[pos]["env"] == name.lower():
                            index = pos
                            break
                    if index is None:
                        continue
                    while len(stack) > index:
                        frame = stack.pop()
                        if frame["env"] == name.lower():
                            frame["end"] = line_no
                            close(frame)

    walk(claims["root"])
    assert not stack, "unclosed environment in the recount"

    equations = sum(1 for kind, *_ in nodes if kind == "eq")
    statements = len(nodes) - equations
    imported = sum(1 for kind, env, *_ in nodes
                   if kind == "stmt" and env in ("imported", "importado"))
    per_state = {state: 0 for state in ("abierto", "lean", "literatura",
                                        "numerico", "sin_declarar")}
    for _, _, _, (archivo, start, end) in nodes:
        traducido = "sin_declarar"
        for line in _read(archivo)[start - 1:end]:
            marks = []
            for pattern, pick in MARK_PATTERNS:
                marks += [(m.start(), pick(m)) for m in pattern.finditer(line)]
            if marks:
                marks.sort()
                traducido = MARK_MAP.get(marks[0][1], marks[0][1])
                break
        per_state[traducido] += 1
    return {"equations": equations,
            "imported": imported,
            "nodes": len(nodes),
            "own": statements - imported,
            "per_state": per_state,
            "sin_declarar": per_state["sin_declarar"],
            "sin_etiqueta": sin_etiqueta,
            "statements": statements}


def test_counts_equal_a_fresh_recount_of_the_sources() -> None:
    """``counts`` is computed, never typed: every figure equals this file's
    independent recount of the manuscript the header declares as its inputs."""
    claims = _committed()
    assert claims["counts"] == _recount(claims), "counts != recount of the sources"
    assert claims["counts"]["nodes"] == len(claims["nodes"])
    assert claims["counts"]["sin_etiqueta"] == len(claims["sin_etiqueta"])


def test_two_runs_are_byte_identical_and_the_commit_is_current() -> None:
    """Determinism: two runs serialize identically and the committed bytes
    are what ``pnpm run generate:claims`` just produced (currency)."""
    first = CLAIMS.payload(CLAIMS.build())
    second = CLAIMS.payload(CLAIMS.build())
    assert first == second, "two runs differ"
    assert first == CLAIMS_JSON.read_text(encoding="utf-8"), \
        "claims.json is stale (run pnpm run generate:claims)"
