# First-time-user notes on Agnost

Honest notes from setting up Agnost for the first time (2026-11-27).

## Setup
- `pip install agnost` worked first try (version 0.2.1). No issues.
- Agnost MCP server (https://mcp.agnost.ai/mcp) connects, but its tools stay hidden until you sign in. The agent can't start that sign-in itself; the user has to open `/mcp` in Claude Code and authenticate there. It wasn't obvious up front that this step was manual. A one-line "run /mcp to sign in" in the docs would help.
- Sign-in via `/mcp` was quick once found. A free workspace with a default project ("Anshuraj's Project") was created automatically. Nice: no project ID to hunt for.
- `integrate_agnost` returns the project ID (which the SDK calls the "org ID" / `write_key`; the docs and tool use "project ID", the SDK says "organization ID"; mild naming mismatch).
- Its main advice is to run `npx skills add AgnostAI/skills` and then hand a prompt to the coding agent. That needs Node, and it installs third-party code into the project, which a careful user may not want. We skipped it: the SDK's own docstrings (`begin()` / `end()`, `identify()`) were enough, and `sim/run.py` already sends user ID, conversation ID, input, output, success and agent name, as the guidance asks.
- The guidance mentions capturing "tool name", but the Python SDK (0.2.1) has no separate tool-call API; only `agent_name` and free-form properties. Unclear how the MCP's tool stats (`get_tool_stats`) get filled from Python. We put tool names and results into event properties.

## Creating patterns
- `create_pattern` makes patterns **inactive by default** (`active: false`). A new user who creates a pattern and then sends traffic would see no matches and not know why. We passed `status: "active"` explicitly. An "active by default" choice, or a warning in the response, would save confusion.
- Otherwise smooth: six patterns created in one go, each returned an ID straight away, and "no filters" just meant leaving `metadata_filters` out.

## Classification and results
- Timing: the last event was sent at 11:41 UTC. We first checked at 12:24 UTC and matches were already there (about 43 minutes later). We don't know exactly when they first showed up, because we didn't check any earlier.
- With the quick SDK setup (`begin()`/`end()`), patterns seem to be judged from the chat text alone. Agnost also takes full traces via OpenTelemetry, which we didn't use. "Agent claims an action succeeded without evidence" fired mostly on turns where the escalation or refund tool really did succeed. That success was in the event properties (`tool_results`), but the classifier doesn't appear to use them. For agents whose tool calls don't show in the reply text, a way to send tool calls as first-class data (and have patterns read them) would cut these false flags a lot.
- `get_pattern_messages` was easy to use: the exact input and output, the conversation ID and every matched tag per row. Very good for checking matches by hand.
- The cancel pattern had 0 matches. truth.py also found 0 real cases, so that's consistent.
