# 8. Incident-response evidence

Use this to support [scorecard](../../SCORECARD.md) Incident response statements
for named agents, machines and paths. See the [domain model](../leash-8.md).

## What to record

- Drill or incident: ID, operator, affected agents/machines, control revision,
  tested paths and safe test environment.
- Stop: trigger, request time, acknowledging component and acknowledgement time.
  For each tested worker and path, record where and when an action available
  before the stop was first observed to be denied by the stop control.
- Downgrade: expected and actual results showing drafting remains available
  while the selected outbound paths are blocked.
- Timing: start event, enforcement observation and clock source; elapsed time,
  measurement uncertainty, clock differences
  and polling intervals. Do not substitute acknowledgement latency.
- Evidence: artifact references, producer and collector for each event, missing
  machines or paths, in-flight work, unresolved effects, corrective actions,
  restoration approval and next drill date.

## Where it lives

Keep a restricted ticket linking control-plane records and observations from
tested paths. Preserve relevant policy revisions;
publish only separately identified, redacted summaries.

## Refresh

Record each incident and drill. Suggested cadence: quarterly and after changes
to stop controls, credentials or execution paths. Assign gaps and repeat the
affected checks after repair.

## Suggested retention

Keep drill evidence for 12 months after the drill, to compare four quarterly
exercises. Retain incident evidence through closure and the next scheduled
review. These are operational suggestions, not legal advice; apply your rules.

## Show it in under a minute

Open the latest drill: show the stop request, observed denials, downgrade check
and measured interval. Point to untested paths and outstanding corrective work.

## Limits

A stop acknowledgement does not establish enforced shutdown. A measured denial
covers the tested path and time; already accepted work may still produce effects.
Do not generalize one machine's result to the fleet or to future runs.
