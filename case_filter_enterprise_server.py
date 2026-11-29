#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Enterprise REST API Server for The Dated Record Method / CaseCompiler v10.01
Author: Irina Vetlugina (Samara, Russia) | IP Priority: n'RIS No. 852-137-831 (2026-11-20) | DOI: 10.5281/zenodo.24516089
License: Dual License — CC BY-NC 4.0 (Free for Non-Commercial) / Paid Commercial (polutshe@mail.ru)

Zero-dependency multi-threaded HTTP server (ThreadingHTTPServer) providing:
  - GET  /health
  - POST /v1/verify  (single text verification)
  - POST /v1/batch   (batch verification up to 500 items)
  - Optional anonymized SHA-256 JSONL audit logging (152-FZ compliant) via CASE_FILTER_AUDIT_LOG
"""

from __future__ import annotations

import os
import json
import time
import argparse
import threading
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any, Dict, List

from case_compiler import CaseCompiler

COMPILER = CaseCompiler()
AUDIT_LOG_PATH = os.environ.get("CASE_FILTER_AUDIT_LOG", "").strip()
_LOG_LOCK = threading.Lock()
MAX_BATCH_SIZE = 500


def write_audit_entry(endpoint: str, result_dict: Dict[str, Any]) -> None:
    if not AUDIT_LOG_PATH:
        return
    entry = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "endpoint": endpoint,
        "audit_sha256": result_dict.get("audit_sha256"),
        "allowed": result_dict.get("allowed"),
        "verdict": result_dict.get("verdict"),
        "purity_score": result_dict.get("purity_score"),
        "latency_ms": result_dict.get("latency_ms"),
        "rules_triggered": [v.get("rule_id") for v in result_dict.get("violations", [])],
    }
    line = json.dumps(entry, ensure_ascii=False) + "\n"
    with _LOG_LOCK:
        with open(AUDIT_LOG_PATH, "a", encoding="utf-8") as fh:
            fh.write(line)


class CaseFilterEnterpriseHandler(BaseHTTPRequestHandler):
    server_version = "CaseCompilerEnterprise/10.0.1"

    def _send_json(self, status_code: int, payload: Dict[str, Any]) -> None:
        body = json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")
        self.end_headers()
        self.wfile.write(body)

    def _read_json_body(self) -> Dict[str, Any]:
        length = int(self.headers.get("Content-Length", "0"))
        if length <= 0:
            return {}
        raw = self.rfile.read(length).decode("utf-8")
        return json.loads(raw)

    def do_OPTIONS(self) -> None:
        self._send_json(200, {"status": "ok"})

    def do_GET(self) -> None:
        if self.path.rstrip("/") == "/health":
            self._send_json(
                200,
                {
                    "status": "healthy",
                    "service": "case-filter-enterprise",
                    "version": "10.0.1",
                    "engine_mode": "morph+fsm" if COMPILER.use_morphology else "fsm-only",
                    "audit_log_enabled": bool(AUDIT_LOG_PATH),
                },
            )
            return
        self._send_json(404, {"error": "Not Found", "path": self.path})

    def do_POST(self) -> None:
        clean_path = self.path.rstrip("/")
        try:
            data = self._read_json_body()
        except Exception as exc:
            self._send_json(400, {"error": f"Invalid JSON payload: {exc}"})
            return

        if clean_path == "/v1/verify":
            text = data.get("text", "")
            if not isinstance(text, str):
                self._send_json(400, {"error": "Field 'text' must be a string."})
                return
            check_fin = bool(data.get("check_financial_anchors", True))
            res = COMPILER.verify(text, check_financial_anchors=check_fin).to_dict()
            write_audit_entry("/v1/verify", res)
            self._send_json(200, res)
            return

        if clean_path == "/v1/batch":
            items = data.get("items")
            if not isinstance(items, list):
                self._send_json(400, {"error": "Field 'items' must be a list of strings."})
                return
            if len(items) > MAX_BATCH_SIZE:
                self._send_json(400, {"error": f"Batch size exceeds limit of {MAX_BATCH_SIZE}."})
                return

            t0 = time.perf_counter()
            check_fin = bool(data.get("check_financial_anchors", True))
            results: List[Dict[str, Any]] = []
            for item in items:
                text = item if isinstance(item, str) else str(item)
                res = COMPILER.verify(text, check_financial_anchors=check_fin).to_dict()
                write_audit_entry("/v1/batch", res)
                results.append(res)

            total_ms = round((time.perf_counter() - t0) * 1000.0, 4)
            self._send_json(
                200,
                {
                    "count": len(results),
                    "total_latency_ms": total_ms,
                    "results": results,
                },
            )
            return

        self._send_json(404, {"error": "Not Found", "path": self.path})

    def log_message(self, format: str, *args: Any) -> None:
        return


def main() -> None:
    parser = argparse.ArgumentParser(description="CaseCompiler Enterprise REST API v10.01")
    parser.add_argument("--host", default=os.environ.get("CASE_FILTER_HOST", "0.0.0.0"), help="Bind host")
    parser.add_argument("--port", type=int, default=int(os.environ.get("CASE_FILTER_PORT", "8080")), help="Bind port")
    args = parser.parse_args()

    server = ThreadingHTTPServer((args.host, args.port), CaseFilterEnterpriseHandler)
    print(
        f"CaseCompiler Enterprise REST API v10.01 listening on http://{args.host}:{args.port} "
        f"[engine={'morph+fsm' if COMPILER.use_morphology else 'fsm-only'}, "
        f"audit_log={AUDIT_LOG_PATH or 'disabled'}]"
    )
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
