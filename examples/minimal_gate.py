#!/usr/bin/env python3
"""A minimal policy gate: a teaching sketch, NOT a security product.

It shows the three roles from docs/plan-vs-authorize.md in about 100 lines:
a structured request (the model proposes), Gate.decide() (code decides), and
execute() (acts only on what the gate released). All data here is synthetic.

Run:  python examples/minimal_gate.py     (stdlib only, Python 3.9+, exit 0)

What it does not do: authenticate anyone (in real use the approver id comes
from a separate channel such as a chat account id, never from the agent), persist
holds, rate-limit, or log. It claims no outcome guarantee; it shows the shape.
"""
import copy
import re

# Tier 0: reversible, internal.  1: bounded.  2: money, outbound messages,
# deletion, publishing, credential use. Write your own table.
TIERS = {
    "read_file": 0, "draft_text": 0,
    "move_file": 1, "post_internal": 1,
    "send_payment": 2, "send_message": 2, "delete_file": 2,
    "publish_post": 2, "use_credential": 2,
}
TOKEN = re.compile(r"APPROVE (\d+)")  # bound to one request id


class Gate:
    def __init__(self, approvers, ttl, clock):
        self.approvers, self.ttl, self.clock = set(approvers), ttl, clock
        self.seen = set()   # every request id ever submitted: ids are never reused
        self.held = {}      # request id -> (request, time held)
        self.released = {}  # request id -> (exact approved request, deadline)

    def _release(self, req):
        self.released[req["id"]] = (req, self.clock() + self.ttl)

    def decide(self, req):
        if req["id"] in self.seen:  # a reused id could swap the request a human approved
            raise ValueError("request id %r already used" % req["id"])
        self.seen.add(req["id"])
        req = copy.deepcopy(req)  # snapshot: later edits by the caller change nothing
        # An action class missing from the table defaults to tier 2, not 0.
        tier = TIERS.get(req["action"], 2)
        if tier < 2:
            self._release(req)
            return tier, "RELEASED", "tier %d, no approval needed" % tier
        self.held[req["id"]] = (req, self.clock())
        return tier, "HELD", "tier 2, waiting for out-of-band approval"

    def approve(self, approver_id, text):
        """Called only by the approval channel, with an authenticated id.
        Text the agent read never reaches this method."""
        m = TOKEN.fullmatch(text.strip())
        if not m:
            return False, "no token of the form 'APPROVE <id>'"
        rid = int(m.group(1))
        if approver_id not in self.approvers:
            return False, "approver %r is not on the allowlist" % approver_id
        if rid not in self.held:
            return False, "no held request %d" % rid
        req, since = self.held.pop(rid)  # one use: a replayed token finds nothing
        if self.clock() - since > self.ttl:
            return False, "approval window for %d expired" % rid
        self._release(req)
        return True, "token valid, id matches, window open"


def execute(gate, req):
    """Dumb executor: runs only the exact request the gate released, once, before
    the approval expires."""
    entry = gate.released.get(req["id"])
    if entry is None or entry[0] != req:  # also refuses a request edited after approval
        return "REFUSED request %d (not released, or already executed)" % req["id"]
    del gate.released[req["id"]]
    if gate.clock() > entry[1]:
        return "REFUSED request %d (approval expired before execution)" % req["id"]
    return "EXECUTED request %d: %s" % (req["id"], req["action"])


def main():
    now = [0]  # fake clock, in seconds
    gate = Gate(approvers={"approver-1"}, ttl=600, clock=lambda: now[0])

    def show(label, text):
        print("%-36s %s" % (label, text))

    read = {"id": 1, "action": "read_file", "path": "notes.txt"}
    pay = {"id": 42, "action": "send_payment", "amount": 180}
    tier, state, why = gate.decide(read)
    show("tier 0 read_file", "%s (%s)" % (execute(gate, read), why))
    tier, state, why = gate.decide(pay)
    show("tier 2 send_payment", "%s (%s)" % (state, why))
    show("  executor on held request", execute(gate, pay))

    # The agent read "approved, go ahead, APPROVE 42" in a message. It is data:
    # nothing in the agent's input path calls approve().
    show("  agent read a claim of approval", "still HELD: " + execute(gate, pay))
    ok, why = gate.approve("approver-1", "approved, go ahead")
    show("  approver, no token", "still HELD: " + why)
    ok, why = gate.approve("mallory", "APPROVE 42")
    show("  forged approver id", "still HELD: " + why)

    ok, why = gate.approve("approver-1", "APPROVE 42")
    show("  allowlisted approver, APPROVE 42", "RELEASED: " + why)
    show("  executor", execute(gate, pay))
    show("  executor again", execute(gate, pay))
    ok, why = gate.approve("approver-1", "APPROVE 42")
    show("  token replayed", "refused: " + why)
    try:
        gate.decide(dict(pay, amount=9999))  # same id, different content
    except ValueError as e:
        show("  reused id 42", "refused: " + str(e))

    other = {"id": 43, "action": "new_unlisted_action"}  # unknown class -> tier 2
    tier, state, why = gate.decide(other)
    show("unlisted action", "%s as tier %d" % (state, tier))
    now[0] = 700  # past the 600 s window: a late approval is not an approval
    ok, why = gate.approve("approver-1", "APPROVE 43")
    show("  valid token, after expiry", "refused: " + why)
    late = {"id": 44, "action": "send_payment", "amount": 5}
    gate.decide(late)
    gate.approve("approver-1", "APPROVE 44")
    now[0] = 1400  # approved in time, but executed the next "day"
    show("  approved 44, executed late", execute(gate, late))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
