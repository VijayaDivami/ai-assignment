# AI Training Projects

Two AI-powered applications built with Pydantic AI and Google Gemini models.

---

## 🛒 E-Commerce AI Assistant

Natural language shopping cart with conversational interface.

### Setup

```bash
cd e-commerce
pip install python-fasthtml pydantic-ai python-dotenv logfire
echo "GOOGLE_API_KEY=your_key_here" > .env
python app.py
# Open: http://localhost:5004
```

### Features

- Natural language add/remove items
- Smart color detection
- Real-time cart updates
- E-commerce focused responses
- Auto-retry on API errors

### Usage

```
"add 3 apples"                  → Adds 3 Apples
"purple top with white pant"    → Adds both items
"remove grapes"                 → Removes all grapes
"how many items?"               → Shows cart summary
"what's the weather?"           → "Sorry, I am an e-commerce assistant..."
```

### Files

- `app.py` - FastHTML web app
- `agent.py` - AI agent with retry logic

---

## 🔬 Research Agent

AI research assistant that searches web and saves findings.

### Setup

```bash
cd research_agent
pip install pydantic-ai httpx python-dotenv logfire
echo "GOOGLE_API_KEY=your_key_here" > .env
python main.py
```

### Features

- Web search (Wikipedia + DuckDuckGo)
- Save research to files
- Conversation memory
- Date/time queries

### Usage

```
You: Research quantum computing
You: Who wrote Five Point Someone?
You: Research Python and save it
```

Exit: `exit`, `quit`, `bye`, or `Ctrl+C`

### Files

- `main.py` - Agent & conversation loop
- `tools.py` - web_search, save_research, get_date_time
- `models.py` - Data models
- `logs/` - Saved research files

---

## 🔧 Common Setup

### Get API Key

1. Visit [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Generate API key (starts with "AIza")
3. Add to `.env` file in each project

### .env Format

```env
GOOGLE_API_KEY=AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

---

## 🐛 Troubleshooting

### API Key Error
- Check `.env` file exists
- Verify key starts with "AIza"
- No quotes or spaces

### 503 Model Overloaded
- E-commerce: Auto-retries 3 times
- Research: Wait 1-2 minutes
- Or switch model to `gemini-1.5-flash`

### Port In Use
Change port in `app.py`:
```python
serve(port=5005)
```

---

## 🎯 Tech Stack

- **AI**: Google Gemini 2.5 Flash
- **Framework**: Pydantic AI
- **E-commerce UI**: FastHTML + HTMX
- **Research UI**: Terminal (CLI)
- **Monitoring**: Logfire

---

## 📊 Comparison

| Feature | E-Commerce | Research Agent |
|---------|------------|----------------|
| Interface | Web | CLI |
| Persistence | Session | Files |
| Tools | None | 3 tools |
| Scope | Shopping | Research |

---

## 🚀 Quick Start Both

```bash
# E-commerce
cd e-commerce && python app.py

# Research (new terminal)
cd research_agent && python main.py
```