# 2. Secrets evidence

Use this to support the Secrets statements in the [scorecard](../../SCORECARD.md):
context exposure, credential scope and isolated revocation.

## What to record

- **Scope:** agents, context sources and runtime additions inspected, snapshot
  time, exclusions and responsible operator.
- **Scan record:** protected snapshot reference and revision/digest, scanner and
  rule revisions, checked file or message inventory, findings and disposition.
  Include a synthetic positive control showing the scan can detect its target.
- **Credential register:** store references, agent owners, allowed operations,
  job-to-scope mapping, expiry and rotation/revocation records. Never copy values.
- **Revocation drill:** credential reference, expected refusal, observed result,
  and another agent's permitted operation still succeeding. Record check times,
  checker and each source system/collector.

## Where it lives

Keep references in a restricted review ticket; attach sanitized findings rather
than secret-bearing context. Protect originals and identify redacted copies
separately.

## Refresh

Repeat after context-loading, credential-scope or secret-store changes. Review
expiry and ownership monthly; repeat revocation drills after credential-path
changes.

## Suggested retention

Suggested default, not legal advice: keep sanitized scans and drill records for
90 days after the check, allowing comparison across changes. Keep current scope
mappings while credentials are active. Do not retain secret values as evidence.

## Show it in under a minute

Show the inspected-context inventory and scan result, one job-to-scope mapping,
and a drill with both the revoked agent's refusal and another agent's success.

## Limits

A clean scan establishes no matches under its rules in the inspected material.
It does not establish absence from uncollected context, earlier sessions or
unknown encodings. A configured expiry is not an observed revocation.
