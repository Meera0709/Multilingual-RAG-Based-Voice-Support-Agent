"""
Intent Detection Service using Zero-Shot Classification
"""
import logging
from transformers import pipeline
from typing import Dict

logger = logging.getLogger(__name__)


class IntentService:
    """
    Intent detection using zero-shot classification
    """
    
    def __init__(self):
        """
        Initialize zero-shot classification pipeline
        """
        logger.info("Loading intent detection model...")
        
        # Use zero-shot classification for flexibility
        self.classifier = pipeline(
            "zero-shot-classification",
            model="facebook/bart-large-mnli"
        )
        
        # Define intent categories
        self.intents = [
            "product_inquiry",
            "technical_support",
            "billing_question",
            "complaint",
            "order_status",
            "return_refund",
            "account_help",
            "general_inquiry",
            "feedback"
        ]
        
        logger.info("Intent detection model loaded successfully")
    
    def detect_intent(self, text: str) -> Dict:
        """
        Detect intent from text
        
        Args:
            text: Input text
            
        Returns:
            Dictionary with intent and confidence
        """
        try:
            logger.info(f"Detecting intent for: {text[:50]}...")
            
            result = self.classifier(text, self.intents)
            
            intent = result["labels"][0]
            confidence = result["scores"][0]
            
            logger.info(f"Detected intent: {intent} (confidence: {confidence:.2f})")
            
            return {
                "intent": intent,
                "confidence": float(confidence)
            }
        except Exception as e:
            logger.error(f"Intent detection error: {str(e)}")
            # Return default intent on error
            return {
                "intent": "general_inquiry",
                "confidence": 0.5
            }

