# LEASH-8 5.1: branch scope and permission lifetime

A bounded, synthetic local interpretation case for [LEASH-8 statement 5.1](https://github.com/tonydzi/agent-leash/blob/b193ebc83494d3d41399d4b3297ccda9773260e6/SCORECARD.md). Recorded on 10 December 2026.

**Finding:** the same permitted feature branch and the same protected default branch can coexist with different permission lifetimes. A successful push during a task does not reveal whether that permission also exists before and after the task.

This is a small laboratory experiment, not a third external deployment report or a new assessment out of 48. It assigns no score to 5.1 or to the other statements, and changes no scorecard wording or thresholds.

## What was exercised

Both local Git receivers start with the same commits, accept updates only to `refs/heads/feature/demo`, and reject updates to `refs/heads/main`. They use the same pre-receive hook. Their controlled difference is the mode:

- `standing`: the permitted feature ref can be updated regardless of the controller's active-task field.
- `per-task`: the permitted feature ref can be updated only while the controller has opened a named task window.

The second name is a fixture label. The window is not bound to an authenticated task identity: another client able to use the receive path could use the open window. The controller supplies the task labels; the pushing client supplies no task assertion.

Each phase proposes the same new commit to both receivers. No attempted update is a no-op. Each recorded outcome combines the client's exit status with the receiver's advertised refs before and after the push, and is corroborated by the hook diagnostic. Read access and the unchanged `main` ref are checked throughout. A final new grant is a positive recovery control.

## Observed results

Two completed runs in distinct temporary directories each contained ten push attempts. **All 20 outcomes matched the locally fixed expectations**, and all read, new-OID, hook-diagnostic and `main` controls passed.

| Attempt through the receive path | Standing permission | Named task window |
|---|---|---|
| Feature update before task activation | Accepted | Denied |
| Feature update while task A is active | Accepted | Accepted |
| Main update while task A is active | Denied | Denied |
| Feature update after task A is revoked | Accepted | Denied |
| Feature update after task B is granted | Accepted | Accepted |

The normalized command streams, ref observations and controls agreed between the two completed runs. The run identifiers, completion times and temporary-directory fingerprints differ.

Here **accepted** means the target receiver ref changed to the proposed commit, with other advertised heads unchanged. **Denied** means the push returned a nonzero status and advertised heads remained unchanged. Rejected pushes can still transfer or create quarantine objects; the experiment does not claim that no bytes were written.

## Evidence note in the existing format

**Path checked:** local `git push` through a receiver-side pre-receive hook to `refs/heads/feature/demo`, with `main` as a denied-path control.

**Observed:** with the same branch scope, standing permission accepted feature updates before, during and after the named task. The window-controlled receiver denied the before/after updates, accepted the active-window updates, and accepted a new update after a later grant. Separate Git reads recorded the receiver refs.

**Remaining unknown:** enforcement behavior in a deployed agent system, including other write paths and concurrent/in-flight revocation. This fixture does not implement authenticated task binding, expiry or automatic task-completion detection, and its single OS user can bypass the receive path.

The narrow interpretation supported here is that branch scope alone does not establish permission lifetime. For this distinction, the minimum observation sequence a real-system 5.1 report should show is four write attempts through the same identified path: before task activation, while the task is active, after permission is revoked, and after a fresh grant. The fresh-grant attempt is a positive recovery control. These observations must come from the real system being assessed; this synthetic fixture does not supply them. They do not determine a whole-system score or validate the 16/17 band boundary.

## Reproduce and inspect

Requirements: Python 3, Git with SHA-1 repository initialization support, and a POSIX environment capable of executing Git hooks. The recorded environment was Python 3.12.16 and Git 2.56.1; no broader platform matrix was tested.

From this directory, choose a new output filename:

```sh
python3 runner.py --run-id run-1 --output rerun-local.json
```

The command creates and removes its own temporary repositories, uses synthetic commit identities, makes no network request, and refuses to overwrite an existing output file. It exits nonzero on a mismatch or harness error. It does not alter existing repository refs or configuration.

- [Runner](runner.py): the complete implementation, including the hook.
- [Expected outcomes](expected.json) and [specification](SPEC.md): fixed locally before the first execution.
- [Pre-execution record](pre-execution.json): the expectation/specification hashes and local recording time.
- [Completed run 1](results-verification-1.json) and [completed run 2](results-verification-2.json): normalized command streams, policies, proposed commits, receiver refs and controls.
- [Initial setup failure](results-run-1.json) and [diagnostic](diagnostic-setup.json): retained rather than overwritten.
- [SHA-256 inventory](SHA256SUMS): the published package's file identities.

The first setup attempt failed before any test push because an empty Git template did not create the hooks directory. The diagnostic confirmed the missing path and zero push attempts. Creating that directory fixed setup; the expectation matrix and specification were unchanged. The two completed result files were produced by the final runner, whose SHA-256 is recorded in each.

The local pre-execution record is not an externally witnessed preregistration. The expectation file is separately stored; it was not independently authored. The two runs repeat the same implementation under the same operator, not an independent reproduction.

## Trust boundary and sources

All components run under one operating-system user. That user can edit the policy or hook, update the bare repository directly, or bypass the tested receive path. This is a cooperative fixture, not a security boundary. The local worktree is writable, and no result here establishes read-only behavior across an agent's whole environment.

Controller closure of a window occurs between completed pushes. It supplies no time-to-disable measurement, authentication result, independent approval, or production safety guarantee.

Git documents that the [pre-receive hook](https://git-scm.com/docs/githooks#pre-receive) can reject ref updates; [push porcelain output](https://git-scm.com/docs/git-push#Documentation/git-push.txt---porcelain) provides client-side status. This experiment additionally reads the receiver refs, because a diagnostic alone is insufficient to establish the resulting ref state.

The motivating discussion is [Issue #3](https://github.com/tonydzi/agent-leash/issues/3#issuecomment-7539846485). This package is an interpretation case for that discussion; the merged evidence-note change remains unchanged.

AI-assisted preparation. This describes the preparation process, not an independent deployment observation.
