from __future__ import annotations

import ipaddress


def parse_domains(text: str) -> set[str]:
    domains: set[str] = set()
    for raw in text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        parts = line.split()
        candidate = parts[-1].lower()
        if len(parts) > 1:
            try:
                ipaddress.ip_address(parts[0])
            except ValueError:
                continue
        if "." in candidate and not candidate.startswith("localhost"):
            domains.add(candidate)
    return domains


def compile_hosts(texts: list[str], sinkhole: str = "0.0.0.0") -> str:
    domains = sorted(set().union(*(parse_domains(text) for text in texts)))
    return "\n".join(f"{sinkhole} {domain}" for domain in domains) + ("\n" if domains else "")
