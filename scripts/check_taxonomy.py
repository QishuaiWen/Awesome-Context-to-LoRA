#!/usr/bin/env python3
"""Validate the controlled taxonomy used by Awesome Context-to-LoRA."""
from pathlib import Path
from collections import Counter
import sys
import re
from datetime import date
import yaml

path = Path("data/papers.yaml")
data = yaml.safe_load(path.read_text(encoding="utf-8"))
family_names = {
    "memory": "Knowledge & Memory Internalization",
    "skill-behavior": "Task, Skill & Behavior Conditioning",
    "domain-modality": "Domain, User & Modality Specialization",
    "executable-specialist": "Executable Specialists & Weight-Space Programming",
}
allowed_scopes = {"core", "adjacent", "precursor"}
allowed_roles = {"method", "memory-system", "behavior-control", "domain-adaptation", "analysis", "benchmark", "framework"}
required = {"id", "title", "year", "scope", "primary_category", "subcategory", "context_source", "carrier", "runtime", "role", "paper", "status", "short_name", "arxiv_id", "arxiv_v1_date", "arxiv_v1_url", "paper_pdf"}
entries = data.get("entries", [])
taxonomy = data.get("taxonomy", [])
detail_fields = ("context_source", "carrier", "runtime")
errors = []
ids = [e.get("id") for e in entries]
for e in entries:
    missing = required - set(e)
    if missing: errors.append(f'{e.get("id")}: missing {sorted(missing)}')
    if e.get("scope") not in allowed_scopes: errors.append(f'{e.get("id")}: invalid scope {e.get("scope")}')
    if e.get("primary_category") not in family_names: errors.append(f'{e.get("id")}: invalid category {e.get("primary_category")}')
    secondary = e.get("secondary_categories", [])
    if (
        not isinstance(secondary, list)
        or any(not isinstance(family, str) or family not in family_names for family in secondary)
        or len(secondary) != len(set(secondary))
        or e.get("primary_category") in secondary
    ):
        errors.append(f'{e.get("id")}: invalid secondary categories {secondary}')
    if e.get("role") not in allowed_roles: errors.append(f'{e.get("id")}: invalid role {e.get("role")}')
    for field in detail_fields:
        tags = e.get(field)
        if not isinstance(tags, list) or not tags or any(not isinstance(tag, str) or not tag.strip() for tag in tags):
            errors.append(f'{e.get("id")}: {field} must be a non-empty list of text tags')
        detail = e.get(f"{field}_detail")
        if detail is not None and (not isinstance(detail, str) or not detail.strip() or re.search(r"[|\r\n]", detail)):
            errors.append(f'{e.get("id")}: invalid {field}_detail')
    if not isinstance(e.get("paper"), str) or not e["paper"].startswith("http"): errors.append(f'{e.get("id")}: paper must be an http(s) URL')
    if not isinstance(e.get("paper_pdf"), str) or not e["paper_pdf"].startswith("https://"):
        errors.append(f'{e.get("id")}: missing or invalid full-text paper link')
    aid, d, url = (e.get(k) for k in ("arxiv_id", "arxiv_v1_date", "arxiv_v1_url"))
    if aid is not None and (not isinstance(aid, str) or not re.fullmatch(r"\d{4}\.\d{4,5}", aid)):
        errors.append(f'{e.get("id")}: invalid arXiv ID')
    if url != (f"https://arxiv.org/abs/{aid}v1" if aid else None):
        errors.append(f'{e.get("id")}: invalid arXiv v1 URL')
    if d is not None:
        try:
            if not aid or date.fromisoformat(d).isoformat() != d:
                raise ValueError("invalid v1 date")
        except (ValueError, TypeError):
            errors.append(f'{e.get("id")}: invalid arXiv v1 date')
    if not e.get("short_name"):
        errors.append(f'{e.get("id")}: missing landscape label')
def order_key(e):
    return (e.get("arxiv_v1_date") or "9999-99-99", e.get("arxiv_id") or "9999.99999", e["id"])
chronological = sorted(entries, key=order_key)
expected_ids = [e["id"] for family in taxonomy for e in chronological if e.get("primary_category") == family]
if ids != expected_ids:
    errors.append("registry is not in family and arXiv v1 order")
if set(taxonomy) != family_names.keys() or len(taxonomy) != len(family_names):
    errors.append("registry must list each taxonomy family once")
if errors:
    print("\n".join(errors)); sys.exit(1)

def expected_row(entry, family=None):
    title = entry["title"]
    primary = entry["primary_category"]
    secondary = entry.get("secondary_categories", [])
    details = [entry.get(f"{field}_detail", ", ".join(entry[field])) for field in detail_fields]
    paper_url = entry["paper"].replace("http://", "https://", 1)
    links = f"[Paper]({paper_url})"
    if entry.get("code"):
        links += f' · [Code]({entry["code"]})'
    if family is None:
        names = "<br>".join(family_names[category] for category in [primary, *secondary])
        return [title, names, *details, entry["role"], links]
    anchor = f'paper-{entry["id"]}'
    if family != primary:
        links = f"[Primary entry](#{anchor})"
    elif secondary:
        title = f'<a name="{anchor}"></a>{title}'
    return [title, *details, links]

table_columns = {
    "README.md": ["Paper", "Context source", "Carrier", "Runtime", "Links"],
    "docs/comparison.md": ["Paper", "Family", "Context source", "Carrier", "Runtime", "Role", "Links"],
}
for doc, header in table_columns.items():
    content = Path(doc).read_text(encoding="utf-8")
    tables = list(re.finditer(r"(?m)^\| Paper +\|[^\n]*(?:\n\|[^\n]*)+", content))
    if doc == "README.md":
        expected_tables = [
            (family, [e for e in chronological if family == e["primary_category"] or family in e.get("secondary_categories", [])])
            for family in taxonomy
        ]
    else:
        expected_tables = [(None, entries)]
    if len(tables) != len(expected_tables):
        errors.append(f"{doc}: incorrect number of paper tables")
    for table, (family, expected_entries) in zip(tables, expected_tables):
        if family is not None:
            headings = re.findall(r"(?m)^### (.+)$", content[:table.start()])
            if not headings or headings[-1] != family_names[family]:
                errors.append(f"{doc}: missing table under {family_names[family]}")
        columns, _, *rows = [
            [cell.strip() for cell in line.strip("|").split("|")]
            for line in table[0].splitlines()
        ]
        if columns != header or any(len(row) != len(header) for row in rows):
            errors.append(f"{doc}: incorrect paper table columns")
        if len(rows) != len(expected_entries):
            errors.append(f"{doc}: incorrect work coverage in {family or 'comparison'} table")
        for entry, row in zip(expected_entries, rows):
            expected = expected_row(entry, family)
            if family is not None:
                row[0] = re.sub(r'^(<a name="paper-[^"]+"></a>)?🌟 ', r"\1", row[0])
            wrong_columns = [column for column, actual, value in zip(header, row, expected) if actual != value]
            if wrong_columns:
                errors.append(f'{doc}: {entry["id"]}: unexpected {", ".join(wrong_columns)}')
    if "arXiv v1 (UTC)" in content or re.search(r'\[\d{4}-\d{2}-\d{2}\]\(https?://arxiv\.org/abs/', content):
        errors.append(f"{doc}: internal submission date is publicly displayed")
readme = Path("README.md").read_text(encoding="utf-8")
landscape = re.search(r"^## Landscape at a glance\s*\n(.*?)(?=^## |\Z)", readme, re.M | re.S)
figure = Path("assets/landscape-at-a-glance.png")
if not landscape or 'src="assets/landscape-at-a-glance.png"' not in landscape.group(1):
    errors.append("Landscape: missing static figure reference")
elif "~~~" in landscape.group(1) or "flowchart " in landscape.group(1):
    errors.append("Landscape: expected a static conceptual figure, not a paper-level flowchart")
if not figure.is_file() or figure.read_bytes()[:8] != b"\x89PNG\r\n\x1a\n":
    errors.append("Landscape: missing or invalid PNG image")
if "Corpus%20Mapped" in readme or "badge/Registry-" in readme:
    errors.append("README: internal corpus or registry statistics are displayed as badges")
if len(ids) != len(set(ids)): errors.append("duplicate IDs found")
counts = Counter(e.get("primary_category") for e in entries)
if errors:
    print("\n".join(errors)); sys.exit(1)
placements = Counter(category for e in entries for category in [e["primary_category"], *e.get("secondary_categories", [])])
print(f"Validated {len(entries)} papers with {sum(placements.values())} family placements")
print(f"Primary counts: {dict(sorted(counts.items()))}")
