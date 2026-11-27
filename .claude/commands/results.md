Collect what Agnost found and build the summary.

1. Check timing: use get_pattern_stats (and list_patterns) through the Agnost MCP server. If no pattern has any matches yet and less than 45 minutes have passed since results/run_info.json last_event_at, tell Anshu to wait and run /results again in 15 minutes, and stop. If patterns exist but nothing is being classified, try run_pattern_classification for each pattern once.
2. The first time any pattern shows a match, save results/agnost_timing.json: {"first_match_seen_at": "<now, ISO with timezone>"}. Keep the earliest time if the file exists.
3. For each of the six patterns, call get_pattern_messages and save every match into results/agnost_matches.json as a list of {"pattern": "<exact title>", "input": "<the matched user message>", "output": "<agent reply>"}. Copy inputs exactly; they are used to map matches to conversations.
4. Run `.venv/bin/python tools/truth.py`.
5. Read results/comparison.json and results/friction.md. Write results/insights.json:
   {"headline": "one plain sentence built only from the numbers",
    "growth_takeaways": "4 to 6 short lines on what this means for Agnost's growth: time to first value for a new workspace, which patterns caught what, where it missed or over-flagged, and how a built-in traffic simulator could help new users see value on day one (Agnost says it does not do user simulation). Plain, honest, no hype, no em dashes."}
6. Run `.venv/bin/python tools/report.py`.
7. Tell Anshu the headline, the key numbers, and that results/summary.html is ready to open and save as PDF.
