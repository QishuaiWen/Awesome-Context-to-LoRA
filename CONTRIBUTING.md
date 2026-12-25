# Contributing

## Suggest a paper or correction

Open a GitHub issue or submit a pull request directly.

For a paper suggestion, provide the full title, a canonical paper URL, and a short explanation grounded in the paper. Identify the **Context source**, the **Carrier**, and the **Runtime**. The list includes methods that internalize context as a parameterized capability and studies of when that approach works. Suggest one primary family using the [taxonomy guide](docs/taxonomy.md). Include a public code link when you can verify it.

For a correction, name the paper or affected passage, describe the proposed change, and link to the source that supports it.

When adding or revising a [reading note](docs/reading-notes/README.md), summarize the contribution and describe **Context source**, **Carrier**, and **Runtime**. Point to the section, figure, or table that supports the note. For a reported result, include the benchmark, baseline, and conditions.

## Update the registry and tables

1. **Register the paper.** Search the [paper registry](data/papers.yaml) by full title and URL before adding an entry. Follow the existing records for `id`, `short_name`, title, publication metadata, `scope`, `status`, the canonical `paper` link, and a direct `paper_pdf` link. Set `code` to a verified public URL or `null`.
2. **Record the classification.** Assign one `primary_category` and a `subcategory`. Add one or more tags for each of `context_source`, `carrier`, and `runtime`, plus one `role`. Use `notes` to explain the evidence for a boundary case or record uncertainty about the mechanism.
3. **Update the reader-facing rows.** Add one row under the matching family in the [README](README.md#taxonomy) and one in the [comparison matrix](docs/comparison.md). Use the full title as plain text in `Paper`. Put the canonical `[Paper]` link in the final `Links` column and append ` · [Code]` when verified. The comparison matrix also shows `Family` and `Role`.
4. **Match the order across all three files.** Within each family, sort by the confirmed arXiv v1 submission date (`arxiv_v1_date`, UTC, `YYYY-MM-DD`), oldest first. Break ties by arXiv ID and then registry ID. Keep entries with an unknown date last. Record `arxiv_id` and `arxiv_v1_url` when known, and use `null` for unconfirmed arXiv metadata. Submission dates and versioned links belong in the registry.

## Run the checks

After editing a README table, align the columns with `npx prettier@3 --write README.md`. The Awesome linter checks each Markdown table against its widest cells, including links and 🌟 markers.

Run the taxonomy and duplicate-link checks from the repository root with PyYAML installed.

```bash
python3 scripts/check_taxonomy.py
python3 scripts/check_duplicates.py
```

GitHub Actions also checks Markdown links and runs the Awesome list linter.
