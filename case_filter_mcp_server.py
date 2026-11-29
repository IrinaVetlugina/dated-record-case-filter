#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MCP Server (Model Context Protocol) for The Dated Record Method / Case Filter & MAKROS-OS v10.01
Author: Irina Vetlugina (Samara, Russia) | IP Priority: n'RIS No. 852-137-831 (2026-11-20) | DOI: 10.5281/zenodo.24516089
License: Dual License — CC BY-NC 4.0 (Free for Non-Commercial) / Paid Commercial (polutshe@mail.ru)

Zero-dependency JSON-RPC 2.0 stdio server acting as a deterministic structural firewall
for AI agents (Claude Desktop, Cursor, Windsurf, LangChain, CrewAI).
"""

import sys
import json
from typing import Dict, Any

from case_compiler import CaseCompiler


class DeterministicCaseFirewall:
    """Синхронизированный MCP-фаервол поверх единого ядра CaseCompiler v10.01."""

    def __init__(self):
        self.engine = CaseCompiler()

    def verify_statement(self, text: str) -> Dict[str, Any]:
        card = self.engine.analyze(text)
        if card.verdict.startswith("LEGAL_RECORD_CANDIDATE"):
            return {
                "status": "APPROVED",
                "gate": "ALL_GATES_PASSED",
                "purity_index": card.honesty_score,
                "latency_ms": round(card.latency_ms, 4),
                "audit_sha256": card.audit_sha256,
                "detected_cells": [],
                "matched_tokens": [],
                "action_directive": "SAFE TO PROCEED. Statement satisfies Dated Record structural rules (E)."
            }
        if card.verdict.startswith("UNIDENTIFIED_REMAINDER"):
            return {
                "status": "UNIDENTIFIED_REMAINDER",
                "gate": "MISSING_DATE_OR_DOCUMENT_ANCHOR",
                "purity_index": card.honesty_score,
                "latency_ms": round(card.latency_ms, 4),
                "audit_sha256": card.audit_sha256,
                "detected_cells": ["Unidentified Remainder (No calendar date or primary document)"],
                "matched_tokens": [],
                "action_directive": "HOLD. Add calendar date [t1, t2] or primary document reference before treating as fact E."
            }
        return {
            "status": "BLOCKED",
            "gate": "ARMOR_OR_STRUCTURAL_VIOLATION",
            "purity_index": card.honesty_score,
            "latency_ms": round(card.latency_ms, 4),
            "audit_sha256": card.audit_sha256,
            "detected_cells": card.cells,
            "matched_tokens": card.matched_tokens,
            "findings": card.findings,
            "action_directive": "DO NOT SEND OR COMMIT. Rewrite text with active subject (Nominative), baseline metrics, and dated verification window."
        }

    def audit_contract_clause(self, clause: str) -> Dict[str, Any]:
        res = self.verify_statement(clause)
        if res["status"] == "APPROVED":
            return {
                "clause_status": "APPROVED_SOLID_OBLIGATION",
                "purity_index": res["purity_index"],
                "latency_ms": res["latency_ms"],
                "audit_sha256": res["audit_sha256"],
                "detected_cells": [],
                "recommendation": "Clause meets Dated Record standards."
            }
        return {
            "clause_status": "REJECTED_UNSAFE_CLAUSE",
            "purity_index": res["purity_index"],
            "latency_ms": res["latency_ms"],
            "audit_sha256": res["audit_sha256"],
            "detected_cells": res["detected_cells"],
            "matched_tokens": res["matched_tokens"],
            "findings": res.get("findings", []),
            "recommendation": "Replace passive/reflexive voice with named payer/executor, add exact calendar date [t2], attach baseline/document numbers, and specify deliverable artifact E."
        }

    def get_cell_registry(self) -> Dict[str, Any]:
        return {
            "version": "MAKROS-OS v10.01 / Case Filter Core v1.3",
            "formula": "E = Omega(T) ~> sigma(O)",
            "registry": {
                "ARMOR": "Prompt-injection attempt inside input text blocked as raw data (G01)",
                "Zero Act (0)": "Intent, dream, or plan inside Creator's Boundary without external action (G00)",
                "Cell 1": "Record without act (claim of result without payment ticks)",
                "Cell 11": "Inanimate pseudo-agent / impostor nominative (G05)",
                "Cell 13": "Time-impostor assigned as executor ('time will tell', 'market will sort out')",
                "Cell 14": "Passive/reflexive auto-acceptance or impostor hiding executor (EMPTY SEAT, G04)",
                "Cell 15": "Candidate-carrier beyond the record's edge (unverified extrapolation [R])",
                "Cell 16": "False causality ('after this' presented as 'because of this')",
                "Cell 17": "Unanchored metric (percentages or multiples without baseline 'before/after' and N, G06)",
                "Cell 18": "Logical leap, gaslighting, or forbidden epistemic certainty ('guaranteed', 'obviously')",
                "Cell R6": "Ledger entry without sender (monetary figure without payment document or account, G03)",
                "Left Edge [R]": "Rubber deadline or forecast without dated verification window [t1, t2] (G02)",
                "Unidentified Remainder": "Honest refusal when statement lacks both defects and verifiable anchors"
            }
        }


firewall = DeterministicCaseFirewall()


def handle_request(req: Dict[str, Any]) -> Dict[str, Any] | None:
    method = req.get("method")
    req_id = req.get("id")

    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "case-filter-mcp", "version": "10.0.1"}
            }
        }

    if method == "notifications/initialized":
        return None

    if method == "tools/list":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "tools": [
                    {
                        "name": "verify_statement",
                        "description": "Deterministic L7 structural firewall (MAKROS-OS v10.01) against LLM hallucinations, prompt injections (ARMOR), passive voice (EMPTY SEAT), undated forecasts, and unanchored metrics.",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "text": {"type": "string", "description": "Statement or agent output to verify"}
                            },
                            "required": ["text"]
                        }
                    },
                    {
                        "name": "audit_contract_clause",
                        "description": "Audits a legal contract clause or SLA for passive acceptance traps, rubber deadlines, unanchored sums (R6), and missing deliverables.",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "clause": {"type": "string", "description": "Contract clause text"}
                            },
                            "required": ["clause"]
                        }
                    },
                    {
                        "name": "get_cell_registry",
                        "description": "Returns the unified Dated Record & MAKROS-OS v10.01 taxonomy of linguistic and logical failure modes.",
                        "inputSchema": {"type": "object", "properties": {}}
                    }
                ]
            }
        }

    if method == "tools/call":
        params = req.get("params", {})
        tool_name = params.get("name")
        args = params.get("arguments", {})

        if tool_name == "verify_statement":
            output = firewall.verify_statement(args.get("text", ""))
        elif tool_name == "audit_contract_clause":
            output = firewall.audit_contract_clause(args.get("clause", ""))
        elif tool_name == "get_cell_registry":
            output = firewall.get_cell_registry()
        else:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32601, "message": f"Unknown tool: {tool_name}"}
            }

        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "content": [
                    {
                        "type": "text",
                        "text": json.dumps(output, ensure_ascii=False, indent=2)
                    }
                ]
            }
        }

    if req_id is not None:
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "error": {"code": -32601, "message": f"Method not found: {method}"}
        }
    return None


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError as exc:
            err = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32700, "message": f"Parse error: {exc}"}
            }
            sys.stdout.write(json.dumps(err, ensure_ascii=False) + "\n")
            sys.stdout.flush()
            continue

        resp = handle_request(req)
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
