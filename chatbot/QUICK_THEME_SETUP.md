# 🚀 QUICK THEME SETUP FOR EVENT

## When They Announce the Theme:

### ⚡ **FASTEST METHOD - Single Line Change**

1. Open: `backend/app/theme_filter.py`
2. Go to **line 239**
3. Change: `CURRENT_THEME = "sports"` to your theme

### 📋 Available Themes (Just Copy-Paste):

```python
CURRENT_THEME = "healthcare"           # Healthcare and Medical Information
CURRENT_THEME = "education"            # Education and Learning
CURRENT_THEME = "technology"           # Technology and Programming
CURRENT_THEME = "environment"          # Environment and Sustainability
CURRENT_THEME = "finance"              # Finance and Investment
CURRENT_THEME = "sustainable_living"   # Sustainable Living
CURRENT_THEME = "sports"               # Sports and Athletics (current)
```

### ✅ What Happens Automatically:
- ✅ Chat responses adapt to new theme
- ✅ Image generation checks new theme keywords
- ✅ Web search focuses on new theme
- ✅ Frontend displays new theme name
- ✅ Server auto-reloads (if running)

---

## 🆕 For CUSTOM Theme (If Not Listed Above):

### Step 1: Add Your Theme (before line 239)

```python
"your_theme": ThemeFilter(
    theme="Your Theme Name",
    theme_keywords=[
        "keyword1", "keyword2", "keyword3",
        # Add 10-20 relevant keywords
    ],
    theme_description="I specialize in [your theme description]."
),
```

### Step 2: Set Current Theme

```python
CURRENT_THEME = "your_theme"
```

---

## 📝 EXAMPLE: Setting Theme to "Health & Fitness"

If they announce **"Health & Fitness"** as the theme:

### Option A: Use Existing "healthcare" Theme
```python
CURRENT_THEME = "healthcare"  # Line 239
```

### Option B: Create Custom Theme
```python
# Add this BEFORE line 239 (after line 235)
"health_fitness": ThemeFilter(
    theme="Health & Fitness",
    theme_keywords=[
        "health", "fitness", "exercise", "workout", "gym", "nutrition",
        "diet", "wellness", "training", "muscle", "cardio", "yoga",
        "running", "strength", "weight", "calories", "protein", "vitamins"
    ],
    theme_description="I specialize in health, fitness, exercise, nutrition, and wellness topics."
),

# Then set it
CURRENT_THEME = "health_fitness"  # Line 239
```

---

## ⚙️ After Changing Theme:

### If Server is Running:
- ✅ Server **auto-reloads** in 2-3 seconds
- ✅ Refresh browser to see new theme

### If Server is Not Running:
```bash
cd backend
python -m uvicorn app.main:app --reload
```

Or double-click: `run_server.bat`

---

## 🎯 COMPETITION DAY CHECKLIST:

- [ ] Open `backend/app/theme_filter.py` in VS Code
- [ ] Scroll to line 239 (CURRENT_THEME)
- [ ] When theme announced:
  - [ ] Check if theme exists in list (line 170-235)
  - [ ] If yes: Copy-paste the CURRENT_THEME line
  - [ ] If no: Create custom theme using template above
- [ ] Save file (Ctrl+S)
- [ ] Server auto-reloads
- [ ] Refresh browser
- [ ] Test with a theme-related question
- [ ] ✅ Ready to compete!

---

## 🔥 ULTRA-FAST SUMMARY:

**File:** `backend/app/theme_filter.py`  
**Line:** 239  
**Change:** `CURRENT_THEME = "your_theme"`  
**Time:** 10 seconds  

That's it! 🎉
