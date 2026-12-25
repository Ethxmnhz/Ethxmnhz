"""Draws card.svg: a profile card with the avatar and live GitHub numbers."""
import base64
import json
import os
import urllib.request
from xml.sax.saxutils import escape

USER = "Ethxmnhz"


def api(path):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": USER}
    if os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    req = urllib.request.Request("https://api.github.com" + path, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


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

rows = [
    ("#", "minhaz@ethxmnhz"),
    ("Role", "Penetration Tester, Founder"),
    ("Building", "HackoSquad, AttaCai"),
    ("Focus", "Core security, AI security, pipelines"),
    ("Cloud", "GCP, Azure, Cloudflare, Docker, MCP"),
    ("Languages", "Python, Rust, Bash"),
    ("Learning", "C++ (very hyped)"),
    ("", ""),
    ("#", "Highlights"),
    ("HackoSquad", "3,000+ users, 200+ hours"),
    ("CTFs", "10+ organised"),
    ("Bug bounty", "20+ bugs reported"),
    ("Writing", "medium.com/@shaikhminhaz1975"),
    ("LinkedIn", "linkedin.com/in/minhazshaikh"),
    ("", ""),
    ("#", "GitHub, live"),
    ("Repos", f'{user["public_repos"]}'),
    ("Stars", f"{stars}"),
    ("Followers", f'{user["followers"]}'),
    ("Commits", f"{commits:,}"),
]

try:
    with open("avatar.png", "rb") as f:
        avatar = base64.b64encode(f.read()).decode("ascii")
except Exception:
    avatar = ""

W, H = 900, 500
out = [
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">',
    "<style>text{font:15px Consolas,Menlo,monospace;fill:#F3E6D8;white-space:pre}"
    ".k{fill:#E8956F}.h{fill:#A9BC98;font-weight:700}.d{fill:#7A675C}"
    ".n{font:700 19px -apple-system,Segoe UI,Helvetica,Arial,sans-serif;fill:#F3E6D8}"
    ".s{font:14px -apple-system,Segoe UI,Helvetica,Arial,sans-serif;fill:#E8956F}"
    ".t{font:13px -apple-system,Segoe UI,Helvetica,Arial,sans-serif;fill:#B9A594}</style>",
    f'<rect width="{W}" height="{H}" rx="20" fill="#2B211D"/>',
    '<defs><clipPath id="av"><circle cx="175" cy="170" r="98"/></clipPath></defs>',
]
if avatar:
    out.append(
        f'<image x="77" y="72" width="196" height="196" href="data:image/png;base64,{avatar}" '
        'clip-path="url(#av)" preserveAspectRatio="xMidYMid slice"/>'
    )
else:
    out.append(
        '<circle cx="175" cy="170" r="98" fill="#3B2F2A"/>'
        '<text x="175" y="184" text-anchor="middle" class="n">MS</text>'
    )
out += [
    '<circle cx="175" cy="170" r="98" fill="none" stroke="#D9734E" stroke-width="3"/>',
    '<text x="175" y="306" text-anchor="middle" class="n">Minhaz Shaikh</text>',
    '<text x="175" y="330" text-anchor="middle" class="s">@ethxmnhz</text>',
    '<text x="175" y="356" text-anchor="middle" class="t">I am a builder.</text>',
]
for i, (key, value) in enumerate(rows):
    y = 52 + i * 21
    if key == "#":
        out.append(f'<text x="350" y="{y}" class="h">{escape(value)} {"─" * (54 - len(value))}</text>')
    elif key:
        dots = "." * (14 - len(key))
        out.append(
            f'<text x="350" y="{y}" xml:space="preserve"><tspan class="k">{key}</tspan> '
            f'<tspan class="d">{dots}</tspan> {escape(value)}</text>'
        )
out.append("</svg>")

with open("card.svg", "w", encoding="utf-8") as f:
    f.write("\n".join(out))
