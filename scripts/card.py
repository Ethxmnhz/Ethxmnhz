"""Builds dark_mode.svg and light_mode.svg: a neofetch-style profile card.

Run from the repository root:  python3 scripts/card.py
Data comes from the public GitHub REST API (GITHUB_TOKEN is used when present).
"""
import datetime
import json
import os
import urllib.request
from xml.sax.saxutils import escape

USER = "Ethxmnhz"

# Pixel-art portrait converted to ASCII (40 columns x 28 rows).
ART = r"""             ..........  ..:::..
           .............   .  .....
         ..........::...        ....
       .....................       .
     .............   ..........       .
     ......................        .....
    ...................::::...   ........
   ..       ...:--=--===+++++=-:.........
  ....    ...:--====++++++***++=-... .  :
  .:    ..::--====+++++++******+=:     ..
    :  :-:.:::--=+********+++++++=-   ..
    -=.=+===-:.::-=****+-::..:---=+: :.
   :+*++*++--:::--=+***=--:.::-=+**-+++.
   :**+###*++++=--=+**+=--==+++****=+*+.
    +*+######**+++**#%#*++++**#####+=++
    .***######****###%##***#######*+**:
     .=+*#######*#**##**#*#######*+=+:
       -+**######*======+**####**+-.
       :=++***+===========-=***++=-
        -=++**++===+======++***+=-.     ..
        .+=++******+==++*****++=:
        .**++++***++++++***++=+:
      ..-****++======-=---==+++::---:"""

W, H = 1000, 520
LEFT, IX, Y0, LH, COL = 24, 408, 36, 19, 24

THEMES = {
    "dark_mode.svg": dict(
        bg="#1B1512", art="#EADFD3", head="#F6ECE0", key="#E8956F",
        val="#D9CBBE", cc="#6F5E54", num="#A9BC98", foot="#6F5E54",
    ),
    "light_mode.svg": dict(
        bg="#FBF3E7", art="#3B2F2A", head="#2B211D", key="#B5562F",
        val="#4A3B33", cc="#C0A996", num="#5F7F4F", foot="#B9A594",
    ),
}


def api(path):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": USER}
    if os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    req = urllib.request.Request("https://api.github.com" + path, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def uptime(created):
    start = datetime.datetime.strptime(created, "%Y-%m-%dT%H:%M:%SZ")
    now = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)
    years = now.year - start.year
    months = now.month - start.month
    days = now.day - start.day
    if days < 0:
        months -= 1
        first = now.replace(day=1)
        prev = first - datetime.timedelta(days=1)
        days += prev.day
    if months < 0:
        years -= 1
        months += 12
    parts = []
    if years:
        parts.append(f"{years} year{'s' if years != 1 else ''}")
    if months:
        parts.append(f"{months} month{'s' if months != 1 else ''}")
    parts.append(f"{days} day{'s' if days != 1 else ''}")
    return ", ".join(parts)


user = api(f"/users/{USER}")
repos, page = [], 1
while True:
    batch = api(f"/users/{USER}/repos?per_page=100&page={page}")
    repos += batch
    if len(batch) < 100:
        break
    page += 1
stars = sum(r["stargazers_count"] for r in repos if not r["fork"])
commits = api(f"/search/commits?q=author:{USER}&per_page=1")["total_count"]
age = uptime(user["created_at"])

ROWS = [
    ("OS", "Windows 11, Android, Linux"),
    ("Uptime", age),
    ("Role", "Penetration Tester, Founder"),
    ("Building", "HackoSquad, AttaCai"),
    ("Focus", "Core security, AI security, pipelines"),
    ("Cloud", "Docker, GCP, Azure, Cloudflare, MCP"),
    ("Code", "Python, JavaScript, PowerShell, Bash, Rust"),
    ("Learning", "C++ (very hyped)"),
    ("Writing", "medium.com/@shaikhminhaz1975"),
    ("Contact.LinkedIn", "linkedin.com/in/minhazshaikh"),
    ("Contact.Email", "officialmnhz@gmail.com"),
    ("Contact.Website", "hackosquad.com"),
    ("Open to", "CTF sponsorships, training, AI security"),
    ("Location", "Mumbai, India"),
]

HIGHLIGHTS = [
    ("HackoSquad", "3,000+ users, 200+ hours, 10+ CTFs"),
    ("Bug bounty", "20+ bugs reported"),
]

STATS = [
    ("Repos", f'{user["public_repos"]}   |   Stars {stars}'),
    ("Commits", f'{commits:,}   |   Followers {user["followers"]}'),
]


def info_lines():
    lines = [("head", "minhaz@ethxmnhz", None)]
    lines += [("row", k, v) for k, v in ROWS]
    lines.append(("blank", None, None))
    lines.append(("head", "Highlights", None))
    lines += [("row", k, v) for k, v in HIGHLIGHTS]
    lines.append(("blank", None, None))
    lines.append(("head", "GitHub Stats", None))
    lines += [("num", k, v) for k, v in STATS]
    return lines


def build(theme):
    c = THEMES[theme]
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        'font-family="Consolas, \'Cascadia Mono\', Menlo, \'DejaVu Sans Mono\', monospace" font-size="15">',
        "<style>",
        "text, tspan { white-space: pre; }",
        f".art {{ fill: {c['art']}; }}",
        f".head {{ fill: {c['head']}; font-weight: 700; }}",
        f".key {{ fill: {c['key']}; }}",
        f".value {{ fill: {c['val']}; }}",
        f".num {{ fill: {c['num']}; font-weight: 700; }}",
        f".cc {{ fill: {c['cc']}; }}",
        f".foot {{ fill: {c['foot']}; font-size: 12px; }}",
        "</style>",
        f'<rect width="{W}" height="{H}" rx="16" fill="{c["bg"]}"/>',
        f'<text class="art" x="{LEFT}" y="{Y0}" xml:space="preserve">',
    ]
    for i, line in enumerate(ART.splitlines()):
        out.append(f'<tspan x="{LEFT}" y="{Y0 + i * LH}">{escape(line)}</tspan>')
    out.append("</text>")

    out.append(f'<text x="{IX}" y="{Y0}" xml:space="preserve">')
    y = Y0
    for kind, key, value in info_lines():
        if kind == "head":
            title = escape(key)
            if key == "minhaz@ethxmnhz":
                out.append(
                    f'<tspan x="{IX}" y="{y}" class="head">{title}</tspan>'
                    f'<tspan class="cc"> {"\u2500" * (64 - len(key))}</tspan>'
                )
            else:
                label = ". " + key
                out.append(
                    f'<tspan x="{IX}" y="{y}" class="cc">. </tspan>'
                    f'<tspan class="head">{escape(key)}</tspan>'
                    f'<tspan class="cc"> {"\u2500" * (60 - len(label))}</tspan>'
                )
        elif kind == "row" or kind == "num":
            prefix = ". " + key + ":"
            dots = "." * max(2, COL - len(prefix))
            cls = "value" if kind == "row" else "num"
            out.append(
                f'<tspan x="{IX}" y="{y}" class="cc">. </tspan>'
                f'<tspan class="key">{escape(key)}</tspan>'
                f'<tspan class="cc">:{dots} </tspan>'
                f'<tspan class="{cls}">{escape(value)}</tspan>'
            )
        y += LH
    out.append("</text>")

    today = datetime.date.today().isoformat()
    out.append(
        f'<text x="{W - 24}" y="{H - 22}" text-anchor="end" class="foot">'
        f'refreshed {today} - github.com/{USER}</text>'
    )
    out.append("</svg>")
    return "\n".join(out)


for filename in THEMES:
    with open(filename, "w", encoding="utf-8") as f:
        f.write(build(filename))
print("wrote", ", ".join(THEMES))
