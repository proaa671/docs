# 🐍 Hydra AI Assistant

A comprehensive Python AI assistant designed for mobile applications, capable of performing various device tasks through voice commands, API calls, and automated workflows.

## 🌟 Features

### Core Capabilities
- **🎤 Voice Recognition & Synthesis** - Natural language interaction with wake word detection
- **💬 Voice Chat** - Full conversational AI with voice-to-voice interaction
- **📷 Camera Integration** - Photo capture and image analysis
- **📁 File Management** - Create, read, update, delete files
- **🌐 Network Operations** - Connectivity checks and web requests
- **🤖 AI Processing** - Text analysis and intelligent responses
- **⚡ Task Automation** - Scheduled and triggered task execution
- **🔧 Device Control** - System information and device management

### Advanced Features
- **🔌 Plugin System** - Extensible architecture for custom functionality
- **📱 Mobile API** - RESTful API for mobile app integration
- **🎯 Task Queue Management** - Asynchronous task processing
- **🔒 Security Controls** - Safe command execution with permissions
- **📊 Comprehensive Logging** - Detailed activity tracking
- **🌍 Multi-language Support** - Configurable language settings

## 🚀 Quick Start

### Installation

1. **Clone or download the project files**
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the assistant:**
   ```bash
   # Basic assistant
   python hydra_ai_assistant.py
   
   # Voice chat mode
   python hydra_voice_chat.py
   
   # Voice chat demo
   python voice_chat_demo.py
   ```

### Basic Usage

```python
from hydra_ai_assistant import HydraAIAssistant, Task, TaskType
import asyncio

async def main():
    # Initialize assistant
    assistant = HydraAIAssistant()
    
    # Start assistant
    await assistant.start()
    
    # Create a task
    task = Task(
        id="example_task",
        type=TaskType.SYSTEM_INFO,
        description="Get system information",
        parameters={}
    )
    
    # Add task to queue
    await assistant.add_task(task)
    
    # Keep running
    await asyncio.sleep(5)
    
    # Stop assistant
    await assistant.stop()

if __name__ == "__main__":
    asyncio.run(main())
```

## 🎤 Voice Chat Features

### Wake Word Detection
The assistant listens for wake words to activate conversation mode:
- "Hydra"
- "Hey Hydra" 
- "OK Hydra"

### Voice Commands
```bash
# System commands
"Take a photo"
"List files"
"System info"
"Check network"
"Create file"

# Conversational
"Hello"
"What time is it?"
"Tell me a joke"
"What can you do?"
"Thank you"
```

### Voice Chat Usage
```python
from hydra_voice_chat import HydraVoiceChat

# Initialize voice chat
voice_chat = HydraVoiceChat()

# Start voice interaction
await voice_chat.start_voice_chat()
```

### Voice API Endpoints
- **POST** `/voice/speak` - Text-to-speech
- **POST** `/voice/listen` - Speech recognition
- **POST** `/voice/chat` - Voice conversation
- **POST** `/voice/conversation` - Start conversation mode

## 📋 Task Types

### System Information
```python
task = Task(
    id="sys_info",
    type=TaskType.SYSTEM_INFO,
    description="Get system information",
    parameters={}
)
```

### File Management
```python
# List files
task = Task(
    id="list_files",
    type=TaskType.FILE_MANAGEMENT,
    description="List files",
    parameters={"action": "list", "path": "."}
)

# Create file
task = Task(
    id="create_file",
    type=TaskType.FILE_MANAGEMENT,
    description="Create file",
    parameters={
        "action": "create",
        "filename": "example.txt",
        "content": "Hello World!"
    }
)
```

### Camera Operations
```python
# Capture photo
task = Task(
    id="take_photo",
    type=TaskType.CAMERA,
    description="Capture photo",
    parameters={"action": "capture"}
)

# Analyze image
task = Task(
    id="analyze_image",
    type=TaskType.CAMERA,
    description="Analyze image",
    parameters={"action": "analyze", "filename": "photo.jpg"}
)
```

### Voice Operations
```python
# Text-to-speech
task = Task(
    id="speak",
    type=TaskType.AUDIO,
    description="Speak text",
    parameters={"action": "speak", "text": "Hello from Hydra!"}
)

# Voice recognition
task = Task(
    id="listen",
    type=TaskType.AUDIO,
    description="Listen for voice",
    parameters={"action": "listen"}
)
```

### AI Processing
```python
# Text analysis
task = Task(
    id="analyze_text",
    type=TaskType.AI_PROCESSING,
    description="Analyze text",
    parameters={
        "action": "analyze_text",
        "text": "Your text here"
    }
)

# Generate response
task = Task(
    id="ai_chat",
    type=TaskType.AI_PROCESSING,
    description="Chat with AI",
    parameters={
        "action": "generate_response",
        "prompt": "Hello AI"
    }
)
```

## 🔌 Plugin System

### Creating a Plugin

```python
from hydra_plugins import HydraPlugin, PluginInfo
from hydra_ai_assistant import Task
from typing import Dict, List, Any

class MyPlugin(HydraPlugin):
    def get_info(self) -> PluginInfo:
        return PluginInfo(
            name="My Plugin",
            version="1.0.0",
            description="My custom plugin",
            author="Your Name",
            dependencies=[]
        )
    
    async def initialize(self, assistant) -> bool:
        self.assistant = assistant
        return True
    
    async def handle_task(self, task: Task) -> Dict[str, Any]:
        # Your plugin logic here
        return {"result": "success"}
    
    def get_supported_task_types(self) -> List[str]:
        return ["my_task_type"]
```

### Using Plugins

```python
from hydra_plugins import PluginManager

# Initialize plugin manager
plugin_manager = PluginManager()

# Load plugins
await plugin_manager.load_plugins()

# Handle task with plugins
result = await plugin_manager.handle_task(task)
```

## 📱 Mobile API Integration

### Starting the API Server

```python
from hydra_mobile_interface import HydraMobileAPI
from hydra_ai_assistant import HydraAIAssistant

# Initialize
assistant = HydraAIAssistant()
mobile_api = HydraMobileAPI(assistant)

# Start server
await mobile_api.start_server(host="0.0.0.0", port=12000)
```

### API Endpoints

- **GET** `/health` - Health check
- **POST** `/tasks` - Create new task
- **GET** `/tasks/{id}` - Get task result
- **POST** `/voice/speak` - Text-to-speech
- **POST** `/voice/listen` - Voice recognition
- **POST** `/camera/capture` - Capture photo
- **GET** `/system/info` - System information
- **GET** `/files` - List files
- **GET** `/network/status` - Network status
- **POST** `/ai/analyze` - Analyze text
- **POST** `/ai/chat` - Chat with AI

### Flutter Integration

```dart
import 'package:http/http.dart' as http;
import 'dart:convert';

class HydraAIClient {
  final String baseUrl;
  
  HydraAIClient({required this.baseUrl});
  
  Future<Map<String, dynamic>> speakText(String text) async {
    final response = await http.post(
      Uri.parse('$baseUrl/voice/speak?text=${Uri.encodeComponent(text)}'),
    );
    return jsonDecode(response.body);
  }
  
  Future<Map<String, dynamic>> capturePhoto() async {
    final response = await http.post(
      Uri.parse('$baseUrl/camera/capture'),
    );
    return jsonDecode(response.body);
  }
}
```

### React Native Integration

```javascript
class HydraAIClient {
  constructor(baseUrl) {
    this.baseUrl = baseUrl;
  }
  
  async speakText(text) {
    const response = await fetch(`${this.baseUrl}/voice/speak?text=${encodeURIComponent(text)}`, {
      method: 'POST',
    });
    return await response.json();
  }
  
  async capturePhoto() {
    const response = await fetch(`${this.baseUrl}/camera/capture`, {
      method: 'POST',
    });
    return await response.json();
  }
}
```

## ⚙️ Configuration

### Configuration File (`hydra_config.json`)

```json
{
  "voice_enabled": true,
  "camera_enabled": true,
  "ai_model": "gpt-3.5-turbo",
  "log_level": "INFO",
  "max_concurrent_tasks": 5,
  "task_timeout": 300,
  "supported_languages": ["en-US", "es-ES", "fr-FR"],
  "device_permissions": {
    "camera": true,
    "microphone": true,
    "storage": true,
    "network": true,
    "location": false
  },
  "security_settings": {
    "require_confirmation": true,
    "safe_mode": true,
    "allowed_commands": ["system_info", "file_list", "camera_capture"],
    "blocked_commands": ["system_shutdown", "file_delete_all"]
  }
}
```

### Environment Variables

```bash
# Optional API keys
export OPENAI_API_KEY="your_openai_key"
export WEATHER_API_KEY="your_weather_key"

# Configuration
export HYDRA_CONFIG_PATH="/path/to/config.json"
export HYDRA_LOG_LEVEL="INFO"
```

## 🎮 Demo & Testing

### Run the Demo

```bash
python hydra_demo.py
```

### Available Demo Modes

1. **Basic Functionality** - Core features demonstration
2. **Plugin System** - Plugin loading and execution
3. **Mobile API** - API server and client examples
4. **Interactive Mode** - Command-line interaction
5. **All Demos** - Complete feature showcase

### CLI Commands

```bash
# Start interactive mode
python hydra_ai_assistant.py

# Available commands:
Hydra> system info
Hydra> take photo
Hydra> list files
Hydra> speak Hello World
Hydra> quit
```

## 🔧 Development

### Project Structure

```
hydra-ai-assistant/
├── hydra_ai_assistant.py      # Main assistant class
├── hydra_mobile_interface.py  # Mobile API interface
├── hydra_plugins.py           # Plugin system
├── hydra_config.json          # Configuration file
├── hydra_demo.py             # Demo script
├── requirements.txt          # Dependencies
├── plugins/                  # Plugin directory
│   ├── weather_plugin.py     # Weather plugin
│   └── calculator_plugin.py  # Calculator plugin
└── README.md                 # This file
```

### Adding New Task Types

1. **Extend TaskType enum:**
   ```python
   class TaskType(Enum):
       YOUR_TASK = "your_task"
   ```

2. **Add task handler:**
   ```python
   async def _handle_your_task(self, task: Task) -> Dict[str, Any]:
       # Implementation here
       return {"result": "success"}
   ```

3. **Register handler:**
   ```python
   self.task_handlers[TaskType.YOUR_TASK] = self._handle_your_task
   ```

### Creating Custom Plugins

1. **Create plugin file in `plugins/` directory**
2. **Inherit from `HydraPlugin`**
3. **Implement required methods**
4. **Plugin will be auto-loaded on startup**

## 📦 Dependencies

### Core Dependencies
- `asyncio` - Asynchronous programming
- `logging` - Logging functionality
- `json` - JSON handling
- `datetime` - Date/time operations
- `typing` - Type hints
- `dataclasses` - Data structures
- `enum` - Enumerations

### Optional Dependencies
- `openai>=1.0.0` - OpenAI API integration
- `speechrecognition>=3.10.0` - Voice recognition
- `pyttsx3>=2.90` - Text-to-speech
- `opencv-python>=4.8.0` - Computer vision
- `pillow>=10.0.0` - Image processing
- `requests>=2.31.0` - HTTP requests
- `numpy>=1.24.0` - Numerical computing
- `psutil>=5.9.0` - System monitoring
- `fastapi>=0.100.0` - Web API framework
- `uvicorn>=0.23.0` - ASGI server

## 🔒 Security Considerations

### Safe Mode
- Commands are filtered through allow/block lists
- Dangerous operations require confirmation
- File system access is restricted
- Network operations are monitored

### Permissions
- Camera access control
- Microphone access control
- Storage access control
- Network access control
- Location access control

### Best Practices
- Always validate input parameters
- Use secure API endpoints
- Implement proper authentication
- Monitor system resources
- Log all activities

## 🐛 Troubleshooting

### Common Issues

1. **Voice recognition not working:**
   - Check microphone permissions
   - Install `pyaudio`: `pip install pyaudio`
   - Verify microphone hardware

2. **Camera not accessible:**
   - Check camera permissions
   - Ensure camera is not used by other apps
   - Install OpenCV properly

3. **Plugin loading errors:**
   - Check plugin syntax
   - Verify plugin dependencies
   - Check plugin directory path

4. **API server not starting:**
   - Check port availability
   - Verify FastAPI installation
   - Check firewall settings

### Debug Mode

```python
# Enable debug logging
assistant = HydraAIAssistant()
assistant.logger.setLevel(logging.DEBUG)
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

### Plugin Development Guidelines
- Follow the plugin interface
- Include comprehensive error handling
- Add proper logging
- Document your plugin
- Test thoroughly

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- OpenAI for AI capabilities
- Speech recognition libraries
- Computer vision libraries
- FastAPI for web framework
- All contributors and testers

## 📞 Support

For support, questions, or feature requests:
- Create an issue in the repository
- Check the documentation
- Review the demo examples
- Test with the provided scripts

---

**Hydra AI Assistant** - Empowering mobile devices with intelligent automation! 🚀🤖📱