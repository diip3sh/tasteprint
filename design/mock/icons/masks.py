#!/usr/bin/env python3
"""Turns the SVG icons into icons.png, the one picture the app needs, and puts it into tasteprint/art.blood.

usage: masks.py <chrome or chrome-headless-shell> <temporary folder>

The icons stand side by side in ORDER, each at the left and top of a cell of 56 by 56 pixels. Two pixels are one point.
Red is how much of a pixel the full part covers. Green is the lighter part, at the strength it has in the set.
The app picks the colour, so one file serves dark, light, resting, chosen and on a picture.

A round button is an icon whose own disc is the button. The app draws the disc, so only what is on it is kept here.
"""
import base64, pathlib, re, subprocess, sys

# The name of the file, and how many points wide it is shown.
ORDER = [("widget-5", 16), ("global", 16), ("album", 16), ("smartphone-2", 16), ("box-minimalistic", 16), ("clapperboard-play", 16),
         ("text-square", 16), ("crown-minimalistic", 16), ("palette-round", 16), ("ruler-pen", 16), ("document-text", 16), ("bookmark", 16),
         ("round-alt-arrow-down", 16), ("round-arrow-right-up", 28), ("play", 16), ("gallery-round", 16), ("play", 18),
         ("round-arrow-right-up", 28), ("add-circle", 28), ("round-arrow-left", 28), ("menu-dots-circle", 28), ("close-circle", 28)]
CELL = 28
here = pathlib.Path(__file__).parent
art = here.parents[2] / "tasteprint" / "art.blood"
chrome, tmp = sys.argv[1], pathlib.Path(sys.argv[2])


def shot(part):
    cells = ""
    for name, size in ORDER:
        svg = (here / f"{name}.svg").read_text().replace('width="24" height="24"', f'width="{size}" height="{size}"')
        if size == CELL:
            # The disc is 20 of the 24 units wide.
            svg = svg.replace('viewBox="0 0 24 24"', 'viewBox="2 2 20 20"')
        cells += f'<div class="{"round" if size == CELL else ""}">{svg}</div>'
    hide = "[opacity]{display:none}" if part == "full" else "svg>:not([opacity]),.round svg{display:none}"
    page = tmp / f"mask-{part}.html"
    page.write_text(f"<style>body{{margin:0;background:#000;color:#fff;display:flex}}div{{width:{CELL}px;height:{CELL}px}}svg{{display:block}}{hide}</style>{cells}")
    out = tmp / f"mask-{part}.png"
    subprocess.run([chrome, "--headless", "--hide-scrollbars", "--force-device-scale-factor=2", f"--window-size={CELL * len(ORDER)},{CELL}",
                    f"--user-data-dir={tmp}/profile-{part}", f"--screenshot={out}", page.as_uri()], check=True, capture_output=True, timeout=40)
    return str(out)


full, light = shot("full"), shot("light")
strip = here / "icons.png"
# Grey as it was drawn, without another curve.
subprocess.run(["magick", full, "-channel", "R", "-separate", "(", light, "-channel", "R", "-separate", ")", "(", "-size", f"{2 * CELL * len(ORDER)}x{2 * CELL}", "xc:black",
                "-channel", "R", "-separate", ")", "-combine", "-strip", "-depth", "8", f"PNG24:{strip}"], check=True)
code = art.read_text()
code, found = re.subn(r'(?m)^const ICONS: str = ".*"$', f'const ICONS: str = "{base64.b64encode(strip.read_bytes()).decode()}"', code)
assert found == 1
art.write_text(code)
print("wrote", strip, "and", art, strip.stat().st_size, "bytes")
