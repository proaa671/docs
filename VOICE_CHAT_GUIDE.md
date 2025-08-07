# 🎤 Hydra AI Assistant - Voice Chat Guide

## 🌟 Voice Chat Features Added

### ✅ What's Been Implemented

1. **🎯 Wake Word Detection**
   - Listens for "Hydra", "Hey Hydra", or "OK Hydra"
   - Activates conversation mode when detected
   - Automatic timeout and return to listening mode

2. **💬 Conversational AI**
   - Natural language processing and responses
   - Context-aware conversations
   - Personality and helpful responses
   - Jokes, time/date queries, and general chat

3. **🎤 Voice Command Processing**
   - System commands: "take photo", "list files", "system info"
   - Conversational queries: "hello", "what time is it?"
   - Intelligent command routing and execution

4. **🔊 Text-to-Speech Integration**
   - Speaks responses back to user
   - Configurable voice settings (rate, volume, voice)
   - Fallback to text output when TTS unavailable

5. **👂 Speech Recognition**
   - Continuous listening with timeout management
   - Ambient noise adjustment
   - Error handling for unclear speech

6. **📱 Mobile API Integration**
   - Voice chat endpoints for mobile apps
   - RESTful API for voice interactions
   - Easy integration with Flutter/React Native

## 🚀 How to Use Voice Chat

### Basic Voice Interaction

1. **Start the voice chat system:**
   ```bash
   python hydra_voice_chat.py
   ```

2. **Say a wake word:**
   - "Hey Hydra"
   - "Hydra"
   - "OK Hydra"

3. **Have a conversation:**
   - Ask questions: "What time is it?"
   - Give commands: "Take a photo"
   - Chat naturally: "How are you?"

4. **End conversation:**
   - Say "goodbye", "bye", or "exit"
   - Or wait for timeout (30 seconds of silence)

### Voice Commands Available

#### System Commands
- **"Take a photo"** - Captures image with camera
- **"List files"** - Shows files in current directory
- **"System info"** - Displays system information
- **"Check network"** - Tests network connectivity
- **"Create file"** - Creates a new file

#### Conversational Queries
- **"Hello"** - Greeting and introduction
- **"What time is it?"** - Current time
- **"What date is it?"** - Current date
- **"Tell me a joke"** - Random programming joke
- **"What can you do?"** - List of capabilities
- **"Who are you?"** - Assistant introduction
- **"Thank you"** - Polite acknowledgment

### Programming Interface

```python
from hydra_voice_chat import HydraVoiceChat

# Initialize voice chat
voice_chat = HydraVoiceChat()

# Start voice interaction
await voice_chat.start_voice_chat()
```

### Mobile API Usage

```javascript
// Start voice conversation
const response = await fetch('/voice/conversation', {
    method: 'POST'
});

// Send text for voice response
const chatResponse = await fetch('/voice/chat', {
    method: 'POST',
    body: 'text=Hello Hydra'
});
```

## 🔧 Installation & Setup

### Required Dependencies

```bash
# Core voice dependencies
pip install speechrecognition pyttsx3 pyaudio

# System-specific audio libraries
# Linux:
sudo apt-get install portaudio19-dev python3-pyaudio

# macOS:
brew install portaudio
```

### Configuration

Voice settings in `hydra_config.json`:

```json
{
  "voice_settings": {
    "voice_rate": 150,
    "voice_volume": 0.8,
    "voice_id": 0,
    "listen_timeout": 5.0,
    "phrase_timeout": 3.0
  },
  "wake_words": ["hydra", "hey hydra", "ok hydra"],
  "conversation_timeout": 30.0
}
```

## 🧪 Testing Voice Features

### Test Scripts Available

1. **`voice_chat_demo.py`** - Complete voice interaction demo
2. **`test_voice_logic.py`** - Test AI logic without audio
3. **`test_hydra.py`** - Full system tests including voice

### Demo Options

```bash
# Run voice chat demo
python voice_chat_demo.py

# Test AI conversation logic
python test_voice_logic.py

# Full system test
python test_hydra.py
```

## 🏗️ Architecture Overview

### Voice Processing Pipeline

1. **Audio Input** → Speech Recognition → Text
2. **Text Processing** → AI Analysis → Response Generation
3. **Response Output** → Text-to-Speech → Audio Output

### Key Components

- **`VoiceProcessor`** - Handles speech recognition and TTS
- **`AIProcessor`** - Manages conversation and AI responses
- **`HydraVoiceChat`** - Main voice chat coordinator
- **`HydraAIAssistant`** - Core assistant with voice integration

### Integration Points

- **Wake Word Detection** - Activates conversation mode
- **Command Routing** - Directs to system tasks or conversation
- **Response Generation** - AI-powered or template-based responses
- **Audio Feedback** - Spoken confirmations and responses

## 📱 Mobile App Integration

### Flutter Example

```dart
class HydraVoiceChat {
  final HydraAIClient client;
  
  Future<void> startVoiceChat(String text) async {
    final response = await client.voiceChat(text);
    // Handle spoken response
  }
}
```

### React Native Example

```javascript
class HydraVoiceChat {
  async startVoiceChat(text) {
    const response = await this.client.voiceChat(text);
    // Handle spoken response
  }
}
```

## 🔍 Troubleshooting

### Common Issues

1. **"Voice dependencies not available"**
   - Install: `pip install speechrecognition pyttsx3 pyaudio`
   - Check system audio libraries

2. **"Microphone not detected"**
   - Check microphone permissions
   - Verify hardware connection
   - Test with other audio applications

3. **"Speech recognition not working"**
   - Check internet connection (Google Speech API)
   - Speak clearly and close to microphone
   - Reduce background noise

4. **"Text-to-speech not working"**
   - Check audio output settings
   - Verify TTS engine installation
   - Try different voice settings

### Debug Mode

```python
# Enable debug logging
voice_chat = HydraVoiceChat()
voice_chat.logger.setLevel(logging.DEBUG)
```

## 🎯 Advanced Features

### Custom Wake Words

```json
{
  "wake_words": ["jarvis", "computer", "assistant"]
}
```

### Voice Personality

Customize responses by modifying the `_generate_conversational_response` method:

```python
async def _generate_conversational_response(self, user_input: str) -> str:
    # Add your custom personality and responses
    return "Your custom response here"
```

### Multi-language Support

```json
{
  "supported_languages": ["en-US", "es-ES", "fr-FR"],
  "voice_settings": {
    "language": "en-US"
  }
}
```

## 🚀 Future Enhancements

### Planned Features
- **Offline Speech Recognition** - Local processing without internet
- **Voice Training** - Personalized voice recognition
- **Emotion Detection** - Respond to user emotional state
- **Multi-turn Conversations** - Context-aware dialogue
- **Voice Shortcuts** - Custom voice macros

### Integration Opportunities
- **Smart Home Control** - Voice-controlled IoT devices
- **Calendar Integration** - Voice scheduling and reminders
- **Email/Messages** - Voice composition and reading
- **Navigation** - Voice-guided directions

## 📊 Performance Notes

### Optimizations
- **Streaming Recognition** - Real-time speech processing
- **Voice Activity Detection** - Efficient listening modes
- **Response Caching** - Faster common query responses
- **Background Processing** - Non-blocking voice operations

### Resource Usage
- **Memory**: ~20MB additional for voice components
- **CPU**: Minimal when idle, moderate during processing
- **Network**: Required for cloud speech recognition
- **Audio**: Continuous microphone access when active

---

## 🎉 Conclusion

The Hydra AI Assistant now includes comprehensive voice chat capabilities, enabling natural voice-to-voice interaction with your mobile device. The system provides:

- ✅ **Natural Conversation** - Talk to your AI assistant like a human
- ✅ **Voice Commands** - Control device functions with speech
- ✅ **Wake Word Activation** - Hands-free operation
- ✅ **Mobile Integration** - Easy API for mobile apps
- ✅ **Extensible Architecture** - Add custom voice features

**Ready to start talking to your AI assistant? Try it now!** 🎤🤖

```bash
python hydra_voice_chat.py
# Say "Hey Hydra" and start chatting!
```