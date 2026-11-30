"""Render schematics on the light and dark site backgrounds for checking.

    python scripts/schematics/preview.py OUT.png name1.svg [name2.svg ...]

Each drawing is shown twice, side by side, on the light theme background
(#ffffff) and the dark theme background (#1c1917), at the width it has in a
reader page, and headless Chrome writes the screenshot to OUT.png.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parents[1] / "assets" / "schematics"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
COL = 720  # px, about the width of the reader's text column


def main():
    out = Path(sys.argv[1]).resolve()
    names = sys.argv[2:]
    rows, height = [], 0
    for n in names:
        f = SRC / n
        if not f.exists():
            f = HERE.parents[2] / "matsci144teaching" / "images" / "schematics" / n
        w, h = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', f.read_text()).groups())
        ih = COL * h / w
        height += ih + 56
        cell = '<div style="background:{bg};padding:12px"><img src="file://{src}" style="width:{w}px;display:block"></div>'
        rows.append(
            f'<div style="display:flex;gap:0">{cell.format(bg="#ffffff", src=f, w=COL)}'
            f'{cell.format(bg="#1c1917", src=f, w=COL)}</div>'
            f'<div style="font:12px sans-serif;color:#777;padding:4px 12px 8px">{n}</div>'
        )
    html = '<html><body style="margin:0;background:#eee">' + "".join(rows) + "</body></html>"
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as t:
        t.write(html)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--allow-file-access-from-files", "--force-device-scale-factor=1",
                    f"--screenshot={out}", f"--window-size={2 * COL + 48},{int(height) + 10}",
                    f"file://{t.name}"], check=True, capture_output=True)
    print("wrote", out)


if __name__ == "__main__":
    main()
