# Syfer - Advanced Voice Assistant

A powerful Python-based voice assistant powered by Llama 3.1, featuring speech recognition, text-to-speech, and intelligent function execution with YouTube integration.

## 🌟 Features

- 🎤 **Voice Recognition**: Advanced speech-to-text processing with Google Speech API
- 🔊 **Text-to-Speech**: Natural voice responses using gTTS and pygame
- 🧠 **Llama 3.1 Integration**: Powered by state-of-the-art local language model via Ollama
- 🎵 **YouTube Integration**: Direct video playback and music streaming
- ⏰ **Smart Functions**: Time, weather, calculations, reminders, and system control
- 🌐 **Web Interface**: Modern, responsive UI with real-time WebSocket communication
- 🎭 **Entertainment**: Jokes, music, videos, and interactive features
- 📁 **System Integration**: Application launching, file operations, and system monitoring
- 🚀 **Fast Response**: Optimized for quick local processing

## 🎯 Voice Commands

### 🎵 Music & Entertainment
- "Play Shape of You" → Direct YouTube video playback
- "Watch funny cat videos" → Auto-play popular content
- "Play Despacito on YouTube" → Instant music streaming
- "Tell me a joke" → AI-generated humor

### 🌐 Web & Applications
- "Open Google" → Launch websites instantly
- "Start Chrome" → Open applications
- "Launch Calculator" → System app control
- "Open Visual Studio Code" → Development tools

### 🔍 Search & Information
- "Search for Python tutorials" → Web search
- "Google machine learning" → Instant search results
- "What time is it?" → Current time
- "What's the weather like?" → Weather information

### 💻 System Control
- "Show system information" → CPU, RAM, disk usage
- "Open Task Manager" → System utilities
- "Launch Settings" → Windows settings

## 🚀 Quick Start

### Prerequisites
- Python 3.8+ (tested with Python 3.12)
- Windows 10/11 (primary support)
- Visual Studio 2022 or Visual C++ Build Tools
- Microphone for voice input

### Installation

1. **Clone the repository**:
```bash
git clone https://github.com/yourusername/syfer-voice-assistant.git
cd syfer-voice-assistant
```

2. **Install Ollama and Llama model**:
```bash
# Install Ollama (visit https://ollama.ai)
curl -fsSL https://ollama.ai/install.sh | sh

# For faster responses, use the mini model
ollama pull phi3:mini

# Or use the full model for better quality
ollama pull llama3.1:8b
```

3. **Install Python dependencies**:
```bash
# Install pipwin for PyAudio (Windows)
pip install pipwin
pipwin install pyaudio

# Install remaining dependencies
pip install -r requirements.txt
```

4. **Start Ollama service**:
```bash
ollama serve
```

5. **Run Syfer**:
```bash
python app.py
```

6. **Open your browser** and navigate to `http://localhost:8000`

## 📦 Dependencies

```txt
fastapi==0.104.1          # Web framework
uvicorn==0.24.0           # ASGI server
websockets==12.0          # Real-time communication
speechrecognition==3.10.0 # Voice recognition
pyaudio==0.2.11          # Audio input/output
pyttsx3==2.90            # Text-to-speech (backup)
gtts==2.4.0              # Google Text-to-Speech
pygame==2.5.2            # Audio playback
ollama==0.1.7            # Llama model integration
psutil==5.9.6            # System monitoring
python-multipart==0.0.6  # File uploads
jinja2==3.1.2            # Template engine
aiofiles==23.2.0         # Async file operations
```

## ⚙️ Configuration

### Model Selection
Edit `llama_client.py` to change the AI model:

```python
def __init__(self, model_name="phi3:mini"):  # Fast responses
# or
def __init__(self, model_name="llama3.1:8b"):  # Better quality
```

### Voice Settings
Modify speech settings in `voice_assistant.py`:

```python
def setup_tts(self):
    # Adjust speech rate and volume
    self.tts_engine.setProperty('rate', 180)
    self.tts_engine.setProperty('volume', 0.9)
```

### YouTube Integration
Add more popular videos in `function_handler.py`:

```python
popular_content = {
    "your_song": "youtube_video_id",
    # Add more mappings
}
```

## 🏗️ Architecture

```
syfer-voice-assistant/
├── app.py                 # FastAPI main application & WebSocket handler
├── voice_assistant.py     # Core voice processing & speech synthesis
├── llama_client.py        # Ollama integration & function detection
├── function_handler.py    # Smart function implementations
├── requirements.txt       # Python dependencies
├── static/
│   ├── index.html        # Web interface
│   ├── style.css         # Modern UI styling
│   ├── script.js         # Frontend JavaScript & WebSocket
│   └── ai.png           # Assistant avatar
├── .github/
│   └── workflows/
│       └── ci.yml        # GitHub Actions CI/CD
└── README.md             # This file
```

## 🔧 API Reference

### WebSocket Endpoints
- `ws://localhost:8000/ws` - Real-time voice/text communication

### HTTP Endpoints
- `GET /` - Main web interface
- `GET /health` - Health check endpoint

### Message Format
```json
{
  "type": "voice|text",
  "content": "user message",
  "timestamp": "2024-01-01T00:00:00Z"
}
```

## 🐛 Troubleshooting

### PyAudio Installation Issues
```bash
# Windows with Visual Studio
pip install pipwin
pipwin install pyaudio

# Alternative: Use Developer Command Prompt
# Open "Developer Command Prompt for VS 2022"
pip install pyaudio
```

### Ollama Connection Problems
```bash
# Check if Ollama is running
ollama list

# Start Ollama service
ollama serve

# Verify model installation
ollama run phi3:mini
```

### Microphone Not Working
- Check Windows microphone permissions
- Ensure no other apps are using the microphone
- Test with: `python -c "import speech_recognition as sr; print(sr.Microphone.list_microphone_names())"`

### Slow Response Times
- Use `phi3:mini` model for faster responses
- Ensure Ollama service is running
- Check system resources (RAM/CPU usage)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit changes: `git commit -m 'Add amazing feature'`
4. Push to branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

### Development Setup
```bash
# Clone your fork
git clone https://github.com/yourusername/syfer-voice-assistant.git

# Install development dependencies
pip install -r requirements-dev.txt

# Run tests
python -m pytest tests/

# Format code
black . && isort .
```

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Ollama](https://ollama.ai) - Local LLM infrastructure
- [Google Speech Recognition](https://cloud.google.com/speech-to-text) - Voice recognition API
- [FastAPI](https://fastapi.tiangolo.com) - Modern web framework
- [gTTS](https://github.com/pndurette/gTTS) - Google Text-to-Speech
- Open source community for inspiration and contributions

## 📊 Performance

- **Response Time**: 2-5 seconds (phi3:mini) | 5-15 seconds (llama3.1:8b)
- **Memory Usage**: ~2GB RAM (phi3:mini) | ~8GB RAM (llama3.1:8b)
- **Supported Platforms**: Windows 10/11 (primary), macOS, Linux
- **Voice Recognition**: Google Speech API (requires internet)
- **Text-to-Speech**: Local gTTS + pygame (offline capable)

---

**Made with ❤️ for the AI community**

*Star ⭐ this repo if you find it useful!*

