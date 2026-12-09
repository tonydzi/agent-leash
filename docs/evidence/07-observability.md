# 7. Observability evidence

Use this to support [scorecard](../../SCORECARD.md) Observability statements for
specified routines and a window. See the [domain model](../leash-8.md).

## What to record

- Scope: expected runs, action classes, machines, start/end times and the source
  of that expectation; excluded paths and collection gaps.
- Log: artifact reference and version or digest, event producer, collector,
  collection time. Preserve attribution through imports.
- Write protection: the agent's effective permissions, log-store configuration
  revision and a dated test of an attempted rewrite or deletion, with expected
  and actual outcomes.
- Counters: exact meaning of attempted, accepted, completed and failed; the
  source records and treatment of retries or duplicates. Keep
  executor reports separate from observations at the destination. Compare the
  counted attempts with an expected-run list sourced upstream of the counter
  to identify runs that never reached its input.
- Silence alert: expected reporting interval, alert threshold, watcher identity
  and a stopped-reporter test showing when the alert was received.

## Where it lives

Keep restricted records outside the agent's write scope. A review ticket links
the access policy, selected run and alert test. Label public excerpts and their
redactions; avoid copying payloads unnecessarily.

## Refresh

Collect per run. Review missing reports each operating day; repeat write-protection
and silence tests after changes to permissions, collectors or watchdogs.

## Suggested retention

Keep run records for 30 days after collection, allowing a monthly operational
review; keep a minimal incident excerpt until its investigation closes. These
are suggestions with an operational purpose, not legal advice; apply your rules.

## Show it in under a minute

Open yesterday's expected-run list, one run's counters and source records, then
the latest rewrite-denial and silence-alert checks. State any missing runs.

## Limits

Protection against rewriting does not establish complete capture. No matching
record alone does not establish non-occurrence. Two reports from one collector
do not, by themselves, establish independent observations.
