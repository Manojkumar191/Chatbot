"""Chat API router with LangChain integration and image generation."""
from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from app.schemas import ChatRequest, ChatResponse
from app.langchain_client import langchain_groq_client
from app.theme_filter import get_current_theme_filter, THEME_CONFIGS
from app.image_generator import image_generator
from app.file_processor import file_processor
from app.search_service import search_service
from typing import Dict, Any
from pydantic import BaseModel
import logging

logger = logging.getLogger(__name__)
router = APIRouter()


class ImageRequest(BaseModel):
    """Request model for image generation."""
    prompt: str
    theme_related: bool = True


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Handle chat requests using LangChain with Groq and theme filtering.
    
    Args:
        request: ChatRequest containing message history
    
    Returns:
        ChatResponse with the assistant's reply
    """
    try:
        theme_filter = get_current_theme_filter()
        
        # Get the latest user message
        if not request.messages or request.messages[-1].role != "user":
            raise HTTPException(status_code=400, detail="Invalid message format")
        
        latest_message = request.messages[-1].content
        
        # Check if the message is theme-related
        if not theme_filter.is_theme_related(latest_message):
            return ChatResponse(
                response=theme_filter.get_rejection_message(),
                model=langchain_groq_client.get_model_info()["model"]
            )
        
        # Convert Pydantic models to dicts for LangChain client
        messages = [{"role": msg.role, "content": msg.content} for msg in request.messages]
        
        # Get system prompt for theme enforcement
        system_prompt = theme_filter.get_theme_prompt()
        
        # Get response from LangChain Groq client with conversation history
        response_text = langchain_groq_client.chat_completion_with_history(
            messages=messages,
            system_prompt=system_prompt
        )
        
        return ChatResponse(
            response=response_text,
            model=langchain_groq_client.get_model_info()["model"]
        )
        
    except Exception as e:
        logger.error(f"Chat endpoint error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/theme-info")
async def get_theme_info() -> Dict[str, Any]:
    """Get information about the current theme."""
    theme_filter = get_current_theme_filter()
    return {
        "current_theme": theme_filter.theme,
        "description": theme_filter.theme_description,
        "keywords": theme_filter.theme_keywords,
        "available_themes": list(THEME_CONFIGS.keys())
    }


@router.get("/model-info")
async def get_model_info() -> Dict[str, Any]:
    """Get information about the LangChain model configuration."""
    try:
        model_info = langchain_groq_client.get_model_info()
        theme_filter = get_current_theme_filter()
        
        return {
            "model_info": model_info,
            "theme": theme_filter.theme,
            "framework": "LangChain + FastAPI",
            "search_available": search_service.is_available(),
            "capabilities": [
                "Themed conversations",
                "Conversation memory",
                "Smart topic filtering",
                "Groq LLM integration",
                "Image generation",
                "Web search (Tavily)" if search_service.is_available() else "Web search (unavailable)",
                "File upload and analysis"
            ]
        }
    except Exception as e:
        logger.error(f"Model info endpoint error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/search-chat")
async def search_chat(request: ChatRequest) -> ChatResponse:
    """
    Handle chat requests with web search enabled.
    
    Uses Tavily search API to find current information before answering.
    
    Args:
        request: ChatRequest containing message history
    
    Returns:
        ChatResponse with the assistant's reply based on web search
    """
    try:
        theme_filter = get_current_theme_filter()
        
        # Get the latest user message
        if not request.messages or request.messages[-1].role != "user":
            raise HTTPException(status_code=400, detail="Invalid message format")
        
        latest_message = request.messages[-1].content
        
        # Check if the message is theme-related
        if not theme_filter.is_theme_related(latest_message):
            return ChatResponse(
                response=theme_filter.get_rejection_message(),
                model="search-enabled"
            )
        
        # Use search service to answer
        result = await search_service.search_and_answer(latest_message)
        
        if result["success"]:
            return ChatResponse(
                response=result["answer"],
                model="groq-with-tavily-search"
            )
        else:
            # Fallback to regular chat if search fails
            client = langchain_groq_client()
            response = client.generate_response(latest_message)
            return ChatResponse(
                response=response,
                model=client.get_model_info()["model"]
            )
            
    except Exception as e:
        logger.error(f"Search chat error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/generate-image")
async def generate_image(request: ImageRequest) -> Dict[str, Any]:
    """
    Generate an image based on the prompt.
    
    Args:
        request: ImageRequest containing the prompt
        
    Returns:
        Dictionary with image generation result
    """
    try:
        theme_filter = get_current_theme_filter()
        
        # Image generation is always available with free online services
        
        # Generate image
        result = image_generator.generate_image(
            prompt=request.prompt,
            theme_related=request.theme_related
        )
        
        if not result["success"]:
            if "Off-topic" in result.get("error", ""):
                raise HTTPException(status_code=400, detail=result["message"])
            else:
                raise HTTPException(status_code=500, detail=result["message"])
        
        return {
            "success": True,
            "image_url": result["image_url"],
            "prompt": result["prompt"],
            "model": result["model"],
            "theme": theme_filter.theme
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Image generation endpoint error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/sample-image-prompts")
async def get_sample_image_prompts() -> Dict[str, Any]:
    """Get sample image prompts for the current theme."""
    try:
        theme_filter = get_current_theme_filter()
        
        return {
            "theme": theme_filter.theme,
            "sample_prompts": image_generator.get_sample_prompts(),
            "instructions": "Use these prompts to generate sustainable living themed images"
        }
        
    except Exception as e:
        logger.error(f"Sample prompts endpoint error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/test-image")
async def test_image_generation() -> Dict[str, Any]:
    """Test image generation with a simple prompt."""
    try:
        result = image_generator.generate_image("solar panels", theme_related=True)
        return result
    except Exception as e:
        logger.error(f"Test image generation error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/image-usage-stats")
async def get_image_usage_stats() -> Dict[str, Any]:
    """Get usage statistics for image generation."""
    try:
        return image_generator.get_usage_stats()
    except Exception as e:
        logger.error(f"Usage stats error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/test-image")
async def test_image_generation() -> Dict[str, Any]:
    """Test image generation with a simple prompt."""
    try:
        result = await image_generator.generate_image("solar panels", theme_related=True)
        return {
            "test": "Image generation test",
            "result": result,
            "status": "success" if result["success"] else "failed"
        }
    except Exception as e:
        logger.error(f"Image test endpoint error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/upload-file")
async def upload_file(file: UploadFile = File(...)) -> Dict[str, Any]:
    """
    Handle file uploads and provide analysis.
    
    Supports images, documents, and other file types.
    Provides content analysis and sustainable living relevance assessment.
    """
    try:
        # Process the uploaded file
        result = await file_processor.process_uploaded_file(file)
        
        if not result["success"]:
            raise HTTPException(status_code=400, detail=result["error"])
        
        # Generate response based on file content
        if result["category"] == "image":
            sustainable_note = 'This image appears to be related to sustainable living topics!' if result['content'].get('sustainable_living_related') else "This image doesn't appear directly related to sustainable living, but I'd be happy to discuss how it might connect to environmental topics."
            
            response_text = f"""I've analyzed your uploaded image "{result['filename']}". 
            
{result['content']['analysis']}

{sustainable_note}

Would you like me to discuss any sustainable living aspects of this image or generate related sustainable living tips?"""

        elif result["category"] == "document":
            content = result["content"]
            if "text_preview" in content:
                sustainable_note = "This document appears to contain sustainable living content!" if content.get('sustainable_related') else "I can help connect this content to sustainable living topics."
                response_text = f"""I've processed your document "{result['filename']}".
                
{sustainable_note}

Here's a preview of the content:
{content['text_preview'][:500]}...

Would you like me to analyze this content from a sustainable living perspective or answer questions about it?"""
            else:
                response_text = f"""I've received your document "{result['filename']}", but encountered an issue processing the content: {content.get('error', 'Unknown error')}

Please try uploading the file again or use a different format. I support PDF, DOCX, and TXT files."""

        else:
            response_text = f"""I've received your file "{result['filename']}". While I can't analyze this file type directly, I'm here to help with sustainable living questions!

Feel free to ask me about:
- Renewable energy solutions
- Eco-friendly lifestyle tips  
- Environmental conservation
- Sustainable home practices
- Green technology"""

        return {
            "success": True,
            "message": "File processed successfully",
            "file_info": {
                "filename": result["filename"],
                "category": result["category"], 
                "size": result["size"]
            },
            "response": response_text,
            "analysis": result["content"]
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"File upload error: {e}")
        raise HTTPException(status_code=500, detail=f"File upload failed: {str(e)}")


@router.post("/chat-with-file")
async def chat_with_file(
    message: str = Form(...),
    file: UploadFile = File(...)
) -> Dict[str, Any]:
    """
    Chat endpoint that processes both a message and an uploaded file.
    
    Combines file analysis with conversational AI response.
    """
    try:
        # Process the uploaded file
        file_result = await file_processor.process_uploaded_file(file)
        
        if not file_result["success"]:
            raise HTTPException(status_code=400, detail=file_result["error"])
        
        # Check if the message is theme-related
        theme_filter = get_current_theme_filter()
        if not theme_filter.is_theme_related(message):
            return {
                "success": False,
                "message": "I focus specifically on sustainable living topics. Please ask questions related to environmental sustainability, renewable energy, eco-friendly practices, or green technology.",
                "theme": theme_filter.theme_name
            }
        
        # Combine file analysis with user message
        file_context = ""
        if file_result["category"] == "image":
            content = file_result["content"]
            file_context = f"\nFile Analysis: User uploaded an image '{file_result['filename']}'. {content.get('analysis', 'Image uploaded')}"
            
        elif file_result["category"] == "document" and "text_preview" in file_result["content"]:
            file_context = f"\nDocument Content: User uploaded '{file_result['filename']}' containing: {file_result['content']['text_preview'][:300]}..."
        
        # Create enhanced message with file context
        enhanced_message = f"{message}{file_context}\n\nPlease provide a helpful response about sustainable living, incorporating both the user's question and the uploaded file context."
        
        # Get AI response
        client = langchain_groq_client()
        ai_response = client.generate_response(enhanced_message)
        
        return {
            "success": True,
            "message": ai_response,
            "file_info": {
                "filename": file_result["filename"],
                "category": file_result["category"],
                "analysis": file_result["content"]
            }
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Chat with file error: {e}")
        raise HTTPException(status_code=500, detail=f"Chat with file failed: {str(e)}")


@router.get("/file-stats")
async def get_file_stats() -> Dict[str, Any]:
    """Get file processing statistics and capabilities."""
    try:
        return {
            "stats": file_processor.get_file_stats(),
            "status": "File processing service active"
        }
    except Exception as e:
        logger.error(f"File stats error: {e}")
        raise HTTPException(status_code=500, detail=str(e))
