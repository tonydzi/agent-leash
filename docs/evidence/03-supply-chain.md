# 3. Tool and skill supply-chain evidence

Use this to support the Supply chain statements in the [scorecard](../../SCORECARD.md).
Link each approval to the material reviewed and the version actually loaded.

## What to record

- **Scope:** agents, loading paths, inventory owner, check time and paths outside
  the allowlist.
- **Approved entry:** allowlist revision, artifact location, immutable revision
  or digest, and the loaded artifact's matching identifier.
- **Review:** reviewer, date, code and instruction files read, permissions,
  decision and limitations. Record separately updated dependencies and their
  version constraints.
- **Rejection check:** synthetic unapproved candidate, expected refusal, loader
  result and reason, collector and log reference. Distinguish rejection during
  review from refusal to load.

## Where it lives

Keep the allowlist in version control, reviews in tickets, and loading records
in restricted logs. Preserve reviewed artifacts or stable references. Share
separately identified redacted copies.

## Refresh

Review each version before allowlisting it, including instruction changes.
Repeat rejection checks after loader or allowlist changes; compare deployed and
allowed versions monthly.

## Suggested retention

Suggested default, not legal advice: keep approval records for the deployed
artifact's lifetime plus 90 days after removal. Keep rejection checks for
90 days after the check to support investigation and comparison across releases.

## Show it in under a minute

Follow one allowlist entry to its review and loaded version, then show an
unapproved candidate refused by the loader.

## Limits

A digest identifies bytes; it does not establish that they are trustworthy.
Approval and version pinning do not demonstrate safe behavior. A refusal on one
loading path does not cover untested paths or separately updated dependencies.
