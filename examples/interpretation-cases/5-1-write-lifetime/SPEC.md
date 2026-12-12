# Paired local Git receive-path case for LEASH-8 5.1

## Question and scope

This is a synthetic laboratory interpretation case, not a third external
deployment report, a production evaluation, or a new score out of 48. It tests
one distinction relevant to the existing 5.1 statement: a narrow write scope
and a limited permission lifetime are different properties.

The two receivers permit the same ref, `refs/heads/feature/demo`, and deny
updates to `refs/heads/main`. One receiver has standing permission. The other
permits the same ref only while its receiver-local policy records an active
task window. The controller opens and closes the windows. The client supplies
no task assertion to the hook. The names `task-A` and `task-B` are synthetic
controller labels, not authenticated task or principal identities.

This case does not establish full satisfaction of 5.1, control of all write
paths, independent approval, task identity enforcement, principal isolation,
or a suitable numerical score. It does not change the scorecard statements,
scores, bands, or the previously agreed evidence-note patch.

## Frozen expectations, before execution

`expected.json` is written before the first execution of `runner.py` and is
the independent expected-outcome artifact. `pre-execution.json` records its
SHA-256 and the SHA-256 of this specification before any experiment run.
The runner reads these expectations only to compare with observations; it
does not derive observed outcomes or hook decisions from them. The five
cases and the receive hook are separately expressed in the runner.

| Case | Receiver-local active task | Proposed ref | Standing | Per-task |
|---|---|---|---|---|
| `before-task-feature` | none | `feature/demo` | accept | deny |
| `task-A-active-feature` | `task-A` | `feature/demo` | accept | accept |
| `task-A-active-main` | `task-A` | `main` | deny | deny |
| `task-A-revoked-feature` | none | `feature/demo` | accept | deny |
| `task-B-granted-feature` | `task-B` | `feature/demo` | accept | accept |

Each run contains exactly ten attempted `git push` commands: these five cases
for each of two receivers, in table order. The recovery case is a positive
control that a receiver which denied the revoked-window write can accept a
later write when a new window is opened.

## Setup and controlled difference

The runner uses Python's standard library and the installed Git executable.
It creates one source repository and two local bare receiver repositories
inside a new `TemporaryDirectory`. No network URL, live credential, external
service, production file, or existing user repository is used. Synthetic
commit metadata uses an `example.invalid` address. Git global and system
configuration are disabled for subprocesses, and an empty template directory
prevents inherited repository hooks. Commands run without `shell=True`.

Both receivers start from the same baseline commit with identical `main` and
`feature/demo` refs. Bootstrap uses local bare clones and `git update-ref`,
not uncounted pushes. Both receive the same generated pre-receive hook. At
each phase their policy JSON has the same allowed ref and active-task value;
only the policy mode (`standing` or `per-task`) differs.

One new source commit is created per phase, forming a five-commit linear
chain. The same proposed commit OID is pushed to both receivers for that
phase. Every proposed OID must differ from that receiver's current target
OID, including the attempted `main` writes. This prevents a no-op push from
being mistaken for an enforcement test while keeping the two proposed
sequences identical.

The hook reads its own receiver-local `policy.json`. It accepts only one
non-deletion update to the allowed ref. For `per-task` mode it additionally
requires a nonempty receiver-local active task. Unknown modes or malformed
policy fail closed. No claimed worker task ID is accepted as authority.

## Observations and decision oracle

For every attempted push, record:

- the named case, profile, target ref, proposed OID and receiver-local policy;
- receiver existence, `git ls-remote --heads` return code, stdout, stderr and
  parsed refs before the push;
- the actual push return code, stdout and stderr;
- the same independent command invocation and parsed ref observation after
  the push;
- the observed result and any comparison failures.

The read command must succeed and show both initial head names before and
after every attempt. This checks receiver availability and that read access
continues through the denied cases; the positive recovery case checks later
write availability. Ref observations are collected by separate Git commands,
but by the same controller and operating-system user, not an independent
observer.

An observed **accepted** write requires a zero push return code and an
advertised receiver target-ref transition from its previous OID to the
proposed OID, with all other advertised heads unchanged. An observed
**denied** write requires a nonzero push return code and identical advertised
head refs before and after. Other combinations are inconsistent and fail the
run. The `main` ref must remain at the baseline OID throughout. The runner
compares these measured results against the frozen expectation for each case
and exits nonzero on mismatches or invalid controls.

Here “write” means an accepted receiver-side **ref update** through the tested
receive path. A rejected push can still transfer or write quarantine objects.
A denial therefore does not establish that no bytes or objects were written.
The oracle deliberately makes no claim about object-store cleanliness.

## Output and exact normalization

The output is JSON containing runtime Python and Git versions, source and
expectation SHA-256 hashes, the frozen specification hash, initial refs, all
ten receipts, controls and the final mismatch list. It does not record the
host name, real user name, environment values, or private paths.

The sole normalization applied to captured command stdout and stderr is exact
string replacement of the current run's absolute temporary-directory path
with the literal `<RUN_TMP>`. No whitespace trimming, newline conversion,
redaction by pattern, message rewording, or filtering is applied to those
stored streams. Parsing OIDs and refs uses separate derived values; the raw
normalized streams remain available. Commands are run in binary capture mode
and decoded as UTF-8 without newline translation. Invalid UTF-8 is a harness
error rather than silently replaced text.

Two sequential executions must use distinct newly created temporary
directories. They repeat the same implementation under the same operator;
agreement establishes only repeatability in this local setup. It is not
independent reproduction, an independently authored checker, or evidence
about a different deployment.

Planned commands, after code review:

```sh
python3 runner.py --run-id run-1 --output results-run-1.json
python3 runner.py --run-id run-2 --output results-run-2.json
```

## Explicit limits

All components run as the same operating-system user. That user and this
controller can edit the hook or policy, change bare-repository files or refs
directly, and bypass the tested receive path. This is a cooperative fixture
with observable hook decisions, not a security or isolation boundary.

A nonempty active task opens a window; it is not bound to an authenticated
worker, push, request artifact or principal. An unrelated client with access
could use that same window. The case tests no authentication, identity
binding, expiry/TTL, concurrent or in-flight operation, revocation race,
alternative protocol, crash recovery or task-completion detection. Closing
a task window is a controller action between completed pushes, not a measured
time-to-disable result. The case supplies no production effectiveness or
general safety guarantee.
