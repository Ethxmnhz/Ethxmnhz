"""Draws card.svg: a neofetch-style profile card with live GitHub numbers."""
import json, os, urllib.request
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

art = r"""
       (  (  (
        )  )  )
     .------------.
     |            |___
     |    >_      |   \
     |            |   |
     |  ethxmnhz  |___/
     |            |
      \          /
   ____'--------'____
   \________________/

     I am a builder.
""".strip("\n").split("\n")

rows = [
    ("#", "minhaz@ethxmnhz"),
    ("Role", "Penetration Tester, Founder"),
    ("Building", "HackoSquad, ATTACAI"),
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

out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 440">',
       '<style>text{font:15px Consolas,Menlo,monospace;fill:#F3E6D8;white-space:pre}'
       '.k{fill:#E8956F}.h{fill:#A9BC98;font-weight:700}.d{fill:#7A675C}</style>',
       '<rect width="900" height="440" rx="20" fill="#2B211D"/>']
for i, line in enumerate(art):
    out.append(f'<text x="30" y="{90 + i*20}" class="k" xml:space="preserve">{escape(line)}</text>')
for i, (key, value) in enumerate(rows):
    y = 45 + i * 21
    if key == "#":
        out.append(f'<text x="330" y="{y}" class="h">{escape(value)} {"─" * (58 - len(value))}</text>')
    elif key:
        dots = "." * (14 - len(key))
        out.append(f'<text x="330" y="{y}" xml:space="preserve"><tspan class="k">{key}</tspan> <tspan class="d">{dots}</tspan> {escape(value)}</text>')
out.append("</svg>")

with open("card.svg", "w", encoding="utf-8") as f:
    f.write("\n".join(out))
