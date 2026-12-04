"""Build nháp bản HS của một phiếu (vào storage/preview/do-trang/, không đụng outputs/ hay run_state)
rồi đo chỗ trống đáy từng trang — dùng khi căn trang (luật 01/12: không trang nào trống quá ~5 cm trừ trang cuối).

  .venv/bin/python scripts/do_trang_phieu.py <seed.json> [--kinds handout,btvn]
In: số trang, mỗi trang: cm trắng ở đáy (trên chân trang) và dải trắng lớn nhất giữa trang.
"""
import glob, subprocess, sys, tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from PIL import Image
from src.main import _load, _build_kinds

J = next((a for a in sys.argv[1:] if a.endswith(".json")), None)
if not J:
    sys.exit(__doc__)
kinds = ["handout"]
if "--kinds" in sys.argv:
    kinds = sys.argv[sys.argv.index("--kinds") + 1].split(",")
out = Path(__file__).resolve().parents[1] / "storage" / "preview" / "do-trang"
lesson = _load(J)
_build_kinds(lesson, kinds, out, force=True, json_path=J, docx=False)

DPI = 50
for pdf in sorted(out.rglob("*.pdf")):
    if not any(k in pdf.name for k in ("Phieu-HS", "Phieu-BTVN")):
        continue
    tmp = tempfile.mkdtemp()
    subprocess.run(["pdftoppm", "-r", str(DPI), "-gray", "-png", str(pdf), f"{tmp}/p"], check=True,
                   stderr=subprocess.DEVNULL)
    pages = sorted(glob.glob(f"{tmp}/p*.png"))
    print(f"{pdf.name}: {len(pages)} trang")
    for i, f in enumerate(pages, 1):
        im = Image.open(f).convert("L")
        w, h = im.size
        px = im.load()
        # vùng nội dung: bỏ 13% trên (logo) và 9% dưới (chân trang), bỏ 9% hai bên (khung)
        top, bot = int(h * 0.13), int(h * 0.905)
        x0, x1 = int(w * 0.09), int(w * 0.91)

        def hang_trang(y):
            # coi là trắng nếu gần như không có điểm tối (ngưỡng nhẹ để bỏ watermark nhạt, nền hộp)
            return sum(1 for x in range(x0, x1, 2) if px[x, y] < 150) < 2

        rows = [hang_trang(y) for y in range(top, bot)]
        k = 0
        while k < len(rows) and rows[-1 - k]:
            k += 1
        best = run = 0
        for r in rows[: len(rows) - k]:
            run = run + 1 if r else 0
            best = max(best, run)
        cm = lambda n: n / DPI * 2.54
        print(f"  trang {i}: đáy trắng {cm(k):4.1f} cm · dải trắng giữa trang lớn nhất {cm(best):4.1f} cm")
