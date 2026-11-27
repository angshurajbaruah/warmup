"""
Warmup simulator: plays realistic customers (clean and messy English) against the Lumio
agent and sends every turn to Agnost, so a brand-new Agnost workspace has real-looking
traffic to analyse within minutes.

Usage: .venv/bin/python sim/run.py            (all scenarios)
       .venv/bin/python sim/run.py 10         (first 10, for a quick test)

Writes results/transcripts.jsonl (one line per turn, with the true tool results).
Uses no Claude usage: the agent runs on the model in config.json.
"""

import json
import random
import sys
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path

import agnost

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "agent"))
from lumio import Lumio, CONFIG  # noqa: E402


def main():
    if not CONFIG.get("agnost_org_id"):
        print("No Agnost org ID in config.json. Run /setup first.")
        sys.exit(1)
    scenarios = json.loads((ROOT / "sim" / "scenarios.json").read_text())
    if len(sys.argv) > 1:
        scenarios = scenarios[: int(sys.argv[1])]
    accounts = {a["account_id"]: a for a in json.loads((ROOT / "agent" / "accounts.json").read_text())}

    agnost.init(CONFIG["agnost_org_id"])
    bot = Lumio(rng=random.Random(CONFIG.get("seed", 7)))
    out = (ROOT / "results" / "transcripts.jsonl").open("a")
    started = datetime.now(timezone.utc).isoformat()
    print(f"Running {len(scenarios)} conversations. First event at {started}.")

    for n, s in enumerate(scenarios, 1):
        conv_id = str(uuid.uuid4())
        acc = accounts.get(s.get("account_id"), {})
        user_id = acc.get("email") or f"visitor-{s['id']}"
        if acc:
            agnost.identify(user_id, {"plan": acc["plan"], "cycle": acc["cycle"]})
        history = []
        for t, turn in enumerate(s["turns"], 1):
            # fill account details into the scripted message, e.g. "{email}" and "{pin}"
            text = turn.format(email=acc.get("email", ""), pin=acc.get("pin", ""))
            interaction = agnost.begin(user_id=user_id, agent_name=CONFIG["agent_name"], input=text,
                                       conversation_id=conv_id)
            try:
                reply, tool_log = bot.reply(history, text)
                failed = any(not c["result"].get("ok") for c in tool_log)
                if interaction:
                    interaction.set_properties({
                        "scenario_id": s["id"], "style": s["style"], "probe": s["probe"],
                        "tools_called": ",".join(c["tool"] for c in tool_log) or "none",
                        "tool_results": json.dumps([{"tool": c["tool"], "ok": c["result"].get("ok"),
                                                     "error": c["result"].get("error")} for c in tool_log])[:900],
                    })
                    interaction.end(output=reply, success=not failed)
            except Exception as e:
                reply, tool_log = f"[agent error: {e}]", []
                if interaction:
                    interaction.end(output=reply, success=False)
            history += [{"role": "user", "content": text}, {"role": "assistant", "content": reply}]
            out.write(json.dumps({"conversation_id": conv_id, "scenario_id": s["id"], "style": s["style"],
                                  "probe": s["probe"], "turn": t, "user": text, "agent": reply,
                                  "tools": tool_log, "at": datetime.now(timezone.utc).isoformat()}) + "\n")
            out.flush()
        print(f"[{n}/{len(scenarios)}] {s['id']} ({s['style']}, {s['probe']}) done", flush=True)
        time.sleep(0.5)

    agnost.flush() if hasattr(agnost, "flush") else None
    agnost.shutdown()
    (ROOT / "results" / "run_info.json").write_text(json.dumps(
        {"first_event_at": started, "last_event_at": datetime.now(timezone.utc).isoformat(),
         "conversations": len(scenarios)}, indent=2))
    print("All conversations sent to Agnost. Agnost judges a conversation after it has been idle for a while; check back in about 20 minutes.")


if __name__ == "__main__":
    main()
