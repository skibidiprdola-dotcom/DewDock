"""Nakreslí docs/desktop.svg: plochu s DewDockem (ostrůvek, widgety, tři panely). Spustit: python make_desktop.py"""
import math
import os

W, H = 1600, 900
FONT = "'Segoe UI Variable Display','Segoe UI',system-ui,sans-serif"
glass_n = 0
out = []


def add(s):
    out.append(s)


def rect(x, y, w, h, r, fill, extra=""):
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {extra}/>')


def text(x, y, s, size, weight=400, anchor="start", fill="#fff", opacity=1.0):
    add(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{fill}" fill-opacity="{opacity}">{s}</text>')


def glass(x, y, w, h, r):
    """Sklo jako v appce: rozostřená tapeta pod tvarem, růžové tónování a světlý okraj."""
    global glass_n
    glass_n += 1
    g = f"g{glass_n}"
    add(f'<clipPath id="{g}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath>')
    rect(x, y + 10, w, h, r, "#000", 'opacity=".28" filter="url(#soft)"')
    add(f'<g clip-path="url(#{g})"><use href="#wall" filter="url(#frost)"/></g>')
    rect(x, y, w, h, r, "url(#tint)")
    rect(x + 1, y + 1, w - 2, h - 2, r - 1, "none", 'stroke="url(#rim)" stroke-width="2"')


def icon(x, y, s, top, bottom, art):
    """Dlaždice aplikace: přechod, lesk a bílý znak kreslený v poli 48×48."""
    global glass_n
    glass_n += 1
    g = f"i{glass_n}"
    add(f'<linearGradient id="{g}" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient>')
    rect(x, y, s, s, s * 0.27, f"url(#{g})")
    rect(x + 1, y + 1, s - 2, s - 2, s * 0.26, "none", 'stroke="#fff" stroke-opacity=".38" stroke-width="1.5"')
    add(f'<g transform="translate({x} {y}) scale({s / 48})">{art}</g>')


def line(d, w=3.2, color="#fff"):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def fill(d, color="#fff", extra=""):
    return f'<path d="{d}" fill="{color}" {extra}/>'


def dot(x, y, r, color="#fff", extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" {extra}/>'


DROP = "M24 9C24 9 13 22 13 29.5a11 11 0 0 0 22 0C35 22 24 9 24 9Z"
APPS = [
    # Files
    ("#6fd0ff", "#1f6fd6", fill("M9 15a3 3 0 0 1 3-3h8l4 4h12a3 3 0 0 1 3 3v14a3 3 0 0 1-3 3H12a3 3 0 0 1-3-3Z") + fill("M9 22h30v2H9z", "#1f6fd6", 'opacity=".35"')),
    # prohlížeč
    ("#ffffff", "#dfe5f0", dot(24, 24, 15, "#e8453c") + fill("M24 24 11 16.5A15 15 0 0 0 24 39Z", "#2da94f") + fill("M24 24v15a15 15 0 0 0 13-22.5Z", "#fbbc09") + dot(24, 24, 7.2) + dot(24, 24, 5.6, "#3c7ef3")),
    # Discord
    ("#7983f5", "#4e5ad8", fill("M16 13c3-1.3 5-1.6 5-1.6l1 2h4l1-2s2 .3 5 1.6c4.500 6.500 6 13 5.500 19-3 2.300-6 3.500-8.500 4l-1.800-3c1.200-.4 2.300-1 3.300-1.700-6 2.600-11 2.600-17 0 1 .7 2.100 1.300 3.300 1.700l-1.800 3c-2.500-.5-5.500-1.700-8.500-4-.5-6 1-12.500 5.500-19Z") + dot(19, 25, 3.4, "#5a66e0") + dot(29, 25, 3.4, "#5a66e0")),
    # Steam
    ("#23476f", "#0d1b2e", dot(30, 19, 8.5) + dot(30, 19, 5, "#17324f") + dot(30, 19, 3) + line("M9 27l10 4.500 8-6", 6) + dot(19, 32, 6.5) + dot(19, 32, 3.6, "#17324f") + dot(19, 32, 2)),
    # Spotify
    ("#33e06d", "#149c46", line("M13 19c7-2.500 16-1.500 22 2", 4, "#0b2414") + line("M15 26c6-2 13-1 18 2", 3.6, "#0b2414") + line("M16.500 32.500c5-1.500 10-1 14 1.500", 3.2, "#0b2414")),
    # Notes
    ("#ffe27a", "#f0a818", fill("M13 10h16l8 8v19a2 2 0 0 1-2 2H13a2 2 0 0 1-2-2V12a2 2 0 0 1 2-2Z") + line("M17 22h14M17 28h14M17 34h9", 2.6, "#d08c08")),
    # Calculator
    ("#5b6478", "#262b38", rect.__name__ and fill("M12 10h24a2 2 0 0 1 2 2v7H10v-7a2 2 0 0 1 2-2Z", "#fff", 'opacity=".9"') + "".join(dot(15 + 9 * i, 26 + 8 * j, 3, "#ff9f43" if i == 2 else "#fff") for i in range(3) for j in range(2))),
    # DewDock nastavení
    ("#46bdff", "#1432aa", fill(DROP) + dot(20, 30, 3, "#46a8ff")),
]
BIN = line("M13 15h22M19 15v-3h10v3M15 15l2 22h14l2-22", 3) + line("M21 21v10M27 21v10", 2.6)

G = {  # malé znaky v panelech, kreslené v poli 24×24
    "search": '<circle cx="10.500" cy="10.500" r="6.500"/><path d="M15.500 15.500 21 21"/>',
    "music": '<path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/>',
    "clip": '<rect x="5" y="5" width="14" height="17" rx="2"/><path d="M9 5V3h6v2M9 11h6M9 15h6"/>',
    "camera": '<rect x="3" y="7" width="18" height="13" rx="3"/><circle cx="12" cy="13.500" r="3.500"/><path d="M8 7l1.500-3h5L16 7"/>',
    "mic": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
    "volume": '<path d="M4 9h4l5-4v14l-5-4H4ZM17 9a4 4 0 0 1 0 6M19.500 6.500a8 8 0 0 1 0 11"/>',
    "sliders": '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2.200"/><circle cx="10" cy="17" r="2.200"/>',
    "grid": '<rect x="4" y="4" width="7" height="9" rx="1.500"/><rect x="13" y="4" width="7" height="5" rx="1.500"/><rect x="4" y="15" width="7" height="5" rx="1.500"/><rect x="13" y="11" width="7" height="9" rx="1.500"/>',
    "gear": '<circle cx="12" cy="12" r="3.200"/><path d="M12 2.500v3M12 18.500v3M2.500 12h3M18.500 12h3M5.300 5.300l2.100 2.100M16.600 16.600l2.100 2.100M18.700 5.300l-2.100 2.100M7.400 16.600l-2.100 2.100"/><circle cx="12" cy="12" r="7"/>',
    "sun": '<circle cx="12" cy="12" r="4.500"/><path d="M12 2v2.500M12 19.500V22M2 12h2.500M19.500 12H22M5 5l1.800 1.800M17.200 17.200 19 19M19 5l-1.800 1.800M6.800 17.200 5 19"/>',
}


def glyph(name, cx, cy, size, opacity=1.0):
    add(f'<g transform="translate({cx - size / 2} {cy - size / 2}) scale({size / 24})" fill="none" stroke="#fff" stroke-opacity="{opacity}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{G[name]}</g>')


def ring(cx, cy, r, part, width):
    c = 2 * math.pi * r
    add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="{width}"/>')
    add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#fff" stroke-width="{width}" stroke-linecap="round" stroke-dasharray="{c * part:.1f} {c:.1f}" transform="rotate(-90 {cx} {cy})"/>')


add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="{FONT}">')
add('<defs><filter id="frost" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="22"/><feColorMatrix type="saturate" values="1.35"/></filter>'
    '<filter id="soft" x="-30%" y="-50%" width="160%" height="220%"><feGaussianBlur stdDeviation="12"/></filter>'
    '<linearGradient id="tint" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#ffd9e6" stop-opacity=".22"/><stop offset="1" stop-color="#ff9db8" stop-opacity=".12"/></linearGradient>'
    '<linearGradient id="rim" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fff" stop-opacity=".85"/><stop offset=".45" stop-color="#ffc2d6" stop-opacity=".25"/><stop offset="1" stop-color="#fff" stop-opacity=".6"/></linearGradient>'
    '<linearGradient id="base" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#240a2e"/><stop offset=".55" stop-color="#5c1238"/><stop offset="1" stop-color="#1a0a22"/></linearGradient>'
    '<clipPath id="screen"><rect width="1600" height="900" rx="30"/></clipPath></defs>')
add('<g clip-path="url(#screen)">')

# tapeta: vlny v barvách motivu
add('<g id="wall">')
rect(0, 0, W, H, 0, "url(#base)")
for i, (top, bottom, d) in enumerate([
    ("#ff8a3d", "#c21f3a", "M-50 640C250 420 420 760 720 560S1180 240 1650 420V960H-50Z"),
    ("#ff4d6d", "#7a1050", "M-50 730C300 560 520 900 860 690S1350 470 1650 610V960H-50Z"),
    ("#b02a8f", "#3a0d52", "M-50 820C340 700 640 960 980 800S1450 660 1650 760V960H-50Z"),
    ("#ffb561", "#e0334c", "M760 -50C900 180 1180 60 1300 250S1520 330 1650 240V-50Z"),
    ("#7b2a9e", "#2a0b45", "M-50 -50H620C520 140 330 90 250 260S60 420-50 360Z"),
]):
    add(f'<linearGradient id="w{i}" x1="0" y1="0" x2=".4" y2="1"><stop stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient>')
    add(f'<path d="{d}" fill="url(#w{i})"/>')
    add(f'<path d="{d}" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="3"/>')
add('</g>')

# ostrůvek
rect(690, 18, 220, 44, 22, "#050307")
glyph("music", 722, 40, 20)
text(814, 47, "21:04", 20, 600, "middle")
for i, h in enumerate((10, 18, 13, 22)):
    rect(860 + i * 8, 40 - h / 2, 4, h, 2, "#ff7a9c")

# velké skleněné hodiny
text(800, 190, "Friday, January 1", 30, 600, "middle", opacity=.95)
add(f'<text x="800" y="362" font-size="188" font-weight="700" text-anchor="middle" fill="#fff" fill-opacity=".34" stroke="#fff" stroke-opacity=".7" stroke-width="2.5">21:04</text>')

# widgety vlevo: kalendář a hudba
glass(48, 52, 300, 300, 34)
text(76, 100, "JANUARY", 20, 700, fill="#ffd0dc")
for i, d in enumerate("MTWTFSS"):
    text(82 + i * 39, 142, d, 15, 600, "middle", opacity=.6)
for n in range(1, 32):
    col, row = (n + 3) % 7, (n + 3) // 7
    cx, cy = 82 + col * 39, 178 + row * 36
    if n == 1:
        add(dot(cx, cy - 6, 16, "#fff"))
    text(cx, cy, n, 17, 600 if n == 1 else 400, "middle", "#a3123c" if n == 1 else "#fff")

glass(48, 376, 300, 132, 30)
icon(70, 398, 88, "#ff9a5c", "#b0204e", fill("M19 14v18.500a5 5 0 1 0 3 4.500V21l11-2.500V29a5 5 0 1 0 3 4.500V10Z"))
text(176, 430, "Glass Tides", 22, 600)
text(176, 456, "Northern Lines", 17, opacity=.72)
add(fill("M196 470v20l-15-10ZM181 470h4v20h-4zM222 469h6v22h-6zM233 469h6v22h-6zM264 470v20l15-10ZM275 470h4v20h-4z"))

# widgety vpravo: počasí a výkon
glass(1252, 52, 300, 180, 34)
text(1280, 96, "Prague", 19, 600, opacity=.85)
text(1278, 176, "4°", 78, 300)
glyph("sun", 1494, 118, 60)
text(1524, 180, "Clear", 20, 600, "end")
text(1524, 206, "H 6°  L -1°", 17, anchor="end", opacity=.7)

glass(1252, 256, 300, 180, 34)
text(1280, 298, "Performance", 19, 600, opacity=.85)
for i, (label, part) in enumerate((("CPU", .34), ("RAM", .61), ("GPU", .22))):
    cx = 1308 + i * 94
    ring(cx, 356, 34, part, 9)
    text(cx, 363, f"{int(part * 100)}%", 18, 600, "middle")
    text(cx, 416, label, 15, anchor="middle", opacity=.7)

# tři panely dole
Y, PH = 780, 92
glass(34, Y, 400, PH, 34)
add(f'<g transform="translate(58 {Y + 22}) scale(1)">{fill(DROP)}</g>')
glyph("search", 134, Y + 46, 28)
for i in range(4):
    cx = 190 + i * 40
    add(dot(cx, Y + 46, 16, "#fff", f'fill-opacity="{.95 if i == 0 else .22}"'))
    text(cx, Y + 52, i + 1, 16, 600, "middle", "#8f1038" if i == 0 else "#fff")
glyph("music", 362, Y + 46, 26, .85)
add(fill(f"M392 {Y + 35}l20 11-20 11Z"))

size, gap = 62, 12
dock_w = 9 * (size + gap) - gap + 30 + 20
dx = (W - dock_w) / 2
glass(dx, Y - 6, dock_w, PH + 6, 36)
x = dx + 16
for i, (top, bottom, art) in enumerate(APPS):
    icon(x, Y + 9, size, top, bottom, art)
    if i in (0, 2, 4):
        add(dot(x + size / 2, Y + 82, 3.5))
    x += size + gap
rect(x + 2, Y + 18, 2, 46, 1, "#fff", 'opacity=".35"')
icon(x + 16, Y + 9, size, "#7fd8e6", "#2f7f9c", BIN)

glass(1166, Y, 400, PH, 34)
ring(1212, Y + 46, 24, .45, 5)
text(1212, Y + 52, "45", 15, 600, "middle")
text(1252, Y + 40, "↓ 0.3 Mb/s", 13, opacity=.85)
text(1252, Y + 62, "↑ 0.1 Mb/s", 13, opacity=.85)
for i, name in enumerate(("mic", "volume", "sliders", "gear")):
    glyph(name, 1354 + i * 36, Y + 46, 24)
text(1546, Y + 42, "21:04", 22, 700, "end")
text(1546, Y + 66, "Fri Jan 1", 14, anchor="end", opacity=.8)

add('</g>')
rect(1, 1, W - 2, H - 2, 30, "none", 'stroke="#fff" stroke-opacity=".22" stroke-width="2"')
add('</svg>')

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs", "desktop.svg"), "w", encoding="utf-8") as f:
    f.write("".join(out))
print("ok")
