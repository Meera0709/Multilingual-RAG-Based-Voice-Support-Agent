"""
Translation Service using MarianMT and M2M100
"""
import logging
from transformers import MarianMTModel, MarianTokenizer, M2M100ForConditionalGeneration, M2M100Tokenizer
from typing import Dict
import torch

logger = logging.getLogger(__name__)


class TranslationService:
    """
    Translation service supporting multiple language pairs
    """
    
    def __init__(self):
        """
        Initialize translation models
        """
        logger.info("Initializing translation service...")
        self.models = {}
        self.tokenizers = {}
        
        # Use M2M100 for better multilingual support
        self.m2m_model_name = "facebook/m2m100_418M"
        self.m2m_model = None
        self.m2m_tokenizer = None
        
        # Language code mapping
        self.lang_codes = {
            "en": "en",
            "es": "es",
            "fr": "fr",
            "de": "de",
            "it": "it",
            "pt": "pt",
            "ru": "ru",
            "ja": "ja",
            "ko": "ko",
            "zh": "zh",
            "ar": "ar",
            "hi": "hi",
            "tr": "tr",
            "pl": "pl",
            "nl": "nl",
            "sv": "sv"
        }
        
        logger.info("Translation service initialized")
    
    def _load_m2m_model(self):
        """Lazy load M2M100 model"""
        if self.m2m_model is None:
            logger.info(f"Loading M2M100 model: {self.m2m_model_name}")
            self.m2m_tokenizer = M2M100Tokenizer.from_pretrained(self.m2m_model_name)
            self.m2m_model = M2M100ForConditionalGeneration.from_pretrained(self.m2m_model_name)
            logger.info("M2M100 model loaded successfully")
    
    def translate(self, text: str, source_lang: str, target_lang: str) -> Dict:
        """
        Translate text from source to target language
        
        Args:
            text: Text to translate
            source_lang: Source language code
            target_lang: Target language code
            
        Returns:
            Dictionary with translated text and language codes
        """
        try:
            # Skip translation if same language
            if source_lang == target_lang:
                return {
                    "translated_text": text,
                    "source_lang": source_lang,
                    "target_lang": target_lang
                }
            
            logger.info(f"Translating from {source_lang} to {target_lang}")
            
            # Load M2M100 model if not loaded
            self._load_m2m_model()
            
            # Set source language
            self.m2m_tokenizer.src_lang = source_lang
            
            # Encode
            encoded = self.m2m_tokenizer(text, return_tensors="pt", padding=True)
            
            # Generate translation
            generated_tokens = self.m2m_model.generate(
                **encoded,
                forced_bos_token_id=self.m2m_tokenizer.get_lang_id(target_lang),
                max_length=512
            )
            
            # Decode
            translated_text = self.m2m_tokenizer.batch_decode(
                generated_tokens, 
                skip_special_tokens=True
            )[0]
            
            logger.info("Translation complete")
            
            return {
                "translated_text": translated_text,
                "source_lang": source_lang,
                "target_lang": target_lang
            }
        except Exception as e:
            logger.error(f"Translation error: {str(e)}")
            # Return original text on error
            return {
                "translated_text": text,
                "source_lang": source_lang,
                "target_lang": target_lang
            }

