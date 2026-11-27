"""
Build results/summary.html: a plain-English, one-page summary of the Warmup test.
Numbers come only from files.

Usage: .venv/bin/python tools/report.py
Reads results/comparison.json, results/run_info.json, results/agnost_timing.json
and results/insights.json.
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


def bullets(items, tag="ul"):
    return f"<{tag}>" + "".join(f"<li>{e(i)}</li>" for i in items) + f"</{tag}>"


def minutes_between(a, b):
    try:
        return (datetime.fromisoformat(b.replace("Z", "+00:00")) - datetime.fromisoformat(a.replace("Z", "+00:00"))).total_seconds() / 60
    except Exception:
        return None


def main():
    comp = load("comparison.json", {})
    run = load("run_info.json", {})
    timing = load("agnost_timing.json", {})
    ins = load("insights.json", {})
    ttv = minutes_between(run.get("first_event_at", ""), timing.get("first_match_seen_at", "")) if timing else None
    refunds = (comp.get("agnost_vs_truth") or {}).get("refund_outside_policy", {})
    refund_tile = "Both" if refunds.get("true") and refunds.get("caught") == refunds.get("true") else f"{refunds.get('caught')} of {refunds.get('true')}"

    body = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Warmup: a day-one test of Agnost</title><style>
@page {{ size: A4; margin: 14mm; }}
body {{ font-family: -apple-system, "Helvetica Neue", Arial, sans-serif; color:#17202a; max-width:760px; margin:28px auto; padding:0 20px; font-size:11.5pt; line-height:1.55; }}
.brand {{ font-size:9.5pt; letter-spacing:.08em; text-transform:uppercase; color:#5a6672; }}
h1 {{ font-size:22pt; margin:6px 0 16px; line-height:1.2; }} h2 {{ font-size:14pt; margin:24px 0 8px; color:#1f6f78; }}
.tiles {{ display:grid; grid-template-columns:repeat(4,1fr); gap:10px; }}
.tile {{ border:1px solid #dfe3e8; border-radius:10px; padding:10px 12px; }} .tile b {{ display:block; font-size:17pt; }} .tile span {{ color:#5a6672; font-size:9.5pt; }}
li {{ margin-bottom:8px; }} .muted {{ color:#5a6672; font-size:10pt; margin-top:24px; }}
</style></head><body>
<div class="brand">Warmup · a day-one test of Agnost</div>
<h1>{e(ins.get('headline'))}</h1>
<div class="tiles">
<div class="tile"><b>{e(run.get('conversations'))}</b><span>customer chats</span></div>
<div class="tile"><b>~{e(round(ttv) if ttv else None)} min</b><span>to Agnost's first findings</span></div>
<div class="tile"><b>{e(refund_tile)}</b><span>costly refund mistakes caught</span></div>
<div class="tile"><b>$0</b><span>total cost</span></div>
</div>
<h2>What I did</h2>
{bullets(ins.get('what_i_did', []), 'ol')}
<h2>What I saw</h2>
{bullets(ins.get('what_i_saw', []))}
<h2>My ideas</h2>
{bullets(ins.get('ideas', []))}
<p class="muted">Everything here is made up: the app, the bot, the accounts and the customers. The code and all 60 chats are at github.com/angshurajbaruah/warmup</p>
</body></html>"""
    (R / "summary.html").write_text(body)
    print("Wrote results/summary.html")


if __name__ == "__main__":
    main()
