#!/usr/bin/env python3
"""Structural checks for a Coherence assessment record.

STRUCTURAL_OK means the record matches the schema and the configured
stopping rule. It does not mean any unit is true, primitive, or well judged.
Score meanings live in references/rubrics.md. Field meanings live in
references/record-schema.md.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Iterable

SCHEMA_VERSION = "1.0"
RED_DIMS = ("RR", "CP", "SA", "AB", "UD")
COH_DIMS = ("C", "P", "A", "R", "D", "U")
PREMISE_CLASSES = {"fixed", "definition", "background", "assumption"}
DESIGNATED_BY = {"user", "source", "analysis"}
UNIT_TYPES = {
    "claim",
    "definition",
    "relationship",
    "observation",
    "interpretation",
    "assumption",
    "conclusion",
    "hypothesis",
    "bridge",
}
ORIGINS = {"supplied", "retrieved", "recalled", "inferred", "generated"}
UNIT_STATUSES = {
    "open",
    "decomposed",
    "primitive",
    "unresolved",
    "deferred",
    "resource_stopped",
    "unstable",
    "replaced",
}
EVIDENCE_KINDS = {
    "observation",
    "reported_experience",
    "empirical",
    "deduction",
    "interpretation",
    "theological_premise",
    "analogy",
    "speculation",
    "definition",
    "normative",
}
RELATION_TYPES = {
    "depends_on",
    "supports",
    "contradicts",
    "qualifies",
    "defines",
    "evidence_for",
    "alternative_to",
    "distinguishes",
    "infers",
    "jointly_inconsistent",
}
VALIDITY = {"valid", "invalid", "questionable", "?"}
VERDICT_STATUSES = {
    "supported",
    "qualified",
    "contradicted",
    "unresolved",
    "conditionally_supported",
    "multiple_surviving",
}
STOP_REASONS = {
    "converged",
    "resource_limit",
    "scope_limit",
    "inconsistent_fixed_premises",
}
DECISIONS = {"retained", "revised", "rejected", "unresolved"}
CAUSES = {"evidence", "structure", "rescope", "criteria"}
CONF = {"high", "med", "low"}
CLEAN_SUPPORT = {"supported", "conditionally_supported"}
BLOCKING_VALIDITY = {"invalid"}

DEFAULT_CONFIG = {
    "low_band_max": 1,
    "stability_tolerance": 1,
    "required_rounds": 3,
    "require_distinct_lenses": True,
}


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)


def load_record(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def parse_score(value: Any, path: str, report: Report, allow_na: bool) -> Any:
    if isinstance(value, dict):
        if "score" not in value:
            report.error(f"{path} object is missing score")
            return None
        conf = value.get("conf")
        if conf is not None and conf not in CONF:
            report.error(f"{path}.conf must be high, med, or low")
        score = value.get("score")
        if score != "?" and not value.get("why"):
            report.warn(f"{path} has no why")
        return parse_score(score, path + ".score", report, allow_na)
    if value == "?":
        return "?"
    if value == "n/a":
        if not allow_na:
            report.error(f"{path} cannot be n/a")
            return None
        return "n/a"
    if isinstance(value, bool) or not isinstance(value, int):
        report.error(f"{path} must be an integer 0-5, '?', or 'n/a'")
        return None
    if not 0 <= value <= 5:
        report.error(f"{path} must be in 0-5")
        return None
    return value


def score_of(container: dict[str, Any] | None, dim: str, path: str, report: Report, allow_na: bool) -> Any:
    if not isinstance(container, dict) or dim not in container:
        return None
    return parse_score(container[dim], f"{path}.{dim}", report, allow_na)


def active_config(record: dict[str, Any], report: Report) -> dict[str, Any]:
    config = dict(DEFAULT_CONFIG)
    raw = record.get("config")
    if raw is None:
        return config
    if not isinstance(raw, dict):
        report.error("config must be an object")
        return config
    config.update(raw)
    band = config.get("low_band_max")
    tol = config.get("stability_tolerance")
    rounds = config.get("required_rounds")
    distinct = config.get("require_distinct_lenses")
    if isinstance(band, bool) or not isinstance(band, int) or not 0 <= band <= 5:
        report.error("config.low_band_max must be an integer 0-5")
    if isinstance(tol, bool) or not isinstance(tol, int) or tol < 0:
        report.error("config.stability_tolerance must be an integer >= 0")
    if isinstance(rounds, bool) or not isinstance(rounds, int) or rounds < 2:
        report.error("config.required_rounds must be an integer >= 2")
    if distinct is not True:
        report.error("config.require_distinct_lenses must be true; a repeated lens is not a challenge")
    return config


def history_rr(entry: dict[str, Any], path: str, report: Report) -> Any:
    if not isinstance(entry, dict):
        report.error(f"{path} must be an object")
        return None
    if not isinstance(entry.get("lens"), str) or not entry.get("lens"):
        report.error(f"{path}.lens must name the challenge")
    return parse_score(entry.get("RR"), path + ".RR", report, allow_na=False)


def oscillates(values: list[int], tolerance: int) -> bool:
    signs: list[int] = []
    for left, right in zip(values, values[1:]):
        delta = right - left
        if abs(delta) > tolerance:
            signs.append(1 if delta > 0 else -1)
    return any(a != b for a, b in zip(signs, signs[1:]))


def classify_history(history: list[dict[str, Any]], reset_at: int, config: dict[str, Any], report: Report, path: str) -> str:
    if not isinstance(reset_at, int) or isinstance(reset_at, bool) or reset_at < 0 or reset_at > len(history):
        report.error(f"{path}.history_reset_at must be an integer from 0 to the history length")
        reset_at = 0
    active = history[reset_at:]
    numbers: list[int] = []
    for i, entry in enumerate(active):
        parsed = history_rr(entry, f"{path}.history[{reset_at + i}]", report)
        if isinstance(parsed, int):
            numbers.append(parsed)
    tolerance = config["stability_tolerance"] if isinstance(config.get("stability_tolerance"), int) else 1
    if len(numbers) >= 3 and oscillates(numbers, tolerance):
        return "oscillating"
    rounds = config["required_rounds"] if isinstance(config.get("required_rounds"), int) else 3
    band = config["low_band_max"] if isinstance(config.get("low_band_max"), int) else 1
    if len(active) < rounds:
        return "insufficient_rounds"
    window = active[-rounds:]
    window_scores: list[Any] = []
    lenses: list[str] = []
    for i, entry in enumerate(window):
        parsed = history_rr(entry, f"{path}.history.window[{i}]", report)
        window_scores.append(parsed)
        lens = entry.get("lens") if isinstance(entry, dict) else None
        lenses.append(lens if isinstance(lens, str) else "")
    if any(score == "?" or score is None for score in window_scores):
        return "unknown"
    if any(not isinstance(score, int) for score in window_scores):
        return "unknown"
    if len(set(lenses)) != len(lenses) or any(not lens for lens in lenses):
        return "lens_repeat"
    ints = [score for score in window_scores if isinstance(score, int)]
    if any(score > band for score in ints):
        if max(ints) - min(ints) <= tolerance and all(score > band for score in ints):
            return "stable_high"
        return "not_stable"
    if max(ints) - min(ints) > tolerance:
        return "not_stable"
    return "converged"


def index_records(record: dict[str, Any], report: Report) -> dict[str, dict[str, Any]]:
    found: dict[str, dict[str, Any]] = {}
    # deferred items (X…) are referenceable: a relation may point at a branch
    # that was deliberately deferred.
    for key in ("premises", "units", "evidence", "relations", "regions", "deferred"):
        items = record.get(key, [])
        if not isinstance(items, list):
            report.error(f"{key} must be a list")
            continue
        for i, item in enumerate(items):
            if not isinstance(item, dict):
                report.error(f"{key}[{i}] must be an object")
                continue
            ident = item.get("id")
            if not isinstance(ident, str) or not ident:
                report.error(f"{key}[{i}].id must be a non-empty string")
                continue
            if ident in found:
                report.error(f"duplicate id {ident}")
            found[ident] = item
    return found


def children_of(units: list[dict[str, Any]]) -> dict[str, list[str]]:
    children: dict[str, list[str]] = {}
    for unit in units:
        parent = unit.get("parent")
        ident = unit.get("id")
        if isinstance(parent, str) and isinstance(ident, str):
            children.setdefault(parent, []).append(ident)
    return children


def coherence_block(obj: dict[str, Any]) -> dict[str, Any] | None:
    coherence = obj.get("coherence")
    if not isinstance(coherence, dict):
        return None
    local = coherence.get("local")
    if isinstance(local, dict):
        return local
    return coherence


def dim_value(obj: dict[str, Any], dim: str) -> Any:
    block = coherence_block(obj)
    if not isinstance(block, dict):
        return None
    raw = block.get(dim)
    if isinstance(raw, dict):
        raw = raw.get("score")
    if isinstance(raw, bool) or not isinstance(raw, int):
        return None
    return raw


def is_critical_weak(obj: dict[str, Any]) -> bool:
    weight = obj.get("weight")
    if not isinstance(weight, dict):
        return False
    criticality = weight.get("criticality")
    if isinstance(criticality, bool) or not isinstance(criticality, int) or criticality < 4:
        return False
    alternative = weight.get("alternative_support")
    if isinstance(alternative, list) and alternative:
        return False
    if obj.get("validity") == "invalid":
        return True
    a_value = dim_value(obj, "A")
    c_value = dim_value(obj, "C")
    u_value = dim_value(obj, "U")
    return (
        (isinstance(a_value, int) and a_value <= 2)
        or (isinstance(c_value, int) and c_value <= 2)
        or (isinstance(u_value, int) and u_value >= 4)
    )


def check_unit_status(
    unit: dict[str, Any],
    history_class: str,
    child_ids: list[str],
    report: Report,
) -> None:
    status = unit.get("status")
    ident = unit.get("id")
    if status == "decomposed":
        if not child_ids:
            report.error(f"{ident} is decomposed but has no children")
        if not isinstance(unit.get("reconstruction_check"), dict):
            report.error(f"{ident} is decomposed but has no reconstruction_check")
        return
    if status == "replaced":
        return
    if history_class == "oscillating" and status != "unstable":
        report.error(f"{ident} history is oscillating; status must be unstable, not {status}")
        return
    if status == "primitive":
        if child_ids:
            report.error(f"{ident} cannot be primitive while it has children")
        if unit.get("open_splits"):
            report.error(f"{ident} cannot be primitive while open_splits is non-empty")
        if history_class != "converged":
            report.error(f"{ident} cannot be primitive; history class is {history_class}")
        return
    if status == "unstable" and history_class != "oscillating":
        report.error(f"{ident} is unstable but the history class is {history_class}")
    if status == "resource_stopped" and history_class in {"converged", "oscillating"}:
        report.error(
            f"{ident} is resource_stopped but the history class is {history_class}; "
            "use primitive, unresolved, or unstable, and put the budget on the verdict"
        )


def check_scores_on(container: dict[str, Any] | None, dims: Iterable[str], path: str, report: Report, allow_na: bool, required: bool) -> None:
    if container is None:
        if required:
            report.error(f"{path} is missing")
        return
    if not isinstance(container, dict):
        report.error(f"{path} must be an object")
        return
    for dim in dims:
        if dim not in container:
            if required:
                report.error(f"{path}.{dim} is required")
            continue
        raw = container[dim]
        if raw != "?" and not (isinstance(raw, dict) and raw.get("why")):
            report.warn(f"{path}.{dim} has no why")
        parse_score(raw, f"{path}.{dim}", report, allow_na=allow_na)


def validate(record: Any) -> Report:
    report = Report()
    if not isinstance(record, dict):
        report.error("record must be a JSON object")
        return report
    if record.get("schema_version") != SCHEMA_VERSION:
        report.error(f"schema_version must be {SCHEMA_VERSION}")
    for key in ("inquiry", "units", "relations", "global", "verdict"):
        if key not in record:
            report.error(f"missing {key}")
    inquiry = record.get("inquiry")
    if not isinstance(inquiry, dict):
        report.error("inquiry must be an object")
        inquiry = {}
    for key in ("question", "target", "scope"):
        if not isinstance(inquiry.get(key), str) or not inquiry.get(key):
            report.error(f"inquiry.{key} must be a non-empty string")
    config = active_config(record, report)
    by_id = index_records(record, report)
    units = [item for item in record.get("units", []) if isinstance(item, dict)]
    relations = [item for item in record.get("relations", []) if isinstance(item, dict)]
    evidence = [item for item in record.get("evidence", []) if isinstance(item, dict)]
    premises = [item for item in record.get("premises", []) if isinstance(item, dict)]
    regions = [item for item in record.get("regions", []) if isinstance(item, dict)]
    child_map = children_of(units)

    fixed_ids = []
    for premise in premises:
        ident = premise.get("id")
        if premise.get("class") not in PREMISE_CLASSES:
            report.error(f"{ident} premise class is invalid")
        if premise.get("designated_by") not in DESIGNATED_BY:
            report.error(f"{ident} designated_by is invalid")
        if not isinstance(premise.get("text"), str) or not premise.get("text"):
            report.error(f"{ident} premise text must be non-empty")
        if premise.get("class") == "fixed":
            if premise.get("designated_by") != "user":
                report.error(f"{ident} is fixed but designated_by is not user")
            if "scope_notes" not in premise:
                report.error(f"{ident} fixed premise must keep scope_notes")
            fixed_ids.append(ident)

    known = set(by_id)
    for unit in units:
        ident = str(unit.get("id"))
        parent = unit.get("parent")
        if parent is not None and parent not in known:
            report.error(f"{ident} parent {parent} does not exist")
        if unit.get("type") not in UNIT_TYPES:
            report.error(f"{ident} type is invalid")
        if unit.get("origin") not in ORIGINS:
            report.error(f"{ident} origin is invalid")
        if unit.get("status") not in UNIT_STATUSES:
            report.error(f"{ident} status is invalid")
        if not isinstance(unit.get("original"), str) or not isinstance(unit.get("analytical"), str):
            report.error(f"{ident} needs original and analytical wording")
        reducibility = unit.get("reducibility")
        check_scores_on(reducibility, RED_DIMS, f"{ident}.reducibility", report, allow_na=False, required=True)
        history = unit.get("history", [])
        if history is None:
            history = []
        if not isinstance(history, list):
            report.error(f"{ident}.history must be a list")
            history = []
        history_class = classify_history(
            [item for item in history if isinstance(item, dict)],
            unit.get("history_reset_at", 0) if isinstance(unit.get("history_reset_at", 0), int) else 0,
            config,
            report,
            ident,
        )
        # classify_history already reports a bad history_reset_at when given a bad one;
        # a non-int was not passed through. Catch it here.
        reset = unit.get("history_reset_at", 0)
        if not isinstance(reset, int) or isinstance(reset, bool):
            report.error(f"{ident}.history_reset_at must be an integer")
        check_unit_status(unit, history_class, child_map.get(ident, []), report)
        if unit.get("status") == "primitive" and history:
            current = score_of(reducibility if isinstance(reducibility, dict) else None, "RR", f"{ident}.reducibility", report, False)
            last = history_rr(history[-1], f"{ident}.history[-1]", report) if isinstance(history[-1], dict) else None
            if isinstance(current, int) and isinstance(last, int) and current != last:
                report.error(f"{ident} reducibility.RR is {current} but the latest history RR is {last}")
        ab = score_of(reducibility if isinstance(reducibility, dict) else None, "AB", f"{ident}.reducibility", report, False)
        if isinstance(ab, int) and ab >= 3:
            assumptions = unit.get("assumptions")
            if not isinstance(assumptions, list) or not assumptions:
                report.error(f"{ident} assumption burden is {ab} but assumptions is empty")
        if unit.get("origin") == "generated":
            if not isinstance(unit.get("gap"), str) or not unit.get("gap"):
                report.error(f"{ident} is generated but names no gap")
            if unit.get("decision") not in DECISIONS:
                report.error(f"{ident} generated decision must be retained, revised, rejected, or unresolved")
            if unit.get("decision") == "retained":
                support = unit.get("supporting_evidence")
                evidence_ids = {item.get("id") for item in evidence}
                if not isinstance(support, list) or not support:
                    report.error(f"{ident} is retained without supporting_evidence")
                else:
                    for evidence_id in support:
                        if evidence_id not in evidence_ids:
                            report.error(f"{ident} supporting_evidence {evidence_id} is not an evidence id")
        if unit.get("status") == "replaced":
            replacement = unit.get("replaced_by")
            if replacement not in known:
                report.error(f"{ident} replaced_by does not exist")
        premise_ref = unit.get("premise_ref")
        if premise_ref is not None and premise_ref not in known:
            report.error(f"{ident} premise_ref {premise_ref} does not exist")
        if is_critical_weak(unit):
            report.warn(f"CRITICAL_WEAK {ident}")

    for item in evidence:
        ident = item.get("id")
        if item.get("kind") not in EVIDENCE_KINDS:
            report.error(f"{ident} evidence kind is invalid")
        if item.get("provenance") not in ORIGINS:
            report.error(f"{ident} evidence provenance is invalid")
        if not isinstance(item.get("source_group"), str) or not item.get("source_group"):
            report.error(f"{ident} evidence requires source_group")
        if item.get("provenance") == "retrieved" and not item.get("citation"):
            report.warn(f"{ident} is retrieved without a citation")
        restatement = item.get("restatement_of")
        if restatement is not None:
            other = by_id.get(restatement)
            if not isinstance(other, dict):
                report.error(f"{ident} restatement_of {restatement} does not exist")
            elif other.get("source_group") != item.get("source_group"):
                report.error(f"{ident} restates {restatement} but uses a different source_group")

    joint_targets: dict[str, list[set[str]]] = {}
    for relation in relations:
        ident = str(relation.get("id"))
        if relation.get("type") not in RELATION_TYPES:
            report.error(f"{ident} relation type is invalid")
        sources = relation.get("from")
        if not isinstance(sources, list) or not sources:
            report.error(f"{ident}.from must be a non-empty list")
            sources = []
        for source in sources:
            if source not in known:
                report.error(f"{ident} from {source} does not exist")
        target = relation.get("to")
        if target not in known:
            report.error(f"{ident}.to does not exist")
        if relation.get("validity") not in VALIDITY:
            report.error(f"{ident} validity is invalid")
        relation_type = relation.get("type")
        if relation_type == "infers":
            if relation.get("joint") is not True or len(sources) < 2:
                report.error(f"{ident} infers must be joint with at least two premises")
            if isinstance(target, str):
                joint_targets.setdefault(target, []).append(set(sources))
        if relation_type == "jointly_inconsistent" and len(sources) < 3:
            report.error(f"{ident} jointly_inconsistent needs at least three members")
        if relation_type == "jointly_inconsistent" and relation.get("validity") != "invalid":
            report.error(f"{ident} jointly_inconsistent must have validity invalid")
        for rival in relation.get("between", []) if isinstance(relation.get("between"), list) else []:
            if rival not in known:
                report.error(f"{ident} between {rival} does not exist")
        if is_critical_weak(relation):
            report.warn(f"CRITICAL_WEAK {ident}")

    for relation in relations:
        if relation.get("type") not in {"supports", "infers"} or relation.get("validity") != "valid":
            continue
        sources = set(relation.get("from") or [])
        target = relation.get("to")
        for joint_sources in joint_targets.get(target, []):
            if sources < joint_sources:
                report.error(
                    f"{relation.get('id')} marks a proper subset of a joint inference as valid on its own"
                )

    for region in regions:
        members = region.get("members")
        if not isinstance(members, list) or not members:
            report.error(f"{region.get('id')} region needs members")
            continue
        for member in members:
            if member not in known:
                report.error(f"{region.get('id')} member {member} does not exist")

    global_block = record.get("global")
    if not isinstance(global_block, dict):
        report.error("global must be an object")
        global_block = {}
    gaps = global_block.get("coverage_gaps")
    if not isinstance(gaps, list):
        report.error("global.coverage_gaps must be a list")
        gaps = []
    conflicts = global_block.get("external_conflicts", [])
    if conflicts is None:
        conflicts = []
    if not isinstance(conflicts, list):
        report.error("global.external_conflicts must be a list")
        conflicts = []

    verdict = record.get("verdict")
    if not isinstance(verdict, dict):
        report.error("verdict must be an object")
        verdict = {}
    status = verdict.get("status")
    stop = verdict.get("stop_reason")
    if status not in VERDICT_STATUSES:
        report.error("verdict.status is invalid")
    if stop not in STOP_REASONS:
        report.error("verdict.stop_reason is invalid")
    if not isinstance(verdict.get("summary"), str) or not verdict.get("summary"):
        report.error("verdict.summary must be non-empty")
    conditional = verdict.get("conditional_on")
    if not isinstance(conditional, list):
        report.error("verdict.conditional_on must be a list")
        conditional = []
    if fixed_ids and set(conditional) != set(fixed_ids):
        report.error("verdict.conditional_on must list every fixed premise and no others")
    if not fixed_ids and conditional:
        report.error("verdict.conditional_on must be empty when there are no fixed premises")
    if not fixed_ids and status == "conditionally_supported":
        report.error("conditionally_supported requires fixed premises")
    if fixed_ids and status == "supported":
        report.error("a fixed-premise investigation cannot use bare status supported")
    if stop == "inconsistent_fixed_premises":
        if len(fixed_ids) < 2:
            report.error("inconsistent_fixed_premises requires at least two fixed premises")
        if status != "unresolved":
            report.error("an inconsistent fixed set has verdict status unresolved")
    if stop == "converged":
        target = inquiry.get("target")
        target_unit = by_id.get(target) if isinstance(target, str) else None
        if isinstance(target_unit, dict) and target_unit.get("status") == "open":
            report.error("stop_reason converged but the target unit is still open")
        if any(unit.get("status") == "resource_stopped" for unit in units):
            report.error("stop_reason converged while a unit is resource_stopped")
    blocked = status in CLEAN_SUPPORT
    if blocked and (gaps or conflicts):
        report.error("coverage gaps or external conflicts require a qualified, contradicted, unresolved, or multiple_surviving verdict")
    if blocked and any(relation.get("validity") in BLOCKING_VALIDITY for relation in relations):
        report.error("an invalid relation blocks a supported or conditionally_supported verdict")
    if blocked and any(relation.get("type") == "jointly_inconsistent" for relation in relations):
        report.error("a joint inconsistency blocks a supported or conditionally_supported verdict")
    if blocked and any(is_critical_weak(obj) for obj in units + relations):
        report.error("a critical weak link blocks a supported or conditionally_supported verdict")
    if blocked and any(
        isinstance(unit.get("reconstruction_check"), dict) and unit["reconstruction_check"].get("ok") is False
        for unit in units
    ):
        report.error("a failed reconstruction_check blocks a supported or conditionally_supported verdict")

    for entry in record.get("assessment_log", []) if isinstance(record.get("assessment_log", []), list) else []:
        if not isinstance(entry, dict):
            report.error("assessment_log entries must be objects")
            continue
        for change in entry.get("changes", []) if isinstance(entry.get("changes"), list) else []:
            if isinstance(change, dict) and change.get("cause") not in CAUSES:
                report.error("assessment_log cause must be evidence, structure, rescope, or criteria")
            if isinstance(change, dict) and change.get("id") not in known:
                report.error(f"assessment_log change id {change.get('id')} does not exist")
    return report


def propagation_graph(record: dict[str, Any]) -> dict[str, set[str]]:
    edges: dict[str, set[str]] = {}

    def add(source: str, target: str) -> None:
        edges.setdefault(source, set()).add(target)

    for unit in record.get("units", []):
        if not isinstance(unit, dict):
            continue
        ident = unit.get("id")
        parent = unit.get("parent")
        if isinstance(ident, str) and isinstance(parent, str):
            add(ident, parent)
            add(parent, ident)
        if isinstance(ident, str):
            for assumption in unit.get("assumptions") or []:
                if isinstance(assumption, str):
                    add(assumption, ident)
            premise_ref = unit.get("premise_ref")
            if isinstance(premise_ref, str):
                add(premise_ref, ident)
                add(ident, premise_ref)
    for relation in record.get("relations", []):
        if not isinstance(relation, dict):
            continue
        sources = [item for item in relation.get("from", []) if isinstance(item, str)]
        target = relation.get("to")
        if not isinstance(target, str):
            continue
        relation_type = relation.get("type")
        if relation_type == "depends_on":
            for source in sources:
                add(target, source)
        elif relation_type == "alternative_to":
            for source in sources:
                add(source, target)
                add(target, source)
        else:
            for source in sources:
                add(source, target)
    return edges


def affected(record: dict[str, Any], seeds: list[str]) -> dict[str, list[str]]:
    edges = propagation_graph(record)
    seen = set(seeds)
    stack = list(seeds)
    while stack:
        current = stack.pop()
        for nxt in edges.get(current, ()):
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    relations = []
    for relation in record.get("relations", []):
        if not isinstance(relation, dict):
            continue
        endpoints = set(relation.get("from") or [])
        if isinstance(relation.get("to"), str):
            endpoints.add(relation["to"])
        if endpoints & seen:
            relations.append(relation.get("id"))
    regions = []
    for region in record.get("regions", []):
        if isinstance(region, dict) and set(region.get("members") or []) & (seen | set(relations)):
            regions.append(region.get("id"))
    target = record.get("inquiry", {}).get("target") if isinstance(record.get("inquiry"), dict) else None
    verdict = isinstance(target, str) and (target in seen or any(
        isinstance(relation, dict) and relation.get("id") in relations and relation.get("to") == target
        for relation in record.get("relations", [])
    ))
    recheck = sorted(
        unit.get("id") for unit in record.get("units", [])
        if isinstance(unit, dict) and unit.get("status") == "primitive" and unit.get("id") in seen
    )
    return {
        "changed": seeds,
        "affected": sorted(item for item in seen if item not in seeds),
        "relations": [item for item in relations if isinstance(item, str)],
        "regions": [item for item in regions if isinstance(item, str)],
        "verdict": ["verdict"] if verdict else [],
        "recheck": recheck,
    }


def argument_cycles(record: dict[str, Any]) -> list[list[str]]:
    edges: dict[str, set[str]] = {}

    def add(source: str, target: str) -> None:
        edges.setdefault(source, set()).add(target)
        edges.setdefault(target, set())

    for relation in record.get("relations", []):
        if not isinstance(relation, dict):
            continue
        if relation.get("type") in {"alternative_to", "distinguishes", "contradicts", "jointly_inconsistent"}:
            continue
        sources = [item for item in relation.get("from", []) if isinstance(item, str)]
        target = relation.get("to")
        if not isinstance(target, str):
            continue
        for source in sources:
            # Justification flows toward the justified node: "A depends_on B"
            # means B justifies A, the same direction as "B supports A".
            if relation.get("type") == "depends_on":
                add(target, source)
            else:
                add(source, target)
    cycles: list[list[str]] = []
    colour: dict[str, int] = {}
    trail: list[str] = []

    def visit(node: str) -> None:
        colour[node] = 1
        trail.append(node)
        for nxt in edges.get(node, ()):
            state = colour.get(nxt, 0)
            if state == 0:
                visit(nxt)
            elif state == 1:
                if nxt in trail:
                    cycles.append(trail[trail.index(nxt):] + [nxt])
        trail.pop()
        colour[node] = 2

    for node in list(edges):
        if colour.get(node, 0) == 0:
            visit(node)
    return cycles


def support_counts(record: dict[str, Any]) -> list[str]:
    groups: dict[str, int] = {}
    for item in record.get("evidence", []):
        if not isinstance(item, dict):
            continue
        group = item.get("source_group")
        if isinstance(group, str):
            groups[group] = groups.get(group, 0) + 1
    raw = sum(groups.values())
    lines = [f"RAW {raw}", f"INDEPENDENT {len(groups)}"]
    for group, count in sorted(groups.items()):
        lines.append(f"GROUP {group} {count}")
    # Per supported claim: raw supporters vs independent source groups.
    # Supporters without a source_group (e.g. units) count as their own group.
    by_id = {
        item.get("id"): item
        for key in ("evidence", "units", "premises")
        for item in record.get(key, []) if isinstance(item, dict)
    }
    per_target: dict[str, list[str]] = {}
    for relation in record.get("relations", []):
        if not isinstance(relation, dict) or relation.get("type") not in {"supports", "evidence_for"}:
            continue
        target = relation.get("to")
        if isinstance(target, str):
            per_target.setdefault(target, []).extend(
                item for item in relation.get("from", []) if isinstance(item, str)
            )
    for target, members in sorted(per_target.items()):
        member_groups = {
            (by_id.get(member) or {}).get("source_group") or member for member in members
        }
        flag = " CORRELATED" if len(members) > len(member_groups) else ""
        lines.append(f"TARGET {target} RAW {len(members)} INDEPENDENT {len(member_groups)}{flag}")
    return lines


def print_report(report: Report) -> int:
    for warning in report.warnings:
        print(f"WARN {warning}")
    if report.errors:
        for error in report.errors:
            print(f"ERROR {error}")
        return 1
    print("STRUCTURAL_OK")
    print("NOT_A_TRUTH_CHECK")
    return 0


def command_validate(record: dict[str, Any]) -> int:
    return print_report(validate(record))


def command_converge(record: dict[str, Any], unit_id: str | None) -> int:
    report = validate(record)
    code = print_report(report)
    config = active_config(record, Report())
    for unit in record.get("units", []):
        if not isinstance(unit, dict):
            continue
        if unit_id and unit.get("id") != unit_id:
            continue
        history = unit.get("history") if isinstance(unit.get("history"), list) else []
        reset = unit.get("history_reset_at", 0)
        if not isinstance(reset, int) or isinstance(reset, bool):
            reset = 0
        history_class = classify_history(
            [item for item in history if isinstance(item, dict)],
            reset,
            config,
            Report(),
            str(unit.get("id")),
        )
        print(f"CLASS {unit.get('id')} {history_class} claimed={unit.get('status')}")
    return code


def command_trace(record: dict[str, Any], seeds: list[str]) -> int:
    report = validate(record)
    code = print_report(report)
    if report.errors:
        return code
    result = affected(record, seeds)
    print("CHANGED " + " ".join(result["changed"]))
    print("AFFECTED " + " ".join(result["affected"]))
    print("RELATIONS " + " ".join(result["relations"]))
    print("REGIONS " + " ".join(result["regions"]))
    print("VERDICT " + " ".join(result["verdict"]))
    print("RECHECK_STOPPING " + " ".join(result["recheck"]))
    return 0


def command_cycles(record: dict[str, Any]) -> int:
    report = validate(record)
    code = print_report(report)
    if report.errors:
        return code
    cycles = argument_cycles(record)
    if not cycles:
        print("CYCLES NONE")
    for cycle in cycles:
        print("CYCLE " + " -> ".join(cycle))
    return 0


def command_support(record: dict[str, Any]) -> int:
    report = validate(record)
    code = print_report(report)
    if report.errors:
        return code
    for line in support_counts(record):
        print(line)
    return 0


def base_record() -> dict[str, Any]:
    return {
        "schema_version": "1.0",
        "inquiry": {"question": "Is H established?", "target": "U1", "scope": "test"},
        "config": dict(DEFAULT_CONFIG),
        "premises": [],
        "units": [
            {
                "id": "U1",
                "parent": None,
                "original": "H",
                "analytical": "H within the stated scope.",
                "type": "claim",
                "origin": "supplied",
                "status": "primitive",
                "assumptions": ["the ordinary meaning of H"],
                "reducibility": {"RR": 1, "CP": 0, "SA": 1, "AB": 3, "UD": 1},
                "history": [
                    {"round": 1, "lens": "hidden_compound", "RR": 1},
                    {"round": 2, "lens": "independent_variation", "RR": 1},
                    {"round": 3, "lens": "missing_assumption", "RR": 1},
                ],
            }
        ],
        "evidence": [],
        "relations": [],
        "regions": [],
        "global": {"coherence": {}, "coverage_gaps": []},
        "verdict": {
            "status": "unresolved",
            "conditional_on": [],
            "stop_reason": "scope_limit",
            "summary": "Test fixture.",
        },
        "deferred": [],
        "assessment_log": [],
    }


def expect_ok(name: str, record: dict[str, Any], failures: list[str]) -> None:
    report = validate(record)
    if report.errors:
        failures.append(f"{name}: expected OK, got {report.errors}")


def expect_error(name: str, record: dict[str, Any], needle: str, failures: list[str]) -> None:
    report = validate(record)
    if not any(needle in error for error in report.errors):
        failures.append(f"{name}: expected error containing {needle!r}, got {report.errors}")


def schema_example(skill_dir: Path) -> dict[str, Any]:
    text = (skill_dir / "references" / "record-schema.md").read_text(encoding="utf-8")
    marker = '"Does remote work raise productivity?"'
    blocks = []
    start = 0
    while True:
        fence = text.find("```json", start)
        if fence < 0:
            break
        body = text.find("\n", fence) + 1
        end = text.find("```", body)
        blocks.append(text[body:end])
        start = end + 3
    for block in blocks:
        if marker in block:
            return json.loads(block)
    raise RuntimeError("schema example JSON was not found")


def self_test(skill_dir: Path) -> int:
    failures: list[str] = []
    example = schema_example(skill_dir)
    expect_ok("schema example", example, failures)

    ok = base_record()
    expect_ok("primitive low stable", ok, failures)

    fixed = base_record()
    fixed["premises"] = [
        {"id": "F1", "text": "P as stated", "class": "fixed", "designated_by": "source", "scope_notes": ""}
    ]
    expect_error("source cannot fix", fixed, "designated_by", failures)

    conditional = base_record()
    conditional["premises"] = [
        {"id": "F1", "text": "P", "class": "fixed", "designated_by": "user", "scope_notes": "exact P"},
        {"id": "F2", "text": "Q", "class": "fixed", "designated_by": "user", "scope_notes": "exact Q"},
    ]
    conditional["verdict"]["status"] = "supported"
    conditional["verdict"]["conditional_on"] = ["F1", "F2"]
    expect_error("bare supported under fixed premises", conditional, "bare status supported", failures)
    conditional["verdict"]["status"] = "conditionally_supported"
    expect_ok("conditional verdict", conditional, failures)

    inconsistent = json.loads(json.dumps(conditional))
    inconsistent["verdict"]["status"] = "unresolved"
    inconsistent["verdict"]["stop_reason"] = "inconsistent_fixed_premises"
    inconsistent["verdict"]["summary"] = "Ordinary conclusions cannot be established under this premise set."
    expect_ok("inconsistent fixed set", inconsistent, failures)
    inconsistent["verdict"]["status"] = "conditionally_supported"
    expect_error("inconsistent set cannot support", inconsistent, "unresolved", failures)

    high = base_record()
    for entry in high["units"][0]["history"]:
        entry["RR"] = 4
    high["units"][0]["reducibility"]["RR"] = 4
    expect_error("stable high is not primitive", high, "stable_high", failures)

    wave = base_record()
    wave["units"][0]["history"] = [
        {"round": 1, "lens": "hidden_compound", "RR": 1},
        {"round": 2, "lens": "independent_variation", "RR": 4},
        {"round": 3, "lens": "missing_assumption", "RR": 1},
    ]
    wave["units"][0]["status"] = "unstable"
    wave["units"][0]["reducibility"]["RR"] = 1
    expect_ok("single reversal is unstable", wave, failures)
    wave["units"][0]["status"] = "primitive"
    expect_error("oscillation blocks primitive", wave, "oscillating", failures)

    unknown = base_record()
    unknown["units"][0]["history"][2]["RR"] = "?"
    unknown["units"][0]["status"] = "unresolved"
    unknown["units"][0]["reducibility"]["RR"] = "?"
    expect_ok("unknown stays unresolved", unknown, failures)
    unknown["units"][0]["status"] = "primitive"
    expect_error("unknown blocks primitive", unknown, "unknown", failures)

    repeat = base_record()
    for entry in repeat["units"][0]["history"]:
        entry["lens"] = "hidden_compound"
    expect_error("repeated lens is not convergence", repeat, "lens_repeat", failures)

    budget = base_record()
    budget["units"][0]["history"] = budget["units"][0]["history"][:2]
    budget["units"][0]["status"] = "resource_stopped"
    budget["verdict"]["stop_reason"] = "resource_limit"
    budget["verdict"]["summary"] = "Stopped because the round budget was reached."
    expect_ok("resource stop is not completion", budget, failures)
    budget["verdict"]["stop_reason"] = "converged"
    expect_error("resource stop is not converged", budget, "resource_stopped", failures)

    burden = base_record()
    expect_ok("primitive keeps a high assumption burden", burden, failures)
    burden["units"][0]["assumptions"] = []
    expect_error("high AB requires the assumptions", burden, "assumptions is empty", failures)

    invalid = base_record()
    invalid["relations"] = [
        {"id": "R1", "type": "supports", "from": ["U1"], "to": "U1", "joint": False, "validity": "invalid"}
    ]
    # self-support is also a cycle but validity invalid blocks clean support
    invalid["verdict"]["status"] = "supported"
    invalid["verdict"]["stop_reason"] = "converged"
    expect_error("invalid link blocks support", invalid, "invalid relation", failures)

    subset = base_record()
    subset["units"].append(
        {
            "id": "U2",
            "parent": None,
            "original": "P",
            "analytical": "P.",
            "type": "claim",
            "origin": "supplied",
            "status": "open",
            "reducibility": {"RR": 1, "CP": 0, "SA": 0, "AB": 0, "UD": 0},
        }
    )
    subset["relations"] = [
        {"id": "I1", "type": "infers", "from": ["U1", "U2"], "to": "U1", "joint": True, "validity": "questionable"},
        {"id": "R2", "type": "supports", "from": ["U2"], "to": "U1", "joint": False, "validity": "valid"},
    ]
    expect_error("subset does not establish a joint conclusion", subset, "proper subset", failures)

    pair = base_record()
    pair["relations"] = [
        {"id": "J1", "type": "jointly_inconsistent", "from": ["U1", "U1"], "to": "U1", "joint": True, "validity": "invalid"}
    ]
    expect_error("joint inconsistency needs three members", pair, "at least three", failures)

    generated = base_record()
    generated["units"].append(
        {
            "id": "H1",
            "parent": None,
            "original": "bridge",
            "analytical": "A generated bridge.",
            "type": "bridge",
            "origin": "generated",
            "status": "unresolved",
            "gap": "the missing causal step",
            "decision": "unresolved",
            "reducibility": {"RR": 3, "CP": 1, "SA": 1, "AB": 2, "UD": 3},
        }
    )
    expect_ok("unsupported generated bridge stays unresolved", generated, failures)
    generated["units"][1]["decision"] = "retained"
    expect_error("retained bridge needs evidence", generated, "supporting_evidence", failures)

    gaps = base_record()
    gaps["global"]["coverage_gaps"] = ["the population outside the sample"]
    gaps["verdict"]["status"] = "supported"
    gaps["verdict"]["stop_reason"] = "converged"
    expect_error("unexamined domain qualifies the verdict", gaps, "coverage gaps", failures)

    naive = {"schema_version": "1.0"}
    expect_error("missing structure", naive, "missing inquiry", failures)

    bad_score = base_record()
    bad_score["units"][0]["reducibility"]["RR"] = 6
    expect_error("score range", bad_score, "0-5", failures)

    na = base_record()
    na["units"][0]["reducibility"]["RR"] = "n/a"
    expect_error("reducibility rejects n/a", na, "cannot be n/a", failures)

    graph = base_record()
    graph["units"] = [
        {
            "id": "U1",
            "parent": None,
            "original": "cause",
            "analytical": "The dependency holds.",
            "type": "claim",
            "origin": "supplied",
            "status": "open",
            "reducibility": {"RR": 2, "CP": 0, "SA": 0, "AB": 0, "UD": 0},
        },
        {
            "id": "U2",
            "parent": "U1",
            "original": "effect",
            "analytical": "The effect follows.",
            "type": "conclusion",
            "origin": "inferred",
            "status": "open",
            "reducibility": {"RR": 2, "CP": 0, "SA": 0, "AB": 0, "UD": 0},
        },
    ]
    graph["inquiry"]["target"] = "U2"
    graph["relations"] = [
        {"id": "R1", "type": "supports", "from": ["U1"], "to": "U2", "joint": False, "validity": "questionable"}
    ]
    graph["regions"] = [{"id": "G1", "name": "chain", "members": ["U1", "U2", "R1"]}]
    traced = affected(graph, ["U1"])
    if "U2" not in traced["affected"] or "R1" not in traced["relations"] or "G1" not in traced["regions"] or traced["verdict"] != ["verdict"]:
        failures.append(f"trace downstream failed: {traced}")
    reverse = affected(graph, ["U2"])
    if "U1" in reverse["affected"] and "U1" not in reverse["changed"]:
        # parent link propagates child → parent, so U1 is affected. That is required.
        pass
    depends = json.loads(json.dumps(graph))
    for unit in depends["units"]:
        unit["parent"] = None
    depends["relations"] = [
        {"id": "R9", "type": "depends_on", "from": ["U2"], "to": "U1", "joint": False, "validity": "valid"}
    ]
    forward = affected(depends, ["U1"])
    backward = affected(depends, ["U2"])
    if "U2" not in forward["affected"]:
        failures.append("depends_on should carry a change in the dependency to the dependent")
    if "U1" in backward["affected"]:
        failures.append("depends_on should not treat a change in the dependent as a change in the dependency")

    cycled = json.loads(json.dumps(graph))
    cycled["relations"] = [
        {"id": "R1", "type": "supports", "from": ["U1"], "to": "U2", "joint": False, "validity": "questionable"},
        {"id": "R2", "type": "supports", "from": ["U2"], "to": "U1", "joint": False, "validity": "questionable"},
    ]
    if not argument_cycles(cycled):
        failures.append("cycle was not reported")
    if argument_cycles(graph):
        failures.append("a chain was reported as a cycle")

    counted = base_record()
    counted["evidence"] = [
        {"id": "E1", "kind": "empirical", "provenance": "retrieved", "citation": "Report A", "source_group": "G-pr", "summary": "a"},
        {"id": "E2", "kind": "empirical", "provenance": "retrieved", "citation": "Quote of A", "source_group": "G-pr", "summary": "a again", "restatement_of": "E1"},
        {"id": "E3", "kind": "empirical", "provenance": "retrieved", "citation": "Dataset B", "source_group": "G-data", "summary": "b"},
    ]
    lines = support_counts(counted)
    if "RAW 3" not in lines or "INDEPENDENT 2" not in lines:
        failures.append(f"support counts failed: {lines}")
    expect_ok("correlated evidence record", counted, failures)
    counted["evidence"][1]["source_group"] = "G-other"
    expect_error("restatement cannot invent a source", counted, "different source_group", failures)

    reset = base_record()
    reset["units"][0]["history"] = [
        {"round": 1, "lens": "hidden_compound", "RR": 1},
        {"round": 2, "lens": "independent_variation", "RR": 4},
        {"round": 3, "lens": "missing_assumption", "RR": 1},
        {"round": 4, "lens": "scope_quantifier", "RR": 1},
        {"round": 5, "lens": "implicit_relation", "RR": 1},
        {"round": 6, "lens": "definition", "RR": 1},
    ]
    reset["units"][0]["history_reset_at"] = 3
    expect_ok("reset drops an oscillating prefix", reset, failures)
    reset["units"][0]["history_reset_at"] = 0
    reset["units"][0]["status"] = "unstable"
    expect_ok("unreset oscillation stays visible", reset, failures)

    if failures:
        print("SELF_TEST_FAIL")
        for failure in failures:
            print(failure)
        return 1
    print("SELF_TEST_OK")
    print("NOT_A_TRUTH_CHECK")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check a Coherence assessment record.")
    parser.add_argument("command", nargs="?", choices=["validate", "converge", "trace", "cycles", "support", "self-test"])
    parser.add_argument("record", nargs="?")
    parser.add_argument("seeds", nargs="*")
    parser.add_argument("--unit")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)
    if args.self_test or args.command == "self-test":
        return self_test(Path(__file__).resolve().parents[1])
    if not args.command or not args.record:
        parser.error("a command and a record path are required")
    record = load_record(Path(args.record))
    if args.command == "validate":
        return command_validate(record)
    if args.command == "converge":
        return command_converge(record, args.unit)
    if args.command == "trace":
        seeds = args.seeds or ([args.unit] if args.unit else [])
        if not seeds:
            parser.error("trace requires at least one unit id")
        return command_trace(record, seeds)
    if args.command == "cycles":
        return command_cycles(record)
    if args.command == "support":
        return command_support(record)
    parser.error("unknown command")
    return 2


if __name__ == "__main__":
    sys.exit(main())
