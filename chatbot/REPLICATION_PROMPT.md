# Complete Chatbot Project Replication Prompt

## Project Overview
Create a competition-ready Sustainable Living chatbot with the following complete feature set:
- FastAPI backend with Groq LLM integration
- LangChain integration for advanced AI capabilities
- Tavily web search API for real-time information retrieval
- Theme-based intelligent filtering (Sustainable Living focus)
- Image generation using Pollinations AI and Unsplash APIs
- File upload and analysis (PDF, DOCX, TXT, images)
- Modern responsive frontend with purple gradient theme
- MongoDB integration (optional)
- Docker support

---

## Tech Stack Requirements

### Backend:
- Python 3.9.5
- FastAPI 0.111.0
- Uvicorn with auto-reload
- Groq API (llama-3.3-70b-versatile)
- LangChain 0.3.13 with LangChain-Groq 0.2.1
- Tavily Search API 0.5.0
- Pydantic for validation
- Python-multipart for file uploads
- Pillow for image processing
- PyPDF2 and python-docx for document processing

### Frontend:
- Pure HTML/CSS/JavaScript (no frameworks)
- Modern gradient design (purple theme: #667eea to #764ba2)
- Responsive chat interface
- Multiple action buttons (Send, Search, Upload File, Generate Image)
- File preview with removal option
- Typing indicators

---

## Detailed Implementation Instructions

### 1. Project Structure
```
chatbot/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                    # FastAPI app with CORS and static file serving
│   │   ├── config.py                  # Settings with Pydantic
│   │   ├── schemas.py                 # Request/Response models
│   │   ├── langchain_client.py        # Groq LLM client
│   │   ├── search_service.py          # Tavily search integration
│   │   ├── theme_filter.py            # Sustainable Living theme filtering
│   │   ├── image_generator.py         # Image generation service
│   │   ├── file_processor.py          # File upload and processing
│   │   └── routers/
│   │       ├── __init__.py
│   │       └── chat.py                # Chat endpoints
│   ├── .env                           # Environment variables
│   ├── requirements.txt               # Python dependencies
│   ├── Dockerfile                     # Docker configuration
│   └── run_server.bat                 # Windows startup script
├── frontend/
│   └── index.html                     # Complete chat UI
├── docker-compose.yml                 # Docker Compose config
├── start.bat                          # Main startup script
└── README.md                          # Documentation
```

### 2. Environment Configuration (.env)
```properties
# Groq API Configuration
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama-3.3-70b-versatile
GROQ_API_URL=https://api.groq.com/openai/v1/chat/completions
REQUEST_TIMEOUT_SECONDS=30

# Tavily Search API for web search capabilities
TAVILY_API_KEY=your_tavily_api_key_here

# MongoDB (Optional)
MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/chatbot
```

### 3. Backend Implementation Details

#### A. Main FastAPI App (main.py)
Features required:
- CORS middleware with allow_origins=["*"]
- Static file mounting to serve frontend from ../frontend
- Health check endpoint at /health
- Include chat router with prefix /api
- Auto-detect frontend path (works from backend directory)
- Log backend, project, and frontend paths on startup

#### B. Configuration (config.py)
Create Settings class with:
- groq_api_key, groq_model, groq_api_url, request_timeout_seconds
- tavily_api_key (Optional)
- mongo_uri (Optional)
- admin_key (Optional)
- Use pydantic-settings with BaseSettings
- Set extra="ignore" to handle extra fields
- Load from .env file with case_sensitive=False

#### C. Schemas (schemas.py)
Define:
- Message model (role: str, content: str)
- ChatRequest model (messages: List[Message], stream: Optional[bool])
- ChatResponse model (response: str)

#### D. LangChain Client (langchain_client.py)
Implement:
- Simple Groq client wrapper
- chat_completion_with_history() method accepting messages list
- generate_response() for single message queries
- get_model_info() returning model metadata
- Conversation history management
- System prompt support for theme enforcement

#### E. Search Service (search_service.py)
Features:
- Initialize TavilySearchResults with max_results=5, search_depth="advanced"
- Create ChatGroq LLM with temperature=0.7
- Build LangChain agent with tool calling
- System prompt focused on Sustainable Living topics
- search_and_answer() method for web-search-enabled responses
- simple_search() for raw search results
- Handle cases when Tavily API key is not provided
- Set TAVILY_API_KEY environment variable for the tool

#### F. Theme Filter (theme_filter.py)
Implement flexible sustainable living detection:
- Core keywords: sustainable, sustainability, renewable, solar, wind, energy, environment, climate, green, eco, organic, recycling, conservation, carbon, emission, pollution, waste, clean
- Concept-based detection for: renewable energy, sustainable lifestyle, environmental conservation, climate action, eco-friendly, green technology, waste management, sustainable agriculture
- Flexible matching (not too strict)
- Borderline topics accepted (water conservation, gardening, health/nutrition in eco context)
- Rejection message for off-topic queries
- get_theme_info() returning theme metadata

#### G. Image Generator (image_generator.py)
Multi-service fallback:
1. Primary: Pollinations AI (https://image.pollinations.ai/prompt/{encoded_prompt})
2. Fallback: Unsplash (https://source.unsplash.com/800x600/?{keywords})
- detect_sustainable_living_keywords() to enhance prompts
- generate_image() with theme_related parameter
- Usage tracking (call_count, success_count, failure_count)
- get_usage_stats() endpoint

#### H. File Processor (file_processor.py)
Support:
- Images: JPG, PNG, GIF, WEBP, BMP (analyze with Pillow)
- Documents: PDF (PyPDF2), DOCX (python-docx), TXT
- Max file size: 10MB general, 5MB images
- File validation and security checks
- Content extraction and analysis
- Sustainable living relevance detection
- process_uploaded_file() returning analysis
- Image analysis: dimensions, color analysis, format
- Document analysis: text extraction, page count
- get_file_stats() for service info

#### I. Chat Router (routers/chat.py)
Endpoints:
1. POST /api/chat - Regular chat with theme filtering
2. POST /api/search-chat - Web-search-enabled chat
3. POST /api/generate-image - Image generation
4. POST /api/upload-file - File upload and analysis
5. POST /api/chat-with-file - Combined file + chat
6. GET /api/theme-info - Theme configuration info
7. GET /api/model-info - Model and capabilities info
8. GET /api/file-stats - File processing stats
9. GET /api/usage - Image generation stats

Each endpoint should:
- Validate theme relevance
- Return appropriate rejection messages
- Handle errors gracefully
- Log important events

### 4. Frontend Implementation (index.html)

#### A. CSS Styling Requirements:
- Purple gradient background: linear-gradient(135deg, #667eea 0%, #764ba2 100%)
- White chat container with 90vh height, 90% width, max-width 800px
- Rounded corners (20px) with shadow
- Message bubbles: user (right, purple gradient), assistant (left, light gray)
- Typing indicator with 3 bouncing dots
- Scrollable message area with custom scrollbar

#### B. UI Components:
1. **Header**: Purple gradient with "Groq Chatbot" title
2. **Theme Info Section**: Display theme name and description
3. **Welcome Message**: Intro with capabilities list
4. **Message Area**: Scrollable chat messages with typing indicator
5. **Input Container**:
   - Text input field (flex: 1)
   - 🔍 Search button (orange gradient, toggleable)
   - 📎 Upload File button (purple/pink gradient)
   - Send button (purple gradient)
   - 🎨 Generate Image button (green gradient)
6. **File Preview**: Shows selected file with remove button

#### C. JavaScript Features:
Variables:
- conversationHistory = [] (for maintaining context)
- selectedFile = null (for file uploads)
- searchEnabled = false (for search toggle)

Functions needed:
1. **addMessage(content, role, isSpecial, imageUrl, imageCaption)**
   - Add message bubble to chat
   - Handle text, images, and special formatting
   - Auto-scroll to bottom

2. **sendMessageWithFile()**
   - Handle regular chat, search-enabled chat, and file uploads
   - Use /api/chat for regular, /api/search-chat for search mode
   - Use /api/chat-with-file for file uploads with message
   - Show typing indicator during processing
   - Update conversation history
   - Handle errors gracefully

3. **toggleSearch()**
   - Toggle searchEnabled flag
   - Update button appearance (add/remove 'active' class)
   - Change placeholder text
   - Show mode change message

4. **generateImage()**
   - Prompt user for image description
   - Call /api/generate-image
   - Display generated image in chat
   - Handle fallback images

5. **handleFileSelect()**
   - Trigger hidden file input
   
6. **showFilePreview(file)**
   - Display file name and size
   - Update selectedFile variable
   - Change input placeholder

7. **removeSelectedFile()**
   - Clear file selection
   - Hide preview
   - Reset placeholder

8. **uploadFile(file, message)**
   - Create FormData with file and optional message
   - POST to appropriate endpoint
   - Return response

9. **loadThemeInfo()**
   - Fetch /api/theme-info on page load
   - Update theme section
   - Show welcome message

10. **showTypingIndicator() / hideTypingIndicator()**
    - Show/hide animated typing dots

Event listeners:
- Click on Send button → sendMessageWithFile()
- Click on Search button → toggleSearch()
- Click on File button → handleFileSelect()
- Click on Image button → generateImage()
- Click on Remove File → removeSelectedFile()
- Enter key in input → sendMessageWithFile()
- File input change → showFilePreview()
- Page load → loadThemeInfo()

### 5. Startup Scripts

#### run_server.bat (backend only):
```batch
@echo off
cd /d "D:\projects\chatbot\backend"
echo Starting server from: %cd%
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
pause
```

#### start.bat (full project):
```batch
@echo off
echo Checking for Python 3.9.5...
python --version | findstr "3.9.5" >nul
if %ERRORLEVEL% neq 0 (
    echo Python 3.9.5 not found!
    pause
    exit /b
)
echo Python 3.9.5 found. Starting backend...
cd backend
start cmd /k "python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"
timeout /t 3 /nobreak >nul
echo Starting frontend...
start http://localhost:8000
echo Chatbot started! Backend running on port 8000, frontend opened in browser.
pause
```

### 6. Key Features Behavior

#### Theme Filtering (Sustainable Living):
**Accept:**
- Renewable energy questions
- Climate change topics
- Eco-friendly product inquiries
- Sustainable lifestyle advice
- Green technology
- Environmental conservation
- Waste reduction and recycling
- Sustainable agriculture and food
- Carbon footprint reduction
- Water conservation
- Green building
- Circular economy

**Flexible on:**
- Gardening (accept if eco-context)
- Health/nutrition (accept if sustainability angle)
- Transportation (accept if eco-friendly focus)
- Technology (accept if green/sustainable)

**Reject:**
- Pure entertainment (movies, sports, music)
- Politics (unless environmental policy)
- Shopping (unless eco-friendly products)
- General travel (unless sustainable tourism)
- Cooking (unless sustainable food systems)

#### Search Mode Behavior:
- Toggle with 🔍 button (orange → red when active)
- Searches web for current information
- Uses LangChain agent with Tavily tool
- Shows "Search ON" when enabled
- Returns to regular chat when disabled

#### File Upload Behavior:
- Click 📎 to select file
- Shows preview with file name and size
- Can send file alone or with message
- Analyzes image properties (dimensions, colors)
- Extracts text from documents
- Detects sustainable living relevance
- Returns AI response about uploaded content

#### Image Generation:
- Click 🎨 button
- Prompts for description
- Enhances prompt with sustainable keywords if theme-related
- Tries Pollinations AI first
- Falls back to Unsplash if needed
- Displays image in chat with caption
- Tracks usage statistics

### 7. Error Handling

All endpoints must handle:
- Invalid API keys → Clear error messages
- Theme filtering failures → Allow request through
- Search unavailable → Fallback to regular chat
- Image generation failures → Try fallback service
- File processing errors → Return helpful error message
- Network timeouts → Retry or inform user
- Malformed requests → 400 Bad Request with details

### 8. Competition Requirements Met

✅ **Themed Chatbot**: Sustainable Living focus with intelligent filtering  
✅ **Rejects Off-Topic**: Politely redirects to theme-related questions  
✅ **Multi-Modal**: Text chat, web search, image generation, file upload  
✅ **Professional UI**: Modern, clean, responsive design  
✅ **Current Information**: Web search via Tavily API  
✅ **Document Processing**: Analyze PDFs, Word docs, text files  
✅ **Image Analysis**: Process and understand uploaded images  
✅ **Scalable**: Docker support, MongoDB ready  
✅ **Well-Documented**: README with setup instructions  
✅ **Error Resilient**: Graceful degradation for missing services

### 9. Testing Checklist

Before submission, verify:
1. ✅ Regular chat works (ask about solar panels)
2. ✅ Theme filtering works (try asking about movies → should reject)
3. ✅ Search mode works (click 🔍, ask about 2025 climate news)
4. ✅ Image generation works (generate sustainable living image)
5. ✅ File upload works (upload PDF/image, get analysis)
6. ✅ Chat with file works (upload + ask question)
7. ✅ Conversation history maintained across messages
8. ✅ All buttons work and show proper visual feedback
9. ✅ Error messages are user-friendly
10. ✅ Mobile responsive (test on small screen)

### 10. API Keys Needed

To replicate exactly:
1. **Groq API**: https://console.groq.com (free tier available)
2. **Tavily Search**: https://tavily.com (get API key for web search)
3. **MongoDB Atlas** (optional): https://www.mongodb.com/cloud/atlas

---

## Quick Start Command Sequence

```bash
# 1. Create project structure
mkdir -p chatbot/backend/app/routers chatbot/frontend

# 2. Install dependencies
cd chatbot/backend
pip install -r requirements.txt

# 3. Configure environment
cp .env.example .env
# Edit .env with your API keys

# 4. Start server
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 5. Open browser
# Navigate to http://localhost:8000
```

---

## Competition Presentation Points

1. **Theme Focus**: "Our chatbot specializes in Sustainable Living, using intelligent filtering to ensure all responses align with environmental and sustainability topics."

2. **Web Search Integration**: "Real-time information retrieval via Tavily API, allowing the chatbot to provide current data on climate news, renewable energy innovations, and eco-friendly products."

3. **Multi-Modal Capabilities**: "Beyond text chat, users can generate sustainable living images, upload and analyze documents, and get AI-powered insights on environmental topics."

4. **Advanced AI**: "Powered by Groq's llama-3.3-70b-versatile model with LangChain agents for sophisticated reasoning and tool usage."

5. **User Experience**: "Modern, intuitive interface with clear visual feedback, file preview, and seamless mode switching between chat, search, and file analysis."

---

## Final Notes

- The theme filter is intentionally flexible to avoid being too restrictive while maintaining focus
- Search mode uses advanced prompting to keep responses aligned with sustainable living
- File processing includes sustainability relevance detection
- All services degrade gracefully if API keys are missing
- Frontend is pure HTML/CSS/JS for maximum compatibility and simplicity
- Backend uses async/await for better performance
- CORS enabled for development flexibility
- Auto-reload enabled for rapid development

**This is a competition-ready, production-quality sustainable living chatbot with comprehensive features and professional implementation.**
