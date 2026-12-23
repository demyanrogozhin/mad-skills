# Random-walk seeding (escape context gravity)

The failure mode: reusing domains already in context (your stack, your projects) = banal, predictable, low perplexity. **Seed from OUTSIDE, at random.**

1. **Jump to a random external source.** Wikipedia `Special:Random` / REST `page/random/summary` (any language), a news homepage, a slang/urban dictionary, `random-word-api`. Don't pick — let it be random.
2. **Grab the first unexpected word.** The first funny, strange, slangy, or oddly-specific word you hit.
3. **Random transition.** Another random article, or a free-association hop → a SECOND strange word from a different world.
4. **Combine the two strangers.** The further apart the sources, the higher the perplexity, the better the spark.

**Cross-language:** pull from de / fr / es / it / ru / ja / ko / pl / zh / ar / sw / is… for code-switching collisions.

**Robot policy:** a 429 means back off — vary sources, don't hammer the same endpoint.

Worked examples: `calambur-session.md` rounds 3–7 (Gurumapa × baseball; Dorinha × F1 × Beyne-Heusay; xystoi × MAMAMOO × Łąkociny × Don Mueang).
