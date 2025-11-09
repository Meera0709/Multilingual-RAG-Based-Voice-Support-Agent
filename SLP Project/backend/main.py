"""
FastAPI Backend for Multilingual AI Customer Support System
Handles ASR, Intent Detection, Translation, RAG, and TTS
"""
import os
import logging
from dotenv import load_dotenv
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import tempfile
from typing import Optional

# Load environment variables from .env file (CRITICAL for Gemini API key)
load_dotenv()

from services.asr_service import ASRService
from services.intent_service import IntentService
from services.translation_service import TranslationService
from services.rag_service import RAGService
from services.tts_service import TTSService

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Multilingual AI Customer Support API",
    description="Real-time voice-based customer support with RAG",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services (lazy loading to avoid startup delays)
asr_service = None
intent_service = None
translation_service = None
rag_service = None
tts_service = None


def get_asr_service():
    global asr_service
    if asr_service is None:
        logger.info("Initializing ASR Service...")
        asr_service = ASRService()
    return asr_service


def get_intent_service():
    global intent_service
    if intent_service is None:
        logger.info("Initializing Intent Service...")
        intent_service = IntentService()
    return intent_service


def get_translation_service():
    global translation_service
    if translation_service is None:
        logger.info("Initializing Translation Service...")
        translation_service = TranslationService()
    return translation_service


def get_rag_service():
    global rag_service
    if rag_service is None:
        logger.info("Initializing RAG Service...")
        rag_service = RAGService()
    return rag_service


def get_tts_service():
    global tts_service
    if tts_service is None:
        logger.info("Initializing TTS Service...")
        tts_service = TTSService()
    return tts_service


# Request/Response Models
class TranscriptionResponse(BaseModel):
    text: str
    language: str
    language_code: str


class IntentRequest(BaseModel):
    text: str


class IntentResponse(BaseModel):
    intent: str
    confidence: float


class TranslationRequest(BaseModel):
    text: str
    source_lang: str
    target_lang: str


class TranslationResponse(BaseModel):
    translated_text: str
    source_lang: str
    target_lang: str


class RAGRequest(BaseModel):
    query: str


class RAGResponse(BaseModel):
    answer: str
    sources: list
    confidence: float


class TTSRequest(BaseModel):
    text: str
    language: str = "en"


class PipelineRequest(BaseModel):
    audio_path: Optional[str] = None
    text: Optional[str] = None


class PipelineResponse(BaseModel):
    transcript: str
    detected_language: str
    intent: str
    intent_confidence: float
    answer: str
    audio_path: str


# Health check
@app.get("/")
async def root():
    return {
        "status": "online",
        "service": "Multilingual AI Customer Support API",
        "version": "1.0.0"
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


# ASR Endpoint
@app.post("/asr", response_model=TranscriptionResponse)
async def transcribe_audio(file: UploadFile = File(...)):
    """
    Accepts audio file and returns transcript with detected language
    """
    try:
        service = get_asr_service()
        
        # Save uploaded file temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as tmp:
            content = await file.read()
            tmp.write(content)
            tmp_path = tmp.name
        
        # Transcribe
        result = service.transcribe(tmp_path)
        
        # Clean up
        os.unlink(tmp_path)
        
        return TranscriptionResponse(**result)
    except Exception as e:
        logger.error(f"ASR Error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Transcription failed: {str(e)}")


# Intent Detection Endpoint
@app.post("/intent", response_model=IntentResponse)
async def detect_intent(request: IntentRequest):
    """
    Detects intent from text
    """
    try:
        service = get_intent_service()
        result = service.detect_intent(request.text)
        return IntentResponse(**result)
    except Exception as e:
        logger.error(f"Intent Detection Error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Intent detection failed: {str(e)}")


# Translation Endpoint
@app.post("/translate", response_model=TranslationResponse)
async def translate_text(request: TranslationRequest):
    """
    Translates text between languages
    """
    try:
        service = get_translation_service()
        result = service.translate(
            text=request.text,
            source_lang=request.source_lang,
            target_lang=request.target_lang
        )
        return TranslationResponse(**result)
    except Exception as e:
        logger.error(f"Translation Error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Translation failed: {str(e)}")


# RAG Endpoint
@app.post("/rag", response_model=RAGResponse)
async def query_knowledge_base(request: RAGRequest):
    """
    Queries knowledge base using RAG
    """
    try:
        service = get_rag_service()
        result = service.query(request.query)
        return RAGResponse(**result)
    except Exception as e:
        logger.error(f"RAG Error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"RAG query failed: {str(e)}")


# TTS Endpoint
@app.post("/tts")
async def text_to_speech(request: TTSRequest):
    """
    Converts text to speech and returns audio file
    """
    try:
        service = get_tts_service()
        audio_path = service.synthesize(request.text, request.language)
        return FileResponse(
            audio_path,
            media_type="audio/mpeg",
            filename="response.mp3"
        )
    except Exception as e:
        logger.error(f"TTS Error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"TTS failed: {str(e)}")


# Full Pipeline Endpoint
@app.post("/pipeline")
async def full_pipeline(file: UploadFile = File(...)):
    """
    End-to-end pipeline: Audio -> Transcript -> Intent -> Translation -> RAG -> TTS
    """
    try:
        # Step 1: ASR
        asr_svc = get_asr_service()
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as tmp:
            content = await file.read()
            tmp.write(content)
            tmp_path = tmp.name
        
        transcript_result = asr_svc.transcribe(tmp_path)
        os.unlink(tmp_path)
        
        transcript = transcript_result["text"]
        detected_lang = transcript_result["language_code"]
        
        # Step 2: Translate to English if needed
        translation_svc = get_translation_service()
        if detected_lang != "en":
            trans_result = translation_svc.translate(
                text=transcript,
                source_lang=detected_lang,
                target_lang="en"
            )
            english_text = trans_result["translated_text"]
        else:
            english_text = transcript
        
        # Step 3: Intent Detection
        intent_svc = get_intent_service()
        intent_result = intent_svc.detect_intent(english_text)
        
        # Step 4: RAG Query
        rag_svc = get_rag_service()
        rag_result = rag_svc.query(english_text)
        answer_english = rag_result["answer"]
        
        # Step 5: Translate answer back to original language
        if detected_lang != "en":
            answer_trans = translation_svc.translate(
                text=answer_english,
                source_lang="en",
                target_lang=detected_lang
            )
            final_answer = answer_trans["translated_text"]
        else:
            final_answer = answer_english
        
        # Step 6: TTS
        tts_svc = get_tts_service()
        audio_path = tts_svc.synthesize(final_answer, detected_lang)
        
        return {
            "transcript": transcript,
            "detected_language": transcript_result["language"],
            "detected_language_code": detected_lang,
            "english_query": english_text,
            "intent": intent_result["intent"],
            "intent_confidence": intent_result["confidence"],
            "answer_english": answer_english,
            "answer": final_answer,
            "sources": rag_result["sources"],
            "audio_path": audio_path
        }
    except Exception as e:
        logger.error(f"Pipeline Error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Pipeline failed: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

