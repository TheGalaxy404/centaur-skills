# Civil, Insurance & Warranty Ledger Reference Schema (`vault-ops` 2-Hop Template)

Load ONLY for `/civil-ledger` non-employment consumer, warranty, vehicle-insurance, supplier, or tenancy receipts. Never use for employer, HR, union, or payslip disputes (route those to `casework-advocate`).

## Privacy Rules
- Scrub customer names, addresses, postcodes, emails, phone numbers, policy/order/claim IDs, and registration plates (Tier A -> `0` leaks).
- Preserve exact purchase/renewal dates, item models, prices paid, excesses, cooling-off windows, and statutory/warranty deadline intervals (Tier B -> `100%`).

## Civil Ledger Entry Template

```markdown
## Civil Record: <YYYY-MM-DD> | <Category: Insurance | Warranty | Supplier | Tenancy>
- **Counterparty / Item:** <generic supplier or product model>
- **Key Figures:** <exact price, renewal quote, prior quote, excess -- verified deterministically>
- **Clock / Window:** <cooling-off days, short-term reject window, warranty expiry date>
- **Action Status:** <OPEN | RESOLVED | ESCALATE_BY YYYY-MM-DD>
- **Unverified Gaps:** <none | list missing receipts>
```
