# Hardware & Vehicle Asset Vault Reference Schema (`vault-ops` 2-Hop Template)

Load ONLY when authoring or updating PC hardware, peripheral, or vehicle maintenance vaults via `/vault` or `/vault-card`.

## Privacy Rules
- Scrub owner names, addresses, postcodes, phone numbers, vehicle registration plates (`[VEH_A]`), VINs, invoice/account numbers, and device serial numbers (Tier A -> `0` leaks).
- Preserve exact component models, driver/firmware versions, temperatures, wattages, mileages, service intervals, and currency totals (Tier B -> `100%`).

## Modular Asset Log Template

```markdown
## Asset Entry: <YYYY-MM-DD> | <Asset Alias e.g. [VEH_A] or Workstation GPU>
- **Model / Spec:** <exact hardware or vehicle model, driver/part code>
- **Telemetry / Mileage:** <exact verified numbers: mileage, temps, VRAM, RPM, voltage>
- **Work / Part Cost:** <exact itemized currency totals verified by deterministic script>
- **Next Scheduled Check:** <date or mileage interval>
- **Unverified Gaps:** <none | list missing fields>
```
