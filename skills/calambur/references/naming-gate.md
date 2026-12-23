# Naming gate — when a calambur becomes a name

A joke needs no uniqueness; a brand does. Apply this **only when naming a real project/brand**.

## Quick uniqueness triage (free, no auth)

1. **GitHub exact-name:** `api.github.com/search/repositories?q=<name>+in:name`, filter `items[].name == <name>` (~10 search req/min unauthenticated).
2. **npm:** `registry.npmjs.org/<name>` → 404 = free, 200 = taken.
3. **Meaning:** Wiktionary / dictionary — hidden slang? (cf. *zook* = Kashmiri). One web search `"<name>"` for brands/products.
4. *(optional)* **Domain:** .com / .io availability.

Bundled: `scripts/quick-unique.py NAME [NAME...]` (GitHub + npm). **A name can be npm-free yet GitHub-taken** — e.g. `zookk`: npm free, but `jeelybeely/Zookk` exists. Check both. The API triage is faster and more thorough than manual search.

## Zooko's triangle

[Zooko's triangle](https://en.wikipedia.org/wiki/Zooko%27s_triangle): a network naming scheme picks at most **two** of three properties:

- **Human-meaningful** — memorable, low-entropy.
- **Secure** — collision / squatting resistant.
- **Decentralized** — resolves without a central authority.

Mapping: **Groan Index = human-meaningful**, **uniqueness = secure**, **ENS / Nostr / Namecoin = decentralized**. Funny names collide; unique names tend to be meaningless (the zookk-style abstract coin). Find the rare coin that is *both* — or knowingly sacrifice a vertex. Some systems (ENS, Nostr) claim to break the trilemma. (`zookk ≈ Zooko` — a happy easter egg.)
