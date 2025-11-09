"""
Text-to-Speech Service using Google TTS (gTTS)
"""
import logging
import os
import tempfile
from gtts import gTTS
from typing import Optional

logger = logging.getLogger(__name__)


class TTSService:
    """
    Text-to-Speech service using Google TTS (gTTS)
    """
    
    def __init__(self):
        """
        Initialize TTS service
        """
        logger.info("Initializing TTS service (gTTS)...")
        
        # gTTS doesn't require model loading - it uses Google's API
        # Output directory for audio files
        self.output_dir = tempfile.gettempdir()
        
        # Language mapping for gTTS
        self.lang_map = {
            "en": "en",
            "es": "es",
            "fr": "fr",
            "de": "de",
            "it": "it",
            "pt": "pt",
            "ru": "ru",
            "ja": "ja",
            "ko": "ko",
            "zh": "zh-CN",
            "ar": "ar",
            "hi": "hi",
            "tr": "tr",
            "pl": "pl",
            "nl": "nl",
            "sv": "sv"
        }
        
        logger.info("TTS service initialized successfully")
    
    def synthesize(self, text: str, language: str = "en") -> str:
        """
        Synthesize speech from text using Google TTS
        
        Args:
            text: Text to synthesize
            language: Language code (en, es, fr, etc.)
            
        Returns:
            Path to generated audio file
        """
        try:
            logger.info(f"Synthesizing speech in {language}: {text[:50]}...")
            
            # Map language code to gTTS format
            gtts_lang = self.lang_map.get(language, "en")
            
            # Generate unique filename
            audio_path = os.path.join(
                self.output_dir,
                f"tts_output_{os.getpid()}_{hash(text) % 10000}.mp3"
            )
            
            # Create gTTS object and save
            tts = gTTS(text=text, lang=gtts_lang, slow=False)
            tts.save(audio_path)
            
            logger.info(f"Speech synthesized successfully: {audio_path}")
            
            return audio_path
        except Exception as e:
            logger.error(f"TTS synthesis error: {str(e)}")
            # Return a default message if TTS fails
            try:
                fallback_text = "I apologize, but I'm having trouble generating the audio response."
                audio_path = os.path.join(
                    self.output_dir,
                    f"tts_fallback_{os.getpid()}.mp3"
                )
                tts = gTTS(text=fallback_text, lang="en", slow=False)
                tts.save(audio_path)
                return audio_path
            except:
                raise Exception(f"Failed to synthesize speech: {str(e)}")

