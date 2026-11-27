# Warmup

What does a brand-new Agnost account show on day one, if you give it realistic customer traffic straight away?

Warmup answers that. It runs a made-up support bot (Lumio, a pretend photo-editing app), has 60 pretend customers chat with it in neat and messy English, sends every chat to Agnost, and then checks Agnost's findings against what really happened. We built the bot and its tools, so we know the truth for every chat.

**Results:** [results/summary.html](results/summary.html) (open in a browser). Every chat is in `results/transcripts.jsonl`, and Agnost's findings are in `results/agnost_matches.json`.

Everything is made up: the app, the accounts and the customers. No real personal data.

## Run it yourself

1. Copy `config.example.json` to `config.json`.
2. Open this folder in Claude Code (the Code tab in the Claude desktop app) and type `/warmup`.

You'll be asked to sign in to Agnost once. Everything else runs by itself, on a free local AI model (Ollama) and a free Agnost account. See [START-HERE.md](START-HERE.md) for details.
