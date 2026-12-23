<div align="center">

<img src="logo.svg" alt="mad-skills logo" width="96" />

# mad-skills

**A personal grimoire of absurd imagination engines.**

[![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-standard-7c3aed)](https://agentskills.io)
[![made with dada](https://img.shields.io/badge/made%20with-dada-22d3ee)](#)

</div>

> Two sibling skills for creative wordplay: **calambur** (associative ideation — names, brands, puns, ideas) and **dadaism** (maximal-OOD dadaist generation — pure surprise). Built on one idea: a pun is a small explosion of meaning, and creativity lives at high perplexity.

## Skills

| Skill | What it does |
|---|---|
| **[calambur](skills/calambur/SKILL.md)** | Associative imagination engine. Collide incompatible domains, fuse their seeds via wordplay, push to absurdity, harvest names / brands / puns / taglines / logo motifs / project ideas. Mode-based (funny word · unique name · Zooko's triangle · logo · hybrid). A **Groan Index** scores funniness; **random-walk seeding** escapes context gravity; a **uniqueness gate** (GitHub + npm + Zooko) applies when a calambur becomes a name. |
| **[dadaism](skills/dadaism/SKILL.md)** | Maximal-OOD dadaist generation. Random dictionary + code-switching + automatic writing → pure absurdity, high perplexity, broken prediction. No uniqueness gate (it's art/joke). Sibling of calambur, tuned for maximal surprise. |

## Install

```bash
npx skills add demyanrogozhin/mad-skills --skill calambur
npx skills add demyanrogozhin/mad-skills --skill dadaism
```

Each skill is a self-contained `skills/<name>/SKILL.md` following the [Agent Skills standard](https://agentskills.io). `calambur` ships `references/` (the methods) and `scripts/quick-unique.py` (the uniqueness triage).

## Philosophy

- **A calambur is a joke, not a name.** Uniqueness is optional for the joke (surprise is the point), required only when it graduates to a brand.
- **Seed at random, outside the context.** Context domains are banal; random external seeds raise perplexity.
- **Non-banal.** `pine + apple = pineapple` is banal; `pineapple + apple + pen` (PPAP 🍍🖊️) is the target.
- **DADA was named by a random dictionary pick** (Tzara, 1916 — *"dada"* = hobbyhorse / *"da-da"* = yes-yes). These skills reproduce that act.

> [!NOTE]
> A frontier model predicts the expected and is therefore banal by default. These skills deliberately break prediction — random sources, absurd fusion, maximal incongruity — to manufacture surprise.

## Structure

```
skills/
  calambur/   SKILL.md + references/ + scripts/quick-unique.py
  dadaism/    SKILL.md
```

English-only. MIT.
