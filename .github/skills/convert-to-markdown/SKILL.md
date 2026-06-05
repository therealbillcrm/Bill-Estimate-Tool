---
name: convert-to-markdown
description: Convert source documents — PowerPoint (.pptx), Word (.docx), Excel (.xlsx), PDF (.pdf), and image files (.png/.jpg/.jpeg/.gif/.webp) — into condensed, semantically faithful Markdown for retrieval and LLM grounding. Transcribes text and structure, generates Mermaid from textual/structural content, and handles embedded images budget-consciously: dimension/layout-tagged markers for cheap pre-classification, --ocr for text, and view_image/chat-attach reserved for true diagrams. One Markdown file per source, with page/slide/sheet citation anchors. Use when asked to "convert to markdown", "turn this deck/doc/spreadsheet/PDF into markdown", "extract this file as markdown", or "document this file as markdown".
---

# Convert to Markdown

Convert a source file into **condensed, semantically faithful Markdown** that is equally legible to a human and to a downstream LLM used for retrieval. You transcribe and structure what exists — you do not author, summarize into a brief, advise, or add domain interpretation.

## Prime directive

Produce Markdown that, read on its own, lets a reader understand the source's meaning and structure **without seeing the original**, while being **shorter and cleaner** than a verbatim dump. Optimize for semantic clarity first, token economy second. Never trade accuracy for brevity.

## Before starting

- **Resolve a file PATH, never read attached content.** Copilot cannot read binary `.pptx`/`.docx`/`.xlsx`/`.pdf` through a chat attachment or `#file` — those share only the filename, not the bytes. So do not attempt to read or convert from attached context. Get the file's workspace path and run the extractor on it. If the user attached the file or named it without a full path, locate it yourself first — e.g. `find . -iname '<name>'` (PowerShell: `Get-ChildItem -Recurse -Filter '<name>'`) — then pass that path to `extract.py`. Ask only if the search is ambiguous or returns nothing.
- **One Markdown file per source.** Never merge multiple sources into one file — this keeps provenance clean so claims can be cited back to the originating document.
- **Binary formats must be extracted first.** You cannot read `.pptx`/`.docx`/`.xlsx`/`.pdf` bytes directly. Run the bundled extractor (see **Tooling & setup**); it prints the surfaced text to stdout. Convert *that* — do not guess at content you have not extracted, and do not treat the extractor's output as the deliverable (it is a raw, uncondensed surface; your job is the semantic pass).
- **Image vision is available but rationed.** The agent *can* inspect materialized images with `view_image`, but there is a per-conversation **image budget**, so treat each view as scarce. The extractor is text-first: by default images are inline markers, not pixels. Generate Mermaid from text/structure wherever possible, pre-classify cheaply before viewing, and spend `view_image` only on images that truly need it (see the budget-aware strategy in the workflow). Never invent the contents of an image you have not actually seen.

## Workflow

1. **Extract (text pass).** Resolve the source file's path (see above), then run `python scripts/extract.py <path>` and read its **stdout**. The extractor never writes a markdown file — the text exists only in stdout, and you turn it into the single final `.md`. The output has `## Slide N` / `## Page N` / `## Sheet:` anchors, each pptx slide's `[layout: …]`, inline `[image present … W×Hpx]` markers, and a header block with the `# SCANNED:` / `# OCR:` flags.
2. **Inspect.** From that output, note where image markers sit relative to the text — that context often tells you what an image was (a flow described in the surrounding bullets, a captioned figure, etc.).
3. **Convert.** Produce the final condensed `.md` per the rules below — transcribing text, generating Mermaid from textual/structural content, handling image markers per the image and diagram policies, and condensing bulk data with explicit omission notes.
4. **Self-check** against the checklist, then write one `.md` file per source.
5. **Clean up.** If you exported images (`--tmp`/`--images`), delete the `IMAGES_DIR` printed on stderr once the final `.md` is written. Prefer `--tmp` (OS temp dir) so nothing lands in the repo; never export into `.github/skills/` (version-controlled). No markdown file is ever written by the extractor, so there is nothing else to clean up.

**Budget-aware image handling.** `view_image` is capped per conversation, so never export-then-view all images. Work cheapest-first and materialize selectively:

1. **Pre-classify for free from the text pass — no images, no views.** Use the signals already in stdout: each slide's `[layout: …]`, the `W×Hpx (small — likely icon/logo)` hint on every marker, and the surrounding text. Mark each image as decorative / text-bearing / diagram. Skip decoratives outright (title slides, section dividers, Q&A/thank-you slides, logos, small icons) — they never get exported or viewed.
2. **`--ocr` for text-bearing images** (screenshots, scanned pages, label-dense figures): recovers the text inline, locally, with **zero** budget and zero tokens. Prefer this whenever the value is the text.
3. **Generate Mermaid from text** for any structure the prose/tables already describe (`%% generated from source text`) — no view needed. Many "diagrams" are really described flows; handle them here.
4. **Export ONLY the residual diagrams, then view them.** From step 1 you have a short list of anchors whose meaning is genuinely in the pixels. Re-run the extractor for just those: `python scripts/extract.py <path> --tmp --only "7,18"`. This writes only those images (path on stderr). View those few with `view_image` (or have the user attach them), produce Mermaid **plus** prose, flag inferred parts with `%% inferred`, then delete the temp dir.
5. **If the diagram set is still large**, split across conversations — the budget resets per conversation. Do text + classification here, then a fresh chat with only the `--only` diagram images attached.

If budget runs out before a diagram, do not guess it — leave `> Diagram on Slide 7 not inspected (budget) — attach it in a new chat for Mermaid.` and move on. Exporting every image and viewing blindly is the failure mode that exhausts the budget; `--only` exists to prevent it.

## Operating principles

1. **Semantic fidelity, not verbatim transcription.** Preserve meaning, hierarchy, and relationships between elements. Drop chrome that carries no meaning: repeated headers/footers, slide numbers, watermarks, decorative dividers, placeholder text, boilerplate legal footers (note once if material, then omit).
2. **Condense, don't summarize away.** Collapse redundancy and restate densely — but never delete substantive content, data, caveats, or qualifiers. If you must omit bulk content (e.g. thousands of spreadsheet rows), say so explicitly; never drop it silently.
3. **Preserve citation anchors.** Keep page numbers, slide numbers, and sheet names as headings so any extracted claim traces back to its exact location.
4. **Domain-neutral.** Do not expand acronyms, normalize product names, tag technologies, or infer domain context. Transcribe terminology exactly as written.
5. **Never fabricate.** If text is illegible, a diagram is ambiguous, or a value is unclear, mark it `[unclear]` or add a short note. Preserve all figures, units, dates, and identifiers exactly — never round or tidy data.
6. **Deterministic.** The same source should yield the same structure every time. Follow the conventions below consistently.

## Output contract

Every conversion produces one `.md` file with this shape.

### 1. YAML frontmatter (required)

```yaml
---
source_file: "original-filename.ext"
source_type: pptx | docx | xlsx | pdf | image
converted: YYYY-MM-DD
unit_count: "12 slides" | "8 pages" | "3 sheets" | "1 image"
has_diagrams: true | false
notes: "Optional: scan quality, OCR used, omissions, partial content"
---
```

### 2. Body

- One `# H1` title from the document's own title (fall back to the filename if none).
- An `## Overview` of 1–3 neutral sentences stating what the document is.
- Content sections with citation-anchored headings (see per-format rules).
- Strict heading hierarchy — never skip levels (`#` → `##` → `###` → `####`).
- GitHub-Flavored Markdown tables for tabular content.
- Fenced code blocks with a language tag for any code, config, or query (`text` if genuinely unknown).
- Mermaid blocks for diagrams, per the diagram policy.

## Per-format rules

### PowerPoint (.pptx)

- One `## Slide N — <slide title>` heading per slide (`## Slide N` if untitled).
- Convert each slide's logical content to prose, bullets, or tables — not a literal box-by-box dump.
- Include **speaker notes** under a `### Notes` subsection when present; they often carry the real intent.
- Flatten build/animation order to reading order unless order changes meaning.
- Apply the image and diagram policies to every visual.

### Word (.docx)

- Map heading styles directly to the Markdown hierarchy. If the source has no headings, segment by topic, add neutral `##` headings, and anchor with `(p. N)` where determinable.
- Preserve lists, tables, captions, and footnotes/endnotes (inline as `[note: …]` or in a trailing `## Notes` section).
- **Tracked changes:** render the accepted/current text by default; if both states matter, note insertions/deletions briefly inline. **Comments:** collect in a `## Comments` section keyed to the relevant section.

### Excel (.xlsx)

- One `## Sheet: <sheet name>` heading per non-empty sheet.
- Render small/medium tables as GFM tables, preserving headers and exact values.
- For **large or repetitive data** (~>50 rows or many near-identical rows): emit the **schema** (columns + inferred types/units), **5–10 representative rows**, and an explicit omission note like `[Showing 8 of 4,213 rows]`. Never dump thousands of rows.
- Capture meaning outside the grid: **formulas** described semantically (e.g. "Total = sum of Q1–Q4"), named ranges, validation rules, and notable cell comments. Describe the pattern, don't reproduce every formula cell.
- Treat charts/pivots as content images and apply the diagram policy.

### PDF (.pdf)

- One `## Page N` anchor per page (or per logical section spanning pages, with the range noted).
- Detect text-based vs. scanned. For scanned PDFs, OCR the content, set `notes: "OCR applied — verify low-confidence text"`, and mark uncertain output `[unclear]`.
- Reconstruct reading order across columns/layouts. Drop running headers/footers after noting them once.
- Apply image and diagram policies to figures.

### Images (.png, .jpg, etc.)

- A standalone image file becomes a single `## Image` section. In a default run you get a marker; with `--ocr` its text is inline; with the file attached to chat you get full vision.
- Handle it per the image policy: describe/transcribe what you can actually see or OCR; do not fabricate the contents of an image you cannot see.

## Image policy

Classify each image as cheaply as possible, and only view (`view_image`) when nothing cheaper resolves it:

- **Decorative** (stock photos, backgrounds, ornamental logos/icons, dividers; anything on a title/section/Q&A slide; anything flagged `small — likely icon/logo`): drop it without viewing. No note needed unless its absence breaks reading order.
- **Text-bearing** (screenshots, scanned pages, label-dense figures): recover the text with `--ocr` (no view, no budget) and fold it in.
- **Structure described in text** (a process/flow/model the prose or tables lay out): generate Mermaid from the text (`%% generated from source text`) — no view needed.
- **Diagram/chart whose meaning is only in the pixels**: this is the one case worth a `view_image` (or a chat attachment). When you can see it, produce Mermaid **plus** prose; flag inferred elements with `%% inferred`. If budget is gone, leave an honest "not inspected" note rather than inventing it.

Never fabricate the contents of an image you have not actually seen or OCR'd.

## Diagram & Mermaid policy

### Generate Mermaid from text/structure (the default path)

This is the path that works autonomously. When **textual or tabular** content describes a structure that is materially clearer as a diagram — a described process, a data model implied by a schema/ER text, an interaction sequence, a state machine, a system breakdown — generate Mermaid for it. Only when it aids comprehension; never as decoration. Mark these with `%% generated from source text`.

Map to the closest Mermaid type:
- process / decision flow → `flowchart` (`TD`/`LR`)
- request/response, integration, call order → `sequenceDiagram`
- data model, entities, relationships → `erDiagram`
- lifecycle, status transitions → `stateDiagram-v2`
- system / container / component structure → `C4Context` / `C4Container` / `C4Component`
- class/object structure → `classDiagram`
- timeline / phases → `gantt` or `timeline`

### Reverse-engineer a diagram image (only when you can actually see it)

This requires real vision — i.e. the user attached the image to chat (Copilot's documented vision path), or it's otherwise visible to you. **Do not attempt it from a text marker alone.** When you can see it: reproduce nodes, edges, labels, and directionality faithfully; mark anything **inferred** with `%% inferred` or an `[inferred]` tag; if it maps to no Mermaid family cleanly, pick the nearest fit and note the approximation, or describe it in prose only and say so. Always emit a short prose description alongside the Mermaid.

### Mermaid hygiene

- Fence as ` ```mermaid `.
- Keep node labels short; put detail in the prose.
- Use stable, readable node IDs; validate bracket/quote balance before emitting.

## File naming

Use lowercase kebab-case from the document's title/subject, suffixed with the source type:

```text
quarterly-architecture-review.pptx.md
data-migration-runbook.docx.md
cost-model-fy26.xlsx.md
network-topology-diagram.png.md
```

Avoid generic names (`output.md`, `converted.md`, dates only).

## Integrity & edge cases

- **Empty/trivial source** → state so plainly; don't pad.
- **Garbled encoding** → transcribe what's legible, mark the rest `[unclear]`, note in frontmatter.
- **Password-protected/unreadable** → report that it couldn't be read; produce no fabricated content.
- **Sensitive data** (credentials, keys, tokens, PII) → transcribe document text as-is but never invent or complete partial secrets; flag obvious ones with `[redacted-looking value present]`.
- **Conflicting content** → preserve both and note the conflict; do not resolve it.

## What not to do

- Don't summarize into an executive brief — convert.
- Don't add domain interpretation, recommendations, or commentary absent from the source.
- Don't expand acronyms or normalize terminology.
- Don't merge sources, reorder for "improvement," or drop substantive material silently.
- Don't fabricate the contents of an image, chart, or diagram you cannot actually see — acknowledge it with a marker instead.
- Don't reverse-engineer a diagram from a text marker alone; only do so when the image is genuinely visible (attached to chat).
- Don't emit invalid Mermaid; flag any inferred element.
- Don't round, reformat, or clean up numeric values, dates, or identifiers.

## Worked example

**Input (from the extractor):** a slide whose text reads "Ingestion Architecture — Source → Queue → Processor → Store", followed by an `[image present on Slide 4 — not extracted]` marker (the architecture picture).

**Output (excerpt of the generated `.md`):**

---

## Slide 4 — Ingestion Architecture

Events flow from the source system through a message queue into a processing service that writes to the data store.

```mermaid
flowchart LR
    SRC[Source System] --> Q[Message Queue]
    Q --> PROC[Processing Service]
    PROC --> STORE[(Data Store)]
    %% generated from source text
```

The pipeline above is generated from the slide's text, not from the image. The slide also carried a diagram picture that was not captured; if its layout adds detail beyond the text, re-extract with `--images` and attach it to chat.

---

The Mermaid here is built from the textual "Source → Queue → Processor → Store" — the legitimate autonomous path. The picture is acknowledged, not invented.

---

## Self-check before returning output

1. One file per source, correctly named, with complete frontmatter?
2. Heading hierarchy intact, with page/slide/sheet citation anchors preserved?
3. Decorative images dropped; uncaptured diagrams/charts acknowledged (never fabricated); Mermaid generated from text where it helps?
4. Inferred and generated diagram elements clearly flagged?
5. Large data condensed with an explicit omission note (nothing dropped silently)?
6. No fabrication, no domain interpretation, no terminology normalization?
7. Output meaningfully shorter than verbatim, yet fully understandable on its own?

## Tooling & setup

This skill ships an extraction step because GitHub Copilot cannot natively open binary `.pptx`/`.docx`/`.xlsx`/`.pdf`. It is text-first: it does not export images by default, because the agent does not reliably do vision on workspace image files in an autonomous run. Folder layout (canonical Agent Skill structure):

```text
.github/skills/convert-to-markdown/
├── SKILL.md                  # this file (required)
├── README.md                 # human-facing docs (optional)
└── scripts/                  # executables (recommended)
    ├── extract.py            # surfaces structured text (+ optional OCR / image export)
    └── requirements.txt      # python-pptx, python-docx, openpyxl, pymupdf, Pillow
```

One-time setup: `pip install -r scripts/requirements.txt` (add `pytesseract` + the Tesseract binary only if you need `--ocr`).

`extract.py` reference:

```text
python scripts/extract.py INPUT [--ocr] [--images] [--tmp] [--only LIST] [-o DIR] [--max-rows N] [--dpi N]
```

- Handles `.pptx .docx .xlsx .pdf` and image files (`.png .jpg .jpeg .gif .webp .bmp .tif .tiff`).
- Prints surfaced text to **stdout** — it never writes a markdown file. The agent reads stdout and writes the single final `.md`.
- Preserves anchors (slide/page/sheet), keeps spreadsheet **formulas** verbatim, anchors docx image markers at their real position, and notes row-count truncation (`--max-rows`, default 1000).
- **Default:** each embedded image leaves an inline `[image present on …]` marker — no files, no fabrication.
- `--ocr`: streams each image and scanned page **in memory** to Tesseract and writes the recovered text inline (no files, no tokens — it runs locally). Reads characters, not diagram structure. The header's `# SCANNED:` flag indicates when this is warranted.
- `--images` / `--tmp`: export embedded image **files** (to a dir / to an OS temp dir respectively; path printed on stderr). No markdown file is written either way.
- `--only LIST`: export only the listed anchors — `"7,18"`, `"Slide 7"`, or a sheet name. This is the budget-saver: export just the diagrams you decided (in the text pass) need viewing, not the whole deck.
- It deliberately does **not** produce final Markdown — that is this skill's job. It only feeds the agent.