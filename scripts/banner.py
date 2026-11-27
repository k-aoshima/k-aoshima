import sys
out = sys.argv[1]
T = {
 "light": dict(bg="#F4F4EF", panel="#FBFBF8", fg="#20242B", dim="#575B63", deco="#A7AAAF", ui="#84878D", sel_bg="#20242B", sel_fg="#F4F4EF", blue="#0058A0", green="#00654A"),
 "dark":  dict(bg="#15171C", panel="#1A1D23", fg="#D9DCE3", dim="#A7ACB6", deco="#4B505B", ui="#707684", sel_bg="#D9DCE3", sel_fg="#15171C", blue="#72B2FF", green="#2FAA80"),
}
MONO = "'JetBrains Mono', 'SF Mono', Menlo, Consolas, 'BIZ UDGothic', monospace"
JP = "'Hiragino Sans', 'Hiragino Kaku Gothic ProN', 'Yu Gothic UI', Meiryo, 'Noto Sans JP', sans-serif"
W, H = 840, 236
def svg(c):
    x0, y0, x1, y1 = 12, 18, W-12, H-12
    s = []
    s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
    s.append(f'<rect width="{W}" height="{H}" fill="{c["bg"]}"/>')
    s.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{c["panel"]}" stroke="{c["ui"]}" stroke-width="1.5"/>')
    # title in border
    s.append(f'<rect x="{x0+14}" y="{y0-9}" width="52" height="18" fill="{c["bg"]}"/>')
    s.append(f'<text x="{x0+22}" y="{y0+5}" font-family="{MONO}" font-size="14" font-weight="700" fill="{c["fg"]}">xami</text>')
    lx = x0 + 24
    def line(y, parts):
        t = f'<text x="{lx}" y="{y}" font-size="15">'
        for txt, col, fam, wt in parts:
            t += f'<tspan font-family="{fam}" fill="{col}" font-weight="{wt}">{txt}</tspan>'
        return t + '</text>'
    s.append(line(y0+38, [("~ % ", c["green"], MONO, 400), ("whoami", c["fg"], MONO, 400)]))
    s.append(line(y0+62, [("Xami", c["fg"], MONO, 700)]))
    s.append(line(y0+96, [("~ % ", c["green"], MONO, 400), ("cat about.txt", c["fg"], MONO, 400)]))
    s.append(line(y0+120, [("エンジニアが毎日使う道具と、その UI を作っています。", c["fg"], JP, 400)]))
    s.append(line(y0+144, [("見た目は CLI/TUI の懐かしい形、中身は今の質。", c["dim"], JP, 400)]))
    s.append(line(y0+170, [("~ % ", c["green"], MONO, 400), ("█", c["blue"], MONO, 400)]))
    # status line
    sy = y1 - 26
    s.append(f'<rect x="{x0+1}" y="{sy}" width="{x1-x0-2}" height="25" fill="{c["sel_bg"]}"/>')
    s.append(f'<text x="{x0+12}" y="{sy+17}" font-family="{MONO}" font-size="13" font-weight="700" fill="{c["sel_fg"]}">NORMAL</text>')
    s.append(f'<text x="{x0+84}" y="{sy+17}" font-family="{MONO}" font-size="13" fill="{c["sel_fg"]}">│ macOS · Swift · Python · TypeScript · local LLM</text>')
    s.append(f'<text x="{x1-12}" y="{sy+17}" text-anchor="end" font-family="{MONO}" font-size="13" fill="{c["sel_fg"]}">zenn.dev/bmexami</text>')
    s.append('</svg>')
    return "\n".join(s)
import os
os.makedirs(out, exist_ok=True)
for k, c in T.items():
    open(f"{out}/banner-{k}.svg", "w").write(svg(c))
