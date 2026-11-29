FROM python:3.12-slim

LABEL maintainer="Irina Vetlugina <polutshe@mail.ru>"
LABEL org.opencontainers.image.title="CaseCompiler Enterprise Guardrails v10.01"
LABEL org.opencontainers.image.description="Deterministic L7 Firewall, REST API & MCP Server (The Dated Record Method)"
LABEL org.opencontainers.image.source="https://github.com/IrinaVetlugina/dated-record-case-filter"

WORKDIR /app

COPY case_compiler.py case_filter_mcp_server.py case_filter_enterprise_server.py pyproject.toml ./

# Установка pymorphy3 для полного морфологического контура (без него работает FSM-fallback)
RUN pip install --no-cache-dir pymorphy3

EXPOSE 8080

# По умолчанию запускается Enterprise REST API с SHA-256 аудит-логом (для MCP-режима переопределите CMD)
CMD ["python3", "case_filter_enterprise_server.py"]
