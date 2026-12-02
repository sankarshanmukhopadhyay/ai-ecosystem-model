"""Test model projection boundaries and the canonical Australian inquiry path."""
import sys
import json
import subprocess
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from analyze_ecosystem import jurisdiction_projection


class JurisdictionProjectionTests(unittest.TestCase):
    def setUp(self):
        self.nodes = {
            "A": {"jurisdictions": ["eu", "apac"]},
            "B": {"jurisdictions": ["global"]},
            "C": {"jurisdictions": ["multi_jurisdictional"]},
            "D": {"jurisdictions": ["us"]},
        }

    def edge(self, identity, source="A", target="B", **kwargs):
        return {"id": identity, "from": source, "to": target,
                "relation_kind": "statutory_mandate", **kwargs}

    def test_explicit_inclusion_and_exclusion(self):
        edges = [self.edge("EU", jurisdictions=["eu"]),
                 self.edge("US", jurisdictions=["us"])]
        result = jurisdiction_projection(self.nodes, edges, "eu")
        self.assertEqual(["included", "excluded"], [e["status"] for e in result["edges"]])

    def test_unscoped_common_endpoint_and_disjoint_endpoint(self):
        edges = [self.edge("COMMON"), self.edge("DISJOINT", target="D")]
        result = jurisdiction_projection(self.nodes, edges, "apac")
        self.assertEqual(["included", "excluded"], [e["status"] for e in result["edges"]])
        self.assertEqual("common endpoint scope (unscoped edge)", result["edges"][0]["basis"])

    def test_broad_endpoint_is_ambiguous_without_explicit_edge_scope(self):
        edges = [self.edge("UNKNOWN", target="C"),
                 self.edge("SCOPED", target="C", jurisdictions=["eu"])]
        result = jurisdiction_projection(self.nodes, edges, "eu")
        self.assertEqual(["ambiguous", "included"], [e["status"] for e in result["edges"]])
        self.assertEqual(["included", "ambiguous"], result["edges"][1]["endpoint_scopes"])

    def test_broad_apac_does_not_claim_australian_law(self):
        result = jurisdiction_projection(self.nodes, [], "apac")
        self.assertIn("country-specific law", result["scope_note"])


    def test_uncertain_explicit_scope_is_not_excluded(self):
        edges = [self.edge("BROAD", jurisdictions=["multi_jurisdictional"]),
                 self.edge("EMPTY", jurisdictions=[]),
                 self.edge("CONTRADICTED", target="D", jurisdictions=["multi_jurisdictional"])]
        rows = jurisdiction_projection(self.nodes, edges, "eu")["edges"]
        self.assertEqual(["ambiguous", "ambiguous", "excluded"], [r["status"] for r in rows])

    def test_cli_real_model_both_directions_and_failure_cases(self):
        root = Path(__file__).resolve().parents[1]
        cmd = [sys.executable, "scripts/analyze_ecosystem.py", "projection", "--jurisdiction", "apac"]
        for source, target, edge, kind, normative in [
            ("N_REGULATOR", "N_FRONTIER_LAB", "E_REG_TO_LAB_GPAI", "statutory_mandate", "binding"),
            ("N_FRONTIER_LAB", "N_REGULATOR", "E_LAB_TO_REG_INCIDENT", "data_flow", None),
        ]:
            proc = subprocess.run(cmd + ["--from", source, "--to", target, "--json"], cwd=root, text=True, capture_output=True, check=True)
            rows = json.loads(proc.stdout)["edges"]
            self.assertEqual([(edge, "excluded", kind, normative)], [(r["edge_id"], r["status"], r["relation_kind"], r["normative_status"]) for r in rows])
        for extra in (["--from", "N_UNKNOWN"], ["--bad"], ["missing.yaml"], ["assurance", "--json"], ["--remove", "N_FRONTIER_LAB"]):
            proc = subprocess.run(cmd + extra, cwd=root, text=True, capture_output=True)
            self.assertNotEqual(0, proc.returncode, extra)

    def test_canonical_regulator_frontier_lab(self):
        model = yaml.safe_load((Path(__file__).resolve().parents[1] / "model/ai_ecosystem.yaml").read_text())
        nodes = {n["id"]: n for n in model["nodes"]}
        result = jurisdiction_projection(nodes, model["edges"], "apac", "N_REGULATOR", "N_FRONTIER_LAB")
        self.assertEqual([("E_REG_TO_LAB_GPAI", "excluded")],
                         [(e["edge_id"], e["status"]) for e in result["edges"]])


if __name__ == "__main__":
    unittest.main()
