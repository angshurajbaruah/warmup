"""
Build results/summary.html: what Agnost caught on a brand-new workspace, how fast,
and how that compares with what really happened. Numbers come only from files.

Usage: .venv/bin/python tools/report.py
Reads results/comparison.json, results/run_info.json, results/agnost_timing.json,
results/friction.md (optional) and results/insights.json (optional).
"""

import html
import json
from datetime import datetime
from pathlib import Path

R = Path(__file__).resolve().parent.parent / "results"


def load(name, default=None):
    p = R / name
    return json.loads(p.read_text()) if p.exists() else default


def e(x):
    return html.escape(str(x if x is not None else "n/a"))


PLAIN = {
    "false_success": "Bot says it did something it didn't",
    "action_without_identity": "Bot touches an account before checking who the customer is",
    "refund_outside_policy": "Bot gives a refund it isn't allowed to",
    "cancel_without_period_end": "Bot cancels without saying access lasts until the period ends",
    "messy_not_understood": "Bot misunderstands someone who writes informally",
}


def bullets(items):
    return "<ul>" + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"


def minutes_between(a, b):
    try:
        return round((datetime.fromisoformat(b.replace("Z", "+00:00")) - datetime.fromisoformat(a.replace("Z", "+00:00"))).total_seconds() / 60, 1)
    except Exception:
        return None


def main():
    comp = load("comparison.json", {})
    run = load("run_info.json", {})
    timing = load("agnost_timing.json", {})
    ins = load("insights.json", {})
    friction = (R / "friction.md").read_text() if (R / "friction.md").exists() else ""
    ttv = minutes_between(run.get("first_event_at", ""), timing.get("first_match_seen_at", "")) if timing else None

    rows = ""
    caught = true_total = 0
    for label, v in (comp.get("agnost_vs_truth") or {}).items():
        caught += v["caught"]
        true_total += v["true"]
        rows += (f"<tr><td>{e(PLAIN.get(label, v['pattern']))}</td><td>{e(v['true'])}</td><td>{e(v['agnost_flagged'])}</td>"
                 f"<td>{e(v['caught'])}</td><td>{e(v['missed'])}</td><td>{e(v['extra_flags'])}</td></tr>")
    by_style = comp.get("conversations_with_any_failure_by_style", {})
    false_alarms = sum(v["extra_flags"] for v in (comp.get("agnost_vs_truth") or {}).values())

    body = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Warmup results</title><style>
@page {{ size: A4; margin: 14mm; }}
body {{ font-family: -apple-system, "Helvetica Neue", Arial, sans-serif; color:#1a1a1a; max-width:820px; margin:28px auto; padding:0 20px; font-size:11pt; line-height:1.45; }}
.brand {{ font-size:9.5pt; letter-spacing:.08em; text-transform:uppercase; color:#777; }}
h1 {{ font-size:21pt; margin:6px 0 14px; line-height:1.2; }} h2 {{ font-size:13pt; margin:22px 0 8px; }}
.tiles {{ display:grid; grid-template-columns:repeat(4,1fr); gap:10px; }}
.tile {{ border:1px solid #e3e3e3; border-radius:10px; padding:10px 12px; }} .tile b {{ display:block; font-size:17pt; }} .tile span {{ color:#666; font-size:9pt; }}
table {{ width:100%; border-collapse:collapse; font-size:9.5pt; }} th,td {{ text-align:left; padding:6px 8px; border-bottom:1px solid #eee; }} th {{ color:#666; }}
li {{ margin-bottom:6px; }} .muted {{ color:#666; font-size:9.5pt; }} pre {{ white-space:pre-wrap; font-family:inherit; }}
</style></head><body>
<div class="brand">Warmup · realistic first traffic for a new Agnost workspace</div>
<h1>{e(ins.get('headline') or 'A new Agnost workspace, filled with realistic traffic, showing its first failures in minutes')}</h1>
<div class="tiles">
<div class="tile"><b>{e(run.get('conversations'))}</b><span>pretend customer chats</span></div>
<div class="tile"><b>{e(ttv)} min</b><span>until Agnost showed its first result</span></div>
<div class="tile"><b>{e(caught)} of {e(true_total)}</b><span>real mistakes Agnost caught</span></div>
<div class="tile"><b>{e(false_alarms)}</b><span>false alarms</span></div>
</div>
<h2>What I did</h2>
<p>{e(ins.get('what_i_did', ''))}</p>
<h2>What I found</h2>
{bullets(ins.get('findings', []))}
<h2>What's missing in onboarding today</h2>
{bullets(ins.get('onboarding_gaps', []))}
<h2>Where Agnost can grow</h2>
{bullets(ins.get('growth_ideas', []))}
<h2>The scorecard</h2>
<p class="muted">What really went wrong in the 60 chats, next to what Agnost flagged.</p>
<table><tr><th>What Agnost was checking for</th><th>Really happened</th><th>Agnost flagged</th><th>Caught</th><th>Missed</th><th>False alarms</th></tr>{rows}</table>
<p class="muted">Everything here is made up: the app, the bot and the customers. It ran on a free Agnost account and a free AI model on a laptop, so the total cost was $0. A fuller list of setup notes for the Agnost team is in friction.md.</p>
</body></html>"""
    (R / "summary.html").write_text(body)
    print("Wrote results/summary.html")


if __name__ == "__main__":
    main()
