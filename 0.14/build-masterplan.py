#!/usr/bin/env python3
"""Build the single-page DX masterplan PDF from the canonical version constant."""

from pathlib import Path
import re

from pypdf import PdfReader, PdfWriter

ROOT = Path(__file__).resolve().parent
VERSION_SOURCE = ROOT / "masterplan-version.js"
P2_PDF = ROOT / "ind-com-diagram-v42.pdf"


def read_version() -> str:
    source = VERSION_SOURCE.read_text(encoding="utf-8")
    match = re.search(r"const\s+MASTERPLAN_VERSION\s*=\s*['\"]([^'\"]+)['\"]", source)
    if not match:
        raise RuntimeError(f"MASTERPLAN_VERSION not found in {VERSION_SOURCE}")
    return match.group(1)


def main() -> None:
    version = read_version()
    output = ROOT / f"DX-MP-{version}.pdf"
    temporary = output.with_suffix(".tmp.pdf")

    writer = PdfWriter()
    reader = PdfReader(P2_PDF)
    if len(reader.pages) != 1:
        raise RuntimeError(f"Expected one page: {P2_PDF} (got {len(reader.pages)})")
    writer.add_page(reader.pages[0])

    with temporary.open("wb") as stream:
        writer.write(stream)
    temporary.replace(output)

    if len(PdfReader(output).pages) != 1:
        raise RuntimeError(f"Expected one output page: {output}")
    print(output)


if __name__ == "__main__":
    main()
