# Changelog

## Initial release

- Curated 57 papers across four research families, with Context source, Carrier, and Runtime for each paper.
- Added English reading notes with per-paper mechanism summaries, evidence from the original papers, and comparisons across methods.

## 2026-11-30 — taxonomy migration

- Reclassified the supplied 48-work corpus into four reader-oriented families and added controlled cross-tags for context source, carrier, runtime, and research role.
- Kept the historical scope metadata in the machine-readable registry while removing it from the reader-facing navigation.
- Rebuilt both README entry points around scan-friendly tables, a reading path, and a compact landscape diagram.
- Expanded the machine-readable registry to `schema_version: 2` and added a full comparison matrix.
- Added deterministic taxonomy validation and CI coverage for registry invariants.

## 2026-12-01 — chronological landscape

- Added all indexed work nodes to four color-coded vertical Mermaid branches.
- Recorded first-submission dates and synchronized chronological order across the registry, README, landscape, and comparison matrix.
- Added copyable repository BibTeX; left unconfirmed dates explicitly unset.

## 2026-12-01 — reader-facing simplification

- Preserve the title-free cover at width 1000; remove the repeated update and corpus summary line.
- Arrange the landscape horizontally and remove dates and ordering labels from its work nodes.
- Replace visible date columns with full-text paper links while preserving internal arXiv chronology.
- Adapt the temporary lint copy to the title-free README and validate paper-link consistency.

## 2026-12-01 — simplify paper navigation

- Removed the two internal corpus/registry badges from the English README.
- Changed Paper link to the canonical abstract or publication landing page; retained PDF URLs and first-submission dates in the registry.
- Kept paper coverage and chronological order unchanged.

## 2026-12-01 — conceptual landscape figure

- Replaced the paper-level Mermaid landscape with the approved static infographic, covering the four research families and three cross-cutting dimensions.
- Preserved the original PNG bytes and synchronized the figure reference and maintenance checks.
