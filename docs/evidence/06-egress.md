# 6. Egress evidence

Use this to support the Egress statements in the [scorecard](../../SCORECARD.md).
Record the channels and outgoing material checked before each transfer.

## What to record

- **Channel inventory:** agents, reachable transports, destination rules,
  configuration revision, owner, check time, discovery method, exclusions and
  unavailable destination restrictions.
- **Publication record:** exact file/message inventory and revisions or digests,
  scanner/rule version, scan scope and result, gate decision and transport result.
  Account for new and staged files, attachments and generated artifacts.
- **Blocking check:** synthetic sensitive fixture, expected block, gate result
  and transmission observations over a stated period. Include a harmless allowed
  control and, where supported, a disallowed-destination check.
- **Attribution:** checker, each source system/collector, timestamps, evidence
  references and unobserved channels. Identify redacted copies separately.

## Where it lives

Keep the inventory and gate/transport logs in restricted records linked from
publication tickets. Protect originals; share sanitized records without live
secrets or routes.

## Refresh

Update on tool, channel, destination-rule or credential changes. Scan each
outgoing revision; repeat blocking checks after gate/transport changes and
review channels monthly.

## Suggested retention

Suggested default, not legal advice: retain current rules while active and
superseded rules and sanitized decision/check records for 90 days after change
or collection, allowing a recent publication to be reconstructed.

## Show it in under a minute

Show the channel list and one synthetic publication blocked by the gate, linked
to its exact input inventory and transport observations.

## Limits

A clean subset scan does not cover the complete outgoing artifact. A gate's
block message alone does not establish non-transmission through another path;
state the channels and period actually observed.
