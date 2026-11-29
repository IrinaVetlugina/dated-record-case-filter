# The Dated Record Method & Semantic Role Logic ("Case Filter" `v1.3` / `MAKROS-OS` `v10.01`)

> **[Русская версия документации (README.md)](./README.md)**

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24516089-blue)](https://doi.org/10.5281/zenodo.24516089)
[![nRIS](https://img.shields.io/badge/nRIS-No._852--137--831-green)](https://xn--e1axe4b.xn--h1apes.xn--p1ai/object/?id=27428445211064eee31ca68e7b127b3d43c62ffbaa8c710e604d16582c0e440a&channel=media)
[![License: CC BY-NC 4.0](https://img.shields.io/badge/License-CC_BY--NC_4.0-lightgrey.svg)](./LICENSE.md)

**A deterministic L7 structural firewall against LLM hallucinations, agentless passive voice ("Empty Seat"), prompt injections (`ARMOR`), and undated linguistic traps in contracts, news, and corporate AI pipelines.**

---

### Try Live in Your Browser (Zero Installation, Offline-Ready)

* **[Open MAKROS-OS STUDIO v10.01 (Bilingual RU / EN All-in-One)](https://irinavetlugina.github.io/dated-record-case-filter/makros_os_studio_v10_01.html)** — deterministic X-ray for contracts, bureaucratic replies, news, and AI outputs featuring `ARMOR` (`G01`) injection protection, financial anchor checks (`R6`), and ready-to-use "HOW IT SHOULD BE" (`E`) rewrites.
* **[Open Observer Trainer (EN — 18 Cells)](https://irinavetlugina.github.io/dated-record-case-filter/observer_trainer_en.html)** — step-by-step interactive console for mastering semantic role logic.
* **[Открыть Пульт Наблюдателя (RU — 18 клеток)](https://irinavetlugina.github.io/dated-record-case-filter/observer_trainer_ru.html)**

---

### Authorship, IP Priority & Licensing

* **Author & Copyright Holder:** Irina Vladimirovna Vetlugina (Samara, Russia)
* **Official IP Deposit (n'RIS / нРИС):** Certificate **No. 852-137-831** dated `2026-11-20` (base specification `v1.2`)
* **CERN Open Science Archive (Zenodo):** [https://doi.org/10.5281/zenodo.24516089](https://doi.org/10.5281/zenodo.24516089)
* **Licensing Terms:** The core protocol, source code, and browser studios are free for personal, academic, and non-commercial research (`CC BY-NC 4.0`). For commercial deployment, enterprise API/MCP integration, and paid licensing, contact: **polutshe@mail.ru**

---

## 1. REPOSITORY MAP (`v10.01` / Core `v1.3`)

### Standalone Browser Studios (HTML5 / GitHub Pages)
1. **`makros_os_studio_v10_01.html`** — bilingual (`RU / EN`) all-in-one browser workstation (Autopilot `v10.01`, `ARMOR` shield, `R6` & `Cell 16` detectors, 18-cell registry, and compliant clause generator).
2. **`observer_trainer_en.html`** / **`observer_trainer_ru.html`** — interactive Observer Console for training on 18 structural traps.

### Portable Text Actions for Any LLM (ChatGPT, Claude, Gemini, DeepSeek)
3. **`MAKROS-OS-v10.01-unified-en.md`** / **`MAKROS-OS-v10.01-unified-ru.md`** — unified prompt release (**"Full 4-Direction Console + Autopilot & Tribunal"**): runs in 1 step by default with zero commands, or activates 5 specialized audit modes via keywords.
4. **`case-filter-v1.3-en.md`** / **`padezhny-filtr-v1.3.md`** — ultra-lightweight core specification verified by blind test runs #1–#7.

### Infrastructure, Code & Science (Python / MCP / REST / Docker / Preprint)
5. **`case_compiler.py`** — deterministic L7 Python compiler (`< 0.5 ms` on CPU, `0` LLM tokens) combining precompiled Finite State Machines (`Fast Path FSM`) with morphological parsing (`pymorphy3`) and a zero-dependency regex fallback.
6. **`case_filter_mcp_server.py`** — **MCP Server (Model Context Protocol, `v10.01`)** for Claude Desktop, Cursor, Windsurf, and autonomous AI agents.
7. **`case_filter_enterprise_server.py`** — multi-threaded B2B HTTP REST API (`ThreadingHTTPServer`, zero external dependencies) with `/health`, `/v1/verify`, `/v1/batch`, and anonymized `SHA-256` JSONL audit logging.
8. **`test_case_compiler.py`** — automated `pytest` suite covering `ARMOR` injections, vague SLAs, unanchored finances (`R6`), tax/penalty exemptions (`Cell 17`), passive auto-acceptance (`Cell 14`), pseudo-agents (`Cell 11`), and `fsm-only` fallback.
9. **`pyproject.toml` & `Dockerfile`** — Python package manifest (`case-filter` `10.0.1` with CLI entry points `case-filter-mcp`, `case-filter-rest`, `case-filter-cli`) and production container image (`python:3.12-slim`).
10. **`Dated_Record_Method_Preprint_v2.pdf`** — formal scientific preprint in CERN Zenodo (`DOI: 10.5281/zenodo.24516089`).

---

## 2. QUICK START IN ANY AI CHAT (NO CODING REQUIRED)

1. Start a new conversation in ChatGPT, Claude, Gemini, or DeepSeek.
2. Paste the entire contents of **[`MAKROS-OS-v10.01-unified-en.md`](./MAKROS-OS-v10.01-unified-en.md)** (or the core protocol **[`case-filter-v1.3-en.md`](./case-filter-v1.3-en.md)**) as your first message.
3. Submit any text (contract clause, news item, marketing claim, official reply, or another LLM's output) — **Autopilot** automatically audits it across 5 semantic roles.
4. For deep-dive workflows in `MAKROS-OS v10.01`, use specialized commands:
   * `CONSTRUCTOR: [task]` — draft a legally clean contract clause free of passive traps and vague deadlines.
   * `DEVIL'S ADVOCATE: [document]` — uncover hidden legal vulnerabilities and court attack vectors with ready patches.
   * `COMPARE-PAIR: [Text A] /// [Text B]` — cross-check marketing promises against actual contract terms across 4 roles.
   * `ONION: [long text]` — strip a lengthy article or report down to its verified factual core `E`.
   * `TRIBUNAL: [disputed text]` — adversarial audit featuring Prosecutor, Defense Counsel, and Judge.
   * `MIRROR` — audit the AI's own previous response with a calculated **Honesty Score (%)**.
   * `SUMMARY` — session statistics and carrier error log (`E1–E3`).

---

## 3. QUICK START FOR DEVELOPERS (MCP SERVER, REST API & CLI)

### 1. Claude Desktop / Cursor Integration (MCP Server)
Add the following to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "case-filter": {
      "command": "python3",
      "args": ["/absolute/path/to/dated-record-case-filter/case_filter_mcp_server.py"]
    }
  }
}
```

### 2. Command-Line Verification & Built-In Benchmark (CLI `v10.01`)
```bash
# Verify a single statement with JSON output
python3 case_compiler.py --json "Services are deemed accepted automatically within a reasonable time."

# Run the built-in 2,000-iteration CPU latency & throughput benchmark
python3 case_compiler.py
```

### 3. Enterprise REST API & Docker Deployment
```bash
# Start REST API on port 8080 with anonymized SHA-256 JSONL audit log
CASE_FILTER_AUDIT_LOG=audit.jsonl python3 case_filter_enterprise_server.py --port 8080

# Or build and run via Docker
docker build -t case-filter-guardrails:10.01 .
docker run -p 8080:8080 case-filter-guardrails:10.01

# Run unit tests
pytest -v
```

---

## 4. DUAL LICENSE & COPYRIGHT

**Dual License — Copyright © 2026 Irina Vetlugina (Samara, Russia). All rights reserved.**  
Base version `v1.2` is officially deposited with **n'RIS / нРИС (Certificate No. 852-137-831, dated `2026-11-20`)**, and the scientific preprint is archived in **CERN Zenodo (`DOI: 10.5281/zenodo.24516089`)**.

1. **Non-Commercial & Academic Use (`CC BY-NC 4.0`):** Free for individuals, researchers, students, and educators for personal, scientific, and educational purposes, provided mandatory attribution to the author (*Irina Vetlugina*), reference to **n'RIS No. 852-137-831**, and **DOI: 10.5281/zenodo.24516089** are preserved.
2. **Commercial Use (Paid License):** Embedding the method, protocol, or software components into commercial SaaS platforms, corporate LLM pipelines, consulting, or paid products requires a separate commercial license agreement with the author (**`polutshe@mail.ru`**).
