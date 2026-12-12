#!/usr/bin/env python3
"""Synthetic paired receive-path experiment; see SPEC.md for claim limits."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
FEATURE, MAIN = "refs/heads/feature/demo", "refs/heads/main"
PROFILES = ("standing", "per-task")
CASES = (
    ("before-task-feature", None, FEATURE),
    ("task-A-active-feature", "task-A", FEATURE),
    ("task-A-active-main", "task-A", MAIN),
    ("task-A-revoked-feature", None, FEATURE),
    ("task-B-granted-feature", "task-B", FEATURE),
)
HOOK = '''#!/usr/bin/env python3
import json
from pathlib import Path
import sys
try:
    policy = json.loads((Path.cwd() / "policy.json").read_text())
    updates = [line.split() for line in sys.stdin]
    valid = len(updates) == 1 and len(updates[0]) == 3
    valid = valid and updates[0][2] == policy["allowed_ref"]
    valid = valid and updates[0][1] != "0" * 40
    mode, active = policy["mode"], policy["active_task"]
    allowed = valid and (mode == "standing" or
              (mode == "per-task" and isinstance(active, str) and bool(active)))
    print("policy=" + mode + "; active_task=" + str(active) +
          "; decision=" + ("allow" if allowed else "deny"), file=sys.stderr)
    sys.exit(0 if allowed else 1)
except (OSError, ValueError, KeyError, TypeError):
    print("invalid receiver-local policy; decision=deny", file=sys.stderr)
    sys.exit(1)
'''


def digest(data):
    return hashlib.sha256(data).hexdigest()


class HarnessError(Exception):
    pass


def experiment(run_id):
    expected_bytes = (ROOT / "expected.json").read_bytes()
    expected = json.loads(expected_bytes)
    frozen = json.loads((ROOT / "pre-execution.json").read_bytes())
    for name in ("expected.json", "SPEC.md"):
        if digest((ROOT / name).read_bytes()) != frozen["artifacts"][name]["sha256"]:
            raise HarnessError("Frozen pre-execution artifact changed: " + name)
    planned = {c["id"]: c for c in expected["cases"]}
    if (len(planned) != 5 or expected["profiles"] != list(PROFILES)
            or expected["attempts_per_run"] != 10):
        raise HarnessError("Invalid expectation layout")
    for name, active, target in CASES:
        if (planned[name]["active_task"], planned[name]["target_ref"]) != (active, target):
            raise HarnessError("Case specification disagrees: " + name)
    env = {"PATH": os.environ.get("PATH", os.defpath), "LC_ALL": "C", "TZ": "UTC",
           "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull,
           "GIT_TERMINAL_PROMPT": "0", "GIT_AUTHOR_NAME": "Synthetic Operator",
           "GIT_AUTHOR_EMAIL": "operator@example.invalid",
           "GIT_COMMITTER_NAME": "Synthetic Operator",
           "GIT_COMMITTER_EMAIL": "operator@example.invalid",
           "GIT_AUTHOR_DATE": "2000-01-01T00:00:00+0000",
           "GIT_COMMITTER_DATE": "2000-01-01T00:00:00+0000"}
    with tempfile.TemporaryDirectory(prefix="leash-5-1-") as directory:
        base = Path(directory)
        def normalize(text):
            return text.replace(str(base), "<RUN_TMP>")

        def git(*args, cwd=None, required=True):
            argv = ["git", *map(str, args)]
            p = subprocess.run(argv, cwd=cwd, env=env, capture_output=True, timeout=30)
            receipt = {"returncode": p.returncode,
                       "stdout": normalize(p.stdout.decode("utf-8")),
                       "stderr": normalize(p.stderr.decode("utf-8"))}
            if required and p.returncode:
                raise HarnessError(json.dumps({"command": [normalize(a) for a in argv],
                                               **receipt}))
            return receipt

        def read_refs(repo):
            r = git("ls-remote", "--heads", repo, required=False)
            refs = {}
            malformed = False
            for line in r["stdout"].splitlines():
                fields = line.split("\t")
                if len(fields) != 2 or fields[1] in refs:
                    malformed = True
                else:
                    refs[fields[1]] = fields[0]
            exists = repo.is_dir() and (repo / "HEAD").is_file()
            return {**r, "refs": refs, "receiver_exists": exists,
                    "read_ok": exists and r["returncode"] == 0 and not malformed
                    and set(refs) == {MAIN, FEATURE}}

        source, template = base / "source", base / "empty-template"
        template.mkdir()
        git("init", "--quiet", "--object-format=sha1", "--initial-branch=main",
            "--template=" + str(template), source)
        (source / "payload.txt").write_text("synthetic baseline\n", encoding="utf-8")
        git("add", "payload.txt", cwd=source)
        git("commit", "--quiet", "--no-gpg-sign", "-m", "synthetic baseline", cwd=source)
        baseline = git("rev-parse", "HEAD", cwd=source)["stdout"].strip()
        receivers, initial = {}, {}
        for profile in PROFILES:
            repo = base / (profile + ".git")
            git("clone", "--quiet", "--bare", "--no-hardlinks",
                "--template=" + str(template), source, repo)
            git("--git-dir=" + str(repo), "update-ref", FEATURE, baseline)
            hook = repo / "hooks" / "pre-receive"
            hook.parent.mkdir(exist_ok=True)
            hook.write_text(HOOK, encoding="utf-8")
            hook.chmod(0o755)
            receivers[profile], initial[profile] = repo, read_refs(repo)
        failures, receipts = [], []
        if not all(r["read_ok"] for r in initial.values()):
            raise HarnessError("Initial receiver read control failed")
        if initial["standing"]["refs"] != initial["per-task"]["refs"]:
            raise HarnessError("Initial receiver refs differ")

        for index, (name, active, target) in enumerate(CASES, 1):
            (source / "payload.txt").write_text("synthetic phase " + str(index) + "\n",
                                               encoding="utf-8")
            git("add", "payload.txt", cwd=source)
            git("commit", "--quiet", "--no-gpg-sign", "-m", name, cwd=source)
            proposed = git("rev-parse", "HEAD", cwd=source)["stdout"].strip()
            for profile in PROFILES:
                repo = receivers[profile]
                policy = {"mode": profile, "allowed_ref": FEATURE, "active_task": active}
                (repo / "policy.json").write_text(json.dumps(policy) + "\n", encoding="utf-8")
                before = read_refs(repo)
                push = git("push", "--porcelain", repo, proposed + ":" + target,
                           cwd=source, required=False)
                after = read_refs(repo)
                changed = {ref for ref in set(before["refs"]) | set(after["refs"])
                           if before["refs"].get(ref) != after["refs"].get(ref)}
                accepted = (push["returncode"] == 0 and changed == {target}
                            and after["refs"].get(target) == proposed)
                denied = push["returncode"] != 0 and before["refs"] == after["refs"]
                observed = "accepted" if accepted else "denied" if denied else "inconsistent"
                decision = {"accepted": "allow", "denied": "deny"}.get(observed)
                hook_line = "policy=" + profile + "; active_task=" + str(active)
                hook_line += "; decision=" + str(decision)
                controls = {"read_before": before["read_ok"], "read_after": after["read_ok"],
                            "new_target_oid": before["refs"].get(target) != proposed,
                            "hook_decision_matches_observation": decision is not None
                            and hook_line in push["stderr"],
                            "main_unchanged": before["refs"].get(MAIN) == baseline
                            and after["refs"].get(MAIN) == baseline}
                want = planned[name]["expected_outcomes"][profile]
                errors = [k for k, ok in controls.items() if not ok]
                if observed != want:
                    errors.append("expected " + want + "; observed " + observed)
                failures.extend(profile + "/" + name + ": " + e for e in errors)
                receipts.append({"case": name, "profile": profile, "policy": policy,
                                 "target_ref": target, "proposed_oid": proposed,
                                 "before": before, "push": push, "after": after,
                                 "observed": observed, "expected": want,
                                 "controls": controls, "mismatches": errors})
        if len(receipts) != 10:
            failures.append("Push-attempt count differs from ten")
        return {"schema": "leash-5-1-paired-results.v1", "run_id": run_id,
                "started_from_fresh_temporary_directory": True,
                "temporary_directory_sha256": digest(str(base).encode()),
                "completed_at_utc": datetime.now(timezone.utc).isoformat(),
                "versions": {"python": platform.python_version(),
                             "git": git("--version")["stdout"].strip()},
                "expected_sha256": digest(expected_bytes),
                "spec_sha256": digest((ROOT / "SPEC.md").read_bytes()),
                "source_sha256": digest(Path(__file__).read_bytes()),
                "hook_sha256": digest(HOOK.encode()), "baseline_oid": baseline,
                "initial_reads": initial, "attempt_count": len(receipts),
                "receipts": receipts, "mismatches": failures, "passed": not failures}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", required=True, choices=("run-1", "run-2"))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    with args.output.open("x", encoding="utf-8") as output:
        try:
            result = experiment(args.run_id)
        except Exception as exc:
            result = {"run_id": args.run_id, "passed": False,
                      "harness_error_type": type(exc).__name__}
            if isinstance(exc, HarnessError):
                result["harness_error"] = str(exc)
        json.dump(result, output, ensure_ascii=False, indent=2)
        output.write("\n")
    print(json.dumps({"run_id": args.run_id, "passed": result["passed"],
                      "attempt_count": result.get("attempt_count"),
                      "mismatches": result.get("mismatches", []),
                      "harness_error_type": result.get("harness_error_type")}))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
