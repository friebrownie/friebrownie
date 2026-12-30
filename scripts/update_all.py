"""Refresh public GitHub facts without third-party dependencies."""
import json
import os
import re
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
USER = "friebrownie"
PULLS = [
    ("Ray-lea/Argus", 1246, "Argus", "Clarified keyboard shortcuts across 13 README languages."),
    ("nextlevelbuilder/ui-ux-pro-max-skill", 914, "UI UX Pro Max", "Translated the README into Spanish and linked it from the language menu."),
]


def get(path):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "blue-ocean-profile"}
    if token := os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    with urlopen(Request("https://api.github.com/" + path, headers=headers), timeout=25) as response:
        return json.load(response)


def status(data):
    if data["merged_at"]:
        return "Merged"
    if data["state"] == "closed":
        return "Closed"
    return "Draft" if data["draft"] else "Open"


def render_pulls():
    rows = ["| Pull request | Contribution | Status |", "| --- | --- | --- |"]
    for repo, number, name, description in PULLS:
        pr = get(f"repos/{repo}/pulls/{number}")
        if pr["user"]["login"] != USER:
            raise ValueError("Unexpected author")
        link = f"[{name} #{number}](https://github.com/{repo}/pull/{number})"
        rows.append(f"| {link} | {description} | {status(pr)} |")
    return "\n".join(rows)


def activity():
    repos = []
    page = 1
    while True:
        batch = get(f"users/{USER}/repos?type=owner&per_page=100&page={page}")
        repos.extend(repo for repo in batch if not repo["private"])
        if len(batch) < 100:
            break
        page += 1
    languages = set()
    for repo in repos:
        if not repo["fork"] and repo["name"] != USER:
            languages.update(get(f"repos/{USER}/{repo['name']}/languages"))
    pulls = get(f"search/issues?q=author%3A{USER}+is%3Apr+is%3Apublic&per_page=1")
    if pulls["incomplete_results"]:
        raise ValueError("Incomplete pull request count")
    return [(len(repos), "Public repos"), (len(languages), "Languages"), (pulls["total_count"], "Public PRs")]


def card(values, label):
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="570" height="106" viewBox="0 0 570 106">',
        f'<title>{label}</title>',
        '<rect width="570" height="106" rx="14" fill="#0b192b"/>',
        '<path d="M190 20v66M380 20v66" stroke="#294765"/>',
        '<g font-family="Arial, sans-serif" text-anchor="middle">',
    ]
    for i, (number, name) in enumerate(values):
        x = 95 + 190 * i
        parts.extend([
            f'<text x="{x}" y="51" font-weight="bold" font-size="38" fill="#70d6ff">{number}</text>',
            f'<text x="{x}" y="82" font-size="25" fill="#dceaff">{name}</text>',
        ])
    return "\n".join(parts + ["</g></svg>", ""])


def main():
    readme = ROOT / "README.md"
    original = readme.read_text(encoding="utf-8")
    values = activity()
    label = ", ".join(f"{num} {key}" for num, key in values)
    table = render_pulls()
    text, count = re.subn(r"<!-- pulls:start -->.*?<!-- pulls:end -->",
                          f"<!-- pulls:start -->\n\n{table}\n\n<!-- pulls:end -->", original, flags=re.S)
    text, images = re.subn(r'(src="./assets/activity.svg" width="570" alt=")[^"]*"',
                           lambda m: m[1] + label + '"', text)
    if count != 1 or images != 1:
        raise ValueError("Expected a single activity card and pull request block")
    for file, content in [(ROOT / "assets/activity.svg", card(values, label)), (readme, text)]:
        if not file.exists() or file.read_text(encoding="utf-8") != content:
            file.write_text(content, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
