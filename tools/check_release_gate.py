#!/usr/bin/env python3
"""Fail-closed prepublication checklist: evidence integrity, not visual judgment."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sys

DOMAINS = ("gameplay", "character_art", "animation", "environment", "ui", "vfx",
           "audio", "narrative_levels", "engineering", "store_release")
PHASES = tuple(f"P{i}" for i in range(6))
KINDS = {
    "P0": {"scope", "benchmark"},
    "P1": {"design", "acceptance_contract"},
    "P2": {"editable_source", "asset_manifest"},
    "P3": {"actual_runtime", "runtime_capture"},
    "P4": {"independent_actual", "independent_quality"},
    "P5": {"coverage_audit", "remote_restore"},
}
SHA256 = re.compile(r"[0-9a-f]{64}\Z")
COMMIT = re.compile(r"[0-9a-f]{40}\Z")
ID = re.compile(r"[a-z0-9][a-z0-9_.:/-]{0,127}\Z")
EMPTY = {"", "todo", "tbd", "pending", "unknown", "n/a", "待测", "待定", "未完成"}

def nonempty(x):
    return isinstance(x, str) and x.strip().casefold() not in EMPTY

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def no_duplicate(pairs):
    d = {}
    for k, v in pairs:
        if k in d:
            raise ValueError(f"duplicate JSON key: {k}")
        d[k] = v
    return d

def validate(data, root, package, expected_platform):
    errors = []
    def need(condition, loc, message):
        if not condition:
            errors.append(f"{loc}: {message}")
        return condition
    if not isinstance(data, dict):
        return ["manifest: expected JSON object"]
    need(type(data.get("schema_version")) is int and data["schema_version"] == 1, "manifest", "schema_version must be 1")
    for k in ("project", "version", "producer", "channel"):
        need(nonempty(data.get(k)), k, "required, not placeholder")
    for k in ("source_commit", "playbook_commit"):
        need(isinstance(data.get(k), str) and bool(COMMIT.fullmatch(data[k])),
             k, "require full 40-character commit SHA")
    candidate = data.get("candidate_sha256")
    need(isinstance(candidate, str) and bool(SHA256.fullmatch(candidate)),
         "candidate_sha256", "require SHA-256")
    try:
        need(package.is_file() and digest(package) == candidate,
             "package", "actual package does not match frozen candidate SHA-256")
    except OSError as exc:
        errors.append(f"package: {exc}")
    root = root.resolve()
    files = {}
    def checked_file(rel, expected, loc):
        if not need(nonempty(rel) and not PurePosixPath(rel).is_absolute()
                    and "\\" not in rel and ".." not in PurePosixPath(rel).parts,
                    loc, "require safe relative evidence file path"):
            return None
        if not need(isinstance(expected, str) and bool(SHA256.fullmatch(expected)),
                    loc, "evidence SHA-256 required"):
            return None
        try:
            p = (root / rel).resolve()
            if not need(p.is_relative_to(root) and p.is_file(), loc, "missing evidence or outside root"):
                return None
            if not need(p.stat().st_size > 0, loc, "empty evidence"):
                return None
            if p not in files:
                files[p] = digest(p)
            if need(files[p] == expected, loc, f"evidence SHA-256 mismatch: {rel}"):
                return p
        except (OSError, ValueError) as exc:
            errors.append(f"{loc}: {exc}")
        return None

    used_attestations = set()
    def evidence(rows, loc, required, scope, reviewer):
        kinds, hashes = set(), set()
        if not need(isinstance(rows, list) and bool(rows), loc, "evidence list required"):
            return hashes
        for n, row in enumerate(rows):
            at = f"{loc}[{n}]"
            if not need(isinstance(row, dict), at, "expected object"):
                continue
            kind = row.get("kind")
            if not need(nonempty(kind), at, "evidence kind required"):
                continue
            kinds.add(kind)
            rel, expected = row.get("path"),row.get("sha256")
            artifact = checked_file(rel, expected, at+".artifact")
            attest = checked_file(row.get("attestation_path"), row.get("attestation_sha256"), at+".attestation")
            if artifact is not None:
                hashes.add(expected)
            if attest is None or artifact is None:
                continue
            need(attest not in used_attestations and attest != artifact,
                 at, "attestation must be separate and unique to this evidence row")
            used_attestations.add(attest)
            try:
                v = json.loads(attest.read_text(encoding="utf-8"), object_pairs_hook=no_duplicate)
                expected_fields = {"schema_version":1,"project":data.get("project"),
                    "version":data.get("version"),"channel":data.get("channel"),
                    "candidate_sha256":candidate,"source_commit":data.get("source_commit"),
                    "playbook_commit":data.get("playbook_commit"),"platform":expected_platform,
                    "scope":scope,"reviewer":reviewer,"kind":kind,
                    "artifact_path":rel,"artifact_sha256":expected}
                need(isinstance(v, dict) and type(v.get("schema_version")) is int
                     and all(v.get(k)==val for k,val in expected_fields.items()),
                     at, "attestation is not bound to exact artifact, candidate, reviewer and scope")
                need(isinstance(v, dict) and nonempty(v.get("conclusion")), at,
                     "attestation needs specific evidence conclusion")
            except (OSError,ValueError,TypeError) as exc:
                errors.append(f"{at}: invalid typed attestation: {exc}")
        need(required <= kinds, loc, "missing evidence kinds: " + ", ".join(sorted(required-kinds)))
        return hashes
    def people(authors, reviewer, loc):
        a = isinstance(authors, list) and bool(authors) and all(nonempty(x) for x in authors)
        r = nonempty(reviewer)
        need(a and r, loc, "all authors and independent reviewer required")
        if a:
            normalized = [x.strip().casefold() for x in authors]
            need(len(normalized) == len(set(normalized)), loc, "duplicate author identifier")
            if r:
                need(reviewer.strip().casefold() not in normalized,
                     loc, "author cannot be independent reviewer")
    def stage(stage_data, phase, author, loc, scope):
        if not need(isinstance(stage_data, dict), loc, "missing phase record"):
            return set()
        people(author, stage_data.get("reviewer"), loc)
        need(stage_data.get("status") == "GO", loc, "only unconditional GO passes")
        need(nonempty(stage_data.get("conclusion")), loc, "specific conclusion required")
        need(stage_data.get("candidate_sha256") == candidate, loc, "stale or missing candidate SHA (reattest earlier evidence for current candidate)")
        return evidence(stage_data.get("evidence"), loc+".evidence", KINDS[phase], scope, stage_data.get("reviewer"))
    requested = data.get("target_platforms")
    if not need(isinstance(requested, list) and bool(requested) and all(
            isinstance(x, str) and ID.fullmatch(x) for x in requested),
            "target_platforms", "nonempty unique lowercase platform IDs required"):
        requested = []
    need(requested == [expected_platform], "target_platforms", "one exact package/manifest per declared platform (must equal --platform)")
    domains = data.get("disciplines")
    if not need(isinstance(domains, dict), "disciplines", "required object"):
        domains = {}
    need(set(domains) == set(DOMAINS), "disciplines", "must contain exactly all required disciplines")
    all_authors = []
    for name in DOMAINS:
        loc = f"disciplines.{name}"
        d = domains.get(name)
        if not need(isinstance(d, dict), loc, "missing discipline"):
            continue
        authors = d.get("authors")
        if isinstance(authors, list) and all(nonempty(x) for x in authors):
            all_authors.extend(authors)
        if d.get("applicable") is False:
            # Even a nonapplicable discipline must be independently verified.
            need(name not in {"gameplay", "ui", "engineering", "store_release"},
                 loc, "this discipline cannot be excluded")
            people(d.get("authors"), d.get("reviewer"), loc)
            need(d.get("status") == "NOT_APPLICABLE" and nonempty(d.get("reason")),
                 loc, "explicit N/A reason and reviewer required")
            need(d.get("candidate_sha256") == candidate, loc, "stale N/A candidate")
            evidence(d.get("evidence"), loc+".evidence", {"scope", "independent_scope"}, {"discipline":name,"item":"__not_applicable__","phase":"P0"}, d.get("reviewer"))
            continue
        need(d.get("applicable") is True, loc, "explicit applicable true or false")
        author = authors
        coverage = d.get("inventory")
        if not need(isinstance(coverage, dict), loc+".inventory", "inventory required"):
            coverage = {}
        people(author, coverage.get("reviewer"), loc+".inventory")
        need(coverage.get("status") == "GO" and coverage.get("complete") is True,
             loc+".inventory", "independent complete inventory GO required")
        need(coverage.get("candidate_sha256") == candidate, loc+".inventory", "stale or missing candidate SHA")
        evidence(coverage.get("evidence"), loc+".inventory.evidence", {"scope", "independent_scope"}, {"discipline":name,"item":"__inventory__","phase":"P0"}, coverage.get("reviewer"))
        items = coverage.get("required_ids")
        if not need(isinstance(items, list) and bool(items) and
                    all(isinstance(x, str) and ID.fullmatch(x) for x in items),
                    loc+".inventory.required_ids", "enumerate actual IDs"):
            items = []
        need(len(items) == len(set(items)), loc+".inventory.required_ids", "duplicate ID")
        rows = d.get("items")
        if not need(isinstance(rows, dict), loc+".items", "required object"):
            rows = {}
        need(set(rows) == set(items), loc+".items", "must match exact approved inventory")
        if name == "engineering":
            for target in requested:
                need(f"platform/{target}" in items, loc, f"missing target-platform ID platform/{target}")
        for item in items:
            row = rows.get(item)
            where = f"{loc}.items.{item}"
            if not need(isinstance(row, dict), where, "missing actual ID"):
                continue
            phases = row.get("phases")
            if not need(isinstance(phases, dict), where, "missing P0–P5"):
                phases = {}
            need(set(phases) == set(PHASES), where, "all P0–P5 required, no extra or missing")
            runtime_hashes, independent_hashes = set(), set()
            for phase in PHASES:
                h = stage(phases.get(phase), phase, author, f"{where}.{phase}",
                          {"discipline":name,"item":item,"phase":phase})
                if h:
                    if phase == "P3": runtime_hashes |= h
                    if phase == "P4": independent_hashes |= h
            need(not (runtime_hashes & independent_hashes), where,
                 "P4 must include independently collected actual/quality artifacts distinct from author P3")
    rel = data.get("release")
    if not need(isinstance(rel, dict), "release", "required object"):
        rel = {}
    need(rel.get("status") == "GO", "release", "final producer verdict GO required")
    need(rel.get("candidate_sha256") == candidate, "release", "stale or missing candidate SHA")
    final_authors = all_authors + [data.get("producer")]
    if all(nonempty(x) for x in final_authors):
        final_authors = list({x.strip().casefold(): x for x in final_authors}.values())
    people(final_authors, rel.get("independent_reviewer"), "release")
    need(rel.get("authorized") is True, "release", "publication authorization required")
    need(nonempty(rel.get("authorization_scope")), "release", "authorization scope required")
    mode = rel.get("rollback_mode")
    need(isinstance(mode,str) and mode in {"previous_package", "unpublish_first_release"}, "release", "explicit rollback mode required")
    if mode == "previous_package":
        sha = rel.get("rollback_sha256")
        need(isinstance(sha, str) and bool(SHA256.fullmatch(sha)) and sha != candidate, "release", "previous rollback package must differ from candidate")
        ev = rel.get("evidence")
        matches = [v for v in ev if isinstance(v,dict) and v.get("kind") == "rollback" and v.get("sha256") == sha] if isinstance(ev,list) else []
        need(bool(matches), "release", "rollback package evidence must match declared SHA-256")
        for v in matches:
            rb = checked_file(v.get("path"), sha, "release.rollback_package")
            if rb is not None:
                with rb.open("rb") as f: prefix = f.read(8)
                need(prefix.startswith((b"PK", b"MZ", b"\x1f\x8b", b"\x7fELF", b"7z\xbc\xaf\x27\x1c")),
                     "release", "rollback proof must be an actual packaged archive/binary, not ordinary text")
    elif mode == "unpublish_first_release":
        need(rel.get("rollback_sha256") is None and nonempty(rel.get("rollback_plan")),
             "release", "first release requires explicit unpublish plan and no invented previous SHA")
    need(nonempty(rel.get("conclusion")), "release", "producer scoped conclusion required")
    release_required = {"authorization", "release_audit", "independent_release", "rollback", "remote_restore", "publication_history"}
    evidence(rel.get("evidence"), "release.evidence", release_required,
             {"discipline":"store_release","item":"__final_release__","phase":"P5"}, rel.get("independent_reviewer"))
    return errors

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest", type=Path)
    p.add_argument("--root", required=True, type=Path, help="local evidence folder")
    p.add_argument("--package", required=True, type=Path, help="exact frozen publishable package")
    p.add_argument("--platform", required=True, help="exact approved target platform for this package")
    args = p.parse_args()
    try:
        if not args.root.is_dir():
            raise ValueError("evidence root must be a directory")
        data = json.loads(args.manifest.read_text(encoding="utf-8"), object_pairs_hook=no_duplicate)
        errors = validate(data, args.root, args.package, args.platform)
    except (TypeError, ValueError, OSError, RecursionError) as exc:
        errors = [f"invalid input: {exc}"]
    if errors:
        for error in errors:
            print("BLOCK:", error)
        print(f"RELEASE BLOCKED ({len(errors)} issues); do not upload.")
        return 1
    print("EVIDENCE CHECK GO: exact package, complete records and local evidence hashes checked.")
    print("Human/independent quality judgment and actual authorization remain authoritative; this does not publish.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
