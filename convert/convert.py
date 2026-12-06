"""pdf → docx. one file in, one .docx out, saved next to the pdf, then opened in Pages."""
import subprocess
import sys
from pathlib import Path

import fitz  # PyMuPDF, ships with pdf2docx

# pdf2docx 0.5.8 calls Rect.get_area, which PyMuPDF 1.25+ removed. put it back.
if not hasattr(fitz.Rect, "get_area"):
    fitz.Rect.get_area = lambda self, unit=None: abs(self)  # noqa: E731

from pdf2docx import Converter  # noqa: E402

# the release stamp · VERSION at the repo root is the one place it is kept
_VERSION_FILE = Path(__file__).resolve().parent.parent / "VERSION"
STAMP = _VERSION_FILE.read_text(encoding="utf-8").strip() if _VERSION_FILE.is_file() else "owed · version"


def has_text(pdf: Path) -> bool:
    with fitz.open(pdf) as doc:
        return any(page.get_text().strip() for page in doc)


def convert(pdf: Path) -> Path:
    out = pdf.with_suffix(".docx")
    cv = Converter(str(pdf))
    try:
        cv.convert(str(out))
    finally:
        cv.close()
    return out


def main(paths):
    print(f"bluepencil convert · {STAMP}")
    failed = 0
    for raw in paths:
        pdf = Path(raw).expanduser()
        if pdf.suffix.lower() != ".pdf" or not pdf.is_file():
            print(f"skip · not a pdf: {pdf}")
            failed += 1
            continue
        if not has_text(pdf):
            print(f"skip · no text layer, this is a scan and needs OCR first: {pdf.name}")
            failed += 1
            continue
        print(f"converting · {pdf.name}")
        try:
            out = convert(pdf)
        except Exception as e:  # noqa: BLE001
            print(f"failed · {pdf.name} · {e}")
            failed += 1
            continue
        print(f"saved · {out}")
        subprocess.run(["open", "-a", "Pages", str(out)], check=False)
    return 1 if failed else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: convert.py file.pdf [more.pdf …]")
        print(STAMP)
        sys.exit(2)
    sys.exit(main(sys.argv[1:]))
