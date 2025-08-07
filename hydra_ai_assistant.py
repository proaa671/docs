#!/usr/bin/env python3
"""
Hydra AI Assistant - A comprehensive AI assistant for mobile device task automation
Author: OpenHands AI
Version: 1.0.0
"""

import os
import sys
import json
import logging
import asyncio
import subprocess
from datetime import datetime
from typing import Dict, List, Any, Optional, Callable
from dataclasses import dataclass
from enum import Enum
import threading
import time

# Core AI and ML imports
try:
    import openai
    import speech_recognition as sr
    import pyttsx3
    import cv2
    import numpy as np
    from PIL import Image
    import requests
except ImportError as e:
    print(f"Warning: Some optional dependencies not installed: {e}")
    print("Install with: pip install openai speechrecognition pyttsx3 opencv-python pillow requests")

class TaskType(Enum):
    """Enumeration of supported task types"""
    SYSTEM_INFO = "system_info"
    FILE_MANAGEMENT = "file_management"
    NETWORK = "network"
    CAMERA = "camera"
    AUDIO = "audio"
    AUTOMATION = "automation"
    AI_PROCESSING = "ai_processing"
    DEVICE_CONTROL = "device_control"

@dataclass
class Task:
    """Task data structure"""
    id: str
    type: TaskType
    description: str
    parameters: Dict[str, Any]
    priority: int = 1
    created_at: datetime = None
    
    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()

class HydraAIAssistant:
    """Main AI Assistant class for Hydra mobile app"""
    
    def __init__(self, config_path: Optional[str] = None):
        self.config = self._load_config(config_path)
        self.logger = self._setup_logging()
        self.task_queue = asyncio.Queue()
        self.running = False
        self.voice_engine = None
        self.speech_recognizer = None
        self.task_handlers = self._register_task_handlers()
        
        # Initialize components
        self._initialize_voice_components()
        self.logger.info("Hydra AI Assistant initialized successfully")
    
    def _load_config(self, config_path: Optional[str]) -> Dict[str, Any]:
        """Load configuration from file or use defaults"""
        default_config = {
            "voice_enabled": True,
            "camera_enabled": True,
            "ai_model": "gpt-3.5-turbo",
            "log_level": "INFO",
            "max_concurrent_tasks": 5,
            "task_timeout": 300,
            "supported_languages": ["en-US", "es-ES", "fr-FR"],
            "device_permissions": {
                "camera": True,
                "microphone": True,
                "storage": True,
                "network": True,
                "location": False
            }
        }
        
        if config_path and os.path.exists(config_path):
            try:
                with open(config_path, 'r') as f:
                    user_config = json.load(f)
                default_config.update(user_config)
            except Exception as e:
                print(f"Error loading config: {e}. Using defaults.")
        
        return default_config
    
    def _setup_logging(self) -> logging.Logger:
        """Setup logging configuration"""
        logger = logging.getLogger("HydraAI")
        logger.setLevel(getattr(logging, self.config.get("log_level", "INFO")))
        
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        
        return logger
    
    def _initialize_voice_components(self):
        """Initialize voice recognition and synthesis"""
        if not self.config.get("voice_enabled", True):
            return
            
        try:
            # Initialize text-to-speech
            self.voice_engine = pyttsx3.init()
            self.voice_engine.setProperty('rate', 150)
            self.voice_engine.setProperty('volume', 0.8)
            
            # Initialize speech recognition
            self.speech_recognizer = sr.Recognizer()
            self.speech_recognizer.energy_threshold = 300
            
            self.logger.info("Voice components initialized")
        except Exception as e:
            self.logger.warning(f"Voice initialization failed: {e}")
    
    def _register_task_handlers(self) -> Dict[TaskType, Callable]:
        """Register task handlers for different task types"""
        return {
            TaskType.SYSTEM_INFO: self._handle_system_info,
            TaskType.FILE_MANAGEMENT: self._handle_file_management,
            TaskType.NETWORK: self._handle_network_task,
            TaskType.CAMERA: self._handle_camera_task,
            TaskType.AUDIO: self._handle_audio_task,
            TaskType.AUTOMATION: self._handle_automation_task,
            TaskType.AI_PROCESSING: self._handle_ai_processing,
            TaskType.DEVICE_CONTROL: self._handle_device_control
        }
    
    async def start(self):
        """Start the AI assistant"""
        self.running = True
        self.logger.info("Hydra AI Assistant started")
        
        # Start task processor
        task_processor = asyncio.create_task(self._process_tasks())
        
        # Start voice listener if enabled
        if self.config.get("voice_enabled", True):
            voice_listener = asyncio.create_task(self._voice_listener())
            await asyncio.gather(task_processor, voice_listener)
        else:
            await task_processor
    
    async def stop(self):
        """Stop the AI assistant"""
        self.running = False
        self.logger.info("Hydra AI Assistant stopped")
    
    async def add_task(self, task: Task) -> str:
        """Add a task to the processing queue"""
        await self.task_queue.put(task)
        self.logger.info(f"Task added: {task.id} - {task.description}")
        return task.id
    
    async def _process_tasks(self):
        """Main task processing loop"""
        while self.running:
            try:
                # Get task from queue with timeout
                task = await asyncio.wait_for(
                    self.task_queue.get(), 
                    timeout=1.0
                )
                
                # Process task
                await self._execute_task(task)
                
            except asyncio.TimeoutError:
                continue
            except Exception as e:
                self.logger.error(f"Task processing error: {e}")
    
    async def _execute_task(self, task: Task):
        """Execute a specific task"""
        try:
            handler = self.task_handlers.get(task.type)
            if handler:
                self.logger.info(f"Executing task: {task.id}")
                result = await handler(task)
                self.logger.info(f"Task completed: {task.id}")
                return result
            else:
                self.logger.error(f"No handler for task type: {task.type}")
        except Exception as e:
            self.logger.error(f"Task execution failed: {task.id} - {e}")
    
    async def _voice_listener(self):
        """Listen for voice commands"""
        if not self.speech_recognizer:
            return
            
        wake_words = ["hydra", "hey hydra", "ok hydra"]
        conversation_mode = False
        last_activity = time.time()
        
        while self.running:
            try:
                with sr.Microphone() as source:
                    # Adjust timeout based on conversation mode
                    timeout = 30.0 if conversation_mode else 2.0
                    
                    self.speech_recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    audio = self.speech_recognizer.listen(source, timeout=timeout, phrase_time_limit=5.0)
                
                # Recognize speech
                command = self.speech_recognizer.recognize_google(audio)
                self.logger.info(f"Voice command received: {command}")
                
                # Check for wake words if not in conversation mode
                if not conversation_mode:
                    command_lower = command.lower()
                    wake_detected = any(wake_word in command_lower for wake_word in wake_words)
                    
                    if wake_detected:
                        conversation_mode = True
                        last_activity = time.time()
                        self.speak("Yes, I'm listening. How can I help you?")
                        continue
                    else:
                        # Check for direct commands without wake word
                        await self._process_voice_command(command)
                        continue
                
                # In conversation mode
                if conversation_mode:
                    # Check for exit commands
                    if any(word in command.lower() for word in ['goodbye', 'bye', 'exit', 'stop talking']):
                        conversation_mode = False
                        self.speak("Goodbye! Say 'Hey Hydra' if you need me again.")
                        continue
                    
                    # Process command and respond
                    response = await self._process_voice_command(command, conversation_mode=True)
                    if response:
                        self.speak(response)
                    
                    last_activity = time.time()
                
                # Check for conversation timeout
                if conversation_mode and (time.time() - last_activity) > 60:
                    conversation_mode = False
                    self.speak("I haven't heard from you in a while. Say 'Hey Hydra' if you need me.")
                
            except sr.WaitTimeoutError:
                if conversation_mode and (time.time() - last_activity) > 30:
                    conversation_mode = False
                    self.speak("I didn't hear anything. Say 'Hey Hydra' if you need me again.")
                continue
            except sr.UnknownValueError:
                if conversation_mode:
                    self.speak("I didn't understand that. Could you repeat?")
                continue
            except Exception as e:
                self.logger.error(f"Voice recognition error: {e}")
                await asyncio.sleep(1)
    
    async def _process_voice_command(self, command: str, conversation_mode: bool = False):
        """Process voice commands and convert to tasks"""
        command_lower = command.lower()
        
        # System commands
        if "system info" in command_lower or "device info" in command_lower:
            task = Task(
                id=f"voice_{int(time.time())}",
                type=TaskType.SYSTEM_INFO,
                description="Get system information",
                parameters={}
            )
            await self.add_task(task)
            return "Getting system information for you."
        
        elif "take photo" in command_lower or "camera" in command_lower or "capture" in command_lower:
            task = Task(
                id=f"voice_{int(time.time())}",
                type=TaskType.CAMERA,
                description="Take a photo",
                parameters={"action": "capture"}
            )
            await self.add_task(task)
            return "Taking a photo now."
        
        elif "list files" in command_lower or "show files" in command_lower:
            task = Task(
                id=f"voice_{int(time.time())}",
                type=TaskType.FILE_MANAGEMENT,
                description="List files",
                parameters={"action": "list", "path": "."}
            )
            await self.add_task(task)
            return "Listing your files."
        
        elif "check network" in command_lower or "network status" in command_lower:
            task = Task(
                id=f"voice_{int(time.time())}",
                type=TaskType.NETWORK,
                description="Check network status",
                parameters={"action": "status"}
            )
            await self.add_task(task)
            return "Checking network status."
        
        elif "create file" in command_lower:
            # Extract filename if mentioned
            filename = "voice_created_file.txt"
            content = f"File created via voice command at {datetime.now()}"
            
            task = Task(
                id=f"voice_{int(time.time())}",
                type=TaskType.FILE_MANAGEMENT,
                description="Create file via voice",
                parameters={
                    "action": "create",
                    "filename": filename,
                    "content": content
                }
            )
            await self.add_task(task)
            return f"Created file {filename} for you."
        
        # Conversational responses for conversation mode
        elif conversation_mode:
            return await self._generate_conversational_response(command)
        
        return None
    
    async def _generate_conversational_response(self, user_input: str) -> str:
        """Generate conversational AI responses"""
        user_lower = user_input.lower()
        
        # Simple pattern matching for common queries
        if any(word in user_lower for word in ['hello', 'hi', 'hey']):
            return "Hello! How can I help you today?"
        
        elif any(word in user_lower for word in ['how are you', 'how do you do']):
            return "I'm doing great! I'm here and ready to help you with any tasks you need."
        
        elif any(word in user_lower for word in ['what can you do', 'help', 'capabilities']):
            return "I can help you with taking photos, managing files, checking system information, network status, and having conversations. What would you like to do?"
        
        elif any(word in user_lower for word in ['time', 'what time']):
            current_time = datetime.now().strftime('%I:%M %p')
            return f"The current time is {current_time}."
        
        elif any(word in user_lower for word in ['date', 'what date', 'today']):
            current_date = datetime.now().strftime('%A, %B %d, %Y')
            return f"Today is {current_date}."
        
        elif any(word in user_lower for word in ['weather']):
            return "I can help you check the weather through the weather plugin. Would you like me to get the current weather for you?"
        
        elif any(word in user_lower for word in ['thank you', 'thanks']):
            return "You're welcome! I'm happy to help."
        
        elif any(word in user_lower for word in ['joke', 'funny']):
            jokes = [
                "Why don't scientists trust atoms? Because they make up everything!",
                "I told my computer a joke about UDP, but it didn't get it.",
                "Why do programmers prefer dark mode? Because light attracts bugs!",
                "I'm not lazy, I'm just in energy-saving mode."
            ]
            import random
            return random.choice(jokes)
        
        elif any(word in user_lower for word in ['name', 'who are you']):
            return "I'm Hydra, your AI assistant. I'm here to help you with various tasks on your device."
        
        elif any(word in user_lower for word in ['calculate', 'math']):
            return "I can help with calculations! You can ask me to calculate expressions or use the calculator plugin for more advanced math."
        
        else:
            # Generic helpful response
            responses = [
                "That's interesting! Is there something specific I can help you with?",
                "I understand. How can I assist you with that?",
                "I'm here to help! What would you like me to do?",
                "That sounds important. What task can I help you with?",
                "I'm listening. What would you like me to help you with?"
            ]
            import random
            return random.choice(responses)
    
    def speak(self, text: str):
        """Text-to-speech output"""
        if self.voice_engine:
            self.voice_engine.say(text)
            self.voice_engine.runAndWait()
    
    # Task Handlers
    async def _handle_system_info(self, task: Task) -> Dict[str, Any]:
        """Handle system information tasks"""
        try:
            import platform
            import psutil
            
            info = {
                "platform": platform.platform(),
                "processor": platform.processor(),
                "architecture": platform.architecture(),
                "python_version": platform.python_version(),
                "cpu_count": psutil.cpu_count(),
                "memory_total": psutil.virtual_memory().total,
                "memory_available": psutil.virtual_memory().available,
                "disk_usage": psutil.disk_usage('/').percent,
                "timestamp": datetime.now().isoformat()
            }
            
            self.logger.info("System information collected")
            self.speak("System information collected successfully")
            return info
            
        except Exception as e:
            self.logger.error(f"System info error: {e}")
            return {"error": str(e)}
    
    async def _handle_file_management(self, task: Task) -> Dict[str, Any]:
        """Handle file management tasks"""
        action = task.parameters.get("action", "list")
        path = task.parameters.get("path", ".")
        
        try:
            if action == "list":
                files = os.listdir(path)
                result = {
                    "action": "list",
                    "path": path,
                    "files": files,
                    "count": len(files)
                }
                self.speak(f"Found {len(files)} items in {path}")
                return result
            
            elif action == "create":
                filename = task.parameters.get("filename")
                content = task.parameters.get("content", "")
                
                with open(os.path.join(path, filename), 'w') as f:
                    f.write(content)
                
                self.speak(f"File {filename} created successfully")
                return {"action": "create", "filename": filename, "status": "success"}
            
            elif action == "delete":
                filename = task.parameters.get("filename")
                file_path = os.path.join(path, filename)
                
                if os.path.exists(file_path):
                    os.remove(file_path)
                    self.speak(f"File {filename} deleted successfully")
                    return {"action": "delete", "filename": filename, "status": "success"}
                else:
                    return {"action": "delete", "filename": filename, "status": "file_not_found"}
            
        except Exception as e:
            self.logger.error(f"File management error: {e}")
            return {"error": str(e)}
    
    async def _handle_network_task(self, task: Task) -> Dict[str, Any]:
        """Handle network-related tasks"""
        action = task.parameters.get("action", "status")
        
        try:
            if action == "status":
                # Check internet connectivity
                try:
                    response = requests.get("https://www.google.com", timeout=5)
                    connected = response.status_code == 200
                except:
                    connected = False
                
                result = {
                    "internet_connected": connected,
                    "timestamp": datetime.now().isoformat()
                }
                
                status_msg = "Internet connection is active" if connected else "No internet connection"
                self.speak(status_msg)
                return result
            
            elif action == "download":
                url = task.parameters.get("url")
                filename = task.parameters.get("filename", "download")
                
                response = requests.get(url)
                with open(filename, 'wb') as f:
                    f.write(response.content)
                
                self.speak(f"File downloaded as {filename}")
                return {"action": "download", "filename": filename, "status": "success"}
            
        except Exception as e:
            self.logger.error(f"Network task error: {e}")
            return {"error": str(e)}
    
    async def _handle_camera_task(self, task: Task) -> Dict[str, Any]:
        """Handle camera-related tasks"""
        action = task.parameters.get("action", "capture")
        
        try:
            if action == "capture":
                # Initialize camera
                cap = cv2.VideoCapture(0)
                
                if not cap.isOpened():
                    return {"error": "Camera not available"}
                
                # Capture frame
                ret, frame = cap.read()
                cap.release()
                
                if ret:
                    # Save image
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    filename = f"hydra_photo_{timestamp}.jpg"
                    cv2.imwrite(filename, frame)
                    
                    self.speak("Photo captured successfully")
                    return {
                        "action": "capture",
                        "filename": filename,
                        "status": "success",
                        "timestamp": timestamp
                    }
                else:
                    return {"error": "Failed to capture image"}
            
            elif action == "analyze":
                # Basic image analysis
                filename = task.parameters.get("filename")
                if not os.path.exists(filename):
                    return {"error": "Image file not found"}
                
                image = cv2.imread(filename)
                height, width, channels = image.shape
                
                # Basic analysis
                analysis = {
                    "dimensions": {"width": width, "height": height},
                    "channels": channels,
                    "file_size": os.path.getsize(filename),
                    "format": "BGR" if channels == 3 else "Grayscale"
                }
                
                self.speak("Image analysis completed")
                return {"action": "analyze", "filename": filename, "analysis": analysis}
            
        except Exception as e:
            self.logger.error(f"Camera task error: {e}")
            return {"error": str(e)}
    
    async def _handle_audio_task(self, task: Task) -> Dict[str, Any]:
        """Handle audio-related tasks"""
        action = task.parameters.get("action", "record")
        
        try:
            if action == "speak":
                text = task.parameters.get("text", "Hello from Hydra AI Assistant")
                self.speak(text)
                return {"action": "speak", "text": text, "status": "success"}
            
            elif action == "listen":
                if not self.speech_recognizer:
                    return {"error": "Speech recognition not available"}
                
                with sr.Microphone() as source:
                    self.speech_recognizer.adjust_for_ambient_noise(source)
                    audio = self.speech_recognizer.listen(source, timeout=5)
                
                text = self.speech_recognizer.recognize_google(audio)
                return {"action": "listen", "recognized_text": text, "status": "success"}
            
        except Exception as e:
            self.logger.error(f"Audio task error: {e}")
            return {"error": str(e)}
    
    async def _handle_automation_task(self, task: Task) -> Dict[str, Any]:
        """Handle automation tasks"""
        action = task.parameters.get("action", "schedule")
        
        try:
            if action == "schedule":
                # Simple task scheduling
                delay = task.parameters.get("delay", 0)
                target_task_params = task.parameters.get("target_task", {})
                
                if delay > 0:
                    await asyncio.sleep(delay)
                
                # Create and execute the target task
                target_task = Task(
                    id=f"scheduled_{int(time.time())}",
                    type=TaskType(target_task_params.get("type", "system_info")),
                    description=target_task_params.get("description", "Scheduled task"),
                    parameters=target_task_params.get("parameters", {})
                )
                
                await self.add_task(target_task)
                return {"action": "schedule", "status": "success", "delay": delay}
            
        except Exception as e:
            self.logger.error(f"Automation task error: {e}")
            return {"error": str(e)}
    
    async def _handle_ai_processing(self, task: Task) -> Dict[str, Any]:
        """Handle AI processing tasks"""
        action = task.parameters.get("action", "analyze")
        
        try:
            if action == "analyze_text":
                text = task.parameters.get("text", "")
                
                # Simple text analysis
                analysis = {
                    "word_count": len(text.split()),
                    "character_count": len(text),
                    "sentence_count": text.count('.') + text.count('!') + text.count('?'),
                    "language": "en",  # Simplified
                    "sentiment": "neutral"  # Simplified
                }
                
                self.speak("Text analysis completed")
                return {"action": "analyze_text", "analysis": analysis}
            
            elif action == "generate_response":
                prompt = task.parameters.get("prompt", "Hello")
                
                # Simple response generation (can be enhanced with actual AI models)
                responses = {
                    "hello": "Hello! How can I help you today?",
                    "time": f"The current time is {datetime.now().strftime('%H:%M:%S')}",
                    "date": f"Today's date is {datetime.now().strftime('%Y-%m-%d')}",
                    "weather": "I don't have access to weather data right now.",
                    "default": "I'm here to help! What would you like me to do?"
                }
                
                response = responses.get(prompt.lower(), responses["default"])
                self.speak(response)
                
                return {"action": "generate_response", "prompt": prompt, "response": response}
            
        except Exception as e:
            self.logger.error(f"AI processing error: {e}")
            return {"error": str(e)}
    
    async def _handle_device_control(self, task: Task) -> Dict[str, Any]:
        """Handle device control tasks"""
        action = task.parameters.get("action", "status")
        
        try:
            if action == "battery_status":
                try:
                    import psutil
                    battery = psutil.sensors_battery()
                    
                    if battery:
                        status = {
                            "percent": battery.percent,
                            "power_plugged": battery.power_plugged,
                            "time_left": battery.secsleft if battery.secsleft != psutil.POWER_TIME_UNLIMITED else None
                        }
                        
                        self.speak(f"Battery level is {battery.percent} percent")
                        return {"action": "battery_status", "status": status}
                    else:
                        return {"error": "Battery information not available"}
                        
                except ImportError:
                    return {"error": "Battery monitoring not supported"}
            
            elif action == "system_command":
                command = task.parameters.get("command", "")
                
                if command in ["shutdown", "restart", "sleep"]:
                    # Safety check - don't actually execute dangerous commands
                    self.speak(f"System {command} command received but not executed for safety")
                    return {"action": "system_command", "command": command, "status": "simulated"}
                
        except Exception as e:
            self.logger.error(f"Device control error: {e}")
            return {"error": str(e)}

# CLI Interface
async def main():
    """Main function for CLI usage"""
    assistant = HydraAIAssistant()
    
    print("🐍 Hydra AI Assistant Starting...")
    print("Available commands:")
    print("  - 'system info' - Get system information")
    print("  - 'take photo' - Capture a photo")
    print("  - 'list files' - List files in current directory")
    print("  - 'speak <text>' - Text-to-speech")
    print("  - 'quit' - Exit the assistant")
    print()
    
    # Start assistant in background
    assistant_task = asyncio.create_task(assistant.start())
    
    try:
        while True:
            command = input("Hydra> ").strip()
            
            if command.lower() == 'quit':
                break
            
            # Parse command and create task
            if command.lower() == 'system info':
                task = Task(
                    id=f"cli_{int(time.time())}",
                    type=TaskType.SYSTEM_INFO,
                    description="Get system information",
                    parameters={}
                )
            elif command.lower() == 'take photo':
                task = Task(
                    id=f"cli_{int(time.time())}",
                    type=TaskType.CAMERA,
                    description="Take a photo",
                    parameters={"action": "capture"}
                )
            elif command.lower() == 'list files':
                task = Task(
                    id=f"cli_{int(time.time())}",
                    type=TaskType.FILE_MANAGEMENT,
                    description="List files",
                    parameters={"action": "list", "path": "."}
                )
            elif command.lower().startswith('speak '):
                text = command[6:]  # Remove 'speak ' prefix
                task = Task(
                    id=f"cli_{int(time.time())}",
                    type=TaskType.AUDIO,
                    description="Text-to-speech",
                    parameters={"action": "speak", "text": text}
                )
            else:
                print("Unknown command. Try 'system info', 'take photo', 'list files', or 'speak <text>'")
                continue
            
            await assistant.add_task(task)
            await asyncio.sleep(0.5)  # Give task time to process
    
    except KeyboardInterrupt:
        pass
    finally:
        await assistant.stop()
        assistant_task.cancel()

if __name__ == "__main__":
    asyncio.run(main())