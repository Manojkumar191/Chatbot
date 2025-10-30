"""File upload and processing service for the Sustainable Living chatbot."""
import os
import base64
from typing import Dict, Any, Optional, List
from fastapi import UploadFile, HTTPException
from PIL import Image
import PyPDF2
from docx import Document
import logging
import uuid
from pathlib import Path
import mimetypes

logger = logging.getLogger(__name__)


class FileProcessor:
    """Handle file uploads and processing for the chatbot."""
    
    def __init__(self):
        """Initialize the file processor."""
        # Create uploads directory
        self.upload_dir = Path("uploads")
        self.upload_dir.mkdir(exist_ok=True)
        
        # Allowed file types
        self.allowed_extensions = {
            # Images
            '.jpg', '.jpeg', '.png', '.gif', '.webp', '.bmp',
            # Documents
            '.pdf', '.txt', '.docx', '.doc',
            # Other
            '.json', '.csv'
        }
        
        # File size limits (in bytes)
        self.max_file_size = 10 * 1024 * 1024  # 10MB
        self.max_image_size = 5 * 1024 * 1024   # 5MB
        
        logger.info("File processor initialized")
    
    def validate_file(self, file: UploadFile) -> Dict[str, Any]:
        """
        Validate uploaded file for security and compatibility.
        
        Args:
            file: FastAPI UploadFile object
            
        Returns:
            Validation result with file info
        """
        try:
            # Check file size
            if file.size and file.size > self.max_file_size:
                return {
                    "valid": False,
                    "error": f"File too large. Maximum size is {self.max_file_size // (1024*1024)}MB"
                }
            
            # Check file extension
            file_ext = Path(file.filename).suffix.lower()
            if file_ext not in self.allowed_extensions:
                return {
                    "valid": False,
                    "error": f"File type not supported. Allowed types: {', '.join(self.allowed_extensions)}"
                }
            
            # Get file type category
            file_category = self._get_file_category(file_ext)
            
            return {
                "valid": True,
                "filename": file.filename,
                "extension": file_ext,
                "category": file_category,
                "size": file.size or 0
            }
            
        except Exception as e:
            logger.error(f"File validation error: {e}")
            return {
                "valid": False,
                "error": "File validation failed"
            }
    
    def _get_file_category(self, file_ext: str) -> str:
        """Determine file category based on extension."""
        image_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.webp', '.bmp'}
        document_extensions = {'.pdf', '.txt', '.docx', '.doc'}
        
        if file_ext in image_extensions:
            return "image"
        elif file_ext in document_extensions:
            return "document"
        else:
            return "other"
    
    async def process_uploaded_file(self, file: UploadFile) -> Dict[str, Any]:
        """
        Process uploaded file and extract relevant information.
        
        Args:
            file: FastAPI UploadFile object
            
        Returns:
            Processing result with extracted content
        """
        try:
            # Validate file
            validation = self.validate_file(file)
            if not validation["valid"]:
                return {
                    "success": False,
                    "error": validation["error"]
                }
            
            # Generate unique filename
            unique_id = str(uuid.uuid4())[:8]
            safe_filename = f"{unique_id}_{file.filename}"
            file_path = self.upload_dir / safe_filename
            
            # Save file temporarily
            content = await file.read()
            with open(file_path, "wb") as f:
                f.write(content)
            
            # Process based on file type
            if validation["category"] == "image":
                result = self._process_image(file_path, content)
            elif validation["category"] == "document":
                result = self._process_document(file_path)
            else:
                result = self._process_other_file(file_path)
            
            # Clean up temporary file
            try:
                os.remove(file_path)
            except:
                pass  # Ignore cleanup errors
            
            return {
                "success": True,
                "filename": file.filename,
                "category": validation["category"],
                "size": validation["size"],
                "content": result
            }
            
        except Exception as e:
            logger.error(f"File processing error: {e}")
            return {
                "success": False,
                "error": f"Failed to process file: {str(e)}"
            }
    
    def _process_image(self, file_path: Path, content: bytes) -> Dict[str, Any]:
        """Process uploaded image."""
        try:
            # Open and analyze image
            with Image.open(file_path) as img:
                # Get image info
                width, height = img.size
                format_name = img.format
                mode = img.mode
                
                # Convert to base64 for potential display
                image_b64 = base64.b64encode(content).decode('utf-8')
                
                # Simple image analysis
                analysis = self._analyze_image_content(img)
                
                return {
                    "type": "image",
                    "dimensions": f"{width}x{height}",
                    "format": format_name,
                    "mode": mode,
                    "base64": image_b64[:100] + "..." if len(image_b64) > 100 else image_b64,  # Truncate for logging
                    "analysis": analysis,
                    "sustainable_living_related": self._is_sustainable_image(analysis)
                }
        except Exception as e:
            return {
                "type": "image",
                "error": f"Failed to process image: {str(e)}",
                "analysis": "Could not analyze image content"
            }
    
    def _analyze_image_content(self, img: Image.Image) -> str:
        """Simple image analysis based on basic properties."""
        width, height = img.size
        
        # Basic analysis based on image properties
        if img.mode == 'RGB':
            # Get dominant colors (simplified)
            colors = img.convert('RGB').getcolors(maxcolors=256*256*256)
            if colors:
                dominant_color = max(colors, key=lambda x: x[0])[1]
                r, g, b = dominant_color
                
                # Simple color-based analysis
                if g > r and g > b:
                    color_analysis = "predominantly green (possibly nature/plants)"
                elif b > r and b > g:
                    color_analysis = "predominantly blue (possibly sky/water)"
                elif r > g and r > b:
                    color_analysis = "predominantly red/warm colors"
                else:
                    color_analysis = "mixed colors"
            else:
                color_analysis = "unable to determine dominant colors"
        else:
            color_analysis = f"image in {img.mode} mode"
        
        return f"Image analysis: {width}x{height} pixels, {color_analysis}. This appears to be a {'landscape' if width > height else 'portrait' if height > width else 'square'} format image."
    
    def _is_sustainable_image(self, analysis: str) -> bool:
        """Check if image appears to be related to sustainable living."""
        sustainable_indicators = [
            "green", "nature", "plants", "solar", "wind", "water", "earth",
            "landscape", "environment", "renewable", "clean"
        ]
        
        analysis_lower = analysis.lower()
        return any(indicator in analysis_lower for indicator in sustainable_indicators)
    
    def _process_document(self, file_path: Path) -> Dict[str, Any]:
        """Process uploaded document."""
        try:
            file_ext = file_path.suffix.lower()
            
            if file_ext == '.pdf':
                return self._extract_pdf_text(file_path)
            elif file_ext == '.docx':
                return self._extract_docx_text(file_path)
            elif file_ext == '.txt':
                return self._extract_txt_text(file_path)
            else:
                return {
                    "type": "document",
                    "error": f"Unsupported document type: {file_ext}"
                }
                
        except Exception as e:
            return {
                "type": "document",
                "error": f"Failed to process document: {str(e)}"
            }
    
    def _extract_pdf_text(self, file_path: Path) -> Dict[str, Any]:
        """Extract text from PDF file."""
        try:
            text_content = ""
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                page_count = len(pdf_reader.pages)
                
                # Extract text from first few pages (limit for performance)
                max_pages = min(page_count, 5)
                for page_num in range(max_pages):
                    page = pdf_reader.pages[page_num]
                    text_content += page.extract_text() + "\n"
            
            # Limit text length
            if len(text_content) > 2000:
                text_content = text_content[:2000] + "... [truncated]"
            
            return {
                "type": "pdf",
                "pages": page_count,
                "text_preview": text_content,
                "sustainable_related": self._is_sustainable_text(text_content)
            }
        except Exception as e:
            return {
                "type": "pdf",
                "error": f"Failed to extract PDF text: {str(e)}"
            }
    
    def _extract_docx_text(self, file_path: Path) -> Dict[str, Any]:
        """Extract text from DOCX file."""
        try:
            doc = Document(file_path)
            text_content = ""
            
            for paragraph in doc.paragraphs[:20]:  # Limit paragraphs
                text_content += paragraph.text + "\n"
            
            # Limit text length
            if len(text_content) > 2000:
                text_content = text_content[:2000] + "... [truncated]"
            
            return {
                "type": "docx",
                "paragraphs": len(doc.paragraphs),
                "text_preview": text_content,
                "sustainable_related": self._is_sustainable_text(text_content)
            }
        except Exception as e:
            return {
                "type": "docx",
                "error": f"Failed to extract DOCX text: {str(e)}"
            }
    
    def _extract_txt_text(self, file_path: Path) -> Dict[str, Any]:
        """Extract text from TXT file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                text_content = file.read()
            
            # Limit text length
            if len(text_content) > 2000:
                text_content = text_content[:2000] + "... [truncated]"
            
            return {
                "type": "txt",
                "length": len(text_content),
                "text_preview": text_content,
                "sustainable_related": self._is_sustainable_text(text_content)
            }
        except Exception as e:
            return {
                "type": "txt",
                "error": f"Failed to read text file: {str(e)}"
            }
    
    def _process_other_file(self, file_path: Path) -> Dict[str, Any]:
        """Process other file types."""
        return {
            "type": "other",
            "message": "File uploaded successfully but content analysis not available for this file type"
        }
    
    def _is_sustainable_text(self, text: str) -> bool:
        """Check if text content is related to sustainable living."""
        sustainable_keywords = [
            "sustainable", "sustainability", "renewable", "solar", "wind", "energy",
            "environment", "climate", "green", "eco", "organic", "recycling",
            "conservation", "carbon", "emission", "pollution", "waste", "clean"
        ]
        
        text_lower = text.lower()
        return any(keyword in text_lower for keyword in sustainable_keywords)
    
    def get_file_stats(self) -> Dict[str, Any]:
        """Get file processing statistics."""
        return {
            "upload_directory": str(self.upload_dir),
            "allowed_extensions": list(self.allowed_extensions),
            "max_file_size_mb": self.max_file_size // (1024 * 1024),
            "max_image_size_mb": self.max_image_size // (1024 * 1024)
        }


# Create global instance
file_processor = FileProcessor()