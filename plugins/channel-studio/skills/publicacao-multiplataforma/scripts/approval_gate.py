"""approval — evidence-based human approval checklist for a manual-publication kit.

This file ONLY evaluates a supplied review record. It never invents approval,
renders media, posts a video or writes a connected Sheet.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

GATES = (
    "roteiro", "fatos_fontes", "titulo_thumbnail", "direitos_midias",
    "video_render", "qa_visual", "qa_audio", "legendas", "kit_textual"
)


def evaluate(record: dict) -> dict:
    if not isinstance(record, dict):
        raise ValueError("Review record must be an object")
    production_id = record.get("production_id")
    if not isinstance(production_id, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,95}", production_id):
        raise ValueError("Valid production ID required")
    mode = record.get("mode", "normal")
    if mode not in ("normal", "automatico"):
        raise ValueError("Unknown production mode")
    revision = record.get("package_fingerprint")
    if not isinstance(revision, str) or not revision.strip():
        raise ValueError("Current package fingerprint required")
    captions_required = record.get("captions_required")
    if type(captions_required) is not bool:
        raise ValueError("Declare whether captions are required")
    gates = record.get("gates")
    if not isinstance(gates, dict) or set(gates) != set(GATES):
        raise ValueError("All nine distinct review gates must be present")
    issues = []
    for name in GATES:
        gate = gates[name]
        if not isinstance(gate, dict) or set(gate) != {"status", "evidence", "package_fingerprint"}:
            raise ValueError(f"Gate {name} must have status, evidence and package fingerprint")
        if gate["status"] not in ("APROVADO", "PENDENTE", "REPROVADO", "NAO_APLICAVEL"):
            raise ValueError(f"Invalid gate state: {name}")
        evidence = gate["evidence"]
        if not isinstance(evidence, str):
            raise ValueError(f"Evidence must be text: {name}")
        status = gate["status"]
        if status == "NAO_APLICAVEL" and (name != "legendas" or captions_required):
            raise ValueError(f"Required gate cannot be skipped: {name}")
        if status in ("APROVADO", "NAO_APLICAVEL") and not evidence.strip():
            raise ValueError(f"Gate requires evidence: {name}")
        if gate["package_fingerprint"] != revision:
            issues.append({"gate": name, "status": "VERSAO_DIVERGENTE"})
        elif status not in ("APROVADO", "NAO_APLICAVEL"):
            issues.append({"gate": name, "status": status})
    decision = record.get("creator_decision")
    if decision is not None:
        if not isinstance(decision, dict) or set(decision) != {"approved", "evidence", "package_fingerprint"}:
            raise ValueError("Invalid creator approval record")
        if type(decision["approved"]) is not bool or not isinstance(decision["evidence"], str):
            raise ValueError("Invalid creator approval decision")
        if decision["approved"] and not decision["evidence"].strip():
            raise ValueError("Human approval without evidence is invalid")
    if mode == "normal":
        if not decision or not decision["approved"] or decision["package_fingerprint"] != revision:
            issues.append({"gate": "criador", "status": "PENDENTE"})
    elif decision and decision["approved"]:
        # The automatic flow does not require or fabricate human approval.
        # Preserve an independently supplied real decision, never infer one.
        pass
    return {
        "status": "KIT_APROVADO_PARA_ENTREGA_MANUAL" if not issues else "REVISAO_PENDENTE",
        "production_id": production_id, "package_fingerprint": revision, "mode": mode, "pending": issues,
        "publication_authorized": False,
        "manual_posting_by_creator": True, "posting_performed": False,
        "sheet_writes_performed": False
    }


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("review_json", type=Path)
    args = p.parse_args()
    result = evaluate(json.loads(args.review_json.read_text(encoding="utf-8")))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
