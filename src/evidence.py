"""Fail-closed evidence checks; no detector or memory-scheduling implementation."""
import hashlib
import math
from pathlib import Path


def check_record(record, root):
    root = Path(root).resolve()
    kind = record.get("kind")
    if kind not in {"preparation", "host_check", "simulation", "board_measurement"}:
        raise ValueError("Unknown evidence kind")
    status = record.get("status")
    if status not in {"planned", "failed", "completed"}:
        raise ValueError("Unknown status")
    artifacts = record.get("artifacts", [])
    if status == "completed" and not artifacts:
        raise ValueError("Completed work requires artifacts")
    if status == "planned" and record.get("measurements"):
        raise ValueError("Planned work cannot contain measurement results")
    seen = set()
    for artifact in artifacts:
        rel = artifact["path"]
        path = (root / rel).resolve()
        if Path(rel).is_absolute() or not path.is_relative_to(root) or path in seen:
            raise ValueError("Unsafe or duplicate evidence path")
        seen.add(path)
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest != artifact["sha256"]:
            raise ValueError("Artifact hash mismatch")
    if kind == "board_measurement" and status == "completed":
        hardware = record.get("hardware", {})
        if not all(hardware.get(k) for k in ("board", "toolchain", "memory_regions")):
            raise ValueError("Board measurement lacks hardware/toolchain/regions")
        values = record.get("measurements", {})
        for key in ("peak_ram_bytes", "cycles"):
            value = values.get(key)
            if (isinstance(value, bool) or not isinstance(value, (int, float))
                    or not math.isfinite(value) or value < 0):
                raise ValueError("Missing or invalid board result: " + key)
        if "energy_joules" in values and not hardware.get("energy_instrument"):
            raise ValueError("Energy result needs an instrument")
    return True


def readiness(study):
    if study.get("paper", {}).get("arxiv_id") != "2303.03611v1":
        raise ValueError("Wrong target paper")
    seeds = study.get("proposed_training_seeds", [])
    if len(set(seeds)) < 3 or any(type(seed) is not int for seed in seeds):
        raise ValueError("Declare at least three distinct integer seeds")
    missing = list(study.get("unresolved", []))
    if not study.get("frozen"):
        missing.append("Protocol is not frozen")
    dataset = study.get("candidate_dataset", {})
    if not dataset.get("selected_file") or not dataset.get("paper_subset_identity_verified"):
        missing.append("Exact dataset subset is unverified")
    hashes = [dataset.get("selected_file_sha256"), dataset.get("split_manifest_sha256")]
    hashes += [study.get(k) for k in ("graph_manifest_sha256", "environment_lock_sha256",
                                      "training_and_scoring_protocol_sha256")]
    if not all(isinstance(h, str) and len(h) == 64
               and all(c in "0123456789abcdef" for c in h) for h in hashes):
        missing.append("Data, graph, environment or scoring hashes are missing")
    return {"preparation_valid": True, "scientific_reproduction_ready": not missing,
            "scope": "Preparation checks only; no model or board result verified",
            "blockers": missing}
