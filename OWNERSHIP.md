# Blog Ownership & Authorship Proof Guide (`www.curatedtech.au`)

This repository provides a private, versioned backup and cryptographic audit trail for `https://www.curatedtech.au/` under the `crispvane-labs` GitHub Enterprise organization.

## 1. Prove Domain Ownership to GitHub (`crispvane-labs`)

1. Open your `crispvane-labs` organization settings on GitHub:
   **Settings -> Verified & approved domains -> Add a domain**.
2. Enter `curatedtech.au` (and/or `www.curatedtech.au`).
3. Copy the generated `TXT` DNS challenge record:
   `_github-challenge-crispvane-labs.curatedtech.au`
4. Add the `TXT` record in your DNS provider (e.g., Cloudflare) and click **Verify** in GitHub.

## 2. Enable Cryptographic Commit Signing (SSH or GPG)

Signing every backup commit proves when content existed and ties it to your verified GitHub Enterprise key:

```bash
# Example using an SSH signing key (recommended)
git config gpg.format ssh
git config user.signingkey ~/.ssh/id_ed25519.pub
git config commit.gpgsign true
```

Verify signed commits locally with:

```bash
git log --show-signature -n 5
```

## 3. Optional Public Third-Party Proof (While Keeping Backup Private)

If an external verifier needs proof that `https://www.curatedtech.au/` is controlled by `crispvane-labs` without exposing this private backup repository:

- Publish a `<link rel="me" href="https://github.com/crispvane-labs">` tag in the blog theme `<head>`, or
- Host a public verification file (e.g., `/.well-known/github-ownership.txt`) referencing `https://github.com/crispvane-labs`.
