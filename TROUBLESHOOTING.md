# Troubleshooting Guide

## Common Issues & Solutions

### 1. GUI Window Crashes
**Error**: `AttributeError: 'NoneType' object has no attribute 'write'`

**Cause**: PyInstaller windowed mode loses stdout

**Solution**: Already fixed in `app.py` (lines 3-8)

```python
if sys.stdout is None:
    import os
    sys.stdout = open(os.devnull, "w")
```

---

### 2. No Translation Output
**Error**: Returns "ALL MODELS FAILED"

**Causes**:
- ❌ No API keys configured
- ❌ All API keys invalid/expired
- ❌ No internet connection
- ❌ All providers down

**Solutions**:
```bash
# Check config.json
cat config.json

# Test each provider individually:
python -c "
from Trans_brain import call_gemini
result = call_gemini('Hello', 'gemini-2.5-flash')
print(result)
"
```

---

### 3. "ModuleNotFoundError: No module named X"
**Solutions**:
```bash
# Reinstall all dependencies
pip install --upgrade -r requirements.txt

# For PySide6 GUI issues:
pip install --force-reinstall pyside6

# For HuggingFace:
pip install --upgrade sentence-transformers huggingface-hub
```

---

### 4. FAISS Index Corruption
**Error**: `RuntimeError: Error in swigc wrap`

**Solution**:
```bash
# Delete corrupted index
rm translation_index.faiss

# System will recreate on next run
python app.py
```

---

### 5. Memory File Issues
**Error**: `JSONDecodeError: Expecting value`

**Solution**:
```bash
# Backup corrupted file
cp translation_memory.json translation_memory.json.backup

# Reset to empty
echo "[]" > translation_memory.json
```

---

### 6. Rate Limiting Issues
**Error**: `429 Too Many Requests`

**Solutions**:
1. Add more API keys to `config.json`
2. Increase delay between requests
3. Use different provider

```python
# Increase timeout
import time
time.sleep(2)  # Add delay between requests
```

---

### 7. PDF Extraction Fails
**Error**: `RuntimeError: cannot open image`

**Causes**:
- Corrupted PDF file
- Unsupported PDF format
- Missing PyMuPDF dependencies

**Solutions**:
```bash
# Reinstall PyMuPDF
pip install --force-reinstall pymupdf

# Try alternative file:
python app.py
# Use TXT file instead of PDF
```

---

### 8. Translation Quality Issues
**Problem**: Translations are poor quality

**Solutions**:
1. **Learn from domain documents**:
   ```python
   engine = Translation_Engineer()
   engine.learn_pdf("legal_samples.pdf", "en-ar")
   ```

2. **Update glossary**:
   Edit `legal_glossary.json` with your terms

3. **Use different language pair**:
   EN↔AR is optimized; other pairs use fallbacks

---

### 9. GUI Window Won't Open
**Error**: No window appears after `python app.py`

**Causes**:
- Display server not available (Linux)
- PySide6 import issue
- Environment variable missing

**Solutions**:
```bash
# Test PySide6
python -c "from PySide6.QtWidgets import QApplication; print('OK')"

# For Linux (if no display):
export QT_QPA_PLATFORM=offscreen
python app.py

# Or use CLI instead:
python Translation_Engineer.py
```

---

### 10. API Key Not Found
**Error**: `KeyError: 'HF_KEYS'` or similar

**Cause**: `config.json` missing or malformed

**Solution**:
```bash
# Create from template
cp config.template.json config.json

# Edit with your keys
nano config.json
```

---

## Performance Optimization

### Reduce Latency
```python
# Use HuggingFace (local) instead of cloud APIs
# Already prioritized in Trans_brain.py
```

### Reduce Costs
```python
# Prioritize free models in config.json:
# 1. HuggingFace (free)
# 2. Groq Free tier
# 3. Gemini Free tier
# 4. OpenRouter free models
```

### Improve Memory
```bash
# Clear old translations
echo "[]" > translation_memory.json
rm translation_index.faiss

# Reload with domain-specific documents
python -c "
from Translation_Engineer import Translation_Engineer
engine = Translation_Engineer()
engine.learn_pdf('your_domain_document.pdf', 'en-ar')
"
```

---

## Advanced Debugging

### Enable Verbose Logging
Modify `Trans_brain.py`:
```python
import logging
logging.basicConfig(level=logging.DEBUG)

# All API calls will now print detailed info
```

### Test Individual Components

```python
# Test Translation_Engineer
from Translation_Engineer import Translation_Engineer
engine = Translation_Engineer()
print(engine.translate("Hello", "en-ar"))

# Test Trans_brain router
from Trans_brain import ask_engineer_brain
print(ask_engineer_brain("Translate to Arabic: Hello", mode="translate"))

# Test KeyRotator
from Trans_brain import KeyRotator, CONFIG
kr = KeyRotator("HF_KEYS")
print(kr.get_current())
print(kr.next_key())
```

---

## Getting Help

1. Check this file first ✅
2. Review `ARCHITECTURE.md` for system design
3. Check `API_SETUP.md` for provider setup
4. Open an issue on GitHub
5. Contact support

---

Made with ❤️