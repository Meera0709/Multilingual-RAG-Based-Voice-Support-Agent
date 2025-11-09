# 🎙️ Multilingual AI Customer Support System

A powerful, real-time conversational AI web agent for multilingual customer support that accepts voice input in any language, intelligently processes queries using RAG (Retrieval-Augmented Generation), and responds with natural voice output.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-009688.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28.1-FF4B4B.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

---

## 🌟 Features

- **🗣️ Multilingual Voice Input**: Accept customer queries in any language via audio upload
- **🎯 Automatic Speech Recognition**: Powered by OpenAI Whisper for accurate transcription
- **🌐 Real-time Translation**: Automatic translation to/from English using M2M100
- **🧠 Intent Detection**: Zero-shot classification to understand customer needs
- **📚 RAG-based Knowledge Retrieval**: Intelligent answer generation using LangChain + FAISS
- **🔊 Natural Voice Responses**: Text-to-speech synthesis with Coqui TTS
- **💬 Conversation History**: Track and review past interactions
- **🎨 Beautiful UI**: Modern, responsive Streamlit interface

---

## 🏗️ System Architecture

```
User Voice Input
      ↓
┌─────────────────────┐
│   ASR (Whisper)     │  ← Transcribe audio to text
└─────────────────────┘
      ↓
┌─────────────────────┐
│ Intent Detection    │  ← Classify customer intent
└─────────────────────┘
      ↓
┌─────────────────────┐
│  Translation (MT)   │  ← Translate to English (if needed)
└─────────────────────┘
      ↓
┌─────────────────────┐
│  RAG Query Engine   │  ← Search knowledge base (LangChain + FAISS)
└─────────────────────┘
      ↓
┌─────────────────────┐
│ Answer Generation   │  ← Generate relevant response
└─────────────────────┘
      ↓
┌─────────────────────┐
│  Translation (MT)   │  ← Translate back to user's language
└─────────────────────┘
      ↓
┌─────────────────────┐
│  TTS (Coqui TTS)    │  ← Convert to speech
└─────────────────────┘
      ↓
Voice Response to User
```

---

## 🚀 Quick Start

### Prerequisites

- **Python 3.8 or higher** (Python 3.9-3.11 recommended)
- **6GB RAM minimum** (8GB+ recommended for better performance)
- **Internet connection** (for initial model downloads)
- **Audio file** with a customer query (WAV, MP3, M4A, etc.)

### Installation (Windows)

1. **Clone or download this repository**:
```bash
cd "path\to\SLP Project"
```

2. **Run the setup script**:
```bash
setup.bat
```

This will:
- Create a virtual environment
- Install all required packages (may take 10-15 minutes)
- Download necessary AI models

3. **Start the backend server** (in Terminal 1):
```bash
start_backend.bat
```

Wait until you see: `Application startup complete`

4. **Start the frontend** (in Terminal 2):
```bash
start_frontend.bat
```

The app will automatically open in your browser at `http://localhost:8501`

### Installation (Linux/Mac)

1. **Clone or download this repository**:
```bash
cd path/to/SLP Project
```

2. **Make scripts executable and run setup**:
```bash
chmod +x setup.sh start_backend.sh start_frontend.sh
./setup.sh
```

3. **Start the backend server** (in Terminal 1):
```bash
./start_backend.sh
```

4. **Start the frontend** (in Terminal 2):
```bash
./start_frontend.sh
```

---

## 📖 Usage Guide

### Step 1: Prepare Audio Input

Record or prepare an audio file with a customer question in any language. Supported formats:
- WAV, MP3, M4A, OGG, FLAC

Example questions:
- English: "What is your return policy?"
- Spanish: "¿Cuánto tiempo tarda el envío?"
- French: "Comment puis-je suivre ma commande?"
- German: "Welche Zahlungsmethoden akzeptieren Sie?"

### Step 2: Upload and Process

1. Open the web app at `http://localhost:8501`
2. Click **"Browse files"** to upload your audio file
3. Click **"🚀 Process Audio"**
4. Wait for processing (usually 10-30 seconds)

### Step 3: View Results

The system will display:
- **Transcription**: Original text in the detected language
- **Translation**: English version (if not originally in English)
- **Intent**: Detected customer intent (e.g., "product_inquiry", "technical_support")
- **Response**: AI-generated answer from the knowledge base
- **Voice Response**: Audio playback of the answer

### Step 4: Review History

Switch to the **"Conversation History"** tab to review past interactions.

---

## 🛠️ Configuration

### Optional: Environment Variables & Gemini API

Copy `env_template.txt` to `.env` and customize:

```bash
# Model sizes (adjust based on your system)
WHISPER_MODEL_SIZE=base  # tiny, base, small, medium, large

# Ports
BACKEND_PORT=8000
FRONTEND_PORT=8501

# Logging
LOG_LEVEL=INFO  # DEBUG for troubleshooting

# Gemini API (RECOMMENDED for natural responses)
GOOGLE_API_KEY=your_api_key_here  # Get free key from https://makersuite.google.com/app/apikey
```

**✨ NEW: Gemini Integration**
- **Without API key**: System works with static knowledge base retrieval
- **With API key**: Get natural, conversational AI-generated responses (still grounded in your knowledge base!)
- **Free tier**: 15 requests/minute, 1M tokens/day - more than enough for most use cases
- See `GEMINI_SETUP_GUIDE.md` for detailed setup instructions

---

## 📚 Knowledge Base

### Default Knowledge Base

The system comes with sample knowledge base data in the `knowledge_base/` directory:
- `faqs.txt` - Frequently Asked Questions
- `products.txt` - Product catalog and information

### Customizing the Knowledge Base

To add your own data:

1. **Create or edit text files** in `knowledge_base/`:
```
knowledge_base/
  ├── faqs.txt           # Your FAQs
  ├── products.txt       # Product information
  └── policies.txt       # Company policies
```

2. **Delete the existing vector store** (if it exists):
```bash
rm -rf knowledge_base/vector_store/
```

3. **Restart the backend** - it will automatically rebuild the vector store with your new data

### Supported Content Types

- Plain text files (.txt)
- Markdown files (.md)
- PDFs (with additional setup)

---

## 🌍 Supported Languages

The system supports **50+ languages**, including:

| Language | Code | Language | Code |
|----------|------|----------|------|
| English | en | Spanish | es |
| French | fr | German | de |
| Italian | it | Portuguese | pt |
| Russian | ru | Japanese | ja |
| Korean | ko | Chinese | zh |
| Arabic | ar | Hindi | hi |
| Turkish | tr | Polish | pl |
| Dutch | nl | Swedish | sv |

And many more...

---

## 🔧 API Endpoints

The backend exposes RESTful APIs:

### Core Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Health check and API info |
| `/health` | GET | Server health status |
| `/asr` | POST | Speech-to-text transcription |
| `/intent` | POST | Intent detection |
| `/translate` | POST | Text translation |
| `/rag` | POST | Knowledge base query |
| `/tts` | POST | Text-to-speech synthesis |
| `/pipeline` | POST | Complete end-to-end processing |

### API Documentation

Once the backend is running, visit:
- **Interactive API Docs**: http://localhost:8000/docs
- **Alternative Docs**: http://localhost:8000/redoc

---

## 🎯 Intent Categories

The system automatically detects customer intents:

- **product_inquiry** - Questions about products
- **technical_support** - Technical help requests
- **billing_question** - Payment and billing issues
- **complaint** - Customer complaints
- **order_status** - Order tracking queries
- **return_refund** - Return and refund requests
- **account_help** - Account-related assistance
- **general_inquiry** - General questions
- **feedback** - Customer feedback

---

## 📦 Project Structure

```
SLP Project/
│
├── backend/                    # FastAPI backend
│   ├── main.py                # Main API server
│   └── services/              # Service modules
│       ├── asr_service.py     # Speech recognition
│       ├── intent_service.py  # Intent detection
│       ├── translation_service.py  # Translation
│       ├── rag_service.py     # RAG/Knowledge base
│       └── tts_service.py     # Text-to-speech
│
├── frontend/                   # Streamlit frontend
│   └── app.py                 # Main UI application
│
├── knowledge_base/             # Knowledge base data
│   ├── faqs.txt               # FAQs
│   ├── products.txt           # Product info
│   └── vector_store/          # FAISS vector database (auto-generated)
│
├── requirements.txt            # Python dependencies
├── config.py                  # Configuration management
├── env_template.txt           # Environment variable template
│
├── setup.bat / setup.sh       # Setup scripts
├── start_backend.bat / .sh    # Backend startup scripts
├── start_frontend.bat / .sh   # Frontend startup scripts
│
└── README.md                  # This file
```

---

## 🧪 Testing the System

### Test Audio Files

You can create test audio files using:
1. Your phone's voice recorder
2. Online text-to-speech tools
3. Free audio recording software (Audacity, etc.)

### Test Queries

Try these sample questions in different languages:

**English**:
- "What is your return policy?"
- "How can I track my order?"
- "Do you offer international shipping?"

**Spanish**:
- "¿Cuánto cuesta el envío?"
- "¿Aceptan pagos con PayPal?"
- "¿Cuál es el precio del TechPro X15?"

**French**:
- "Quelle est votre politique de garantie?"
- "Comment puis-je contacter le support technique?"

---

## 🚨 Troubleshooting

### Common Issues

#### 1. Backend won't start
**Error**: `ModuleNotFoundError` or `ImportError`

**Solution**: 
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

#### 2. Models downloading slowly
**Issue**: First-time model downloads can take time

**Solution**: Be patient. Models are downloaded once and cached:
- Whisper: ~140MB (base model)
- M2M100: ~1.2GB
- BART: ~1.6GB
- Coqui TTS: ~1.8GB

#### 3. Frontend can't connect to backend
**Error**: "Cannot connect to backend server"

**Solution**: 
- Ensure backend is running first
- Check that backend is on `http://localhost:8000`
- Try accessing http://localhost:8000/health directly

#### 4. Out of memory errors
**Issue**: Not enough RAM

**Solution**: 
- Use smaller models: Set `WHISPER_MODEL_SIZE=tiny` in env_template.txt
- Close other applications
- Upgrade RAM (8GB+ recommended)

#### 5. Audio processing fails
**Error**: "Failed to transcribe audio"

**Solution**:
- Ensure audio file is not corrupted
- Try converting to WAV format
- Check audio is not silent/empty
- Verify audio is under 60 seconds

### Getting Help

If you encounter issues:

1. Check the logs in the terminal running the backend
2. Try with `LOG_LEVEL=DEBUG` for detailed information
3. Ensure all dependencies are installed correctly
4. Review the error messages carefully

---

## 📊 Performance Notes

### Expected Processing Times

| Operation | Time (base models) |
|-----------|-------------------|
| ASR (Whisper) | 2-5 seconds |
| Intent Detection | 0.5-1 second |
| Translation | 1-3 seconds |
| RAG Query | 0.5-1 second |
| TTS | 2-5 seconds |
| **Total Pipeline** | **10-30 seconds** |

### System Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| RAM | 6GB | 8GB+ |
| CPU | 4 cores | 8 cores |
| Storage | 5GB | 10GB |
| GPU | None | NVIDIA GPU (for faster processing) |

---

## 🔐 Security Notes

### Data Privacy

- **Core processing is local** - ASR, translation, and retrieval run locally
- **Optional Gemini API** - If enabled, query context is sent to Google for response generation (still grounded in your knowledge base)
- Audio files are temporarily stored and deleted after processing
- No conversation data is persisted beyond the session
- **Fallback mode**: System works fully offline without API key (retrieval-only)

### Production Deployment

For production use, consider:
- Adding authentication/authorization
- Implementing rate limiting
- Setting up HTTPS/SSL
- Using proper logging and monitoring
- Implementing data retention policies

---

## 🎓 Technical Stack

### Backend
- **FastAPI** - Modern Python web framework
- **Whisper** - OpenAI's speech recognition
- **Transformers** - HuggingFace NLP models
- **LangChain** - RAG framework
- **FAISS** - Vector similarity search
- **Coqui TTS** - Text-to-speech synthesis

### Frontend
- **Streamlit** - Interactive web UI

### AI Models
- **Whisper (base)** - Multilingual ASR
- **BART-large-mnli** - Zero-shot intent classification
- **M2M100** - Multilingual translation
- **MiniLM** - Sentence embeddings for RAG
- **XTTS v2** - Multilingual TTS

---

## 📝 License

This project is provided as-is for educational and commercial use.

---

## 🙏 Acknowledgments

- OpenAI for Whisper
- HuggingFace for Transformers
- Meta for M2M100
- Coqui for TTS
- LangChain community

---

## 📞 Support

For questions or issues:
1. Check the Troubleshooting section above
2. Review the logs for detailed error messages
3. Ensure all prerequisites are met

---

## 🔄 Updates and Maintenance

### Updating Dependencies

```bash
# Activate virtual environment first
pip install -r requirements.txt --upgrade
```

### Adding New Languages

The system automatically supports all languages available in the underlying models. No additional configuration needed!

---

## ⚙️ Advanced Configuration

### Using GPU Acceleration

If you have an NVIDIA GPU:

```bash
# Install PyTorch with CUDA support
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

### Changing Model Sizes

Edit `env_template.txt`:

```bash
# For faster processing (less accurate)
WHISPER_MODEL_SIZE=tiny

# For better accuracy (slower)
WHISPER_MODEL_SIZE=medium
```

### Custom Knowledge Base

Replace content in `knowledge_base/` with your own:
- Company FAQs
- Product documentation
- Support articles
- Policy documents

The RAG system will automatically index and use this content.

---

## 🎉 You're All Set!

Your multilingual AI customer support system is ready to use. Simply:

1. ✅ Run `setup.bat` (or `setup.sh` on Linux/Mac)
2. ✅ Start backend with `start_backend.bat`
3. ✅ Start frontend with `start_frontend.bat`
4. ✅ Upload audio and get instant multilingual support!

**No API keys required - everything works locally!**

---

## 🌟 Features Roadmap

Potential future enhancements:
- [ ] Real-time streaming audio input
- [ ] Multi-turn conversations with context
- [ ] Integration with customer databases
- [ ] Analytics dashboard
- [ ] Mobile app version
- [ ] Custom model fine-tuning

---

**Built with ❤️ for seamless multilingual customer support**

