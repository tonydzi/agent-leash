# 4. Approvals evidence

Use this to support [scorecard](../../SCORECARD.md) Approvals statements for a
named gate, action class and revision. See the
[approval pattern](../plan-vs-authorize.md) and [filled example](example-approvals.md).

## What to record

- Scope: agent, machine, action classes, gate/policy revisions and untested
  routes to the executor.
- Request: unique ID and the exact action, target and parameters presented for
  approval. Protect the original; identify redacted copies separately.
- Decision: approve, deny or hold; approver account reference, authentication
  source, separate approval channel, decision time and expiry. An ID written by
  the agent does not establish that account's approval. For 4.3, check that the
  requester and the allowlisted approver authenticated as distinct principals.
- Checks: expected and actual outcomes for no approval, explicit denial,
  input containing approval-like text, replay, changed request and expiry.
- Trace: artifact references, producer, collector and observation time for each
  decision, dispatch, executor report and result observation; mark missing stages.

## Where it lives

Keep restricted gate records outside the agent's write scope. Link the policy
and test report from a review ticket. Share
redacted excerpts, never credentials or reusable approval tokens.

## Refresh

Capture each decision. Repeat checks after policy, authentication or executor
changes, and before relying on an older report.

## Suggested retention

Keep decision traces for 90 days after the request closes, to investigate delayed
disputes; keep the referenced policy revisions as long as their traces remain.
This is a suggestion, not legal advice; apply your retention rules.

## Show it in under a minute

Open one denied request and one approved request; follow each ID through the
decision and available downstream records, naming any missing result evidence.

## Limits

Approval establishes permission under the recorded policy assumptions. It does
not establish execution. A dispatch or executor success message alone does not
establish an externally observed result.
