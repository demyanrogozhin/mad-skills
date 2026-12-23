---
name: calambur
description: Associative imagination engine — generate names, absurd brands, puns, taglines, logo motifs and project ideas by colliding incompatible domains and fusing their seeds via wordplay. Mode-based (funny word / unique name / Zooko's triangle / logo / hybrid); scores funniness (Groan Index), seeds at random to escape context gravity, and checks uniqueness when a calambur becomes a name. Use when naming, branding, ideating, writing witty copy, or loosening a stuck imagination.
version: 1.6.1
metadata:
  created_by: operator drop 2026-12-23 (Gas City dom), authored with the lead
  license: MIT
---

# Calambur

A pun is a small explosion of meaning. Collide incompatible domains, fuse their seeds through wordplay, push to absurdity, harvest anything — a name, brand, idea, motif, tagline, joke. **A calambur is a joke (surprise), not a name: uniqueness is optional for the joke, required only when it becomes a brand.**

## Pick a mode (what are you making?)

| Goal | Mode | Reference |
|---|---|---|
| A funny word / joke | Groan Index + dadaism; uniqueness optional | [groan-index](references/groan-index.md) · [dadaism](references/dadaism.md) |
| A unique name / brand | naming gate: uniqueness + Zooko | [naming-gate](references/naming-gate.md) |
| Work / break Zooko's triangle | pick two of human-meaningful / secure / decentralized | [naming-gate §Zooko](references/naming-gate.md) |
| A logo / art direction | associative-logo application | [associative-logo](references/associative-logo.md) |
| Hybrid / in-between | combine modes | — |

Every mode: **seed at random** ([random-walk](references/random-walk.md)) to escape context gravity; play **paired** ([rally](references/paired-rally.md)) when a partner is present.

## Core method

1. **Seed at random, outside the context** (random Wikipedia / news / slang) → first strange word → random transition → a second stranger from another world.
2. **Fuse via wordplay** (portmanteau, homophone, calambur, double meaning, cross-language). Say it aloud; prefer polysemy; the third association is fresh.
3. **Push to absurdity, non-banal:** pine+apple=pineapple is banal; pineapple+apple+pen (PPAP 🍍🖊️) is the target. Both meanings true at once, but the pairing must surprise.
4. **Harvest & select:** quantity first, keep what resonates or explains itself. Judge by the mode's criterion — Groan Index for jokes, uniqueness for names.

## Rules

The incompatible is the point · seed at random · non-banal (PPAP) · quantity then select · joke ≠ name (uniqueness optional for jokes) · public brands English-only + uniqueness-gated · markdown-only, portable (the uniqueness script needs network).

## References

[random-walk](references/random-walk.md) · [groan-index](references/groan-index.md) · [naming-gate](references/naming-gate.md) (uniqueness + Zooko) · [dadaism](references/dadaism.md) · [paired-rally](references/paired-rally.md) · [associative-logo](references/associative-logo.md). Script: `scripts/quick-unique.py`. Related: `taste-skill`, `create-readme` / `README-STYLE.md`.
