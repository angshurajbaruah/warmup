One-time setup. Keep a short note of anything confusing or broken along the way in results/friction.md (first-time-user notes about Agnost: setup steps, docs, errors, what was unclear). Be honest and specific.

1. Python: `python3 -m venv .venv`, then `.venv/bin/pip install agnost openai`.
2. Free local model:
   - If `ollama` is not installed: if Homebrew exists, `brew install ollama`; otherwise tell Anshu in one line to download Ollama from ollama.com and open it once, then continue when he says done.
   - Make sure the Ollama server is running (`ollama serve` in the background if needed), then `ollama pull qwen2.5:3b`.
   - Check it answers with a one-line test through the OpenAI-compatible endpoint in config.json.
   - If the Mac struggles (very slow or out of memory), tell Anshu, and offer the free Groq API as an alternative: he creates a free key at console.groq.com, and you set llm_base_url to https://api.groq.com/openai/v1, llm_api_key to the key, llm_model to a Groq model that supports tool calling.
3. Agnost: this project's .mcp.json connects the Agnost MCP server (https://mcp.agnost.ai/mcp). Call one of its tools (for example list_patterns). The first call opens a browser for Google sign-in; tell Anshu in one line to sign in, it's a one-time step and creates his free Agnost workspace. If the MCP server does not appear, add it with `claude mcp add --transport http agnost-ai https://mcp.agnost.ai/mcp` and ask Anshu to restart the session.
4. Ask the Agnost MCP server how to integrate (its integration tool returns the organization ID and setup guidance). Save the org ID into config.json as agnost_org_id. Read its guidance; if it recommends something different from sim/run.py's begin()/end() tracking, adjust sim/run.py to follow it.
5. Confirm in one line.
