"""Wrapper tai lap toan bo bieu do Buoc 4 chuan Engine v2.1 (3 Seeds: 42, 100, 999).

Script nay goi truc tiep script chuan 3-seed tai:
    05_Output_Cac_Notebook/11_Phan_Tich_Bo_Sung_3Seeds/generate_charts_and_roi_3seeds.py
nham dam bao 100% dong bo hinh anh trong `buoc4_bieu_do/` (fig1..fig7 PNG 300 DPI + PDF)
voi so lieu 3-seed trong `09_Notebook_Tach_Le_Tung_Module/` va `10_Ket_Hop_Module_Va_Lam_Giau_3Seeds/`.
"""

from __future__ import annotations

from pathlib import Path
import runpy


SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[2]
CANONICAL_SCRIPT = (
    REPO_ROOT
    / "05_Output_Cac_Notebook"
    / "11_Phan_Tich_Bo_Sung_3Seeds"
    / "generate_charts_and_roi_3seeds.py"
)


def main() -> None:
    """Chay script chuan 3-seed de tai tao fig1..fig7 vao 11_ va buoc4_bieu_do."""
    if not CANONICAL_SCRIPT.is_file():
        raise FileNotFoundError(f"Khong tim thay script chuan 3-seed: {CANONICAL_SCRIPT}")
    runpy.run_path(str(CANONICAL_SCRIPT), run_name="__main__")


if __name__ == "__main__":
    main()
