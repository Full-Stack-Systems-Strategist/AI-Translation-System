# System Architecture

## Overview

The AI Translation System is built on a **modular, layered architecture** with clear separation of concerns:

```
┌─────────────────────────────────────────────┐
│     Presentation Layer (GUI/CLI)            │
│   - PySide6 Desktop Application             │
│   - Command-line Interface                  │
└──────────────────┬──────────────────────────┘
                   │
┌──────────────────▼──────────────────────────┐
│     Application Layer (Controllers)         │
│   - Input validation                        │
│   - Request routing                         │
│   - Response formatting                     │
└──────────────────┬──────────────────────────┘
                   │
┌──────────────────▼──────────────────────────┐
│      Business Logic Layer                   │
│   - Translation_Engineer (core engine)      │
│   - Memory management                       │
│   - Learning pipelines                      │
│   - File handling                           │
└──────────────────┬──────────────────────────┘
                   │
┌──────────────────▼────────────��─────────────┐
│      Integration Layer (Router)             │
│   - Trans_brain (multi-API orchestration)   │
│   - Model selection logic                   │
│   - Rate limiting & key rotation            │
│   - Fallback strategies                     │
└──────────────────┬──────────────────────────┘
                   │
        ┌──────────┼──────────┬──────────┐
        │          │          │          │
    ┌───▼──────┬───▼──────┬───▼──────┬───▼──────┐
    │OpenRouter│  Gemini  │   Groq   │    HF    │
    │  API     │   API    │   API    │   API    │
    └──────────┴──────────┴──────────┴──────────┘
```

## Component Details

### 1. **Presentation Layer** (app.py)
**Responsibility**: User interface and interaction

- **PySide6 GUI**
  - Tab-based interface (Translate / Settings)
  - Real-time translation display
  - File dialog support
  - API key management

**Key Classes**:
```python
class App(QWidget):
    - init_main()        # Translation tab UI
    - init_settings()    # Settings tab UI
    - handle_translate() # Text translation handler
    - handle_file()      # File translation handler
    - save_config()      # Persist API keys
```

**Features**:
- Dropdown for language pair selection
- Text input/output areas
- File picker for document translation
- Loading indicators

### 2. **Controller Layer** (controller.py)
**Responsibility**: Route requests to appropriate handlers

**Functions**:
```python
def translate_text(text, lang_pair)
    └─> engine.translate()

def translate_file(path, lang_pair)
    └─> engine.translate_file()

def learn_pdf(path, lang_pair)
    └─> engine.learn_pdf()
```

**Design Pattern**: Facade pattern to simplify API

### 3. **Core Engine** (Translation_Engineer.py)
**Responsibility**: Translation logic, memory management, learning

#### Memory Management
```
Translation Memory (JSON)
├─ Structure: List of translation pairs
├─ Fields: source, target, lang_pair, quality_score, timestamp
└─ Persistence: translation_memory.json

FAISS Index
├─ Type: Flat L2 (Euclidean distance)
├─ Dimension: 384 (SentenceTransformer)
├─ Operation: O(n) search
└─ Persistence: translation_index.faiss
```

#### Translation Pipeline
```
Input Text
    │
    ├─> Smart Split (regex sentence splitting)
    │
    ├─> For each sentence:
    │   ├─> Search Memory (FAISS)
    │   ├─> Build Prompt with examples
    │   ├─> Call Trans_brain (get draft)
    │   ├─> Review & Refine (call Trans_brain again)
    │   ├─> Apply Glossary
    │   ├─> Score Translation
    │   └─> Learn if high quality
    │
    └─> Output: Combined translation
```

**Key Methods**:
```python
translate(text, lang_pair)
├─ Smart sentence splitting
├─ Memory search for examples
├─ Draft generation via Trans_brain
├─ Review & quality scoring
├─ Adaptive learning
└─ Return final translation

learn_pdf(path, lang_pair)
├─ Extract text from PDF
├─ Smart text parsing
├─ Semantic alignment check
└─ Add to memory & index

search_memory(query, k=5)
├─ Embed query (SentenceTransformer)
├─ FAISS search (k-nearest neighbors)
└─ Return similar translations
```

### 4. **Router Layer** (Trans_brain.py)
**Responsibility**: Multi-API orchestration, model selection, rate limiting

#### KeyRotator Class
```python
class KeyRotator:
    - keys: List[str]          # Available API keys
    - index: int               # Current position
    - tried_all: bool          # All keys exhausted?
    
    Methods:
    - get_current()            # Current key
    - next_key()               # Rotate to next
    - reset()                  # Reset to first
```

**State Management**:
```
Initial State: index=0, tried_all=False
    │
    ├─ Success: return result
    │
    └─ Rate limit (429):
        ├─ next_key() → index+=1
        ├─ Check index < len(keys)
        │   ├─ Yes: continue with new key
        │   └─ No: set tried_all=True, return None
```

#### Model Selection Strategy
```
ask_engineer_brain(prompt, mode)
    │
    ├─ 1️⃣ HuggingFace (Language-optimized)
    │   ├─ EN↔AR: opus-mt-en-ar, nllb-200
    │   └─ Any: nllb-200-distilled-600M
    │
    ├─ 2️⃣ Gemini 2.5 Flash
    │   └─ gemini-2.5-flash (good quality, moderate speed)
    │
    ├─ 3️⃣ OpenRouter (Free models)
    │   ├─ Qwen 3 235B
    │   ├─ Claude 3 Opus
    │   └─ Mistral Small
    │
    ├─ 4️⃣ Groq 3.3 70B
    │   └─ Ultra-fast fallback
    │
    └─ 5️⃣ HuggingFace (Full catalog)
        └─ Exhaustive fallback
```

#### Fallback Logic
```
if success(response):
    return result
else if rate_limited:
    rotate_key()
    retry with same model
else if model_unavailable:
    try next model in sequence
else if all_models_failed:
    return error message
```

## Data Flow Diagrams

### Text Translation Flow
```
User Input (GUI)
    │
    ├─> controller.translate_text()
    │
    ├─> Translation_Engineer.translate()
    │   ├─> smart_split()
    │   ├─> For each sentence:
    │   │   ├─> search_memory()
    │   │   │   └─> FAISS index query
    │   │   ├─> ask_engineer_brain() [draft]
    │   │   │   └─> Trans_brain router
    │   │   │       ��─> Multi-API orchestration
    │   │   ├─> ask_engineer_brain() [review]
    │   │   ├─> apply_glossary()
    │   │   ├─> score_translation()
    │   │   └─> learn_pair() [if high quality]
    │   │       └─> Update FAISS + JSON
    │   │
    │   └─> Return final translation
    │
    └─> Display in GUI output area
```

### File Translation Flow
```
User selects file
    │
    ├─> controller.translate_file()
    │
    ├─> Check file extension
    │   ├─ .pdf → fitz.open() → extract text
    │   └─ .txt → open() → read text
    │
    ├─> Split into chunks
    │
    ├─> For each chunk:
    │   └─> translate() [same as text flow]
    │
    ├─> Combine results
    │
    ├─> save_docx()
    │   └─ Create Word document with original + translation
    │
    └─> Return confirmation
```

### Learning Flow
```
User provides document
    │
    ├─> learn_pdf() or learn_text()
    │
    ├─> Parse content into sentences
    │
    ├─> For each sentence pair:
    │   ├─> cosine_similarity() check
    │   ├─ Similarity >= 0.3?
    │   │   ├─ Yes: add to memory
    │   │   │   ├─> Embed sentence
    │   │   │   └─> Add to FAISS
    │   │   └─ No: skip (bad alignment)
    │
    ├─> save_memory() → translation_memory.json
    ├─> save_index() → translation_index.faiss
    │
    └─> Return learned count
```

## Design Patterns

### 1. **Facade Pattern** (controller.py)
Simplifies complex Translation_Engineer interface:
```python
# Complex:
engine.translate(text, lang_pair)

# Simplified:
translate_text(text, lang_pair)
```

### 2. **Strategy Pattern** (Trans_brain.py)
Different API strategies with common interface:
```python
call_openrouter(prompt, model)
call_gemini(prompt, model)
call_groq(prompt, model)
call_hf(prompt, model)
```

### 3. **Adapter Pattern** (Translation_Engineer.py)
Adapts different file formats to common text:
```python
.pdf → fitz.open() → text
.txt → open() → text
```

### 4. **Rotation/Fallback Pattern** (KeyRotator, Trans_brain.py)
Graceful degradation across API keys and models

## Performance Optimizations

### 1. **FAISS Indexing**
- O(n) search with L2 distance
- Batch operations possible
- Memory-efficient on large datasets

### 2. **Caching**
- Load memory once at startup
- Cache embeddings in FAISS
- Glossary loaded once

### 3. **Parallel API Calls** (Future)
- asyncio for concurrent API requests
- Reduces overall latency

### 4. **Model Selection**
- Language-pair specific models
- Free tier prioritization
- Cost-aware routing

## Error Handling Strategy

```
Try API Call
    │
    ├─ Success (200)
    │   └─ Return response
    │
    ├─ Rate Limit (429)
    │   ├─ Rotate key
    │   ├─ Retry same model
    │   └─ If all keys exhausted → next model
    │
    ├─ Invalid Key (401/403)
    │   ├─ Skip key
    │   └─ Next model
    │
    ├─ Model Not Found (404)
    │   └─ Next model
    │
    └─ Connection Error
        ├─ Retry (exponential backoff)
        └─ Next model
```

## Configuration Management

### config.json
- Loaded at startup
- Watched for changes (can reload)
- Validates API key format

### Environment Variables
- Secondary source (overrides config.json)
- Sensitive data not in git
- Used in deployment

## Thread Safety

**Current**: Single-threaded (GIL in Python)

**Future Improvements**:
- asyncio for concurrent API calls
- Thread-safe FAISS operations
- Queue-based request processing

---

Made with ❤️