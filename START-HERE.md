# Start here

1. Unzip `warmup.zip` into your home folder.
2. Open the Claude desktop app, go to the Code tab and pick the `warmup` folder.
3. Type `/warmup`.

You may be asked to do two things, once each:
- Sign in to Agnost with Google when a browser window opens. This creates your free Agnost workspace.
- Download Ollama from ollama.com, if your Mac doesn't have Homebrew. It's the free local AI model the test agent runs on.

Then it runs itself: builds the test agent, writes 60 customer conversations, creates six failure patterns in your Agnost workspace, runs the conversations, waits for Agnost to analyse them, and builds `results/summary.html`.

If it says Agnost needs more time, type `/results` again 15 minutes later. If usage runs out, type `/warmup` after the reset.

You can also open app.agnost.ai while it runs and watch your workspace fill up. That's worth doing: it's exactly what a new Agnost user sees.
