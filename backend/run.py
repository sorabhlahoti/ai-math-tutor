"""
Development server runner.

Why this file exists:
- Simplifies running the server (just `python run.py`)
- Handles Python path issues automatically
- Configures uvicorn with sensible defaults for development

Usage:
    python run.py
"""
import sys
from pathlib import Path

# Add the backend directory to Python path
# This ensures 'import app' works correctly
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

if __name__ == "__main__":
    import uvicorn
    
    print("=" * 60)
    print("🚀 Starting AI Math Tutor API Server")
    print("=" * 60)
    print(f"📍 Server will run at: http://localhost:8000")
    print(f"📚 API docs available at: http://localhost:8000/docs")
    print(f"🔄 Hot reload: ENABLED")
    print("=" * 60)
    print()
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",  # Bind to all interfaces
        port=8000,
        reload=True,  # Auto-reload on code changes
        log_level="info"
    )