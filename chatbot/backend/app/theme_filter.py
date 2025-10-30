"""Theme-based content filtering for the chatbot."""
from typing import List, Dict
import re


class ThemeFilter:
    """Filter that ensures chatbot only responds to theme-related questions."""
    
    def __init__(self, theme: str, theme_keywords: List[str], theme_description: str):
        self.theme = theme
        self.theme_keywords = [keyword.lower() for keyword in theme_keywords]
        self.theme_description = theme_description
        
        # Common off-topic patterns to detect
        self.off_topic_patterns = [
            r'\b(weather|climate|temperature|rain|sunny|cloudy)\b',
            r'\b(politics|government|election|vote|politician)\b',
            r'\b(sports|football|basketball|soccer|cricket|tennis)\b',
            r'\b(cooking|recipe|food|restaurant|meal)\b',
            r'\b(movie|film|cinema|actor|actress|hollywood)\b',
            r'\b(music|song|singer|band|album|concert)\b',
            r'\b(travel|vacation|hotel|flight|tourism)\b',
            r'\b(shopping|buy|purchase|store|mall|price)\b'
        ]
    
    def is_theme_related(self, user_message: str) -> bool:
        """
        Check if the user message is related to the theme with flexible matching.
        
        Args:
            user_message: The user's input message
            
        Returns:
            True if message is theme-related, False otherwise
        """
        message_lower = user_message.lower()
        
        # For Sustainable Living theme, use more flexible matching
        if self.theme == "Sustainable Living":
            return self._is_sustainable_living_related(message_lower)
        
        # For other themes, use original logic
        # Check for theme keywords
        for keyword in self.theme_keywords:
            if keyword in message_lower:
                return True
        
        # Check for off-topic patterns (if found, it's likely off-topic)
        for pattern in self.off_topic_patterns:
            if re.search(pattern, message_lower, re.IGNORECASE):
                return False
        
        # If no theme keywords found and no off-topic patterns, 
        # we'll let the AI decide but with strong instructions
        return True  # Let AI handle with strong theme instructions
    
    def _is_sustainable_living_related(self, message_lower: str) -> bool:
        """
        Advanced sustainable living topic detection with flexible matching.
        
        Args:
            message_lower: Lowercase user message
            
        Returns:
            True if related to sustainable living
        """
        # Core sustainable living concepts (broader matching)
        sustainable_concepts = {
            # Energy related
            "energy": ["energy", "power", "electricity", "fuel", "battery", "grid"],
            "renewable": ["solar", "wind", "hydro", "geothermal", "renewable", "clean", "green energy"],
            "efficiency": ["efficient", "save", "conservation", "reduce consumption", "smart home"],
            
            # Environmental
            "environment": ["environment", "climate", "carbon", "emission", "pollution", "air quality"],
            "nature": ["nature", "forest", "wildlife", "biodiversity", "ecosystem", "natural"],
            "water": ["water", "rain", "irrigation", "conservation", "purification", "watershed"],
            
            # Lifestyle & Practices  
            "waste": ["waste", "recycling", "compost", "trash", "garbage", "landfill", "reuse"],
            "food": ["organic", "local food", "farming", "agriculture", "permaculture", "garden"],
            "transport": ["transport", "bike", "walk", "public transport", "electric", "hybrid"],
            "building": ["building", "construction", "insulation", "green building", "eco home"],
            
            # Products & Materials
            "materials": ["plastic", "paper", "glass", "metal", "biodegradable", "sustainable materials"],
            "products": ["eco-friendly", "natural", "non-toxic", "sustainable products", "green products"],
            
            # Broader concepts
            "lifestyle": ["lifestyle", "living", "habits", "choices", "practices", "behavior"],
            "future": ["future", "generations", "planet", "earth", "world", "sustainability"]
        }
        
        # Check if message contains any sustainable living concepts
        for category, keywords in sustainable_concepts.items():
            for keyword in keywords:
                if keyword in message_lower:
                    return True
        
        # Check for question patterns that might be sustainable living related
        question_patterns = [
            r'\b(how to|ways to|tips for).*(save|reduce|conserve|sustainable|eco|green|environment)',
            r'\b(what is|tell me about).*(renewable|solar|wind|composting|recycling|organic)',
            r'\b(best|better|alternative).*(energy|transport|food|materials|products)',
            r'\b(reduce|minimize|lower).*(impact|footprint|waste|consumption|emissions)',
            r'\b(sustainable|eco-friendly|green|environmental).*(way|method|approach|solution)'
        ]
        
        for pattern in question_patterns:
            if re.search(pattern, message_lower):
                return True
        
        # Check for clearly off-topic patterns
        off_topic_strict = [
            r'\b(movie|film|cinema|entertainment|celebrity|actor|actress)\b',
            r'\b(sports|football|basketball|soccer|tennis|game|match|score)\b',
            r'\b(music|song|singer|band|concert|album|lyrics)\b',
            r'\b(politics|election|vote|government|politician|president)\b',
            r'\b(shopping|buy|purchase|sale|discount|price|store|mall)\b',
            r'\b(personal|relationship|dating|love|marriage|family drama)\b',
            r'\b(math|calculation|homework|assignment|exam|test|grade)\b'
        ]
        
        for pattern in off_topic_strict:
            if re.search(pattern, message_lower):
                return False
        
        # If we can't clearly categorize, allow it (let AI handle with context)
        # This makes the system more permissive for borderline cases
        return True
    
    def get_theme_prompt(self) -> str:
        """Get the system prompt that enforces theme restrictions."""
        if self.theme == "Sustainable Living":
            return """You are an expert chatbot that answers only questions related to Sustainable Living. If a user asks about anything outside this topic, politely respond with: 'I'm sorry, I can only answer questions related to Sustainable Living.' Always keep your answers short, factual, and relevant to the theme."""
        
        return f"""You are a specialized chatbot for the theme: {self.theme}.

{self.theme_description}

STRICT RULES:
1. ONLY answer questions related to {self.theme}
2. If a question is NOT related to {self.theme}, politely decline and redirect
3. Use keywords: {', '.join(self.theme_keywords)}
4. Stay focused on {self.theme} topics only

If someone asks about anything outside {self.theme}, respond with:
"I'm sorry, I can only help with questions related to {self.theme}. Please ask me something about {self.theme} instead!"

Always be helpful and informative about {self.theme} topics."""

    def get_rejection_message(self) -> str:
        """Get the message to show when rejecting off-topic questions."""
        if self.theme == "Sustainable Living":
            return "I'm sorry, I can only answer questions related to Sustainable Living."
        return f"I'm sorry, I can only help with questions related to {self.theme}. Please ask me something about {self.theme} instead!"


# Example theme configurations - you can modify these or create new ones
THEME_CONFIGS = {
    "healthcare": ThemeFilter(
        theme="Healthcare and Medical Information",
        theme_keywords=[
            "health", "medical", "doctor", "hospital", "medicine", "treatment", 
            "disease", "symptom", "diagnosis", "medication", "therapy", "wellness",
            "fitness", "nutrition", "diet", "exercise", "mental health", "pharmacy"
        ],
        theme_description="I specialize in providing information about healthcare, medical topics, wellness, and health-related questions."
    ),
    
    "education": ThemeFilter(
        theme="Education and Learning",
        theme_keywords=[
            "education", "learning", "school", "university", "student", "teacher",
            "study", "exam", "course", "curriculum", "homework", "assignment",
            "degree", "college", "academic", "knowledge", "skill", "training"
        ],
        theme_description="I specialize in educational topics, learning resources, study help, and academic guidance."
    ),
    
    "technology": ThemeFilter(
        theme="Technology and Programming",
        theme_keywords=[
            "technology", "programming", "software", "computer", "coding", "development",
            "AI", "machine learning", "data science", "web", "mobile", "app",
            "algorithm", "database", "cybersecurity", "cloud", "automation"
        ],
        theme_description="I specialize in technology, programming, software development, and tech-related topics."
    ),
    
    "environment": ThemeFilter(
        theme="Environment and Sustainability",
        theme_keywords=[
            "environment", "climate change", "sustainability", "renewable energy",
            "pollution", "conservation", "ecology", "green", "carbon", "recycling",
            "biodiversity", "ecosystem", "environmental protection", "clean energy"
        ],
        theme_description="I specialize in environmental issues, sustainability, climate change, and eco-friendly practices."
    ),
    
    "finance": ThemeFilter(
        theme="Finance and Investment",
        theme_keywords=[
            "finance", "money", "investment", "banking", "loan", "credit", "debt",
            "budget", "savings", "stock", "market", "trading", "cryptocurrency",
            "insurance", "tax", "financial planning", "economics", "business"
        ],
        theme_description="I specialize in financial advice, investment guidance, and money management topics."
    ),
    
    "sustainable_living": ThemeFilter(
        theme="Sustainable Living",
        theme_keywords=[
            "sustainable living", "sustainability", "renewable energy", "solar power", 
            "wind energy", "eco-friendly", "green living", "environmental", "recycling",
            "waste reduction", "composting", "organic", "carbon footprint", "clean energy",
            "energy efficiency", "sustainable agriculture", "permaculture", "zero waste",
            "green technology", "biodegradable", "sustainable transport", "electric vehicles",
            "sustainable fashion", "eco-conscious", "environmental impact", "green building",
            "sustainable food", "local produce", "water conservation", "energy saving","Sustainability", "Renewable energy", "Green lifestyle", "Eco-friendly", "Climate change", "Carbon footprint", "Recycling", "Composting", "Solar power", "Wind energy", "Hydropower", "Organic farming", "Local produce", "Zero waste", "Minimalism", "Energy efficiency", "Water conservation", "Biodiversity", "Sustainable transport", "Electric vehicles", "Public transport", "Green building", "Sustainable architecture", "Eco-conscious", "Reforestation", "Afforestation", "Deforestation control", "Green economy", "Sustainable development", "Responsible consumption", "Circular economy", "Upcycling", "Waste management", "Pollution control", "Air quality", "Environmental awareness", "Sustainable agriculture", "Food security", "Ethical fashion", "Sustainable tourism", "Carbon neutrality", "Renewable resources", "Environmental education", "Green technology", "Smart cities", "Natural resources", "Urban farming", "Hydroponics", "Rainwater harvesting", "Greywater recycling", "Plastic-free living", "Biodegradable materials", "Sustainable packaging", "Eco-innovation", "Wildlife protection", "Forest preservation", "Ocean conservation", "Sustainable fisheries", "Clean energy", "Green jobs", "Environmental policy", "Sustainable design", "Eco-architecture", "Sustainable transport systems", "Energy conservation", "Eco-communities", "Fair trade", "Ethical sourcing", "Green supply chain", "Carbon offset", "Tree planting", "Climate action", "Global warming", "Habitat restoration", "Sustainable homes", "Smart grids", "Electric mobility", "Low-carbon economy", "Eco-balance", "Sustainable lifestyle", "Water pollution", "Soil conservation", "Environmental protection", "Renewable materials", "Clean technologies", "Responsible tourism", "Eco-labeling", "Green infrastructure", "Waste segregation", "Green finance", "Natural energy", "Sustainable innovation", "Conscious living", "Green consumerism", "Carbon reduction", "Sustainable food systems", "Eco-education", "Resource efficiency", "Planet-friendly habits", "Sustainable future",
            "rain water"
        ],
        theme_description="I am an expert chatbot that answers only questions related to Sustainable Living. I provide information about renewable energy, eco-friendly practices, waste reduction, sustainable agriculture, green technology, and environmentally conscious lifestyle choices."
    ),
    
    # EXAMPLE: Add your custom theme here
    "sports": ThemeFilter(
        theme="Sports and Athletics",
        theme_keywords=[
            "sports", "football", "basketball", "cricket", "tennis", "athlete",
            "game", "match", "tournament", "championship", "fitness", "training"
        ],
        theme_description="I specialize in sports, athletics, games, and fitness topics."
    ),

    "college": ThemeFilter(
        theme="college",
        theme_keywords=['students', 'book', 'admission', 'library', 'lab'],
        theme_description="here is description about college"
    ),


    "8": ThemeFilter(
        theme="hotel",
        theme_keywords=['food', 'plate', 'money', 'billing', 'chef', 'cook', 'sidedish'],
        theme_description="i am chatbot assistant you can ask any question about the hotel"
    ),

}

# Set your theme here - change this to match your competition theme
CURRENT_THEME = "8"  # Changed to hotel
# Old: CURRENT_THEME = "college"  # Active theme

def get_current_theme_filter() -> ThemeFilter:
    """Get the currently active theme filter."""
    return THEME_CONFIGS.get(CURRENT_THEME, THEME_CONFIGS["finance"])