"""プロフィールの活動の SVG を作る。GitHub Actions から 1 日 1 回動かす。

数えるもの:
  - 過去 1 年のコントリビューション数（非公開の分は件数だけ。リポジトリ名は出さない）
  - 今の連続日数と、この 1 年の最長
  - 直近 30 日の日ごとの数
  - 公開リポジトリ（フォークと EXCLUDE を除く）の言語の割合

使い方: GITHUB_TOKEN=... python3 scripts/stats.py <出力フォルダ>
標準ライブラリだけで動く。
"""
import datetime as dt
import json
import os
import sys
import urllib.request

USER = "k-aoshima"
EXCLUDE = {"k-aoshima", "lull-preview"}  # プロフィール自身と、ビルド成果物だけのリポジトリ
TOP_LANGS = 5
JST = dt.timezone(dt.timedelta(hours=9))


def today():
    return dt.datetime.now(JST).date().isoformat()

THEMES = {
    "light": dict(bg="#F4F4EF", panel="#FBFBF8", fg="#20242B", dim="#575B63", faint="#666A72", ui="#84878D",
                  track="#E4E5E1", sel_bg="#20242B", sel_fg="#F4F4EF",
                  ansi=["#0058A0", "#00654A", "#9A3C78", "#8A5800", "#006A8C", "#BE3F0E"]),
    "dark": dict(bg="#15171C", panel="#1A1D23", fg="#D9DCE3", dim="#A7ACB6", faint="#9196A1", ui="#707684",
                 track="#2A2E36", sel_bg="#D9DCE3", sel_fg="#15171C",
                 ansi=["#72B2FF", "#2FAA80", "#E58EC6", "#EDBE4F", "#5CC6EE", "#FF9670"]),
}
MONO = "'JetBrains Mono', 'SF Mono', Menlo, Consolas, monospace"
JP = "'Hiragino Sans', 'Hiragino Kaku Gothic ProN', 'Yu Gothic UI', Meiryo, 'Noto Sans JP', sans-serif"


def gql(query, **variables):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as r:
        body = json.load(r)
    if "errors" in body:
        raise SystemExit(f"GraphQL error: {body['errors']}")
    return body["data"]


def fetch():
    d = gql("""
    query($login: String!) {
      user(login: $login) {
        contributionsCollection {
          contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } }
        }
        repositories(first: 100, privacy: PUBLIC, ownerAffiliations: OWNER, isFork: false) {
          nodes { name languages(first: 10, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name color } } } }
        }
      }
    }""", login=USER)["user"]
    cal = d["contributionsCollection"]["contributionCalendar"]
    days = [(x["date"], x["contributionCount"]) for w in cal["weeks"] for x in w["contributionDays"]]
    langs = {}
    for repo in d["repositories"]["nodes"]:
        if repo["name"] in EXCLUDE:
            continue
        for e in repo["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    return cal["totalContributions"], days, langs


def streaks(days):
    t = today()
    counts = [c for d, c in days if d <= t]
    longest = run = 0
    for c in counts:
        run = run + 1 if c > 0 else 0
        longest = max(longest, run)
    cur = 0
    seq = counts[:-1] if counts and counts[-1] == 0 else counts  # 今日まだ何もしていなくても途切れ扱いにしない
    for c in reversed(seq):
        if c == 0:
            break
        cur += 1
    return cur, longest


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(c, total, days, langs, cur, longest, updated):
    W, H = 840, 300
    x0, y0, x1, y1 = 12, 18, W - 12, H - 12
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         "<style>",
         ".grow{transform-box:fill-box;transform-origin:bottom;animation:g .5s ease-out}",
         ".fill{transform-box:fill-box;transform-origin:left;animation:f .6s ease-out}",
         "@keyframes g{from{transform:scaleY(0)}}@keyframes f{from{transform:scaleX(0)}}",
         "@media (prefers-reduced-motion: reduce){.grow,.fill{animation:none}}",
         "</style>",
         f'<rect width="{W}" height="{H}" fill="{c["bg"]}"/>',
         f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{c["panel"]}" stroke="{c["ui"]}" stroke-width="1.5"/>',
         f'<rect x="{x0 + 14}" y="{y0 - 9}" width="84" height="18" fill="{c["bg"]}"/>',
         f'<text x="{x0 + 22}" y="{y0 + 5}" font-family="{MONO}" font-size="14" font-weight="700" fill="{c["fg"]}">activity</text>']

    # 左: 数字
    lx, ly = x0 + 24, y0 + 44
    rows = [("contributions", f"{total:,}", "過去1年"),
            ("streak", f"{cur} 日", f"最長 {longest} 日"),
            ("active days", f"{sum(1 for _, n in days if n > 0)} 日", "過去1年")]
    for i, (k, v, note) in enumerate(rows):
        y = ly + i * 34
        o.append(f'<text x="{lx}" y="{y}" font-family="{MONO}" font-size="13" fill="{c["faint"]}">{k}</text>')
        o.append(f'<text x="{lx + 128}" y="{y}" font-family="{MONO}" font-size="18" font-weight="700" fill="{c["fg"]}">{esc(v)}</text>')
        o.append(f'<text x="{lx + 128}" y="{y + 15}" font-family="{JP}" font-size="11" fill="{c["dim"]}">{esc(note)}</text>')

    # 右上: 直近 30 日の棒（LED のブロックを縦に積む）
    last = [n for d, n in days if d <= today()][-30:]
    bx, base = x0 + 330, y0 + 112
    cell, gap, maxb = 4, 2, 11
    peak = max(last) if last and max(last) > 0 else 1
    o.append(f'<text x="{bx}" y="{y0 + 30}" font-family="{MONO}" font-size="13" fill="{c["faint"]}">last 30 days</text>')
    o.append(f'<text x="{x1 - 24}" y="{y0 + 30}" text-anchor="end" font-family="{MONO}" font-size="12" fill="{c["dim"]}">max {peak}/day</text>')
    colw = 15
    for i, n in enumerate(last):
        x = bx + i * colw
        for b in range(maxb):
            o.append(f'<rect x="{x}" y="{base - (b + 1) * (cell + gap) + gap}" width="{colw - 4}" height="{cell}" fill="{c["track"]}"/>')
        k = 0 if n == 0 else max(1, round(n / peak * maxb))
        if k:
            o.append('<g class="grow">')
            for b in range(k):
                o.append(f'<rect x="{x}" y="{base - (b + 1) * (cell + gap) + gap}" width="{colw - 4}" height="{cell}" fill="{c["ansi"][0]}"/>')
            o.append("</g>")

    # 下: 言語の割合（LED の帯）
    tot = sum(langs.values()) or 1
    top = sorted(langs.items(), key=lambda kv: -kv[1])[:TOP_LANGS]
    ty = y0 + 150
    o.append(f'<text x="{lx}" y="{ty}" font-family="{MONO}" font-size="13" fill="{c["faint"]}">languages</text>')
    o.append(f'<text x="{x1 - 24}" y="{ty}" text-anchor="end" font-family="{JP}" font-size="11" fill="{c["dim"]}">公開リポジトリのみ</text>')
    barx, barw = lx, (x1 - 24) - lx
    pitch = 6
    nblk = barw // pitch
    by = ty + 12
    for i in range(nblk):
        o.append(f'<rect x="{barx + i * pitch}" y="{by}" width="4" height="8" fill="{c["track"]}"/>')
    o.append('<g class="fill">')
    start = 0
    for j, (name, size) in enumerate(top):
        cnt = round(size / tot * nblk)
        for i in range(start, min(nblk, start + cnt)):
            o.append(f'<rect x="{barx + i * pitch}" y="{by}" width="4" height="8" fill="{c["ansi"][j % 6]}"/>')
        start += cnt
    o.append("</g>")
    lgx, lgy = lx, by + 30
    for j, (name, size) in enumerate(top):
        x = lgx + j * 150
        o.append(f'<rect x="{x}" y="{lgy - 9}" width="8" height="8" fill="{c["ansi"][j % 6]}"/>')
        o.append(f'<text x="{x + 14}" y="{lgy}" font-family="{MONO}" font-size="12" fill="{c["fg"]}">{esc(name)} <tspan fill="{c["dim"]}">{size / tot * 100:.1f}%</tspan></text>')

    # ステータスライン
    sy = y1 - 26
    o.append(f'<rect x="{x0 + 1}" y="{sy}" width="{x1 - x0 - 2}" height="25" fill="{c["sel_bg"]}"/>')
    o.append(f'<text x="{x0 + 12}" y="{sy + 17}" font-family="{MONO}" font-size="13" font-weight="700" fill="{c["sel_fg"]}">STATS</text>')
    o.append(f'<text x="{x0 + 70}" y="{sy + 17}" font-family="{MONO}" font-size="13" fill="{c["sel_fg"]}">│ github.com/{USER}</text>')
    o.append(f'<text x="{x1 - 12}" y="{sy + 17}" text-anchor="end" font-family="{MONO}" font-size="13" fill="{c["sel_fg"]}">updated {updated}</text>')
    o.append("</svg>")
    return "\n".join(o)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "assets"
    total, days, langs = fetch()
    cur, longest = streaks(days)
    updated = dt.datetime.now(JST).strftime("%Y-%m-%d")
    os.makedirs(out, exist_ok=True)
    for name, c in THEMES.items():
        with open(os.path.join(out, f"stats-{name}.svg"), "w") as f:
            f.write(svg(c, total, days, langs, cur, longest, updated))
    print(f"total={total} streak={cur} longest={longest} langs={sorted(langs.items(), key=lambda kv: -kv[1])[:TOP_LANGS]}")


if __name__ == "__main__":
    main()
