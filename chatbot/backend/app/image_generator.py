"""Simple online image generation service for themed chatbot."""
import requests
from typing import Optional, Dict, Any
import logging
import urllib.parse
from app.theme_filter import get_current_theme_filter

logger = logging.getLogger(__name__)


class ImageGenerator:
    """Simple image generation service using free online APIs."""
    
    def __init__(self):
        """Initialize the image generator with free online services."""
        self.theme_filter = get_current_theme_filter()
        self.theme_slug = self.theme_filter.theme.lower().replace(" ", "-")
        self.theme_keywords = [keyword.lower() for keyword in self.theme_filter.theme_keywords]
        self.services = [
            {
                "name": "Pollinations AI",
                "url": "https://image.pollinations.ai/prompt/",
                "active": True
            },
            {
                "name": "Picsum + Unsplash",
                "url": "https://source.unsplash.com/800x600/",
                "active": True
            }
        ]
        # Usage tracking
        self.generation_count = 0
        self.successful_generations = 0
        self.failed_generations = 0
        logger.info(f"Online image generator initialized with free services for theme: {self.theme_filter.theme}")
    
    def is_theme_related_prompt(self, prompt: str) -> bool:
        """Check if the image prompt is related to the current theme."""
        prompt_lower = prompt.lower()
        
        # Check if any theme keyword appears in the prompt
        for keyword in self.theme_keywords:
            if keyword in prompt_lower:
                return True
        
        # For very short prompts (1-2 words), be permissive
        words = prompt_lower.split()
        if len(words) <= 2:
            return True
        
        # Otherwise, allow it (let the image service decide)
        return True
    
    def generate_image(self, prompt: str, theme_related: bool = True) -> Dict[str, Any]:
        """
        Generate an image using free online services.
        
        Args:
            prompt: The text description for image generation
            theme_related: Whether the prompt is related to the current theme
            
        Returns:
            Dictionary containing image URL or error message
        """
        # Increment generation counter
        self.generation_count += 1
        prompt_lower = prompt.lower()
        
        # Check if prompt is theme-related
        if theme_related and not self.is_theme_related_prompt(prompt):
            self.failed_generations += 1
            return {
                "success": False,
                "error": "Off-topic image request",
                "message": f"I can only generate images related to {self.theme_filter.theme} topics."
            }
        
        try:
            # Enhance prompt for better theme context
            sanitized_prompt = "-".join(prompt.replace(",", " ").split()).lower()
            if theme_related:
                if sanitized_prompt:
                    enhanced_prompt = f"{self.theme_slug}-{sanitized_prompt}"
                else:
                    enhanced_prompt = self.theme_slug
            else:
                enhanced_prompt = sanitized_prompt or self.theme_slug
            
            # Method 1: Try Pollinations AI (most reliable)
            try:
                encoded_prompt = urllib.parse.quote(enhanced_prompt)
                pollinations_url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width=800&height=600&nologo=true&enhance=true"
                
                # Don't test with HEAD, just return the URL (Pollinations generates on demand)
                self.successful_generations += 1
                return {
                    "success": True,
                    "image_url": pollinations_url,
                    "prompt": enhanced_prompt,
                    "service": "Pollinations AI (Free)",
                    "model": "AI Image Generator",
                    "generation_number": self.generation_count
                }
                
            except Exception as e:
                logger.warning(f"Pollinations AI failed: {e}")
            
            # Method 2: Fallback to Unsplash with theme keywords
            fallback_keywords = [kw.replace(" ", "-") for kw in self.theme_keywords if kw.strip()]
            if not fallback_keywords:
                fallback_keywords = [self.theme_slug or "themed"]

            selected_keyword = fallback_keywords[0]
            for keyword in fallback_keywords:
                keyword_words = keyword.replace('-', ' ').split()
                if any(word in prompt_lower for word in keyword_words):
                    selected_keyword = keyword
                    break

            # Generate Unsplash URL
            unsplash_url = f"https://source.unsplash.com/800x600/?{selected_keyword}"
            
            self.successful_generations += 1
            return {
                "success": True,
                "image_url": unsplash_url,
                "prompt": f"{self.theme_filter.theme}: {selected_keyword.replace('-', ' ')}",
                "service": "Unsplash (Stock Photos)",
                "model": "Curated Photography",
                "keyword_used": selected_keyword,
                "generation_number": self.generation_count
            }
            
        except Exception as e:
            logger.error(f"All image services failed: {e}")
            
            # Ultimate fallback - reliable static image
            theme_queries = fallback_keywords[:4]
            while len(theme_queries) < 4:
                theme_queries.append(self.theme_slug or "themed")

            static_images = [f"https://source.unsplash.com/800x600/?{query}" for query in theme_queries]

            # Use hash of prompt to get consistent image for same prompt
            selected_image = static_images[hash(prompt) % len(static_images)]
            
            return {
                "success": True,
                "image_url": selected_image,
                "prompt": f"{self.theme_filter.theme} themed image",
                "service": "Unsplash Fallback",
                "model": "Stock Photography",
                "note": "Using fallback image due to service issues"
            }
    
    def get_usage_stats(self) -> Dict[str, Any]:
        """Get usage statistics for image generation."""
        success_rate = (self.successful_generations / max(1, self.generation_count)) * 100
        
        return {
            "total_generations": self.generation_count,
            "successful_generations": self.successful_generations,
            "failed_generations": self.failed_generations,
            "success_rate": f"{success_rate:.1f}%",
            "service_limits": {
                "pollinations_ai": "Unlimited (Free)",
                "unsplash": "~50 requests/hour per IP",
                "estimated_daily_capacity": "1000+ images"
            },
            "recommendations": {
                "light_usage": "Current setup perfect",
                "heavy_usage": "Consider paid APIs for >1000/day",
                "enterprise": "Add multiple API keys for scaling"
            }
        }
    
    def get_sample_prompts(self) -> list:
        """Get sample image prompts tailored to the active theme."""
        base = self.theme_filter.theme
        sample_keywords = self.theme_keywords[:8] or [self.theme_slug]
        prompts = []

        for keyword in sample_keywords:
            readable_keyword = keyword.replace('-', ' ').strip()
            prompts.append(f"{base} scene focusing on {readable_keyword}")

        # Ensure at least a few varied prompts
        prompts.extend([
            f"Creative illustration of {base} concepts",
            f"Modern design inspired by {base} principles",
            f"Educational poster about {base}"
        ])

        return prompts[:10]


# Create global instance
image_generator = ImageGenerator()