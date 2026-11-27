# Warmup

A small, hands-on test of what a brand-new Agnost account looks like when it gets a batch of real-looking customer conversations on day one.

## What I did

I made up a photo-editing app called Lumio and gave it a customer support bot, a refund policy and 20 pretend customer accounts. Then I wrote 60 customer chats: half neat, half the way people really type, with typos, shortcuts, Indian English and Hinglish. I connected the bot to a free Agnost account with a few lines of code, set up six kinds of mistakes for Agnost to watch for, and ran all 60 chats.

It's a small experiment: one bot, one free AI model running on a laptop, and 60 chats. Everything is made up, including the app, the accounts and the customers.

## What I saw

- Agnost's first findings were ready within about 48 minutes.
- It caught both costly refund mistakes, where the bot gave a refund the policy didn't allow.
- Every finding came with the exact chat, so each one was quick to check.
- An AI assistant (Claude) set up Agnost, created the checks and read the results through Agnost's MCP server.
- Total cost: $0.

## My ideas

- **Practice customers on day one**, so a brand-new account fills up with findings in its first hour.
- **Starter checks for common bots**, such as refunds, handing off to a person, and confirming who the customer is.
- **Show the full picture early**, with a friendly prompt to connect what the bot does as well as what it says.
- **A short "reading your first chats" message**, so new users know when to expect their first results.
- **AI assistants as a channel**, since an assistant can set up Agnost from start to finish.

## See the results

- [Summary page](results/summary.html) (download and open in a browser)
- [PDF](results/Agnost-day-one-test.pdf)
- All 60 chats: `results/transcripts.jsonl`

## Run it yourself

1. Copy `config.example.json` to `config.json`.
2. Open this folder in Claude Code (the Code tab in the Claude desktop app) and type `/warmup`.

You'll be asked to sign in to Agnost once. Everything else runs by itself on a free local AI model and a free Agnost account. See [START-HERE.md](START-HERE.md) for details.
