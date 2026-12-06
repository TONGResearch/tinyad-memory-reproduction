"""Evidence integrity and scope checks use synthetic fixtures, not study results."""
import hashlib
import importlib.util
from pathlib import Path
import tempfile
import unittest

root = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("evidence", root / "src/evidence.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class EvidenceTests(unittest.TestCase):
    def test_completed_without_file_rejected(self):
        with self.assertRaises(ValueError):
            module.check_record({"kind": "preparation", "status": "completed"}, root)

    def test_planned_measurement_rejected(self):
        with self.assertRaises(ValueError):
            module.check_record({"kind": "simulation", "status": "planned", "measurements": {"ram": 0}}, root)

    def test_hash_tampering_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "log.txt"
            path.write_bytes(b"fixture")
            record = {"kind": "host_check", "status": "completed", "artifacts": [
                {"path": "log.txt", "sha256": hashlib.sha256(b"fixture").hexdigest()}]}
            self.assertTrue(module.check_record(record, tmp))
            path.write_bytes(b"changed")
            with self.assertRaises(ValueError):
                module.check_record(record, tmp)

    def test_board_claim_without_method_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "log").write_bytes(b"fixture")
            record = {"kind": "board_measurement", "status": "completed", "artifacts": [
                {"path": "log", "sha256": hashlib.sha256(b"fixture").hexdigest()}]}
            with self.assertRaises(ValueError):
                module.check_record(record, tmp)

    def test_path_escape_rejected(self):
        with self.assertRaises(ValueError):
            module.check_record({"kind": "preparation", "status": "failed", "artifacts": [
                {"path": "../outside", "sha256": "0"*64}]}, root)

    def test_no_readiness_from_removing_unresolved_only(self):
        study = {"paper": {"arxiv_id": "2303.03611v1"}, "proposed_training_seeds": [17, 42, 2026],
                 "frozen": True, "unresolved": []}
        self.assertFalse(module.readiness(study)["scientific_reproduction_ready"])

    def test_wrong_paper_rejected(self):
        with self.assertRaises(ValueError):
            module.readiness({"paper": {"arxiv_id": "2106.07597"}})

    def test_three_distinct_seeds_required(self):
        with self.assertRaises(ValueError):
            module.readiness({"paper": {"arxiv_id": "2303.03611v1"},
                              "proposed_training_seeds": [17, 17, 17]})


if __name__ == "__main__":
    unittest.main()
