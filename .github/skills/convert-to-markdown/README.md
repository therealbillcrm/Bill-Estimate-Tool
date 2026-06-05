# convert-to-markdown

A GitHub Copilot [Agent Skill](https://docs.github.com/en/copilot) that converts source documents — PowerPoint, Word, Excel, PDF, and images — into **condensed, semantically faithful Markdown** suitable for retrieval and LLM grounding (RFP corpora, spec-driven development, architecture context).

Text and structure are transcribed and **Mermaid is generated from textual/structural content**. It is text-first: embedded images are left as honest inline markers rather than exported (the agent doesn't reliably do vision on workspace files in an autonomous run), with `--ocr` and `--images` paths when you do need image content. Output is one Markdown file per source, with slide/page/sheet anchors so any claim can be cited back to its origin.

## Install

Copy this folder to `.github/skills/convert-to-markdown/` in your repo (or `~/.copilot/skills/` for personal use), then in the Copilot extension pane select **Refresh**. The skill appears under **My Skills** and as the `/convert-to-markdown` slash command.

Install the extraction dependencies once:

```bash
pip install -r scripts/requirements.txt
```

OCR for scanned PDFs / image-only files is optional and additionally needs `pytesseract` plus the Tesseract binary (see comments in `requirements.txt`).

## How it works

Copilot cannot read binary Office/PDF bytes on its own, so the skill runs in two stages — mechanical extraction, then a semantic conversion pass (they are different jobs, not the same work done twice):

```mermaid
flowchart LR
    SRC[Source file] --> EX[scripts/extract.py]
    EX -->|stdout| AGENT[Copilot + SKILL.md]
    AGENT --> OUT[final condensed .md]
```

1. **`scripts/extract.py`** does the mechanical work: opens the container and prints structured text with anchors to **stdout — it never writes a markdown file**. Embedded images become inline `[image present … W×Hpx]` markers; `--ocr` pulls their text out in memory; `--images`/`--tmp` export image files (selectively, with `--only`) when you need to view specific diagrams.
2. **Copilot, guided by `SKILL.md`**, does the semantic work on that output — condensing, dropping boilerplate, generating Mermaid from text, and writing the single final Markdown file. This pass is the skill's value; the extractor only surfaces raw text.

The extractor deliberately does **not** write the final Markdown; that division keeps the mechanical and judgment work separate.

## Usage

Ask Copilot naturally ("convert this deck to markdown"), or invoke directly:

```bash
python scripts/extract.py path/to/source.pptx          # text-first; image markers, no files
python scripts/extract.py scan.pdf --ocr               # pull text out of a scanned PDF (in memory)
python scripts/extract.py deck.pptx --ocr              # stream images to Tesseract locally (no files, no tokens)
python scripts/extract.py deck.pptx --tmp              # ephemeral image files in OS temp; delete after converting
python scripts/extract.py big.xlsx --max-rows 2000     # raise the per-sheet row cap
```

Supported inputs: `.pptx .docx .xlsx .pdf` and `.png .jpg .jpeg .gif .webp .bmp .tif .tiff`.

## Known limits

- **Image vision is rationed, not absent.** Copilot's agent can inspect images with `view_image`, but there's a **per-conversation image budget**, so the skill never exports-then-views the whole deck. Instead: a text pass tags each image with dimensions and each slide with its layout, the agent pre-classifies *for free* (skipping title/section slides and small icons), `--ocr` recovers image text with no budget cost, Mermaid is generated from text where possible, and only the residual true diagrams are exported with `--only "7,18"` and viewed. If the diagram set is still large, attach those few PNGs to a fresh chat (separate budget). Exporting and viewing every image is what exhausts the budget — `--only` prevents it.
- **Excel charts** can't be rasterized headless — the extractor records a `[CHART present: …]` marker rather than fabricating an image. Render in Excel first if the chart's visual detail matters.
- **Legacy formats** (`.ppt`, `.doc`, `.xls`, `.ods`) aren't handled yet — convert to the modern format first, or extend `extract.py`.
- OCR quality depends on scan resolution; tune `--dpi` (default 200) for poor scans.

## Customizing

`SKILL.md` is the contract — edit the conversion rules (image policy, Mermaid mapping, condensing thresholds) there. The `description` frontmatter field controls when Copilot auto-loads the skill; tune its trigger phrases if it fires too often or not enough.

## Troubleshooting

**"The agent can't see my file."** Attaching a `.pptx`/`.docx`/`.xlsx`/`.pdf` to Copilot chat shares only the *filename*, not the content — Copilot can't read binary formats through context attachment. Reference the file by **path** instead (or just name it and let the skill locate it). The skill works by running `extract.py` on a path, so a path is what it needs; an attachment chip is not enough. The skill now resolves the path itself (searching the workspace by name) when you don't give a full one.