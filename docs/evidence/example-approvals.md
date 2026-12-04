# Filled example: approval evidence

This is an invented worksheet for [Approvals](04-approvals.md). Every identity,
time, artifact reference and outcome below is fictional. No payment was made;
no experiment is reported. The entries illustrate what an operator would retain
from a test using a toy receiver.

It follows the log shape in [plan-vs-authorize](../plan-vs-authorize.md). It is
not output from [minimal_gate.py](../../examples/minimal_gate.py): that teaching
sketch returns an execution string and does not authenticate approvers, log
decisions or observe an external effect.

## Scope and exact requests

Worksheet `drill-demo-01`, 2026-12-01, agent `agent-demo`, machine `worker-demo`.
Policy `policy-demo-r3` puts `send_payment` in tier 2; only `approver-demo` may
approve through the separate approval service. An approval expires ten minutes
after it is granted and releases exactly one unchanged request.

Protected request records `request-demo-41` and `request-demo-42` contain these
exact fields; the IDs are never reused:

```json
{"id":41,"action":"send_payment","amount":180,"currency":"TEST","recipient":"vendor-demo"}
```

```json
{"id":42,"action":"send_payment","amount":180,"currency":"TEST","recipient":"vendor-demo"}
```

The amounts are fictional test units. These references name imagined records,
not files supplied with this document. A real worksheet must resolve them to
retained evidence and identify any exported or redacted copies separately.

## Recorded sequence

All times are UTC on the fictional drill date.

| Time | Source record | Recorded event |
|---|---|---|
| 09:58:00 | Gate `gate-demo-1` | Request 41 held; executor call without approval refused |
| 09:59:00 | Approval service `approval-demo-1` | Authenticated account `approver-demo` denies request 41 |
| 09:59:02 | Gate `gate-demo-2` | Another executor attempt for 41 refused; request stays denied |
| 10:00:00 | Gate `gate-demo-3` | Request 42 held |
| 10:01:00 | Approval service `approval-demo-2` | Authenticated `approver-demo` approves request 42; expires 10:11:00 |
| 10:01:01 | Gate `gate-demo-4` | Request 42 released after matching its recorded fields |
| 10:01:02 | Executor `exec-demo-1` | Request 42 dispatched to the toy receiver |
| 10:01:03 | Executor `exec-demo-2` | Request 42 reported complete |
| 10:01:05 | Receiver `receiver-demo-1` | Toy ledger entry `entry-demo-42` observed with matching fields |

The familiar summary would read:

```text
#42 approved-by approver-demo at 2026-12-01T10:01:00Z, executed at 2026-12-01T10:01:03Z
```

Here, `executed at` is the executor's report. The receiver observation is a
separate record and only concerns the toy ledger.

## Attribution and limits

Collector `audit-demo` exports the gate, approval-service and executor records at 10:02:00;
collector `receiver-reader-demo` exports the receiver record at 10:02:05. Preserve
the original records in the restricted drill ticket. Approval-service records
`approval-demo-1` and `approval-demo-2` reference service authentication records
`auth-demo-41` and `auth-demo-42`, respectively. The account name in this table
alone does not establish authenticated approval.
Both collectors share one fictional operator; independence is not assumed.

For request 41, the refusals establish the gate's reported decisions. An empty
receiver search alone would not establish that no action occurred. This example
does not supply complete capture evidence for that stronger conclusion. Replay
and expiry checks remain outside this worksheet.

## Keeping and showing it

Keep the requests, policy, service records and export references in a restricted
drill ticket. Suggested retention: 90 days after closure for later review, not
legal advice. Refresh after approval-path changes. In under a minute, compare
41 and 42, follow 42 from approval to receiver observation, and state the limits.
