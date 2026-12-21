#!/usr/bin/env python3
"""Independent tests for coherence_check.py (complements its built-in self-test).

Run from scripts/:  python3 -m unittest -v test_coherence_check
"""
import copy
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import coherence_check as cc  # noqa: E402

CFG = dict(cc.DEFAULT_CONFIG)
SCRIPT = os.path.join(HERE, "coherence_check.py")


def S(v, why="j"):
    return {"score": v, "why": why, "conf": "med"}


def red(rr=1, cp=1, sa=1, ab=1, ud=1):
    return {"RR": S(rr), "CP": S(cp), "SA": S(sa), "AB": S(ab), "UD": S(ud)}


def hist(*pairs):
    return [{"round": i + 1, "lens": l, "RR": v} for i, (l, v) in enumerate(pairs)]


BASE = {
    "schema_version": "1.0",
    "inquiry": {"question": "Q?", "target": "U1", "scope": "s", "out_of_scope": []},
    "config": dict(CFG),
    "premises": [{"id": "A1", "text": "selection is not the cause", "class": "assumption",
                  "designated_by": "analysis"}],
    "units": [
        {"id": "U1", "parent": None, "original": "o", "analytical": "a", "type": "claim",
         "origin": "supplied", "status": "decomposed", "reducibility": red(4, 3, 2, 2, 2),
         "reconstruction_check": {"ok": True, "note": "n"}},
        {"id": "U1.1", "parent": "U1", "original": "o1", "analytical": "a1", "type": "observation",
         "origin": "supplied", "status": "primitive", "reducibility": red(0, 1, 2, 2, 1),
         "history": hist(("hidden_compound", 1), ("scope_quantifier", 1), ("obs_interp_concl", 0))},
        {"id": "U1.2", "parent": "U1", "original": "o2", "analytical": "a2", "type": "relationship",
         "origin": "inferred", "status": "open", "reducibility": red(3, 2, 1, 4, 4),
         "assumptions": ["A1"]},
    ],
    "evidence": [],
    "relations": [
        {"id": "I1", "type": "infers", "from": ["U1.1", "U1.2"], "to": "U1", "joint": True,
         "validity": "valid"},
    ],
    "regions": [],
    "global": {"coherence": {}, "coverage_gaps": ["g"]},
    "verdict": {"status": "unresolved", "conditional_on": [], "stop_reason": "resource_limit",
                "summary": "s"},
    "deferred": [],
    "assessment_log": [],
}


def rec(**over):
    r = copy.deepcopy(BASE)
    r.update(over)
    return r


def errs(r):
    return cc.validate(r).errors


def warns(r):
    return cc.validate(r).warnings


def has(msgs, needle):
    return any(needle in m for m in msgs)


def unit(r, uid):
    return next(u for u in r["units"] if u["id"] == uid)


class Converge(unittest.TestCase):
    def cls(self, h, reset=0, cfg=CFG):
        return cc.classify_history(h, reset, cfg, cc.Report(), "U")

    def test_converged(self):
        self.assertEqual(self.cls(hist(("hidden_compound", 2), ("scope_quantifier", 1),
                                       ("obs_interp_concl", 1), ("definition", 0))), "converged")

    def test_stable_high_is_not_convergence(self):
        self.assertEqual(self.cls(hist(("hidden_compound", 3), ("missing_assumption", 3),
                                       ("independent_variation", 3))), "stable_high")

    def test_oscillating(self):
        self.assertEqual(self.cls(hist(("hidden_compound", 1), ("missing_assumption", 3),
                                       ("independent_variation", 1), ("definition", 3))), "oscillating")

    def test_single_reversal_blocks_later_low_scores(self):
        h = hist(("hidden_compound", 1), ("definition", 3), ("scope_quantifier", 1),
                 ("counterexample", 1), ("missing_assumption", 0))
        self.assertEqual(self.cls(h), "oscillating")

    def test_reset_past_reversal_allows_convergence(self):
        h = hist(("hidden_compound", 1), ("definition", 3), ("scope_quantifier", 1),
                 ("counterexample", 1), ("missing_assumption", 0))
        self.assertEqual(self.cls(h, reset=2), "converged")

    def test_unknown(self):
        self.assertEqual(self.cls(hist(("definition", 1), ("scope_quantifier", "?"),
                                       ("hidden_compound", 1))), "unknown")

    def test_lens_repeat(self):
        self.assertEqual(self.cls(hist(("hidden_compound", 1), ("hidden_compound", 1),
                                       ("hidden_compound", 1))), "lens_repeat")

    def test_insufficient(self):
        self.assertEqual(self.cls(hist(("hidden_compound", 3), ("definition", 2))),
                         "insufficient_rounds")

    def test_reset_discards_old_rounds(self):
        h = hist(("hidden_compound", 1), ("definition", 1), ("scope_quantifier", 0),
                 ("counterexample", 1))
        self.assertEqual(self.cls(h, reset=2), "insufficient_rounds")

    def test_score_objects_in_history(self):
        h = [{"lens": "hidden_compound", "RR": S(1)}, {"lens": "definition", "RR": S(0)},
             {"lens": "counterexample", "RR": S(1)}]
        self.assertEqual(self.cls(h), "converged")


class Validate(unittest.TestCase):
    def test_base_valid(self):
        self.assertEqual(errs(rec()), [])

    def test_primitive_needs_convergence(self):
        r = rec()
        unit(r, "U1.1")["history"] = hist(("hidden_compound", 3), ("definition", 3),
                                          ("scope_quantifier", 3))
        unit(r, "U1.1")["reducibility"]["RR"] = S(3)
        self.assertTrue(has(errs(r), "cannot be primitive"))

    def test_primitive_blocked_by_open_splits(self):
        r = rec()
        unit(r, "U1.1")["open_splits"] = ["by study"]
        self.assertTrue(has(errs(r), "open_splits"))

    def test_oscillating_must_be_unstable(self):
        r = rec()
        unit(r, "U1.2")["history"] = hist(("hidden_compound", 1), ("definition", 3),
                                          ("scope_quantifier", 1))
        self.assertTrue(has(errs(r), "status must be unstable"))
        unit(r, "U1.2")["status"] = "unstable"
        self.assertEqual(errs(r), [])

    def test_resource_stopped_is_not_primitive(self):
        r = rec()
        unit(r, "U1.2").update(status="resource_stopped",
                               history=hist(("hidden_compound", 3), ("definition", 2)))
        self.assertEqual(errs(r), [])

    def test_fixed_requires_user(self):
        r = rec()
        r["premises"].append({"id": "F1", "text": "t", "class": "fixed",
                              "designated_by": "source", "scope_notes": ""})
        r["verdict"]["conditional_on"] = ["F1"]
        self.assertTrue(has(errs(r), "designated_by is not user"))

    def test_verdict_conditional_on_fixed(self):
        r = rec()
        r["premises"].append({"id": "F1", "text": "t", "class": "fixed",
                              "designated_by": "user", "scope_notes": ""})
        self.assertTrue(has(errs(r), "conditional_on must list every fixed premise"))
        r["verdict"]["conditional_on"] = ["F1"]
        self.assertEqual(errs(r), [])

    def test_supported_with_fixed_is_error(self):
        r = rec()
        r["premises"].append({"id": "F1", "text": "t", "class": "fixed",
                              "designated_by": "user", "scope_notes": ""})
        r["verdict"].update(conditional_on=["F1"], status="supported")
        self.assertTrue(has(errs(r), "cannot use bare status supported"))

    def test_conditional_status_needs_fixed(self):
        r = rec()
        r["verdict"]["status"] = "conditionally_supported"
        self.assertTrue(has(errs(r), "requires fixed premises"))

    def test_infers_must_be_joint(self):
        r = rec()
        r["relations"][0]["joint"] = False
        self.assertTrue(has(errs(r), "infers must be joint"))

    def test_subset_of_joint_cannot_be_valid_alone(self):
        r = rec()
        r["relations"].append({"id": "R2", "type": "supports", "from": ["U1.1"], "to": "U1",
                               "validity": "valid"})
        self.assertTrue(has(errs(r), "proper subset of a joint inference"))

    def test_joint_inconsistency_rules(self):
        r = rec()
        r["relations"].append({"id": "R9", "type": "jointly_inconsistent",
                               "from": ["U1.1", "U1.2"], "to": "U1", "validity": "invalid"})
        self.assertTrue(has(errs(r), "at least three members"))

    def test_missing_reducibility_dim(self):
        r = rec()
        del unit(r, "U1.2")["reducibility"]["UD"]
        self.assertTrue(has(errs(r), "reducibility.UD is required"))

    def test_score_range(self):
        r = rec()
        unit(r, "U1.2")["reducibility"]["RR"] = 6
        self.assertTrue(has(errs(r), "must be in 0-5"))

    def test_unknown_allowed_na_not_for_reducibility(self):
        r = rec()
        unit(r, "U1.2")["reducibility"]["SA"] = "?"
        self.assertEqual(errs(r), [])
        unit(r, "U1.2")["reducibility"]["SA"] = "n/a"
        self.assertTrue(has(errs(r), "cannot be n/a"))

    def test_high_assumption_burden_needs_assumptions(self):
        r = rec()
        unit(r, "U1.2")["assumptions"] = []
        self.assertTrue(has(errs(r), "assumption burden is 4"))

    def test_generated_needs_gap_and_decision(self):
        r = rec()
        r["units"].append({"id": "H1", "original": "o", "analytical": "a", "type": "bridge",
                           "origin": "generated", "status": "open", "reducibility": red()})
        e = errs(r)
        self.assertTrue(has(e, "names no gap"))
        self.assertTrue(has(e, "generated decision"))

    def test_retained_needs_supporting_evidence(self):
        r = rec()
        r["units"].append({"id": "H1", "original": "o", "analytical": "a", "type": "bridge",
                           "origin": "generated", "status": "open", "reducibility": red(),
                           "gap": "g", "decision": "retained"})
        self.assertTrue(has(errs(r), "retained without supporting_evidence"))
        unit(r, "H1")["supporting_evidence"] = ["E1"]
        self.assertTrue(has(errs(r), "is not an evidence id"))
        r["evidence"] = [{"id": "E1", "kind": "deduction", "provenance": "inferred",
                          "source_group": "g1"}]
        self.assertEqual(errs(r), [])

    def test_config_rules(self):
        self.assertTrue(has(errs(rec(config=dict(CFG, required_rounds=1))), "required_rounds"))
        self.assertTrue(has(errs(rec(config=dict(CFG, require_distinct_lenses=False))),
                            "require_distinct_lenses must be true"))

    def test_coverage_gaps_required(self):
        r = rec()
        r["global"] = {}
        self.assertTrue(has(errs(r), "coverage_gaps must be a list"))

    def test_coverage_gap_blocks_supported(self):
        r = rec()
        r["verdict"]["status"] = "supported"
        self.assertTrue(has(errs(r), "coverage gaps or external conflicts"))

    def test_invalid_relation_blocks_supported(self):
        r = rec()
        r["global"]["coverage_gaps"] = []
        r["verdict"]["status"] = "supported"
        r["relations"][0]["validity"] = "invalid"
        self.assertTrue(has(errs(r), "invalid relation blocks"))

    def test_evidence_source_group_required(self):
        r = rec(evidence=[{"id": "E1", "kind": "empirical", "provenance": "supplied"}])
        self.assertTrue(has(errs(r), "requires source_group"))

    def test_restatement_must_share_group(self):
        r = rec(evidence=[
            {"id": "E1", "kind": "empirical", "provenance": "supplied", "source_group": "a"},
            {"id": "E2", "kind": "empirical", "provenance": "supplied", "source_group": "b",
             "restatement_of": "E1"}])
        self.assertTrue(has(errs(r), "different source_group"))

    def test_decomposed_needs_children(self):
        r = rec()
        unit(r, "U1.2")["status"] = "decomposed"
        self.assertTrue(has(errs(r), "has no children"))

    def test_dangling_relation(self):
        r = rec()
        r["relations"][0]["from"].append("U9")
        self.assertTrue(has(errs(r), "U9 does not exist"))

    def test_relation_may_reference_deferred_item(self):
        r = rec(deferred=[{"id": "X1", "what": "sector trend", "why": "resource"}])
        r["relations"].append({"id": "R7", "type": "qualifies", "from": ["X1"], "to": "U1",
                               "validity": "?"})
        self.assertEqual(errs(r), [])

    def test_relation_needs_validity(self):
        r = rec()
        del r["relations"][0]["validity"]
        self.assertTrue(has(errs(r), "validity is invalid"))

    def test_duplicate_ids(self):
        r = rec(evidence=[{"id": "U1", "kind": "empirical", "provenance": "supplied",
                           "source_group": "g"}])
        self.assertTrue(has(errs(r), "duplicate id U1"))

    def test_log_cause_required(self):
        r = rec(assessment_log=[{"round": 1, "changes": [{"id": "U1", "field": "x",
                                                          "from": 1, "to": 2}]}])
        self.assertTrue(has(errs(r), "cause"))

    def test_critical_weak_link_reported(self):
        r = rec()
        unit(r, "U1.2")["coherence"] = {"local": {"A": S(1), "C": S(3)}}
        unit(r, "U1.2")["weight"] = {"criticality": 5, "alternative_support": [],
                                     "removal_effect": "x"}
        self.assertTrue(has(warns(r), "CRITICAL_WEAK U1.2"))

    def test_invalid_inference_is_critical(self):
        r = rec()
        r["relations"][0].update(validity="invalid", weight={"criticality": 5})
        self.assertTrue(has(warns(r), "CRITICAL_WEAK I1"))


class Graph(unittest.TestCase):
    def test_trace_propagates_to_target(self):
        res = cc.affected(rec(), ["U1.2"])
        self.assertIn("U1", res["affected"])
        self.assertIn("I1", res["relations"])
        self.assertEqual(res["verdict"], ["verdict"])
        # sibling reached via parent: decomposition reopens, stopping judgement rechecked
        self.assertIn("U1.1", res["recheck"])

    def test_trace_follows_assumptions(self):
        self.assertIn("U1.2", cc.affected(rec(), ["A1"])["affected"])

    def test_trace_depends_on_direction(self):
        r = rec()
        r["units"].append({"id": "U2", "original": "o", "analytical": "a", "type": "claim",
                           "origin": "supplied", "status": "open", "reducibility": red()})
        r["relations"].append({"id": "R2", "type": "depends_on", "from": ["U2"], "to": "U1.2",
                               "validity": "valid"})
        self.assertIn("U2", cc.affected(r, ["U1.2"])["affected"])
        self.assertNotIn("U1.2", cc.affected(r, ["U2"])["affected"])

    def test_cycles(self):
        r = rec()
        r["relations"] += [
            {"id": "R1", "type": "supports", "from": ["U1.1"], "to": "U1.2", "validity": "valid"},
            {"id": "R2", "type": "supports", "from": ["U1.2"], "to": "U1.1", "validity": "valid"},
        ]
        cyc = [c for c in cc.argument_cycles(r) if "U1.1" in c and "U1.2" in c]
        self.assertEqual(len(cyc), 1)

    def test_depends_on_plus_support_is_not_a_cycle(self):
        r = rec()
        r["relations"] += [
            {"id": "R1", "type": "depends_on", "from": ["U1.2"], "to": "U1.1", "validity": "valid"},
            {"id": "R2", "type": "supports", "from": ["U1.1"], "to": "U1.2", "validity": "valid"},
        ]
        self.assertEqual([c for c in cc.argument_cycles(r) if "U1.1" in c and "U1.2" in c], [])

    def test_no_cycle_from_alternative(self):
        r = rec()
        r["relations"].append({"id": "R1", "type": "alternative_to", "from": ["U1.1"],
                               "to": "U1.2", "validity": "?"})
        self.assertEqual([c for c in cc.argument_cycles(r) if "U1.1" in c], [])

    def test_support_correlated_per_target(self):
        r = rec(evidence=[{"id": f"E{i}", "kind": "empirical", "provenance": "supplied",
                           "source_group": "press" if i < 5 else "data"} for i in range(1, 6)])
        r["relations"].append({"id": "R5", "type": "evidence_for",
                               "from": ["E1", "E2", "E3", "E4", "E5"], "to": "U1.2",
                               "validity": "valid"})
        self.assertIn("TARGET U1.2 RAW 5 INDEPENDENT 2 CORRELATED", cc.support_counts(r))


class CLI(unittest.TestCase):
    def run_cli(self, r, *args):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
            json.dump(r, fh)
            path = fh.name
        try:
            return subprocess.run([sys.executable, SCRIPT, args[0], path, *args[1:]],
                                  capture_output=True, text=True)
        finally:
            os.unlink(path)

    def test_validate_exit_codes(self):
        self.assertEqual(self.run_cli(rec(), "validate").returncode, 0)
        bad = rec()
        bad["global"] = {}
        self.assertEqual(self.run_cli(bad, "validate").returncode, 1)

    def test_converge_reports_class(self):
        self.assertIn("CLASS U1.1 converged", self.run_cli(rec(), "converge").stdout)

    def test_trace_reports_recheck(self):
        self.assertIn("RECHECK_STOPPING U1.1", self.run_cli(rec(), "trace", "U1.2").stdout)

    def test_builtin_self_test(self):
        p = subprocess.run([sys.executable, SCRIPT, "self-test"], capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("SELF_TEST_OK", p.stdout)


if __name__ == "__main__":
    unittest.main()
