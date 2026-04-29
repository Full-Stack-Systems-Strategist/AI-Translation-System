# 🌍 AI Translation System

A powerful, multi-model AI translation engine with legal document support, memory learning, and intelligent routing across multiple AI providers (HuggingFace, Gemini, Groq, OpenRouter).

## ✨ Features

- **🔄 Multi-Model Routing**: Automatically routes requests to the best available AI model
- **📚 Translation Memory**: Learns from previous translations and improves over time
- **⚖️ Legal Translation Support**: Specialized for legal documents with glossary support
- **📄 Multi-Format Support**: Handles PDF, TXT, DOCX files
- **🎯 Language Pair Optimization**: Specialized models for specific language pairs (English ↔ Arabic)
- **🔑 Multi-API Support**: OpenRouter, Gemini, Groq, HuggingFace with key rotation
- **🎨 Modern UI**: PySide6-based GUI for easy interaction
- **💾 Semantic Search**: FAISS-based memory search for contextual translations

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- pip or poetry

### Installation

```bash
# Clone the repository
git clone https://github.com/Full-Stack-Systems-Strategist/ai-translation-system.git
cd ai-translation-system

# Install dependencies
pip install -r requirements.txt

# Configure your API keys
cp config.template.json config.json
# Edit config.json with your API keys