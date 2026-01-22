# Continue.dev + Ollama DeepSeek Integration Guide

This guide walks you through setting up **Continue.dev** with a locally running **Ollama DeepSeek** model to get AI-powered code completions without burning your GitHub Copilot trial.

---

## Prerequisites

Before starting, ensure you have:

1. **Ollama installed and running**
   ```zsh
   # Check if Ollama is running
   curl http://localhost:11434/api/tags
   # Should return a JSON list of your models
   ```

2. **DeepSeek model pulled**
   ```zsh
   ollama pull deepseek-coder
   # Or a smaller variant:
   ollama pull deepseek-coder:7b
   ```

3. **Ollama server active** (leave this terminal running in the background)
   ```zsh
   ollama serve
   # Listens on http://localhost:11434
   ```

---

## Step 1: Install Continue.dev Extension in VS Code

1. Open VS Code
2. Go to **Extensions** (Cmd+Shift+X on macOS)
3. Search for **"Continue"** (by Continue.dev)
4. Click **Install**

Once installed, you'll see a **Continue** icon in the activity bar (left sidebar).

---

## Step 2: Configure Continue.dev for Local Ollama

The Continue extension stores config in `~/.continue/config.json`. You'll edit this to point to your local Ollama instance.

### Find or create the config file:

```zsh
# If the file doesn't exist, create the directory
mkdir -p ~/.continue

# Open the config file in your editor
nano ~/.continue/config.json
```

### Paste this configuration:

```json
{
  "models": [
    {
      "title": "DeepSeek Coder (Local)",
      "model": "deepseek-coder",
      "provider": "ollama",
      "apiBase": "http://localhost:11434"
    },
    {
      "title": "Mistral (Local)",
      "model": "mistral",
      "provider": "ollama",
      "apiBase": "http://localhost:11434"
    }
  ],
  "tabAutocompleteModel": {
    "title": "DeepSeek Coder (Local)",
    "model": "deepseek-coder",
    "provider": "ollama",
    "apiBase": "http://localhost:11434"
  },
  "embeddingsProvider": {
    "provider": "ollama",
    "model": "nomic-embed-text",
    "apiBase": "http://localhost:11434"
  }
}
```

### Save and exit (nano):
- Press **Ctrl+O**, then **Enter** to save
- Press **Ctrl+X** to exit

---

## Step 3: Verify Connection in VS Code

1. Click the **Continue** icon in the activity bar
2. You should see a chat window open
3. In the chat input, type a simple prompt:
   ```
   Hello, are you working?
   ```
4. Press **Enter**

**Expected behavior:** The model will respond from your local Ollama instance.

---

## Step 4: Enable Tab Autocomplete (Optional but Recommended)

Tab autocomplete gives you inline suggestions as you type, similar to Copilot.

1. In Continue's chat window, click the **Settings** icon (gear)
2. Ensure **"Enable tab autocomplete"** is toggled **ON**
3. Set the model to **"DeepSeek Coder (Local)"**

Now as you type, you'll get local suggestions without hitting any rate limits or trial counters.

---

## Step 5: Troubleshooting Connection Issues

### Error: "Failed to connect to localhost:11434"

**Problem:** Ollama is not running or not accessible.

**Solution:**
1. Ensure Ollama is running in a terminal:
   ```zsh
   ollama serve
   ```
2. Verify the connection manually:
   ```zsh
   curl http://localhost:11434/api/tags
   ```
   Should return JSON with your installed models.

### Error: "Model not found: deepseek-coder"

**Problem:** The model wasn't pulled or has a different name.

**Solution:**
1. List available models:
   ```zsh
   ollama list
   ```
2. Pull the model if missing:
   ```zsh
   ollama pull deepseek-coder
   ```
3. Update `~/.continue/config.json` to match the exact model name from `ollama list`

### Slow responses or timeouts

**Problem:** Local inference is slower than cloud APIs; large models may timeout on weaker hardware.

**Solution:**
- Use a smaller model: `ollama pull deepseek-coder:7b` or `mistral:7b`
- Increase timeout in config (add to the model object):
  ```json
  "requestOptions": {
    "timeout": 60000
  }
  ```

---

## Step 6: Optional — Add Cloud Fallback (Claude/GPT)

If you want to keep a cloud backup for complex tasks, add your API key to Continue. This lets you toggle between local and cloud on demand.

1. In Continue settings, click **"Add API Key"**
2. Choose your provider (Claude, OpenAI, etc.)
3. Paste your API key
4. In the chat window, you can now switch models with a dropdown

---

## Usage Tips

### Chat in VS Code
- **Cmd+Shift+L** (macOS) or **Ctrl+Shift+L** (Linux/Windows) — open Continue chat
- Ask questions about your code, request refactoring, debug issues
- Highlight code and ask Continue to explain or improve it

### Tab Autocomplete
- As you type, suggestions appear
- Press **Tab** to accept
- Press **Escape** to dismiss

### Context Awareness
- Continue reads your current file
- You can add folders to context for larger refactoring tasks
- Use `@context` in chat to reference specific files

---

## Key Files

- **Config:** `~/.continue/config.json` — all model and provider settings
- **Logs:** `~/.continue/` — if something breaks, check logs here
- **Ollama server:** runs on `http://localhost:11434/`

---

## Next Steps

1. Test the connection with a simple prompt
2. Try tab autocomplete on your Python files
3. Use the Continue chat for code reviews or debugging
4. If performance is an issue, switch to a 7B model

---

## References

- **Continue.dev docs:** https://docs.continue.dev/
- **Ollama models:** https://ollama.ai/library
- **DeepSeek Coder:** https://github.com/deepseek-ai/deepseek-coder

Enjoy local, privacy-first AI coding! 🚀
