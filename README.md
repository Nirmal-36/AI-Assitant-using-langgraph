# 🤖 AI Assistant Cursor

A sophisticated AI-powered assistant that combines speech recognition, computer vision, and natural language processing to create an interactive, multimodal experience. Meet **Dora** - your witty, clever, and helpful AI companion that can see, hear, and respond naturally.

## Features

- **Voice Interaction**: Real-time speech-to-text conversion using Groq's Whisper model
- **Computer Vision**: Live webcam feed with AI-powered image analysis
- **Text-to-Speech**: Multiple TTS options (ElevenLabs and Google TTS)
- **Intelligent Agent**: Powered by Llama 3 70B model via LangChain and LangGraph
- **Web Interface**: Clean, responsive Gradio-based UI with live video streaming
- **Real-time Processing**: Continuous audio listening with immediate responses

## 🏗️ Architecture

The project consists of several modular components:

- **`main.py`**: Gradio web interface with webcam integration
- **`ai_agent.py`**: Core AI agent using LangChain/LangGraph with Groq LLM
- **`speech_to_text.py`**: Audio recording and transcription functionality
- **`text_to_speech.py`**: Voice synthesis with multiple provider options
- **`tools.py`**: Computer vision tools for image capture and analysis

## Getting Started

### Prerequisites

- Python 3.11+
- Webcam and microphone
- API keys for:
  - [Groq API](https://console.groq.com/) (for LLM and speech recognition)
  - [ElevenLabs API](https://elevenlabs.io/) (optional, for premium TTS)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/AI_assistant_cursor.git
   cd AI_assistant_cursor
   ```

2. **Install dependencies using uv (recommended)**
   ```bash
   pip install uv
   uv sync
   ```

   Or using pip:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   Create a `.env` file in the root directory:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ELEVENLABS_API_KEY=your_elevenlabs_api_key_here  # Optional
   ```

4. **Run the application**
   ```bash
   python main.py
   ```

   The application will launch on `http://localhost:7860`

## Usage

1. **Start the Application**: Run `python main.py` and open the web interface
2. **Enable Camera**: Click "Start Camera" to begin the live video feed
3. **Voice Interaction**: The app automatically listens for voice input - just start speaking!
4. **Visual Questions**: Ask questions about what the camera sees (e.g., "What do you see?", "How many people are in the room?")
5. **Exit**: Say "goodbye" to end the conversation

### Example Interactions

- "What's in front of me?"
- "How many objects do you see?"
- "Describe what you observe"
- "What colors are visible?"

## 🛠️ Technical Details

### Dependencies

- **AI/ML**: `langchain-groq`, `langgraph`, `groq`
- **Speech**: `speechrecognition`, `pydub`, `pyaudio`
- **TTS**: `elevenlabs`, `gtts`
- **Computer Vision**: `opencv-python`
- **Web Interface**: `gradio`
- **Utilities**: `python-dotenv`

### Models Used

- **LLM**: Llama 3 70B (via Groq)
- **Speech-to-Text**: Whisper Large V3 (via Groq)
- **Vision**: Llama 4 Maverick 17B (via Groq)
- **Text-to-Speech**: ElevenLabs API or Google TTS

### System Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Gradio UI     │────│   Main App       │────│   AI Agent      │
│   (Frontend)    │    │   (Orchestrator) │    │   (LangGraph)   │
└─────────────────┘    └──────────────────┘    └─────────────────┘
         │                       │                       │
         ├───────────────────────┼───────────────────────┤
         │                       │                       │
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│  Webcam     │    │ Speech-to-  │    │ Text-to-    │    │ Vision      │
│  Capture    │    │ Text        │    │ Speech      │    │ Analysis    │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
```

## 📁 Project Structure

```
AI_assistant_cursor/
├── main.py                 # Main application with Gradio interface
├── ai_agent.py            # AI agent implementation
├── speech_to_text.py      # Audio recording and transcription
├── text_to_speech.py      # Voice synthesis
├── tools.py               # Computer vision and image analysis
├── pyproject.toml         # Project configuration and dependencies
├── uv.lock                # Lock file for reproducible builds
├── test.ipynb            # Development notebook
├── .env                   # Environment variables (create this)
└── README.md              # This file
```

## Configuration

### Camera Settings
The application automatically detects and configures your camera with optimized settings:
- Resolution: 640x480
- Frame rate: 30 FPS
- Buffer size: Minimized for reduced latency

### Audio Settings
- Timeout: 20 seconds for phrase detection
- Ambient noise adjustment: 1 second calibration
- Format: MP3 at 128kbps

### AI Agent Personality
Dora is configured to be:
- Witty and conversational
- Proactive in using computer vision when needed
- Natural in presenting results
- Direct in taking actions without asking for permission

## 🚨 Troubleshooting

### Common Issues

1. **Camera not detected**
   - Ensure camera permissions are granted
   - Try running with different camera indices
   - Check if camera is being used by other applications

2. **Audio recording fails**
   - Verify microphone permissions
   - Install/update PyAudio: `pip install pyaudio`
   - On macOS: `brew install portaudio`

3. **API errors**
   - Verify your API keys in the `.env` file
   - Check API quotas and billing status
   - Ensure stable internet connection

4. **Dependencies issues**
   - Use Python 3.11+ as required
   - Consider using virtual environment
   - On macOS with M1/M2: may need specific OpenCV installation

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request


## Acknowledgments

- [Groq](https://groq.com/) for fast LLM inference and Whisper API
- [ElevenLabs](https://elevenlabs.io/) for high-quality text-to-speech
- [Gradio](https://gradio.app/) for the amazing web interface framework
- [LangChain](https://langchain.com/) for LLM orchestration tools


---

Your personal assistant that truly sees and hears you <3
