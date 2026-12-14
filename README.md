# CuratedTech Blog Backup (`www.curatedtech.au`)

Private backup and ownership-proof staging repository for `https://www.curatedtech.au/`, maintained under the `crispvane-labs` GitHub Enterprise organization.

## Directory Layout

- `exports/` — Blogger content exports (XML) and post archives
- `pages/` — Static pages (`/p/...`, including Privacy Policy, About, Contact)
- `theme/` — Blogger theme template XML/HTML and custom redirect configs
- `scripts/` — Local pre-commit PII, secret, and GitHub file-size audit scripts
- `OWNERSHIP.md` — Step-by-step domain verification, signed commit, and attestation guide

## Pre-Commit Audit

Run the audit script before staging or committing new exports:

```bash
./scripts/audit_backup.sh
```
