# 1. Identity evidence

Use this to support the Identity statements in the [scorecard](../../SCORECARD.md).
State which agents, machines and period the record covers.

## What to record

- **Scope and owner:** inventory revision, agent roles, machines, responsible
  operator, and excluded or shared identities.
- **Principal mapping:** agent, account/principal ID and credential reference;
  record the issuing system's reference, never the credential value. Include
  effective permissions so a separate name does not hide shared broad access.
- **Attribution sample:** action record reference, agent, machine, task and time,
  plus the authentication record that supports that mapping.
- **Check:** expected separation, observed principals, discrepancies, check time,
  checker, and each source system/collector. Keep artifact references and
  revisions or digests.

## Where it lives

Keep the register with restricted access-control exports and action logs.
For external review, make a separately identified redacted copy.

## Refresh

Update on agent creation, removal, credential reassignment or permission change.
Review the register monthly; repeat attribution checks after authentication or
logging changes.

## Suggested retention

Suggested default, not legal advice: retain the current mapping while active and
superseded mappings for 90 days after replacement or removal. Align this period
with retained action logs so old actions remain attributable.

## Show it in under a minute

Open the register, show two agents with distinct credential references, then
follow one action to its authenticated principal, machine and task.

## Limits

A name in a log alone is self-description. Samples do not establish separation
for omitted agents, and separate accounts do not establish independent operators.
