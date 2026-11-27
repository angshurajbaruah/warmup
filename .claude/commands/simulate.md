Run the simulator.

1. Quick test first: `.venv/bin/python sim/run.py 2`. Check results/transcripts.jsonl has turns with real agent replies. If the agent errors or replies are empty, fix the cause (model not running, wrong model name, tool-calling not supported by the model) and test again. Then delete results/transcripts.jsonl and results/run_info.json (only those two files) so the full run starts clean.
2. Full run: `.venv/bin/python sim/run.py`. It sends every turn to Agnost and uses no Claude usage. If it would exceed the tool time limit, run it in the background and check progress every few minutes.
3. Tell Anshu how many conversations were sent, and that Agnost needs some idle time before it judges them (about 15 to 20 minutes).
