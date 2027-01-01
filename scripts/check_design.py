#!/usr/bin/env python3
"""Checks that every page still follows the shared design (DESIGN.md).

Run from the repository root: python3 scripts/check_design.py

Looks at: the shared stylesheet and script, the skip link, one shared menu and footer,
no private <style> blocks or fonts, colours used through the names in assets/site.css,
and enough contrast between those colours in light and dark mode.
Uses only the Python standard library.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
problems = []

# (text or edge, what it sits on, smallest contrast allowed)
PAIRS = [
    ("ink", "bg", 4.5), ("ink", "panel", 4.5), ("ink", "panel-tint", 4.5),
    ("ink-soft", "bg", 4.5), ("ink-soft", "panel", 4.5), ("ink-soft", "panel-tint", 4.5),
    ("accent-strong", "bg", 4.5), ("accent-strong", "panel-tint", 4.5),
    ("accent-contrast", "accent-strong", 4.5), ("strip-ink", "strip", 4.5),
    ("autumn", "panel-tint", 4.5), ("winter", "panel-tint", 4.5),
    ("spring", "panel-tint", 4.5), ("summer", "panel-tint", 4.5),
    ("field-border", "panel", 3), ("focus", "bg", 3),
]


def luminance(colour):
    parts = [int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    red, green, blue = (p / 12.92 if p <= 0.04045 else ((p + 0.055) / 1.055) ** 2.4 for p in parts)
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def contrast(a, b):
    light, dark = sorted((luminance(a), luminance(b)), reverse=True)
    return (light + 0.05) / (dark + 0.05)


def colours(block):
    return dict(re.findall(r"--([\w-]+):\s*(#[0-9A-Fa-f]{6})\b", block))


def links(html, tag):
    found = re.search(rf'<{tag} class="site-{tag}".*?</{tag}>', html, re.S)
    return re.findall(r'href="([^"]+)"', found.group(0)) if found else None


css = (ROOT / "assets/site.css").read_text(encoding="utf-8")
light = colours(re.search(r":root\s*\{(.*?)\n\}", css, re.S).group(1))
dark = light | colours(re.search(r'html\[data-theme="dark"\]\s*\{(.*?)\n\}', css, re.S).group(1))
for mode, named in (("light", light), ("dark", dark)):
    for text, behind, least in PAIRS:
        if text not in named or behind not in named:
            problems.append(f"assets/site.css: the colour --{text if text not in named else behind} is missing in {mode} mode.")
            continue
        ratio = contrast(named[text], named[behind])
        if ratio < least:
            problems.append(f"assets/site.css: --{text} on --{behind} is {ratio:.2f}:1 in {mode} mode. It needs {least}:1 to be readable.")

for name, text in [("assets/site.css", css)] + [(p.name, p.read_text(encoding="utf-8")) for p in sorted(ROOT.glob("*.html"))]:
    for size, unit in re.findall(r"font-size:\s*([\d.]+)(rem|px)", text):
        if float(size) * (16 if unit == "rem" else 1) < 16:
            problems.append(f"{name}: font-size {size}{unit} is too small to read easily. Use 1rem or more.")

home = (ROOT / "index.html").read_text(encoding="utf-8")
for path in sorted(ROOT.glob("*.html")):
    page, html = path.name, path.read_text(encoding="utf-8")
    for needed, why in (
        ('assets/site.css', "the shared stylesheet"),
        ('assets/site.js', "the shared script (menu, light and dark mode, seasonal notices)"),
        ('class="skip-link"', "the skip-to-content link"),
        ('<main id="main"', "the main content marker the skip link goes to"),
        ('name="viewport"', "the setting that makes it fit phones"),
        ('lang="en', "the language setting screen readers use"),
    ):
        if needed not in html:
            problems.append(f"{page}: is missing {why}. Copy it from index.html.")
    if re.search(r"<style\b", html):
        problems.append(f"{page}: has its own <style> block. Put the rule in assets/site.css, so every page matches.")
    for style in re.findall(r'<(?!svg|g|path|circle)[a-z0-9]+\b[^>]*\sstyle="([^"]*)"', html):
        if re.search(r"#[0-9A-Fa-f]{3,8}\b|\brgba?\(|font-family", style):
            problems.append(f'{page}: style="{style}" sets its own colour or font. Use a name from assets/site.css, such as var(--ink).')
    for tag, name in (("nav", "menu"), ("footer", "footer")):
        if links(html, tag) != links(home, tag):
            problems.append(f"{page}: its {name} links differ from the home page's.")

if problems:
    print("\n".join(problems))
    print(f"\n{len(problems)} problem(s).")
    sys.exit(1)
print("All design checks passed.")
