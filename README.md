# 📚 AI Documentation Writer

> Automatically generate comprehensive documentation from your code

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/)

## 🎯 Why This Exists

Documentation is essential but time-consuming. This tool analyzes your codebase and generates professional documentation automatically.

## ✨ Features

- 📝 Generates README, API docs, and inline comments
- 🔍 Analyzes code structure automatically
- 🎨 Multiple output formats (Markdown, HTML, PDF)
- 🌐 Multi-language support (Python, JavaScript, Go, Rust, Java)
- ⚡ Fast - processes entire projects in seconds
- 🤖 Powered by Claude/GPT-4

## 🚀 Quick Start

```bash
# Install
pip install ai-doc-writer

# Generate docs for your project
ai-doc generate ./src

# Generate README
ai-doc readme

# Add inline comments
ai-doc comments ./src/main.py
```

## 📦 Installation

### PyPI
```bash
pip install ai-doc-writer
```

### From Source
```bash
git clone https://github.com/YOUR_USERNAME/ai-doc-writer.git
cd ai-doc-writer
pip install -e .
```

## 🎮 Usage

### Generate Full Documentation
```bash
# Analyze and document entire project
ai-doc generate ./src --output ./docs

# Specific file
ai-doc generate ./src/api.py
```

### Generate README
```bash
# Auto-generate README from code
ai-doc readme --output README.md

# Include badges and examples
ai-doc readme --badges --examples
```

### Add Inline Comments
```bash
# Add docstrings/comments to code
ai-doc comments ./src --in-place

# Preview without modifying
ai-doc comments ./src --dry-run
```

### API Documentation
```bash
# Generate API reference
ai-doc api ./src --format markdown

# HTML output
ai-doc api ./src --format html --output ./docs/api
```

## ⚙️ Configuration

Create `.aidocrc.json`:

```json
{
  "provider": "anthropic",
  "model": "claude-sonnet-4",
  "language": "en",
  "style": "google",
  "includeExamples": true,
  "includeTypes": true
}
```

## 📝 Output Examples

### Generated README Structure
- Project overview
- Installation instructions
- Usage examples
- API reference
- Contributing guidelines

### API Documentation
- Function signatures
- Parameter descriptions
- Return values
- Usage examples
- Error handling

## 🤝 Contributing

Contributions welcome! See [CONTRIBUTING.md](CONTRIBUTING.md)

## 📄 License

MIT License

---

**Made with ❤️ for developers who value good documentation**
