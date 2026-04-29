# API Setup Guide

## Getting API Keys for Each Provider

### 1. OpenRouter (Free & Paid)

**Why Use It**: Largest model selection, pay-per-token pricing

**Steps**:
1. Visit [openrouter.ai](https://openrouter.ai)
2. Sign up / Login
3. Go to **Keys** → **Create new key**
4. Copy the API key

**Free Models Available**:
- `qwen/qwen-2.5-72b-instruct:free`
- `mistralai/mistral-small:free`
- `qwen/qwen3-235b-a22b-instruct`

**Configuration**:
```json
{
  "OPENROUTER_KEYS": [
    "sk-or-v1-xxxxxxxxxxxxx"
  ]
}
```

**Pricing**: $0.0001 - $0.015 per 1K tokens (varies by model)

---

### 2. Google Gemini

**Why Use It**: Excellent quality, fast (2.5 Flash)

**Steps**:
1. Visit [Google AI Studio](https://aistudio.google.com)
2. Click **Get API Key**
3. Create new API key in Google Cloud
4. Copy the key

**Free Tier**:
- 60 requests per minute
- Limited context window
- Excellent for testing

**Configuration**:
```json
{
  "GEMINI_KEYS": [
    "AIzaSyDxxxxxxxxxxxxxxxxxxxxxxxx"
  ]
}
```

**Pricing**: Free tier available, then $0.075/1M input tokens, $0.30/1M output tokens

---

### 3. Groq

**Why Use It**: Lightning-fast inference (50+ tokens/second)

**Steps**:
1. Visit [console.groq.com](https://console.groq.com)
2. Sign up
3. Go to **Keys**
4. Create new API key
5. Copy the key

**Available Models**:
- `llama-3.3-70b-versatile` (recommended)
- `llama-3.1-8b-instant` (lightweight)

**Configuration**:
```json
{
  "GROQ_API_KEYS": [
    "gsk_xxxxxxxxxxxxxxxxxxxxxxxx"
  ]
}
```

**Pricing**: Free tier (limited requests), then usage-based

---

### 4. HuggingFace

**Why Use It**: Open-source models, free inference API

**Steps**:
1. Visit [huggingface.co](https://huggingface.co)
2. Sign up
3. Go to **Profile** → **Settings** → **Access Tokens**
4. Create **Fine-grained token**
5. Set permissions: `repo.read`
6. Copy the token

**Recommended Models**:
- `Helsinki-NLP/opus-mt-en-ar` (EN↔AR specialist)
- `facebook/nllb-200-distilled-600M` (Multilingual)
- `Qwen/Qwen2.5-1.5B` (Lightweight)

**Configuration**:
```json
{
  "HF_KEYS": [
    "hf_xxxxxxxxxxxxxxxxxxxxxxxx"
  ]
}
```

**Pricing**: Free tier, unlimited tokens

---

## Complete Setup Checklist

### Step 1: Create config.json
```bash
cp config.template.json config.json
```

### Step 2: Add All Keys
Edit `config.json`:

```json
{
  "OPENROUTER_KEYS": [
    "sk-or-v1-xxxxxxxxx",
    "sk-or-v1-yyyyyyyyy"
  ],
  "GEMINI_KEYS": [
    "AIzaSyDxxxxxxxxx"
  ],
  "GROQ_API_KEYS": [
    "gsk_xxxxxxxxx"
  ],
  "HF_KEYS": [
    "hf_xxxxxxxxx",
    "hf_yyyyyyyyy"
  ]
}
```

### Step 3: Test Each Provider

```python
from Trans_brain import refresh_keys, call_gemini, call_groq, call_hf, call_openrouter

refresh_keys()

# Test Gemini
print(call_gemini("Hello, how are you?", "gemini-2.5-flash"))

# Test Groq
print(call_groq("Hello, how are you?", "llama-3.3-70b-versatile"))

# Test HF
print(call_hf("Translate: Hello to Arabic", "facebook/nllb-200-distilled-600M"))

# Test OpenRouter
print(call_openrouter("Hello, how are you?", "mistralai/mistral-small:free"))
```

### Step 4: Start Application
```bash
python app.py
```

---

## Troubleshooting

### "No API key found"
- Check `config.json` exists
- Verify keys are not empty strings
- Restart the application

### "Rate limit exceeded (429)"
- Add more API keys to the same provider
- System will automatically rotate
- Increase wait time between requests

### "Invalid API key (401)"
- Verify key format matches provider specs
- Check if key has expired
- Test key directly on provider's website

### "Model not found (404)"
- Verify model name matches exactly
- Check if model is available in your region
- Use OpenRouter fallback

### "Connection timeout"
- Check internet connection
- Try with a different provider
- Increase timeout value in code

---

## Cost Optimization

### Free Tier Strategy
```
1. HuggingFace     (unlimited free)
   ├─ Best for: High-volume, offline-capable
   └─ Models: NLLB, Mistral, Qwen

2. Groq Free       (limited requests)
   ├─ Best for: Speed-critical tasks
   └─ Models: Llama 3.3 70B

3. Gemini Free     (60 req/min)
   ├─ Best for: Quality-critical tasks
   └─ Models: Gemini 2.5 Flash

4. OpenRouter Free (specific free models)
   ├─ Best for: Large model fallback
   └─ Models: Qwen, Mistral
```

### Paid Strategy (if needed)
```json
Budget Allocation:
- 50% HuggingFace (if not free)
- 30% Groq (ultra-fast)
- 15% Gemini (quality)
- 5% OpenRouter (fallback)
```

### Monitoring Usage
```python
# Use print_usage_report() to track:
print_usage_report(headers, key_index, "Provider")
# Output: Key[0] Status: 45 req left | 50000 tokens left
```

---

## Environment Setup for Deployment

### Docker
```dockerfile
FROM python:3.10

ENV OPENROUTER_API_KEY=your_key
ENV GEMINI_API_KEY=your_key
ENV GROQ_API_KEY=your_key
ENV HUGGINGFACE_API_KEY=your_key

WORKDIR /app
COPY config.json .
COPY . .
RUN pip install -r requirements.txt

CMD ["python", "app.py"]
```

### GitHub Actions (CI/CD)
```yaml
env:
  OPENROUTER_API_KEY: ${{ secrets.OPENROUTER_API_KEY }}
  GEMINI_API_KEY: ${{ secrets.GEMINI_API_KEY }}
  GROQ_API_KEY: ${{ secrets.GROQ_API_KEY }}
  HUGGINGFACE_API_KEY: ${{ secrets.HUGGINGFACE_API_KEY }}
```

---

## Security Best Practices

✅ **DO**:
- Store keys in environment variables
- Use `.gitignore` for config.json
- Rotate keys regularly
- Use fine-grained tokens (HuggingFace)
- Monitor API usage

❌ **DON'T**:
- Commit keys to git repository
- Share keys in public issues/forums
- Use same key across projects
- Store keys in plain text

---

Made with ❤️