"""Build Toán 9 Sketchnote Knowledge Summary PDF."""

from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from data_lop_9 import BOOK_LOP_9  # noqa: E402
from renderer import REPO_ROOT, render_book_to_pdf  # noqa: E402


def main() -> None:
    out_pdf = (
        REPO_ROOT
        / "outputs"
        / "lop-9"
        / "tong-hop-kien-thuc"
        / "Tong-Hop-Kien-Thuc-Toan-9-MathTech.pdf"
    )
    pdf_path = render_book_to_pdf(BOOK_LOP_9, out_pdf)
    print(f"OK: {pdf_path}")


if __name__ == "__main__":
    main()
