"""
Configuration Management for Multilingual AI Customer Support System
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Config:
    """Application configuration"""
    
    # Backend API
    BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")
    BACKEND_HOST = os.getenv("BACKEND_HOST", "0.0.0.0")
    BACKEND_PORT = int(os.getenv("BACKEND_PORT", "8000"))
    
    # Frontend
    FRONTEND_PORT = int(os.getenv("FRONTEND_PORT", "8501"))
    
    # Model Configuration
    WHISPER_MODEL_SIZE = os.getenv("WHISPER_MODEL_SIZE", "base")
    TTS_MODEL = os.getenv("TTS_MODEL", "tts_models/multilingual/multi-dataset/xtts_v2")
    
    # API Keys
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")  # For Gemini RAG generation
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")  # Optional
    HUGGINGFACE_API_KEY = os.getenv("HUGGINGFACE_API_KEY", "")  # Optional
    
    # Logging
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    
    # Knowledge Base
    KB_PATH = os.getenv("KB_PATH", "knowledge_base")
    VECTOR_STORE_PATH = os.getenv("VECTOR_STORE_PATH", "knowledge_base/vector_store")
    
    # Audio Settings
    MAX_AUDIO_LENGTH_SECONDS = int(os.getenv("MAX_AUDIO_LENGTH_SECONDS", "60"))
    AUDIO_SAMPLE_RATE = int(os.getenv("AUDIO_SAMPLE_RATE", "16000"))
    
    @classmethod
    def validate(cls):
        """Validate configuration"""
        issues = []
        
        # Check for required directories
        if not os.path.exists(cls.KB_PATH):
            issues.append(f"Knowledge base directory not found: {cls.KB_PATH}")
        
        return issues


# Create config instance
config = Config()


if __name__ == "__main__":
    # Test configuration
    print("Configuration:")
    print(f"  Backend URL: {config.BACKEND_URL}")
    print(f"  Whisper Model: {config.WHISPER_MODEL_SIZE}")
    print(f"  Knowledge Base: {config.KB_PATH}")
    
    issues = config.validate()
    if issues:
        print("\nConfiguration Issues:")
        for issue in issues:
            print(f"  - {issue}")
    else:
        print("\n✅ Configuration is valid")

