"""
Streamlit Frontend for Multilingual AI Customer Support System
"""
import streamlit as st
import requests
import time
from datetime import datetime
import os
import tempfile
import base64

# Configuration
BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

# Page configuration
st.set_page_config(
    page_title="AI Customer Support",
    page_icon="🎙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .status-box {
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
    }
    .info-box {
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        color: #0c5460;
    }
    .warning-box {
        background-color: #fff3cd;
        border: 1px solid #ffeeba;
        color: #856404;
    }
    .conversation-card {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
        border-left: 4px solid #1f77b4;
    }
</style>
""", unsafe_allow_html=True)


def init_session_state():
    """Initialize session state variables"""
    if 'conversation_history' not in st.session_state:
        st.session_state.conversation_history = []
    if 'processing' not in st.session_state:
        st.session_state.processing = False


def save_uploaded_file(uploaded_file):
    """Save uploaded audio file to temporary location"""
    with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as tmp_file:
        tmp_file.write(uploaded_file.getvalue())
        return tmp_file.name


def process_audio_pipeline(audio_path):
    """Process audio through the complete pipeline"""
    try:
        # Send audio to backend pipeline
        with open(audio_path, 'rb') as audio_file:
            files = {'file': audio_file}
            response = requests.post(
                f"{BACKEND_URL}/pipeline",
                files=files,
                timeout=120  # 2 minutes timeout for full pipeline
            )
        
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"Error: {response.status_code} - {response.text}")
            return None
    except requests.exceptions.ConnectionError:
        st.error("⚠️ Cannot connect to backend server. Please ensure the backend is running.")
        return None
    except Exception as e:
        st.error(f"Error processing audio: {str(e)}")
        return None


def display_result(result):
    """Display pipeline result in a formatted way"""
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📝 Transcription")
        st.info(f"**Original ({result['detected_language']}):**\n\n{result['transcript']}")
        
        if result['detected_language_code'] != 'en':
            st.info(f"**English Translation:**\n\n{result['english_query']}")
    
    with col2:
        st.markdown("### 🎯 Intent Detection")
        intent = result['intent'].replace('_', ' ').title()
        confidence = result['intent_confidence']
        st.success(f"**Detected Intent:** {intent}\n\n**Confidence:** {confidence:.2%}")
    
    st.markdown("---")
    
    # Answer section
    st.markdown("### 💬 AI Response")
    col3, col4 = st.columns(2)
    
    with col3:
        if result['detected_language_code'] != 'en':
            st.markdown(f"**Response in {result['detected_language']}:**")
            st.success(result['answer'])
        else:
            st.markdown("**Response:**")
            st.success(result['answer'])
    
    with col4:
        if result['detected_language_code'] != 'en':
            st.markdown("**Original English Response:**")
            st.info(result['answer_english'])
    
    # Sources
    if result.get('sources'):
        with st.expander("📚 Knowledge Base Sources"):
            for i, source in enumerate(result['sources'][:3], 1):
                st.markdown(f"**Source {i}** (Score: {source['score']:.4f})")
                st.text(source['content'][:200] + "...")
    
    # Audio playback
    st.markdown("---")
    st.markdown("### 🔊 Voice Response")
    
    try:
        # Read audio file directly
        if result.get('audio_path') and os.path.exists(result['audio_path']):
            with open(result['audio_path'], 'rb') as audio_file:
                audio_bytes = audio_file.read()
            st.audio(audio_bytes, format='audio/mpeg')
        else:
            st.warning("Audio response not available")
    except Exception as e:
        st.warning(f"Could not load audio response: {str(e)}")


def main():
    """Main application"""
    init_session_state()
    
    # Header
    st.markdown('<div class="main-header">🎙️ Multilingual AI Customer Support</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Real-time Voice Support in Any Language</div>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("## 🔧 Settings")
        st.markdown(f"**Backend Status:** {'🟢 Connected' if check_backend() else '🔴 Disconnected'}")
        
        st.markdown("---")
        st.markdown("## 📊 Statistics")
        st.metric("Total Conversations", len(st.session_state.conversation_history))
        
        st.markdown("---")
        st.markdown("## ℹ️ About")
        st.info("""
        This AI-powered customer support system:
        
        ✅ Accepts voice input in any language
        
        ✅ Transcribes and translates automatically
        
        ✅ Detects customer intent
        
        ✅ Retrieves relevant information using RAG
        
        ✅ Responds with natural voice
        
        **Supported Languages:** English, Spanish, French, German, Italian, Portuguese, and many more!
        """)
        
        if st.button("🗑️ Clear History"):
            st.session_state.conversation_history = []
            st.rerun()
    
    # Main content area
    tab1, tab2 = st.tabs(["🎤 Voice Support", "📜 Conversation History"])
    
    with tab1:
        st.markdown("### How to Use")
        st.markdown("""
        1. Upload an audio file (WAV, MP3, M4A) containing your question
        2. The system will process your request automatically
        3. Get instant responses in your language with voice output
        """)
        
        st.markdown("---")
        
        # File upload method
        st.markdown("### Upload Audio File")
        uploaded_file = st.file_uploader(
            "Choose an audio file",
            type=['wav', 'mp3', 'm4a', 'ogg', 'flac'],
            help="Upload an audio file with your question in any language"
        )
        
        if uploaded_file is not None:
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                if st.button("🚀 Process Audio", type="primary", use_container_width=True):
                    process_audio(uploaded_file)
        
        # Alternative: Record audio directly (HTML5)
        st.markdown("---")
        st.markdown("### 🎤 Or Record Audio Directly")
        
        # Check if Streamlit has built-in audio input (Streamlit 1.25+)
        try:
            audio_bytes = st.audio_input("🎙️ Click to record your question")
            
            if audio_bytes:
                st.audio(audio_bytes)
                
                col1, col2, col3 = st.columns([1, 2, 1])
                with col2:
                    if st.button("🚀 Process Recorded Audio", type="primary", use_container_width=True):
                        # Create a file-like object
                        class AudioFile:
                            def __init__(self, data):
                                self.data = data
                            def getvalue(self):
                                return self.data.read() if hasattr(self.data, 'read') else self.data
                        
                        audio_file = AudioFile(audio_bytes)
                        process_audio(audio_file)
        except AttributeError:
            # Fallback for older Streamlit versions
            st.info("""
            💡 **Audio Recording Options:**
            
            **Option 1:** Use your phone or computer to record audio and upload the file above.
            
            **Option 2:** Install FFmpeg to enable in-browser recording:
            - Download from: https://www.gyan.dev/ffmpeg/builds/
            - Extract to C:\\ffmpeg
            - Add C:\\ffmpeg\\bin to your System PATH
            - Restart the application
            
            **Option 3:** Use online voice recorder tools (e.g., voice-recorder.com) and upload the file.
            """)
    
    with tab2:
        st.markdown("### Conversation History")
        
        if not st.session_state.conversation_history:
            st.info("No conversations yet. Start by uploading an audio file!")
        else:
            for i, conv in enumerate(reversed(st.session_state.conversation_history)):
                with st.expander(f"🗨️ Conversation {len(st.session_state.conversation_history) - i} - {conv['timestamp']}"):
                    st.markdown(f"**Language:** {conv['detected_language']}")
                    st.markdown(f"**Intent:** {conv['intent'].replace('_', ' ').title()}")
                    st.markdown(f"**Question:** {conv['transcript']}")
                    st.markdown(f"**Response:** {conv['answer']}")


def check_backend():
    """Check if backend is running"""
    try:
        response = requests.get(f"{BACKEND_URL}/health", timeout=5)
        return response.status_code == 200
    except Exception as e:
        return False


def process_audio(uploaded_file):
    """Process uploaded audio file"""
    with st.spinner("🎙️ Processing your request..."):
        # Create progress indicators
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        # Save file
        status_text.text("📁 Saving audio file...")
        progress_bar.progress(10)
        audio_path = save_uploaded_file(uploaded_file)
        time.sleep(0.5)
        
        # Transcription
        status_text.text("🎯 Transcribing audio...")
        progress_bar.progress(25)
        time.sleep(0.5)
        
        # Translation
        status_text.text("🌐 Translating text...")
        progress_bar.progress(40)
        time.sleep(0.5)
        
        # Intent detection
        status_text.text("🔍 Detecting intent...")
        progress_bar.progress(55)
        time.sleep(0.5)
        
        # RAG query
        status_text.text("📚 Searching knowledge base...")
        progress_bar.progress(70)
        time.sleep(0.5)
        
        # Generate response
        status_text.text("💡 Generating response...")
        progress_bar.progress(85)
        
        # Process through pipeline
        result = process_audio_pipeline(audio_path)
        
        if result:
            progress_bar.progress(100)
            status_text.text("✅ Processing complete!")
            time.sleep(0.5)
            
            # Clear progress indicators
            progress_bar.empty()
            status_text.empty()
            
            # Display results
            st.success("✅ Request processed successfully!")
            display_result(result)
            
            # Add to conversation history
            st.session_state.conversation_history.append({
                'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                'transcript': result['transcript'],
                'detected_language': result['detected_language'],
                'intent': result['intent'],
                'answer': result['answer']
            })
            
            # Clean up
            try:
                os.unlink(audio_path)
            except:
                pass
        else:
            progress_bar.empty()
            status_text.empty()
            st.error("❌ Failed to process audio. Please try again.")


if __name__ == "__main__":
    main()

