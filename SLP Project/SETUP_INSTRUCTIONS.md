# 🚀 Quick Setup Instructions

## For Windows Users

### Step 1: Run Setup
Double-click `setup.bat` or run in terminal:
```bash
setup.bat
```

### Step 2: Start Backend
Double-click `start_backend.bat` or run:
```bash
start_backend.bat
```
Wait for "Application startup complete" message.

### Step 3: Start Frontend
Open a **NEW** terminal window, then double-click `start_frontend.bat` or run:
```bash
start_frontend.bat
```

### Step 4: Use the Application
Your browser will open automatically to `http://localhost:8501`

---

## For Linux/Mac Users

### Step 1: Make Scripts Executable
```bash
chmod +x setup.sh start_backend.sh start_frontend.sh
```

### Step 2: Run Setup
```bash
./setup.sh
```

### Step 3: Start Backend
In Terminal 1:
```bash
./start_backend.sh
```

### Step 4: Start Frontend
In Terminal 2:
```bash
./start_frontend.sh
```

### Step 5: Use the Application
Open browser to `http://localhost:8501`

---

## 🎯 First Time Usage

1. **Prepare an audio file** (WAV, MP3, M4A, etc.) with a question in any language
   - Example: "What is your return policy?"
   - Or: "¿Cuánto cuesta el envío?" (Spanish)

2. **Upload the file** in the web interface

3. **Click "Process Audio"** and wait 10-30 seconds

4. **View results**:
   - Transcription in original language
   - Detected intent
   - AI-generated response
   - Voice response playback

---

## ⚠️ Important Notes

### Do NOT close terminals while using the app
- Keep backend terminal running
- Keep frontend terminal running
- Only close them when you're done

### First run will be slower
- AI models need to download (5-10 minutes)
- Models are cached for future use
- Subsequent runs will be much faster

### System Requirements
- **RAM**: 6GB minimum (8GB recommended)
- **Storage**: 5GB free space for models
- **Internet**: Required for initial setup

---

## ❓ Quick Troubleshooting

### "Python not found"
- Install Python 3.8+ from https://www.python.org/
- Make sure to check "Add Python to PATH" during installation

### "Cannot connect to backend"
- Ensure backend started successfully (check for errors)
- Wait for "Application startup complete" message
- Try accessing http://localhost:8000/health

### "Out of memory"
- Close other applications
- Use smaller models (edit env_template.txt: `WHISPER_MODEL_SIZE=tiny`)

---

## 📚 Need More Help?

See the full **README.md** for:
- Detailed documentation
- API endpoints
- Configuration options
- Advanced troubleshooting
- Customization guide

---

**That's it! You're ready to go! 🎉**

