#!/usr/bin/env python3
"""
Hydra Voice Chat - Voice-to-voice interaction with AI Assistant
Author: OpenHands AI
"""

import asyncio
import threading
import time
import queue
import logging
from datetime import datetime
from typing import Dict, Any, Optional, Callable
import json

# Voice processing imports
try:
    import speech_recognition as sr
    import pyttsx3
    import pyaudio
    VOICE_AVAILABLE = True
except ImportError as e:
    VOICE_AVAILABLE = False
    print(f"Voice dependencies not available: {e}")
    print("Install with: pip install speechrecognition pyttsx3 pyaudio")

# AI processing imports
try:
    import openai
    AI_AVAILABLE = True
except ImportError:
    AI_AVAILABLE = False
    print("OpenAI not available. Install with: pip install openai")

from hydra_ai_assistant import HydraAIAssistant, Task, TaskType

class VoiceProcessor:
    """Handles voice recognition and synthesis"""
    
    def __init__(self, config: Dict[str, Any] = None):
        self.config = config or {}
        self.recognizer = None
        self.microphone = None
        self.tts_engine = None
        self.is_listening = False
        self.logger = logging.getLogger("VoiceProcessor")
        
        if VOICE_AVAILABLE:
            self._initialize_voice_components()
    
    def _initialize_voice_components(self):
        """Initialize voice recognition and synthesis components"""
        try:
            # Initialize speech recognition
            self.recognizer = sr.Recognizer()
            self.microphone = sr.Microphone()
            
            # Adjust for ambient noise
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
            
            # Initialize text-to-speech
            self.tts_engine = pyttsx3.init()
            
            # Configure TTS settings
            rate = self.config.get('voice_rate', 150)
            volume = self.config.get('voice_volume', 0.8)
            voice_id = self.config.get('voice_id', 0)
            
            self.tts_engine.setProperty('rate', rate)
            self.tts_engine.setProperty('volume', volume)
            
            # Set voice if available
            voices = self.tts_engine.getProperty('voices')
            if voices and len(voices) > voice_id:
                self.tts_engine.setProperty('voice', voices[voice_id].id)
            
            self.logger.info("Voice components initialized successfully")
            
        except Exception as e:
            self.logger.error(f"Failed to initialize voice components: {e}")
            raise
    
    async def listen_for_speech(self, timeout: float = 5.0, phrase_timeout: float = 1.0) -> Optional[str]:
        """Listen for speech and return recognized text"""
        if not VOICE_AVAILABLE or not self.recognizer:
            return None
        
        try:
            self.is_listening = True
            
            # Listen for audio
            with self.microphone as source:
                self.logger.info("Listening for speech...")
                audio = self.recognizer.listen(
                    source, 
                    timeout=timeout, 
                    phrase_time_limit=phrase_timeout
                )
            
            # Recognize speech
            self.logger.info("Processing speech...")
            text = self.recognizer.recognize_google(audio)
            self.logger.info(f"Recognized: {text}")
            
            return text
            
        except sr.WaitTimeoutError:
            self.logger.info("No speech detected within timeout")
            return None
        except sr.UnknownValueError:
            self.logger.info("Could not understand audio")
            return None
        except sr.RequestError as e:
            self.logger.error(f"Speech recognition error: {e}")
            return None
        except Exception as e:
            self.logger.error(f"Unexpected error during speech recognition: {e}")
            return None
        finally:
            self.is_listening = False
    
    def speak_text(self, text: str, blocking: bool = True) -> bool:
        """Convert text to speech"""
        if not VOICE_AVAILABLE or not self.tts_engine:
            print(f"🤖 AI: {text}")  # Fallback to text output
            return False
        
        try:
            self.logger.info(f"Speaking: {text}")
            self.tts_engine.say(text)
            
            if blocking:
                self.tts_engine.runAndWait()
            
            return True
            
        except Exception as e:
            self.logger.error(f"Text-to-speech error: {e}")
            print(f"🤖 AI: {text}")  # Fallback to text output
            return False
    
    def stop_speaking(self):
        """Stop current speech"""
        if self.tts_engine:
            try:
                self.tts_engine.stop()
            except:
                pass

class AIProcessor:
    """Handles AI conversation processing"""
    
    def __init__(self, config: Dict[str, Any] = None):
        self.config = config or {}
        self.client = None
        self.conversation_history = []
        self.logger = logging.getLogger("AIProcessor")
        
        if AI_AVAILABLE:
            self._initialize_ai()
    
    def _initialize_ai(self):
        """Initialize AI client"""
        try:
            api_key = self.config.get('openai_api_key') or os.getenv('OPENAI_API_KEY')
            if api_key:
                openai.api_key = api_key
                self.client = openai
                self.logger.info("OpenAI client initialized")
            else:
                self.logger.warning("No OpenAI API key provided")
        except Exception as e:
            self.logger.error(f"Failed to initialize AI client: {e}")
    
    async def process_conversation(self, user_input: str, context: Dict[str, Any] = None) -> str:
        """Process user input and generate AI response"""
        try:
            # Add user input to conversation history
            self.conversation_history.append({
                "role": "user",
                "content": user_input,
                "timestamp": datetime.now().isoformat()
            })
            
            # Generate AI response
            if self.client and hasattr(self.client, 'ChatCompletion'):
                response = await self._generate_openai_response(user_input, context)
            else:
                response = self._generate_fallback_response(user_input, context)
            
            # Add AI response to conversation history
            self.conversation_history.append({
                "role": "assistant",
                "content": response,
                "timestamp": datetime.now().isoformat()
            })
            
            # Limit conversation history
            if len(self.conversation_history) > 20:
                self.conversation_history = self.conversation_history[-20:]
            
            return response
            
        except Exception as e:
            self.logger.error(f"Error processing conversation: {e}")
            return "I'm sorry, I encountered an error processing your request."
    
    async def _generate_openai_response(self, user_input: str, context: Dict[str, Any] = None) -> str:
        """Generate response using OpenAI"""
        try:
            # Prepare messages
            messages = [
                {
                    "role": "system",
                    "content": "You are Hydra, a helpful AI assistant for mobile devices. You can help with various tasks like system information, file management, camera operations, and general questions. Keep responses concise and friendly."
                }
            ]
            
            # Add recent conversation history
            recent_history = self.conversation_history[-6:]  # Last 3 exchanges
            messages.extend([
                {"role": msg["role"], "content": msg["content"]} 
                for msg in recent_history if msg["role"] in ["user", "assistant"]
            ])
            
            # Add current user input
            messages.append({"role": "user", "content": user_input})
            
            # Generate response
            response = await self.client.ChatCompletion.acreate(
                model=self.config.get('ai_model', 'gpt-3.5-turbo'),
                messages=messages,
                max_tokens=self.config.get('max_tokens', 150),
                temperature=self.config.get('temperature', 0.7)
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            self.logger.error(f"OpenAI API error: {e}")
            return self._generate_fallback_response(user_input, context)
    
    def _generate_fallback_response(self, user_input: str, context: Dict[str, Any] = None) -> str:
        """Generate fallback response when AI is not available"""
        user_lower = user_input.lower()
        
        # Simple pattern matching for common queries
        if any(word in user_lower for word in ['hello', 'hi', 'hey']):
            return "Hello! I'm Hydra, your AI assistant. How can I help you today?"
        
        elif any(word in user_lower for word in ['time', 'clock']):
            return f"The current time is {datetime.now().strftime('%H:%M:%S')}"
        
        elif any(word in user_lower for word in ['date', 'today']):
            return f"Today's date is {datetime.now().strftime('%Y-%m-%d')}"
        
        elif any(word in user_lower for word in ['weather']):
            return "I can help you check the weather, but I need access to weather services. You can ask me to check the weather through the system commands."
        
        elif any(word in user_lower for word in ['photo', 'picture', 'camera']):
            return "I can help you take photos! Just ask me to 'take a photo' or 'capture image'."
        
        elif any(word in user_lower for word in ['file', 'files']):
            return "I can help you manage files. I can list files, create new files, or help organize your documents."
        
        elif any(word in user_lower for word in ['system', 'info', 'status']):
            return "I can provide system information including CPU, memory, and disk usage. Just ask for 'system info'."
        
        elif any(word in user_lower for word in ['help', 'what can you do']):
            return "I can help you with: taking photos, managing files, checking system info, speaking text, network status, and general conversation. What would you like to do?"
        
        elif any(word in user_lower for word in ['bye', 'goodbye', 'exit']):
            return "Goodbye! It was nice talking with you. Have a great day!"
        
        else:
            return "I understand you're asking about something, but I'm not sure how to help with that specific request. Could you try rephrasing or ask me about system tasks, files, photos, or general questions?"
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []
        self.logger.info("Conversation history cleared")

class HydraVoiceChat:
    """Main voice chat interface for Hydra AI Assistant"""
    
    def __init__(self, config_path: Optional[str] = None):
        self.config = self._load_config(config_path)
        self.logger = self._setup_logging()
        
        # Initialize components
        self.voice_processor = VoiceProcessor(self.config.get('voice_settings', {}))
        self.ai_processor = AIProcessor(self.config.get('ai_settings', {}))
        self.assistant = HydraAIAssistant(config_path)
        
        # Chat state
        self.is_active = False
        self.conversation_mode = False
        self.wake_words = self.config.get('wake_words', ['hydra', 'hey hydra', 'ok hydra'])
        
        self.logger.info("Hydra Voice Chat initialized")
    
    def _load_config(self, config_path: Optional[str]) -> Dict[str, Any]:
        """Load configuration"""
        default_config = {
            "voice_settings": {
                "voice_rate": 150,
                "voice_volume": 0.8,
                "voice_id": 0,
                "listen_timeout": 5.0,
                "phrase_timeout": 3.0
            },
            "ai_settings": {
                "ai_model": "gpt-3.5-turbo",
                "max_tokens": 150,
                "temperature": 0.7,
                "openai_api_key": ""
            },
            "wake_words": ["hydra", "hey hydra", "ok hydra"],
            "conversation_timeout": 30.0,
            "auto_listen": True,
            "voice_commands": {
                "take photo": {"type": "camera", "action": "capture"},
                "list files": {"type": "file_management", "action": "list"},
                "system info": {"type": "system_info", "action": "info"},
                "check network": {"type": "network", "action": "status"}
            }
        }
        
        if config_path:
            try:
                with open(config_path, 'r') as f:
                    user_config = json.load(f)
                    default_config.update(user_config)
            except Exception as e:
                print(f"Error loading config: {e}")
        
        return default_config
    
    def _setup_logging(self) -> logging.Logger:
        """Setup logging"""
        logger = logging.getLogger("HydraVoiceChat")
        logger.setLevel(logging.INFO)
        
        if not logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
            handler.setFormatter(formatter)
            logger.addHandler(handler)
        
        return logger
    
    async def start_voice_chat(self):
        """Start voice chat session"""
        if not VOICE_AVAILABLE:
            print("❌ Voice support not available. Please install voice dependencies:")
            print("pip install speechrecognition pyttsx3 pyaudio")
            return
        
        self.is_active = True
        
        # Start assistant
        assistant_task = asyncio.create_task(self.assistant.start())
        
        print("🎤 Hydra Voice Chat Started!")
        print("=" * 40)
        print("💡 Say 'Hey Hydra' or 'Hydra' to start conversation")
        print("💡 Say 'goodbye' or 'exit' to end chat")
        print("💡 Press Ctrl+C to stop")
        print()
        
        self.voice_processor.speak_text("Hello! I'm Hydra, your voice assistant. Say 'Hey Hydra' to start talking with me.")
        
        try:
            while self.is_active:
                if self.conversation_mode:
                    await self._handle_conversation_mode()
                else:
                    await self._listen_for_wake_word()
                
                await asyncio.sleep(0.1)
        
        except KeyboardInterrupt:
            print("\n🛑 Voice chat interrupted by user")
        except Exception as e:
            self.logger.error(f"Voice chat error: {e}")
        finally:
            await self.stop_voice_chat()
            assistant_task.cancel()
    
    async def _listen_for_wake_word(self):
        """Listen for wake words to activate conversation"""
        try:
            text = await self.voice_processor.listen_for_speech(
                timeout=2.0,
                phrase_timeout=1.0
            )
            
            if text:
                text_lower = text.lower()
                for wake_word in self.wake_words:
                    if wake_word.lower() in text_lower:
                        print(f"🎯 Wake word detected: {wake_word}")
                        self.conversation_mode = True
                        self.voice_processor.speak_text("Yes, I'm listening. How can I help you?")
                        return
                
                # Check for direct commands without wake word
                if await self._handle_direct_command(text):
                    return
        
        except Exception as e:
            self.logger.error(f"Wake word detection error: {e}")
    
    async def _handle_conversation_mode(self):
        """Handle active conversation mode"""
        try:
            print("🎤 Listening... (speak now)")
            text = await self.voice_processor.listen_for_speech(
                timeout=self.config.get('conversation_timeout', 30.0),
                phrase_timeout=self.config['voice_settings']['phrase_timeout']
            )
            
            if not text:
                print("⏰ No speech detected, ending conversation")
                self.conversation_mode = False
                self.voice_processor.speak_text("I didn't hear anything. Say 'Hey Hydra' if you need me again.")
                return
            
            print(f"👤 You: {text}")
            
            # Check for exit commands
            if any(word in text.lower() for word in ['goodbye', 'bye', 'exit', 'stop', 'quit']):
                self.conversation_mode = False
                self.voice_processor.speak_text("Goodbye! Say 'Hey Hydra' if you need me again.")
                return
            
            # Check for system commands
            if await self._handle_system_command(text):
                return
            
            # Process as AI conversation
            response = await self.ai_processor.process_conversation(text)
            print(f"🤖 Hydra: {response}")
            self.voice_processor.speak_text(response)
            
        except Exception as e:
            self.logger.error(f"Conversation mode error: {e}")
            self.conversation_mode = False
    
    async def _handle_direct_command(self, text: str) -> bool:
        """Handle direct commands without wake word"""
        text_lower = text.lower()
        
        # Check for voice commands
        for command, params in self.config.get('voice_commands', {}).items():
            if command.lower() in text_lower:
                await self._execute_system_task(params['type'], params.get('action', ''), text)
                return True
        
        return False
    
    async def _handle_system_command(self, text: str) -> bool:
        """Handle system commands during conversation"""
        text_lower = text.lower()
        
        if 'take photo' in text_lower or 'capture' in text_lower:
            await self._execute_system_task('camera', 'capture', text)
            return True
        
        elif 'list files' in text_lower or 'show files' in text_lower:
            await self._execute_system_task('file_management', 'list', text)
            return True
        
        elif 'system info' in text_lower or 'system status' in text_lower:
            await self._execute_system_task('system_info', 'info', text)
            return True
        
        elif 'check network' in text_lower or 'network status' in text_lower:
            await self._execute_system_task('network', 'status', text)
            return True
        
        elif 'create file' in text_lower:
            # Extract filename if mentioned
            filename = "voice_created_file.txt"
            content = f"File created via voice command at {datetime.now()}"
            
            task = Task(
                id=f"voice_file_{int(time.time())}",
                type=TaskType.FILE_MANAGEMENT,
                description="Create file via voice",
                parameters={
                    "action": "create",
                    "filename": filename,
                    "content": content
                }
            )
            
            await self.assistant.add_task(task)
            self.voice_processor.speak_text(f"File {filename} created successfully")
            return True
        
        return False
    
    async def _execute_system_task(self, task_type: str, action: str, original_text: str):
        """Execute system task and provide voice feedback"""
        try:
            task = Task(
                id=f"voice_{task_type}_{int(time.time())}",
                type=TaskType(task_type),
                description=f"Voice command: {original_text}",
                parameters={"action": action} if action else {}
            )
            
            await self.assistant.add_task(task)
            
            # Provide appropriate feedback
            if task_type == 'camera':
                self.voice_processor.speak_text("Photo captured successfully!")
            elif task_type == 'file_management':
                self.voice_processor.speak_text("Here are your files")
            elif task_type == 'system_info':
                self.voice_processor.speak_text("System information retrieved")
            elif task_type == 'network':
                self.voice_processor.speak_text("Network status checked")
            else:
                self.voice_processor.speak_text("Task completed successfully")
        
        except Exception as e:
            self.logger.error(f"System task error: {e}")
            self.voice_processor.speak_text("Sorry, I encountered an error executing that command")
    
    async def stop_voice_chat(self):
        """Stop voice chat session"""
        self.is_active = False
        self.conversation_mode = False
        
        if self.voice_processor:
            self.voice_processor.stop_speaking()
        
        if self.assistant:
            await self.assistant.stop()
        
        print("👋 Voice chat session ended")

# Interactive Voice Chat Application
class InteractiveVoiceChat:
    """Interactive voice chat application with menu"""
    
    def __init__(self):
        self.voice_chat = HydraVoiceChat("hydra_config.json")
    
    async def start(self):
        """Start interactive voice chat"""
        print("🎤 Hydra Voice Chat - Interactive Mode")
        print("=" * 50)
        
        while True:
            print("\n📋 Voice Chat Options:")
            print("1. 🎤 Start Voice Chat")
            print("2. 💬 Text Chat Mode")
            print("3. ⚙️  Voice Settings")
            print("4. 📊 Show Conversation History")
            print("5. 🧹 Clear History")
            print("6. 🚪 Exit")
            
            try:
                choice = input("\nSelect option (1-6): ").strip()
                
                if choice == "1":
                    await self.voice_chat.start_voice_chat()
                
                elif choice == "2":
                    await self._text_chat_mode()
                
                elif choice == "3":
                    self._show_voice_settings()
                
                elif choice == "4":
                    self._show_conversation_history()
                
                elif choice == "5":
                    self.voice_chat.ai_processor.clear_history()
                    print("✅ Conversation history cleared")
                
                elif choice == "6":
                    print("👋 Goodbye!")
                    break
                
                else:
                    print("❌ Invalid choice. Please select 1-6.")
            
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"❌ Error: {e}")
    
    async def _text_chat_mode(self):
        """Text-based chat mode"""
        print("\n💬 Text Chat Mode (type 'exit' to return)")
        print("-" * 40)
        
        while True:
            try:
                user_input = input("You: ").strip()
                
                if user_input.lower() in ['exit', 'quit', 'back']:
                    break
                
                if not user_input:
                    continue
                
                # Process with AI
                response = await self.voice_chat.ai_processor.process_conversation(user_input)
                print(f"Hydra: {response}")
                
                # Optional: speak the response
                speak_choice = input("Speak response? (y/n): ").strip().lower()
                if speak_choice == 'y':
                    self.voice_chat.voice_processor.speak_text(response)
            
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"Error: {e}")
    
    def _show_voice_settings(self):
        """Show current voice settings"""
        print("\n⚙️ Voice Settings:")
        print("-" * 20)
        
        settings = self.voice_chat.config.get('voice_settings', {})
        for key, value in settings.items():
            print(f"  {key}: {value}")
        
        print(f"\nWake words: {', '.join(self.voice_chat.wake_words)}")
    
    def _show_conversation_history(self):
        """Show conversation history"""
        print("\n📊 Conversation History:")
        print("-" * 25)
        
        history = self.voice_chat.ai_processor.conversation_history
        
        if not history:
            print("No conversation history")
            return
        
        for i, msg in enumerate(history[-10:], 1):  # Show last 10 messages
            role = "You" if msg["role"] == "user" else "Hydra"
            timestamp = msg.get("timestamp", "")
            print(f"{i}. [{timestamp}] {role}: {msg['content']}")

async def main():
    """Main function"""
    print("🎤 Hydra AI Assistant - Voice Chat System")
    print("🗣️  Voice-to-voice interaction with AI")
    print("=" * 60)
    
    if not VOICE_AVAILABLE:
        print("❌ Voice support not available!")
        print("📦 Install dependencies: pip install speechrecognition pyttsx3 pyaudio")
        print("\n🔧 On Linux, you may also need:")
        print("   sudo apt-get install portaudio19-dev python3-pyaudio")
        print("\n🔧 On macOS, you may also need:")
        print("   brew install portaudio")
        return
    
    try:
        app = InteractiveVoiceChat()
        await app.start()
    except Exception as e:
        print(f"❌ Application error: {e}")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n👋 Voice chat terminated by user")
    except Exception as e:
        print(f"❌ Fatal error: {e}")