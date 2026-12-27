# Gaming Vault Reference Schema (`vault-ops` 2-Hop Template)

Load ONLY when authoring or updating a gaming build/session vault via `/vault` or `/vault-card`.

## Privacy Rules
- Scrub `[OPERATOR]` account ID, friend names, and emails (Tier A -> `0` leaks).
- Preserve exact build names, items/augments, verified scores/timers/KDA, and non-PII banter quotes (Tier B -> `100%`).
- Apply `tier_c_policy: role_tokens` by default (`[ALLY_1]`, `[ENEMY_1]`); switch to `raw` only when explicitly requested for non-indexed co-op modes.

## Modular Vault Card Template

```markdown
## Session Card: <YYYY-MM-DD> | <Game / Mode>
- **Build / Loadout:** <character, items, augments, version/patch>
- **Verified Scalars:** <KDA / wave / clear time / DPS / exact patch numbers>
- **Lobby (`tier_c_policy: role_tokens`):** `[OPERATOR]`, `[ALLY_1]`, `[ENEMY_1]`
- **Notes & Banter:** <short verbatim non-PII quotes or mechanical findings>
- **Unverified Gaps:** <none | list occluded fields>
```
