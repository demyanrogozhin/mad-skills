#!/usr/bin/env python3
"""Quick uniqueness triage for a name — GitHub exact-name repos + npm availability.

Usage: quick-unique.py NAME [NAME ...]
Fast, free, no auth. GitHub search is rate-limited to ~10 req/min unauthenticated.
A name can be npm-free yet GitHub-taken; check both. Add a Wiktionary/web check for
hidden meanings (cf. zook = Kashmiri slang) before committing to a public brand.
"""
import sys
import json
import urllib.request
import urllib.error


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "calambur-quick-unique"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception:
        return None, ""


def main(names):
    for name in names:
        print(f"=== {name} ===")
        code, body = get(
            f"https://api.github.com/search/repositories?q={name}+in:name&per_page=10"
        )
        if code == 200 and body:
            d = json.loads(body)
            exact = [i for i in d.get("items", []) if i["name"].lower() == name.lower()]
            print(f"GitHub: {d.get('total_count')} fuzzy, {len(exact)} exact-name")
            for i in exact:
                print(f"  - {i['full_name']}  *{i['stargazers_count']}  {i.get('description') or '(no desc)'}")
        else:
            print(f"GitHub: HTTP {code} (rate-limited or blocked)")
        code, _ = get(f"https://registry.npmjs.org/{name}")
        print(f"npm: {'FREE' if code == 404 else 'TAKEN (' + str(code) + ')'}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    main(sys.argv[1:])
