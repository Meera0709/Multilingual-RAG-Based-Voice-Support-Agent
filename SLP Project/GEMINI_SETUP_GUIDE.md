# 🚀 Gemini API Setup Guide

Your system has been upgraded to use **Google Gemini API** for natural, intelligent responses instead of static knowledge base chunks!

---

## 📋 Quick Setup (5 Minutes)

### **Step 1: Get Your Free Gemini API Key**

1. Go to: **https://makersuite.google.com/app/apikey**
2. Click **"Create API Key"**
3. Select **"Create API key in new project"** or use existing project
4. Copy your API key (starts with `AIza...`)

**Note:** Gemini 1.5 Flash has a generous free tier:
- ✅ 15 requests/minute
- ✅ 1 million tokens/day
- ✅ Essentially free for most use cases!

---

### **Step 2: Install Gemini Package**

In your terminal (with venv activated):

```bash
pip install google-generativeai
```

---

### **Step 3: Configure API Key**

**Option A: Create `.env` file (Recommended)**

Create a file named `.env` in your project root:

```bash
GOOGLE_API_KEY=AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

**Option B: Add to environment variables**

Windows:
```bash
set GOOGLE_API_KEY=AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

Linux/Mac:
```bash
export GOOGLE_API_KEY=AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

---

### **Step 4: Restart Backend**

1. **Stop the backend** (Ctrl+C in backend terminal)
2. **Start again:**
   ```bash
   start_backend.bat
   ```

You should see in the logs:
```
INFO:services.rag_service:Gemini API configured successfully
```

---

## ✅ Test It!

Try the same queries that gave static responses before:

**Example Queries:**
- "What is your return policy?"
- "How long does shipping take?"
- "Do you offer warranties?"
- "What payment methods do you accept?"

**Before (Static):**
```
"Q: What is your return policy? A: We offer a 30-day money-back 
guarantee on all products. Items must be returned in original 
condition with all packaging and accessories..."
```

**After (Natural with Gemini):**
```
"We offer a generous 30-day money-back guarantee on all products. 
Simply return items in their original condition with all packaging 
and accessories. Return shipping is free for defective items, though 
customer-initiated returns may have a small restocking fee."
```

---

## 🎯 How It Works Now

1. **User asks a question** (in any language)
2. **System retrieves** relevant chunks from knowledge base (FAISS)
3. **Gemini synthesizes** a natural answer from the retrieved context
4. **System translates** answer back to user's language
5. **TTS generates** voice response

The system still uses your knowledge base (no hallucination), but now generates **natural, conversational responses** instead of raw chunks!

---

## 🔒 Fallback Mode

If the API key is missing or invalid, the system automatically falls back to retrieval-only mode (current behavior). No errors, just works!

Check logs for:
```
WARNING:services.rag_service:GOOGLE_API_KEY not found. Using retrieval-only mode.
```

---

## 💰 Pricing

**Gemini 1.5 Flash (Current Model):**
- **Free tier:** 15 req/min, 1M tokens/day
- **Paid:** $0.075 per 1M input tokens
- **For typical use:** Free tier is more than enough!

**Average token usage per query:**
- Input: ~500-800 tokens (context + prompt)
- Output: ~100-200 tokens (response)

**Free tier capacity:** ~1000-2000 queries/day!

---

## 🛠️ Troubleshooting

### **"API key not found" warning**
- Check `.env` file exists in project root
- Verify `GOOGLE_API_KEY=` line is present
- Restart backend after adding key

### **"Gemini generation error"**
- Check API key is valid
- Verify internet connection
- Check free tier limits not exceeded
- System automatically falls back to retrieval-only

### **Still getting static responses**
- Check backend logs for "Gemini API configured successfully"
- Verify backend restarted after adding API key
- Test with a simple query first

---

## 🎉 That's It!

Your system now has intelligent, natural response generation while maintaining the accuracy of your knowledge base!

**Questions?** Check the backend logs for detailed information about Gemini usage.

