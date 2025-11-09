# 📡 API Documentation

Complete API reference for the Multilingual AI Customer Support System backend.

---

## Base URL

```
http://localhost:8000
```

---

## Endpoints

### 1. Health Check

#### `GET /`
Get API information and status.

**Response:**
```json
{
  "status": "online",
  "service": "Multilingual AI Customer Support API",
  "version": "1.0.0"
}
```

#### `GET /health`
Check server health.

**Response:**
```json
{
  "status": "healthy"
}
```

---

### 2. Automatic Speech Recognition (ASR)

#### `POST /asr`
Transcribe audio to text with language detection.

**Request:**
- **Content-Type:** `multipart/form-data`
- **Body:** Audio file (WAV, MP3, M4A, etc.)

**Example (cURL):**
```bash
curl -X POST "http://localhost:8000/asr" \
  -F "file=@audio.wav"
```

**Response:**
```json
{
  "text": "What is your return policy?",
  "language": "English",
  "language_code": "en"
}
```

---

### 3. Intent Detection

#### `POST /intent`
Detect customer intent from text.

**Request:**
```json
{
  "text": "I want to return my laptop"
}
```

**Response:**
```json
{
  "intent": "return_refund",
  "confidence": 0.94
}
```

**Intent Categories:**
- `product_inquiry`
- `technical_support`
- `billing_question`
- `complaint`
- `order_status`
- `return_refund`
- `account_help`
- `general_inquiry`
- `feedback`

---

### 4. Translation

#### `POST /translate`
Translate text between languages.

**Request:**
```json
{
  "text": "¿Cuánto cuesta el envío?",
  "source_lang": "es",
  "target_lang": "en"
}
```

**Response:**
```json
{
  "translated_text": "How much does shipping cost?",
  "source_lang": "es",
  "target_lang": "en"
}
```

**Supported Languages:**
- `en` (English)
- `es` (Spanish)
- `fr` (French)
- `de` (German)
- `it` (Italian)
- `pt` (Portuguese)
- `ru` (Russian)
- `ja` (Japanese)
- `ko` (Korean)
- `zh` (Chinese)
- `ar` (Arabic)
- `hi` (Hindi)
- And 40+ more...

---

### 5. RAG (Retrieval-Augmented Generation)

#### `POST /rag`
Query the knowledge base using RAG.

**Request:**
```json
{
  "query": "What is your return policy?"
}
```

**Response:**
```json
{
  "answer": "We offer a 30-day money-back guarantee on all products. Items must be returned in original condition...",
  "sources": [
    {
      "content": "Q: What is your return policy? A: We offer a 30-day money-back guarantee...",
      "score": 0.245
    }
  ],
  "confidence": 0.89
}
```

---

### 6. Text-to-Speech (TTS)

#### `POST /tts`
Convert text to speech.

**Request:**
```json
{
  "text": "Thank you for contacting us.",
  "language": "en"
}
```

**Response:**
- **Content-Type:** `audio/wav`
- Binary audio data (WAV format)

**Example (cURL):**
```bash
curl -X POST "http://localhost:8000/tts" \
  -H "Content-Type: application/json" \
  -d '{"text":"Hello","language":"en"}' \
  --output response.wav
```

---

### 7. Full Pipeline (End-to-End)

#### `POST /pipeline`
Complete processing pipeline: ASR → Intent → Translation → RAG → TTS

**Request:**
- **Content-Type:** `multipart/form-data`
- **Body:** Audio file

**Example:**
```bash
curl -X POST "http://localhost:8000/pipeline" \
  -F "file=@question.wav"
```

**Response:**
```json
{
  "transcript": "¿Cuál es su política de devolución?",
  "detected_language": "Spanish",
  "detected_language_code": "es",
  "english_query": "What is your return policy?",
  "intent": "return_refund",
  "intent_confidence": 0.92,
  "answer_english": "We offer a 30-day money-back guarantee on all products...",
  "answer": "Ofrecemos una garantía de devolución de dinero de 30 días...",
  "sources": [
    {
      "content": "Q: What is your return policy?...",
      "score": 0.245
    }
  ],
  "audio_path": "/tmp/tts_output_12345.wav"
}
```

---

## Error Responses

All endpoints may return error responses:

### 400 Bad Request
```json
{
  "detail": "Invalid request parameters"
}
```

### 500 Internal Server Error
```json
{
  "detail": "Translation failed: Connection timeout"
}
```

---

## Rate Limiting

Currently no rate limiting is implemented. For production use, consider:
- Implementing rate limiting per IP
- Adding authentication tokens
- Setting up request quotas

---

## Interactive Documentation

Visit these URLs when the backend is running:

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

These provide:
- Interactive API testing
- Request/response schemas
- Example requests
- Try-it-out functionality

---

## Python SDK Example

```python
import requests

# ASR Example
with open("audio.wav", "rb") as f:
    response = requests.post(
        "http://localhost:8000/asr",
        files={"file": f}
    )
    print(response.json())

# Intent Detection
response = requests.post(
    "http://localhost:8000/intent",
    json={"text": "I want to return my laptop"}
)
print(response.json())

# Translation
response = requests.post(
    "http://localhost:8000/translate",
    json={
        "text": "Hello",
        "source_lang": "en",
        "target_lang": "es"
    }
)
print(response.json())

# RAG Query
response = requests.post(
    "http://localhost:8000/rag",
    json={"query": "What products do you offer?"}
)
print(response.json())

# Full Pipeline
with open("question.wav", "rb") as f:
    response = requests.post(
        "http://localhost:8000/pipeline",
        files={"file": f}
    )
    print(response.json())
```

---

## JavaScript/Node.js Example

```javascript
const axios = require('axios');
const FormData = require('form-data');
const fs = require('fs');

// ASR Example
const formData = new FormData();
formData.append('file', fs.createReadStream('audio.wav'));

axios.post('http://localhost:8000/asr', formData, {
  headers: formData.getHeaders()
})
.then(response => console.log(response.data))
.catch(error => console.error(error));

// Intent Detection
axios.post('http://localhost:8000/intent', {
  text: 'I want to return my laptop'
})
.then(response => console.log(response.data))
.catch(error => console.error(error));
```

---

## Testing with Postman

1. Import the following collection:

```json
{
  "info": {
    "name": "AI Customer Support API",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
  },
  "item": [
    {
      "name": "Health Check",
      "request": {
        "method": "GET",
        "header": [],
        "url": {
          "raw": "http://localhost:8000/health",
          "protocol": "http",
          "host": ["localhost"],
          "port": "8000",
          "path": ["health"]
        }
      }
    },
    {
      "name": "ASR",
      "request": {
        "method": "POST",
        "header": [],
        "body": {
          "mode": "formdata",
          "formdata": [
            {
              "key": "file",
              "type": "file",
              "src": "/path/to/audio.wav"
            }
          ]
        },
        "url": {
          "raw": "http://localhost:8000/asr",
          "protocol": "http",
          "host": ["localhost"],
          "port": "8000",
          "path": ["asr"]
        }
      }
    }
  ]
}
```

---

## Performance Tips

1. **Use the pipeline endpoint** for complete workflows (reduces round trips)
2. **Cache translations** for common phrases
3. **Compress audio files** before sending (reduces transfer time)
4. **Use smaller models** for faster processing (trade-off with accuracy)
5. **Enable GPU acceleration** if available

---

## Security Considerations

For production deployment:

1. **Add authentication**: Implement JWT or API key authentication
2. **Rate limiting**: Prevent abuse with rate limits
3. **Input validation**: Validate all inputs thoroughly
4. **HTTPS**: Use SSL/TLS encryption
5. **CORS**: Configure CORS properly for your domains
6. **File size limits**: Limit audio file sizes
7. **Timeout settings**: Set appropriate timeouts

---

## Support

For API questions or issues:
1. Check the interactive docs at `/docs`
2. Review example code above
3. Check logs for detailed error messages
4. Refer to README.md for configuration

---

**Happy coding! 🚀**

