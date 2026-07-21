#!/usr/bin/env python3
"""Emit the awesome-list README for the "Runs on Compute" public repo from the
same ledger.json the site renders — one source of truth.

Each entry carries a **donate badge to that project's OWN funding** (Sponsors,
Ko-fi, Open Collective, …). The list is a genuine, even-handed resource; TokenTip
is the publisher and point of view, not the only road. That honesty is what makes
it worth starring and citing rather than reading as an ad.
"""
import json
import re
import sys
import urllib.parse

DATA = "data/ledger.json"

PLATFORM = {
    "github": "GitHub Sponsors", "ko_fi": "Ko-fi", "open_collective": "Open Collective",
    "buy_me_a_coffee": "Buy Me a Coffee", "patreon": "Patreon", "polar": "Polar",
    "issuehunt": "IssueHunt", "liberapay": "Liberapay", "tidelift": "Tidelift",
    "custom": "Donate",
}
COLOR = "2ea043"  # GitHub sponsor green


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def shield(label, message, url):
    def enc(s):
        return urllib.parse.quote(s.replace("-", "--").replace("_", "__"))
    src = f"https://img.shields.io/badge/{enc(label)}-{enc(message)}-{COLOR}?style=flat-square"
    return f"[![{message}]({src})]({url})"


def donate_badge(entry):
    f = entry.get("funding") or []
    if f:
        primary = f[0]
        return shield("donate", PLATFORM.get(primary["platform"], "Donate"), primary["url"])
    # no declared funding — point at the repo's own sponsor surface
    return shield("support", "on GitHub", entry["url"])


def stars(n):
    return f"{n/1000:.1f}k★" if n >= 1000 else f"{n}★"


def main():
    d = json.load(open(DATA))
    L = []
    L += [
        "# Runs on Compute [![Awesome](https://awesome.re/badge-flat2.svg)](https://awesome.re)",
        "",
        "> The open-source AI tools that run on inference — and how to fund the people who build them.",
        "",
        "Open source used to cost maintainers their time. It still does — but a second "
        "bill arrived, paid in **compute**: the agents, evals, and models these tools call "
        "every day. This is a curated, living directory of open-source projects that run on "
        "inference, and the people who quietly pay for it.",
        "",
        "**Each project links its own funding first** — GitHub Sponsors, Ko-fi, Open "
        "Collective, wherever the maintainer already is. Support them however you can.",
        "",
        f"Published by **[TokenTip](https://tokentip.to)** — the way readers can fund a "
        f"maintainer's compute directly, every fee shown. See the "
        f"[rendered directory](https://tokentip.to/runs-on-compute). "
        f"_Generated {d['generated']} · {d['count']} projects · refreshed monthly._",
        "",
        "[![Fund the compute your work runs on](https://tokentip.to/badge/copyleftdev.svg?logo=1)](https://tokentip.to/@copyleftdev)",
        "",
        "## Contents",
        "",
    ]
    for c in d["categories"]:
        L.append(f"- [{c['name']}](#{slug(c['name'])})")
    L += ["- [Contributing](#contributing)", "- [License](#license)", ""]

    for c in d["categories"]:
        L += [f"## {c['name']}", "", f"> {c['blurb']}", ""]
        for e in c["entries"]:
            lang = f" · `{e['lang']}`" if e.get("lang") else ""
            desc = (e.get("desc") or "").strip().rstrip(".")
            L.append(
                f"- **[{e['repo']}]({e['url']})** {stars(e['stars'])}{lang} — "
                f"{desc}. {donate_badge(e)}"
            )
        L.append("")

    L += [
        "## Contributing",
        "",
        "Know an open-source project that **runs on compute** and **accepts funding**? "
        "Open a pull request — or open an issue with the repo link. Inclusion criteria: "
        "genuinely calls model inference (not a link collection), active, and has a real "
        "funding link. We exclude mega-corp repos (they don't need tips) and tools whose "
        "purpose is evading detection.",
        "",
        "Maintain something here and want readers to fund your **compute** directly? "
        "[Claim a TokenTip page](https://tokentip.to) and add the badge.",
        "",
        "## License",
        "",
        "[CC0-1.0](LICENSE) — public domain. Share it, fork it, build on it.",
        "",
    ]
    sys.stdout.write("\n".join(L))


if __name__ == "__main__":
    main()
