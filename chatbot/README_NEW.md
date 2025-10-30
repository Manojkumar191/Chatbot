# 🤖 Themed Chatbot with LangChain, Groq LLM & Tavily Search

A **competition-ready themed chatbot** with web search, image generation, and file upload capabilities. **Change theme in 10 seconds** when announced at your event!

---

## 🚀 COMPETITION DAY - QUICK THEME CHANGE

### ⚡ Method 1: Double-Click (EASIEST)
```
1. Double-click: CHANGE_THEME.bat
2. Select theme number
3. Done! ✅
```

### ⚡ Method 2: Edit One Line (10 SECONDS)
```
1. Open: backend/app/theme_filter.py
2. Line 239: CURRENT_THEME = "your_theme"
3. Save (Ctrl+S)
4. Done! ✅
```

**📖 Full Guide:** See `QUICK_THEME_SETUP.md`

---

## 🎯 Features

✅ **Theme-Based Filtering** - Only answers questions related to your chosen theme  
✅ **Web Search** - Tavily API integration with LangChain agents  
✅ **Image Generation** - Pollinations AI + Unsplash fallback  
✅ **File Upload** - Supports PDF, DOCX, images, and text files  
✅ **Auto Theme Switching** - All components adapt to theme automatically  
✅ **7 Pre-Built Themes** - Healthcare, Education, Technology, Environment, Finance, Sustainable Living, Sports  
✅ **Custom Theme Support** - Add your own theme in 2 minutes  

---

## 📋 Prerequisites

- **Python 3.9.5+**
- **Groq API Key** - Get free at [console.groq.com](https://console.groq.com)
- **Tavily API Key** - Get free at [tavily.com](https://tavily.com)

---

## 🏃 Quick Start

### 1. Setup Environment

```powershell
# Copy environment file
Copy-Item backend/.env.example backend/.env

# Edit backend/.env and add your API keys:
GROQ_API_KEY=your_groq_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

### 2. Start the Chatbot

```powershell
# Double-click this file:
start.bat

# OR run manually:
cd backend
python -m uvicorn app.main:app --reload
```

### 3. Open Browser

Navigate to: **http://localhost:8000**

---

## 🎨 Available Themes

| Theme ID | Theme Name | Use Case |
|----------|-----------|----------|
| `healthcare` | Healthcare and Medical Information | Medical, health, wellness topics |
| `education` | Education and Learning | School, study, academic help |
| `technology` | Technology and Programming | Software, coding, tech topics |
| `environment` | Environment and Sustainability | Climate, ecology, conservation |
| `finance` | Finance and Investment | Money, banking, investments |
| `sustainable_living` | Sustainable Living | Green living, renewable energy |
| `sports` | Sports and Athletics | Sports, fitness, games |

---

## 🔧 Changing Theme

### Quick Method (Recommended)
```powershell
# Run the theme changer
python change_theme.py

# Or double-click:
CHANGE_THEME.bat
```

### Manual Method
1. Open `backend/app/theme_filter.py`
2. Find line 239: `CURRENT_THEME = "sports"`
3. Change to your theme: `CURRENT_THEME = "healthcare"`
4. Save file
5. Server auto-reloads!

---

## 🆕 Creating Custom Theme

### Option A: Use Theme Changer Script
```powershell
python change_theme.py
# Select option 8 (Custom Theme)
# Follow the prompts
```

### Option B: Manual Creation

Edit `backend/app/theme_filter.py` and add before line 239:

```python
"my_theme": ThemeFilter(
    theme="My Custom Theme",
    theme_keywords=[
        "keyword1", "keyword2", "keyword3",
        # Add 10-20 relevant keywords
    ],
    theme_description="I specialize in my custom theme topics."
),
```

Then set:
```python
CURRENT_THEME = "my_theme"
```

---

## 🧪 Testing

```powershell
cd backend
pytest
```

---

## 📁 Project Structure

```
chatbot/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI application
│   │   ├── config.py            # Settings & API keys
│   │   ├── theme_filter.py      # ⭐ CHANGE THEME HERE (line 239)
│   │   ├── langchain_client.py  # Groq LLM wrapper
│   │   ├── search_service.py    # Tavily web search
│   │   ├── image_generator.py   # Image generation
│   │   ├── file_processor.py    # File upload handler
│   │   └── routers/
│   │       └── chat.py          # Chat endpoints
│   ├── requirements.txt
│   └── .env                     # API keys here
├── frontend/
│   └── index.html               # Chat UI
├── CHANGE_THEME.bat             # ⭐ Quick theme changer
├── change_theme.py              # Theme changer script
├── QUICK_THEME_SETUP.md         # ⭐ Competition day guide
├── start.bat                    # Start server
└── README.md                    # This file
```

---

## 🎮 How to Use

### Chat
- Type your question
- Click **Send** or press Enter
- Chatbot responds (theme-filtered)

### Web Search
- Click **🔍 Search** button (toggle)
- Type your question
- Gets real-time web results via Tavily

### Image Generation
- Click **🎨 Generate Image**
- Enter image description
- Gets image from Pollinations AI

### File Upload
- Click **📎 Upload File**
- Select PDF/DOCX/Image/TXT
- Ask questions about the file

---

## 🔑 API Keys Setup

### Groq API Key
1. Visit [console.groq.com](https://console.groq.com)
2. Sign up (free)
3. Create API key
4. Add to `backend/.env`:
   ```
   GROQ_API_KEY=gsk_your_key_here
   ```

### Tavily API Key
1. Visit [tavily.com](https://tavily.com)
2. Sign up (free)
3. Get API key
4. Add to `backend/.env`:
   ```
   TAVILY_API_KEY=tvly-your_key_here
   ```

---

## 🐛 Troubleshooting

### Server won't start
```powershell
cd backend
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

### Theme not changing
- Make sure you saved `theme_filter.py`
- Server should auto-reload (check terminal)
- Refresh browser (Ctrl+F5)

### Search not working
- Check `TAVILY_API_KEY` in `.env`
- Restart server

### Image generation fails
- Check internet connection
- Try different prompt
- Service may be temporarily down (has fallback)

---

## 📚 Documentation

- **`QUICK_THEME_SETUP.md`** - Competition day theme change guide
- **`REPLICATION_PROMPT.md`** - Complete project replication guide
- **`backend/app/`** - Inline code documentation

---

## 🏆 Competition Tips

1. **Before Event:**
   - Test all features
   - Have API keys ready
   - Bookmark `theme_filter.py` line 239
   
2. **During Event:**
   - When theme announced → Use `CHANGE_THEME.bat`
   - Test with theme question
   - Show off web search & image generation
   
3. **Demo Order:**
   - Basic chat (theme filtering)
   - Web search (real-time info)
   - Image generation (visual)
   - File upload (advanced)

---

## 🚀 Tech Stack

- **Backend:** FastAPI 0.111.0, Python 3.9.5
- **LLM:** Groq Cloud (llama-3.3-70b-versatile)
- **Search:** Tavily API with LangChain agents
- **Image:** Pollinations AI + Unsplash
- **Frontend:** Pure HTML/CSS/JavaScript
- **Theme System:** Dynamic keyword-based filtering

---

## 📄 License

MIT License - Free to use for competitions and projects

---

## 🎯 Quick Reference Card

```
FILES TO KNOW:
- backend/app/theme_filter.py (line 239) → Change theme
- backend/.env → API keys
- CHANGE_THEME.bat → Quick theme switcher

COMMANDS:
- start.bat → Start server
- python change_theme.py → Change theme
- pytest → Run tests

URLS:
- http://localhost:8000 → Chat interface
- http://localhost:8000/docs → API documentation
```

---

**Ready to compete! 🏆 Good luck!**
