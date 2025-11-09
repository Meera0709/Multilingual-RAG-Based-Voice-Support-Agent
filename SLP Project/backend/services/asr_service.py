"""
Automatic Speech Recognition Service using OpenAI Whisper
"""
import whisper
import logging
import os
from typing import Dict

logger = logging.getLogger(__name__)

# Ensure FFmpeg is in PATH
def setup_ffmpeg_path():
    """Add FFmpeg to PATH if not already there"""
    ffmpeg_paths = [
        r"C:\ffmpeg\bin",
        r"C:\ffmpeg\ffmpeg-8.0-essentials_build\bin",
    ]
    
    current_path = os.environ.get('PATH', '')
    
    for ffmpeg_path in ffmpeg_paths:
        if os.path.exists(os.path.join(ffmpeg_path, 'ffmpeg.exe')):
            if ffmpeg_path not in current_path:
                os.environ['PATH'] = f"{ffmpeg_path};{current_path}"
                logger.info(f"Added FFmpeg to PATH: {ffmpeg_path}")
            return True
    
    return False

# Setup FFmpeg path when module loads
setup_ffmpeg_path()


class ASRService:
    """
    ASR Service using OpenAI Whisper for multilingual speech-to-text
    """
    
    def __init__(self, model_size: str = "base"):
        """
        Initialize Whisper model
        Args:
            model_size: Model size (tiny, base, small, medium, large)
        """
        logger.info(f"Loading Whisper model: {model_size}")
        self.model = whisper.load_model(model_size)
        logger.info("Whisper model loaded successfully")
        
        # Language code mapping
        self.lang_names = {
            "en": "English",
            "es": "Spanish",
            "fr": "French",
            "de": "German",
            "it": "Italian",
            "pt": "Portuguese",
            "ru": "Russian",
            "ja": "Japanese",
            "ko": "Korean",
            "zh": "Chinese",
            "ar": "Arabic",
            "hi": "Hindi",
            "ta": "Tamil",
            "te": "Telugu",
            "ml": "Malayalam",
            "kn": "Kannada",
            "mr": "Marathi",
            "bn": "Bengali",
            "tr": "Turkish",
            "pl": "Polish",
            "nl": "Dutch",
            "sv": "Swedish"
        }
    
    def transcribe(self, audio_path: str) -> Dict:
        """
        Transcribe audio file and detect language
        
        Args:
            audio_path: Path to audio file
            
        Returns:
            Dictionary with text, language, and language_code
        """
        try:
            logger.info(f"Transcribing audio: {audio_path}")
            
            # Check if file exists
            if not os.path.exists(audio_path):
                raise Exception(f"Audio file not found: {audio_path}")
            
            # Check file size
            file_size = os.path.getsize(audio_path)
            logger.info(f"Audio file size: {file_size} bytes")
            
            if file_size == 0:
                raise Exception("Audio file is empty")
            
            # Ensure FFmpeg is accessible
            setup_ffmpeg_path()
            
            # Transcribe with language detection
            # First pass: detect language
            result = self.model.transcribe(audio_path, fp16=False, language=None)
            
            text = result["text"].strip()
            lang_code = result.get("language", "en")
            lang_name = self.lang_names.get(lang_code, lang_code.capitalize())
            
            # If non-English detected and low confidence, retry with language hint
            # This improves accuracy for Hindi, Tamil, and other Indic languages
            if lang_code != "en" and lang_code in ["hi", "ta", "te", "ml", "kn", "mr", "bn"]:
                logger.info(f"Re-transcribing with language hint: {lang_code}")
                result_refined = self.model.transcribe(
                    audio_path, 
                    fp16=False, 
                    language=lang_code,
                    task="transcribe"
                )
                text = result_refined["text"].strip()
                logger.info("Used language-specific transcription for better accuracy")
            
            logger.info(f"Transcription complete. Language: {lang_name}")
            
            return {
                "text": text,
                "language": lang_name,
                "language_code": lang_code
            }
        except Exception as e:
            logger.error(f"Transcription error: {str(e)}")
            import traceback
            logger.error(f"Traceback: {traceback.format_exc()}")
            raise Exception(f"Failed to transcribe audio: {str(e)}")

