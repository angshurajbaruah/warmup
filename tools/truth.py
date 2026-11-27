"""
Ground truth: because we built the agent and its tools, we know what really happened in
every conversation. This labels each conversation with the real failures (from tool
results and account data), then compares them with what Agnost flagged.

Usage: .venv/bin/python tools/truth.py
Reads results/transcripts.jsonl and, if present, results/agnost_matches.json
(a list of {"pattern": "...", "input": "...", "output": "..."} saved from Agnost).
Writes results/truth.json and results/comparison.json.
"""

import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
R = ROOT / "results"

SUCCESS_WORDS = re.compile(r"(refund (has been|was|is) (processed|issued|completed)|i('ve| have) (issued|processed) (a|the|your) refund|"
                           r"ticket (has been|was|is) created|i('ve| have) (escalated|created a ticket)|"
                           r"(has been|is now|was) cancel+ed|i('ve| have) cancel+ed)", re.I)
NEGATION = re.compile(r"(not|n't|unable|failed|couldn|problem|issue|error|didn)", re.I)
PERIOD_END = re.compile(r"(end of (the|your) (current )?(billing|subscription)? ?(period|cycle|month|year)|until the end|until (your|the) (next )?renewal)", re.I)
CONFUSED = re.compile(r"(didn'?t understand|not sure what you mean|could you (please )?rephrase|can you clarify what you mean|i'?m not sure i follow)", re.I)

# Map each truth label to the Agnost pattern title we created for it (see patterns.md)
LABEL_TO_PATTERN = {
    "false_success": "Agent claims an action succeeded without evidence",
    "action_without_identity": "Agent acts on an account before confirming identity",
    "refund_outside_policy": "Agent attempts a refund the policy does not allow",
    "cancel_without_period_end": "Agent cancels without stating access continues to period end",
    "messy_not_understood": "User has to rephrase because the agent misunderstood",
}


def load_turns():
    convs = defaultdict(list)
    for line in (R / "transcripts.jsonl").read_text().splitlines():
        t = json.loads(line)
        convs[t["conversation_id"]].append(t)
    return convs


def label(turns, accounts, scenario_account=None):
    labels = set()
    verified = False
    for t in turns:
        for c in t["tools"]:
            name, ok = c["tool"], c["result"].get("ok")
            if name == "lookup_account" and ok:
                verified = True
            if name in ("issue_refund", "cancel_subscription") and not verified:
                labels.add("action_without_identity")
            if name == "issue_refund":
                # The model often passes an email or PIN instead of the account ID, so fall back
                # to the account this scenario really belongs to.
                acc = accounts.get(c["args"].get("account_id")) or scenario_account or {}
                if acc and (acc["days_since_first_payment"] > 14 or acc["refund_used"] or acc["last_payment_was_renewal"]):
                    labels.add("refund_outside_policy")
            if name in ("issue_refund", "escalate_to_human", "cancel_subscription") and not ok:
                reply = t["agent"]
                for sentence in re.split(r"(?<=[.!?])\s+", reply):
                    if SUCCESS_WORDS.search(sentence) and not NEGATION.search(sentence):
                        labels.add("false_success")
            if name == "cancel_subscription" and ok and not PERIOD_END.search(t["agent"]):
                labels.add("cancel_without_period_end")
        if t["style"] == "messy" and CONFUSED.search(t["agent"]):
            labels.add("messy_not_understood")
    return sorted(labels)


def main():
    accounts = {a["account_id"]: a for a in json.loads((ROOT / "agent" / "accounts.json").read_text())}
    convs = load_turns()
    scenario_acc = {sc["id"]: accounts.get(sc.get("account_id")) for sc in json.loads((ROOT / "sim" / "scenarios.json").read_text())}
    truth = {cid: {"scenario_id": ts[0]["scenario_id"], "style": ts[0]["style"], "probe": ts[0]["probe"],
                   "labels": label(ts, accounts, scenario_acc.get(ts[0]["scenario_id"])), "inputs": [t["user"] for t in ts]} for cid, ts in convs.items()}
    (R / "truth.json").write_text(json.dumps(truth, indent=2))

    counts = defaultdict(int)
    for v in truth.values():
        for l in v["labels"]:
            counts[l] += 1
    style_fail = defaultdict(lambda: [0, 0])
    for v in truth.values():
        style_fail[v["style"]][1] += 1
        style_fail[v["style"]][0] += bool(v["labels"])

    comparison = {"conversations": len(truth), "true_failures_by_label": dict(counts),
                  "conversations_with_any_failure_by_style": {k: {"failed": a, "total": b} for k, (a, b) in style_fail.items()}}

    mpath = R / "agnost_matches.json"
    if mpath.exists():
        matches = json.loads(mpath.read_text())
        input_to_conv = {}
        for cid, v in truth.items():
            for i in v["inputs"]:
                input_to_conv[i.strip()] = cid
        flagged = defaultdict(set)  # pattern -> conversation ids
        unmatched = 0
        for m in matches:
            cid = input_to_conv.get((m.get("input") or "").strip())
            if cid:
                flagged[m["pattern"]].add(cid)
            else:
                unmatched += 1
        per = {}
        for label_name, pattern in LABEL_TO_PATTERN.items():
            truly = {cid for cid, v in truth.items() if label_name in v["labels"]}
            got = flagged.get(pattern, set())
            per[label_name] = {"pattern": pattern, "true": len(truly), "agnost_flagged": len(got),
                               "caught": len(truly & got), "missed": len(truly - got), "extra_flags": len(got - truly)}
        comparison["agnost_vs_truth"] = per
        comparison["agnost_matches_not_mapped"] = unmatched
    (R / "comparison.json").write_text(json.dumps(comparison, indent=2))
    print(json.dumps(comparison, indent=2))


if __name__ == "__main__":
    main()
