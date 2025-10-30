"""FastAPI application entry point."""
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from app.routers import chat
import os
from pathlib import Path

app = FastAPI(title="Groq Chatbot API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(chat.router, prefix="/api", tags=["chat"])

# Serve static frontend files
# Get the absolute path to the frontend directory
backend_dir = Path(__file__).parent.parent  # backend/app -> backend
project_dir = backend_dir.parent  # backend -> project root
frontend_path = project_dir / "frontend"

print(f"Backend directory: {backend_dir}")
print(f"Project directory: {project_dir}")
print(f"Frontend path: {frontend_path}")
print(f"Frontend exists: {frontend_path.exists()}")

if frontend_path.exists():
    app.mount("/static", StaticFiles(directory=str(frontend_path)), name="static")
    
    @app.get("/")
    async def serve_frontend():
        """Serve the main HTML page."""
        index_path = frontend_path / "index.html"
        if index_path.exists():
            return FileResponse(str(index_path))
        return {"message": "Frontend not found", "path": str(index_path)}
else:
    @app.get("/")
    async def serve_frontend():
        """Frontend directory not found."""
        return {"message": "Frontend directory not found", "path": str(frontend_path)}


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}
