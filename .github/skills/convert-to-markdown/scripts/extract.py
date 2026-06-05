#!/usr/bin/env python3
"""
extract.py — extraction step for the `convert-to-markdown` GitHub Copilot skill.

GitHub Copilot's agent cannot natively open binary Office/PDF formats. This
script does the mechanical extraction so the agent can reason over the result:
it prints structured text (with slide/page/sheet anchors) to STDOUT. It never
writes a markdown file — the agent reads stdout and produces the single final .md.

It is text-first by design. Embedded images are left as inline markers carrying a
cheap dimension/icon hint, so the agent can pre-classify WITHOUT spending its
limited per-conversation view_image budget. Use --ocr to pull text out of images
in memory (no files, no budget). Use --images/--tmp to export image files, and
--only to export just the few slides/pages you actually need to view.

Usage:
    python extract.py INPUT [--ocr] [--images] [--tmp] [--only LIST]
                            [-o DIR] [--max-rows N] [--dpi N]

Supported inputs: .pptx .docx .xlsx .pdf .png .jpg .jpeg .gif .webp .bmp .tif .tiff

Output:
    Surfaced text → STDOUT (always; no markdown file is ever written).
    Image files   → only with --images/--tmp, into a directory; the directory
                    path is printed to STDERR. --tmp uses a throwaway OS temp dir.
    --only LIST    → comma-separated anchors to export, e.g. "7,18" or "Slide 7"
                    or a sheet name. Without it, --images exports every image.

Dependencies: see requirements.txt. OCR additionally needs the Tesseract binary.
"""
from __future__ import annotations

import argparse
import io
import re
from pathlib import Path

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".tif", ".tiff"}


def slugify(text: str, fallback: str = "item") -> str:
    keep = "".join(c if c.isalnum() else "-" for c in (text or "").lower())
    out = "-".join(filter(None, keep.split("-")))
    return out or fallback


def ocr_bytes(blob: bytes) -> str | None:
    try:
        import pytesseract
        from PIL import Image
    except Exception:
        return None
    try:
        text = pytesseract.image_to_string(Image.open(io.BytesIO(blob))).strip()
        return text or None
    except Exception:
        return None


def img_note(blob: bytes) -> str:
    """Cheap classification hint (dimensions + icon flag) so the agent can
    pre-classify images WITHOUT spending its limited view_image budget."""
    try:
        from PIL import Image
        with Image.open(io.BytesIO(blob)) as im:
            w, h = im.size
    except Exception:
        return ""
    flag = " (small — likely icon/logo)" if max(w, h) < 200 else ""
    return f" {w}×{h}px{flag}"


class Extractor:
    def __init__(self, src: Path, images_dir: Path | None, ocr: bool,
                 save_images: bool, only: set[str] | None, max_rows: int, dpi: int):
        self.src = src
        self.images_dir = images_dir
        self.ocr = ocr
        self.save_images = save_images
        self.only = only
        self.max_rows = max_rows
        self.dpi = dpi
        self.lines: list[str] = []
        self.img_counts: dict[str, int] = {}
        self.unit_count = ""
        self.scanned = False
        if self.save_images and self.images_dir is not None:
            self.images_dir.mkdir(parents=True, exist_ok=True)

    def w(self, line: str = "") -> None:
        self.lines.append(line)

    def _selected(self, anchor: str) -> bool:
        if not self.only:
            return True
        a = anchor.lower()
        tail = re.search(r"(\d+)\s*$", anchor)
        anum = tail.group(1) if tail else None
        for tok in self.only:
            t = tok.strip().lower()
            if not t:
                continue
            if t == anum:                       # "7" matches "Slide 7" exactly
                return True
            if not t.isdigit() and t in a:      # name/substring, e.g. "costs", "slide 7"
                return True
        return False

    def image(self, blob: bytes, anchor: str, ext: str, alt: str = "image") -> None:
        """Always leave an inline trace with a dimension hint. Export the file
        only when --images/--tmp is on AND this anchor is selected by --only."""
        note = img_note(blob)
        emitted = False
        if self.save_images and self.images_dir is not None and self._selected(anchor):
            ext = (ext or "png").lower().lstrip(".") or "png"
            self.img_counts[anchor] = self.img_counts.get(anchor, 0) + 1
            name = f"{slugify(anchor)}-img-{self.img_counts[anchor]}.{ext}"
            (self.images_dir / name).write_bytes(blob)
            self.w(f"![{alt}]({name})" + (f" <!--{note} -->" if note else ""))
            self.w()
            emitted = True
        if self.ocr:
            text = ocr_bytes(blob)
            if text:
                self.w(f"> OCR ({anchor}):")
                for ln in text.splitlines():
                    self.w(f"> {ln}")
                self.w()
                emitted = True
        if not emitted:
            self.w(f"[{alt} present on {anchor}:{note or ' (size unknown)'} — not extracted]")
            self.w()

    # -- format handlers ----------------------------------------------------
    def handle_pptx(self) -> None:
        from pptx import Presentation
        from pptx.enum.shapes import MSO_SHAPE_TYPE

        prs = Presentation(str(self.src))
        slides = list(prs.slides)
        self.unit_count = f"{len(slides)} slide{'s' if len(slides) != 1 else ''}"

        def walk(shapes, anchor):
            for shape in shapes:
                if shape.shape_type == MSO_SHAPE_TYPE.GROUP:
                    walk(shape.shapes, anchor)
                elif shape.has_table:
                    self._emit_table([[c.text for c in row.cells] for row in shape.table.rows])
                elif shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
                    self.image(shape.image.blob, anchor, shape.image.ext)
                elif shape.has_text_frame and shape.text_frame.text.strip():
                    self.w(shape.text_frame.text.strip())
                    self.w()

        for i, slide in enumerate(slides, 1):
            title = ""
            if slide.shapes.title and slide.shapes.title.text:
                title = slide.shapes.title.text.strip().splitlines()[0]
            anchor = f"Slide {i}"
            layout = ""
            try:
                layout = (slide.slide_layout.name or "").strip()
            except Exception:
                pass
            heading = f"## {anchor}{(' — ' + title) if title else ''}"
            if layout:
                heading += f"  [layout: {layout}]"
            self.w(heading)
            self.w()
            walk(slide.shapes, anchor)
            if slide.has_notes_slide:
                notes = slide.notes_slide.notes_text_frame.text.strip()
                if notes:
                    self.w("### Notes")
                    self.w(notes)
                    self.w()

    def handle_docx(self) -> None:
        from docx import Document
        from docx.table import Table
        from docx.text.paragraph import Paragraph

        doc = Document(str(self.src))
        NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
        EMBED = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed"
        anchor = "Document"

        def emit_paragraph(p: Paragraph) -> None:
            for blip in p._p.findall(".//a:blip", NS):
                rid = blip.get(EMBED)
                part = doc.part.related_parts.get(rid) if rid else None
                if part is not None:
                    self.image(part.blob, anchor, Path(part.partname).suffix)
            text = p.text.strip()
            if not text:
                return
            style = (p.style.name or "").lower() if p.style else ""
            if style.startswith("heading"):
                try:
                    level = int(style.split()[-1])
                except ValueError:
                    level = 2
                self.w("#" * min(level + 1, 6) + " " + text)
            elif "list" in style or style.startswith("bullet"):
                self.w(f"- {text}")
            else:
                self.w(text)
            self.w()

        for child in doc.element.body.iterchildren():
            tag = child.tag.split("}")[-1]
            if tag == "p":
                emit_paragraph(Paragraph(child, doc))
            elif tag == "tbl":
                self._emit_table([[c.text for c in row.cells] for row in Table(child, doc).rows])
        self.unit_count = f"{len(doc.paragraphs)} paragraphs"

    def handle_xlsx(self) -> None:
        from openpyxl import load_workbook

        wb = load_workbook(str(self.src), data_only=False)
        self.unit_count = f"{len(wb.sheetnames)} sheet{'s' if len(wb.sheetnames) != 1 else ''}"

        if wb.defined_names:
            names = list(wb.defined_names)
            if names:
                self.w("### Named ranges")
                for n in names:
                    try:
                        self.w(f"- `{n}` → {wb.defined_names[n].value}")
                    except Exception:
                        self.w(f"- `{n}`")
                self.w()

        for ws in wb.worksheets:
            anchor = f"Sheet: {ws.title}"
            self.w(f"## {anchor}")
            self.w()
            total = ws.max_row or 0
            rows = []
            for r_i, row in enumerate(ws.iter_rows(values_only=True), 1):
                if r_i > self.max_rows:
                    break
                rows.append(["" if v is None else str(v) for v in row])
            if rows:
                self._emit_table(rows, has_header=True)
            if total > self.max_rows:
                self.w(f"[Showing first {self.max_rows} of {total} rows in sheet '{ws.title}']")
                self.w()
            for img in getattr(ws, "_images", []):
                try:
                    self.image(img._data(), anchor, getattr(img, "format", None) or "png")
                except Exception:
                    pass
            for ch in getattr(ws, "_charts", []):
                title = ""
                try:
                    if ch.title and ch.title.tx and ch.title.tx.rich:
                        title = ch.title.tx.rich.p[0].r[0].t
                except Exception:
                    pass
                self.w(f"[CHART present: type={type(ch).__name__}"
                       f"{(', title=' + title) if title else ''} — render in source app if visual detail needed]")
                self.w()

    def handle_pdf(self) -> None:
        import fitz  # PyMuPDF

        doc = fitz.open(str(self.src))
        n = doc.page_count
        self.unit_count = f"{n} page{'s' if n != 1 else ''}"
        total_text = 0

        for i, page in enumerate(doc, 1):
            anchor = f"Page {i}"
            self.w(f"## {anchor}")
            self.w()
            text = page.get_text("text").strip()
            total_text += len(text)
            if text:
                self.w(text)
                self.w()
            for img in page.get_images(full=True):
                try:
                    base = doc.extract_image(img[0])
                    self.image(base["image"], anchor, base.get("ext", "png"))
                except Exception:
                    pass
            if len(text) < 20:  # scanned page: rasterize so --ocr can read it
                try:
                    pix = page.get_pixmap(dpi=self.dpi)
                    self.image(pix.tobytes("png"), anchor, "png", alt="page render")
                except Exception:
                    pass

        self.scanned = total_text < 20 * n
        doc.close()

    def handle_image(self) -> None:
        self.unit_count = "1 image"
        self.w("## Image")
        self.w()
        self.image(self.src.read_bytes(), "Image", self.src.suffix)

    # -- table renderer -----------------------------------------------------
    def _emit_table(self, rows: list[list[str]], has_header: bool = False) -> None:
        rows = [r for r in rows if any(str(c).strip() for c in r)]
        if not rows:
            return
        width = max(len(r) for r in rows)
        rows = [list(r) + [""] * (width - len(r)) for r in rows]

        def cell(x) -> str:
            return str(x).replace("|", "\\|").replace("\n", " ").strip()

        header = rows[0] if has_header else [f"col{i+1}" for i in range(width)]
        self.w("| " + " | ".join(cell(c) for c in header) + " |")
        self.w("| " + " | ".join("---" for _ in range(width)) + " |")
        for r in (rows[1:] if has_header else rows):
            self.w("| " + " | ".join(cell(c) for c in r) + " |")
        self.w()

    # -- driver -------------------------------------------------------------
    def run(self) -> str:
        ext = self.src.suffix.lower()
        handlers = {".pptx": self.handle_pptx, ".docx": self.handle_docx,
                    ".xlsx": self.handle_xlsx, ".pdf": self.handle_pdf}
        if ext in handlers:
            stype = ext.lstrip(".")
            handlers[ext]()
        elif ext in IMAGE_EXTS:
            stype = "image"
            self.handle_image()
        else:
            raise SystemExit(f"Unsupported file type: {ext}")

        header = [
            "<!-- EXTRACTION INTERMEDIATE (stdout) — raw surfaced text for the",
            "     convert-to-markdown skill. NOT the deliverable; condense it into one .md. -->",
            "",
            f"# SOURCE: {self.src.name}",
            f"# TYPE: {stype}",
            f"# UNITS: {self.unit_count}",
            f"# SCANNED: {str(self.scanned).lower()}",
            f"# OCR: {str(self.ocr).lower()}",
            "",
        ]
        return "\n".join(header + self.lines).rstrip() + "\n"


def main() -> None:
    import sys
    import tempfile

    ap = argparse.ArgumentParser(description="Surface document text to stdout for the convert-to-markdown skill. Never writes a markdown file.")
    ap.add_argument("input", type=Path)
    ap.add_argument("--ocr", action="store_true", help="OCR images and scanned pages in memory (zero files, zero budget); text inline. Needs Tesseract")
    ap.add_argument("--images", action="store_true", help="Export embedded images to a directory (default <stem>.extracted/) for viewing/attachment")
    ap.add_argument("--tmp", action="store_true", help="Like --images but export to a throwaway OS temp dir (path printed to stderr); keeps images out of your repo")
    ap.add_argument("--only", type=str, default=None, help="Comma-separated anchors to export, e.g. \"7,18\" or \"Slide 7\" or a sheet name. Export ONLY these (conserves view_image budget)")
    ap.add_argument("-o", "--outdir", type=Path, default=None, help="Image output directory (used with --images)")
    ap.add_argument("--max-rows", type=int, default=1000, help="Max spreadsheet rows per sheet to emit")
    ap.add_argument("--dpi", type=int, default=200, help="DPI for rasterizing scanned PDF pages")
    args = ap.parse_args()

    if not args.input.exists():
        raise SystemExit(f"No such file: {args.input}")

    save_images = bool(args.images or args.tmp)
    images_dir = None
    if save_images:
        if args.tmp:
            images_dir = Path(tempfile.mkdtemp(prefix="cvt2md-"))
        else:
            images_dir = args.outdir or args.input.with_suffix("").parent / f"{args.input.stem}.extracted"

    only = {t for t in args.only.split(",")} if args.only else None

    text = Extractor(args.input, images_dir, args.ocr, save_images, only,
                     args.max_rows, args.dpi).run()

    # Text ALWAYS goes to stdout — no markdown file is ever written.
    sys.stdout.write(text)

    # Operational messages go to stderr so they don't pollute the piped text.
    if save_images:
        print(f"IMAGES_DIR: {images_dir}", file=sys.stderr)
        if args.tmp:
            print("(temporary — delete this directory after the final .md is written)", file=sys.stderr)


if __name__ == "__main__":
    main()