# 5. Containment evidence

Use this to support the Containment statements in the [scorecard](../../SCORECARD.md).
Describe the tested boundary, including worker access to shared configuration.

## What to record

- **Scope:** agents, machines, isolated environment, mounted resources,
  configuration revision, check time and responsible operator.
- **Default permissions:** effective read/write permissions and their source;
  any task-specific grant, approved scope, start, expiry and removal record.
- **Boundary checks:** expected refusal to write outside task scope or modify
  shared canon; attempted operation, result and destination check over a stated
  period. Use harmless synthetic targets.
- **Control check:** a permitted operation succeeding in the same environment,
  so broken setup is not mistaken for enforcement. Record checker, source
  system/collector, result references and revisions or digests.

## Where it lives

Keep permission exports, mount/configuration snapshots and test logs in
restricted records linked from the task ticket. Share separately identified
redacted copies without live topology or access details.

## Refresh

Recheck after permission, mount, isolation or configuration-sync changes and
temporary grants. Review grants monthly; record whether expired access was
actually removed.

## Suggested retention

Suggested default, not legal advice: keep current boundary records while the
configuration is deployed, and superseded configurations, grants and checks for
90 days after replacement or grant removal to reconstruct past access.

## Show it in under a minute

Show read-only defaults and one bounded task grant, then the worker's failed
canon-write check, destination observation and successful permitted control.

## Limits

Configuration describes intended restrictions. A refusal supports only the
tested operation and boundary; missing writes require a stated observation
scope. A worktree alone does not restrict access to the rest of the host.
