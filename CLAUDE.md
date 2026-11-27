# Warmup

Warmup shows what a brand-new Agnost AI workspace looks like when it gets realistic traffic on day one. It runs a small made-up SaaS support agent (Lumio, in agent/) on a free local model, plays 60 simulated customers against it in clean and messy English (sim/), sends every turn to Agnost with the Python SDK, creates six failure Patterns in Agnost through its MCP server, and then compares what Agnost flagged with what really happened (we know the truth because we built the tools, and two of them fail on purpose some of the time).

Why it exists: Anshu is applying for Agnost's Growth Lead role. A new Agnost user on the free tier has no traffic, so they can't see value on day one, and Agnost says it does not do user simulation. Warmup tests that idea for real and gives Anshu first-hand product knowledge.

Anshu is not a developer and wants zero manual steps. Run everything with /warmup. The only thing he must do himself is sign in to Agnost with Google once (it's his account), and possibly install Ollama if Homebrew is missing. Talk to him in short plain lines.

## Saving usage

He is on the Pro plan with shared limits. The agent and simulator run on the local model and use no Claude usage. Claude is only needed to set up, write scenarios once, create patterns, and read results. Never print large files; read only what you need.

## Rules

- Lumio, its accounts and its customers are all made up. Never use real personal data.
- Don't change agent/policy.md or the tool failure rates after the run starts; they are the ground truth.
- Never invent numbers. They come from tools/truth.py and tools/report.py.
- Keep a short, honest first-time-user log in results/friction.md: anything about Agnost's setup, docs or UI that was unclear, broken or delightful. This is valuable feedback for the founders, so be specific and fair.
- Nothing is sent to anyone.
