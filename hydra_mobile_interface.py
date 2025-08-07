#!/usr/bin/env python3
"""
Hydra Mobile Interface - Mobile-specific functionality and API endpoints
Author: OpenHands AI
"""

import asyncio
import json
from typing import Dict, List, Any, Optional
from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
from datetime import datetime

from hydra_ai_assistant import HydraAIAssistant, Task, TaskType

class TaskRequest(BaseModel):
    """Request model for task creation"""
    type: str
    description: str
    parameters: Dict[str, Any] = {}
    priority: int = 1

class TaskResponse(BaseModel):
    """Response model for task results"""
    task_id: str
    status: str
    result: Optional[Dict[str, Any]] = None
    error: Optional[str] = None
    timestamp: str

class HydraMobileAPI:
    """Mobile API interface for Hydra AI Assistant"""
    
    def __init__(self, assistant: HydraAIAssistant):
        self.assistant = assistant
        self.app = FastAPI(
            title="Hydra AI Assistant API",
            description="Mobile API for Hydra AI Assistant",
            version="1.0.0"
        )
        self.task_results = {}
        self._setup_routes()
        self._setup_middleware()
    
    def _setup_middleware(self):
        """Setup CORS and other middleware"""
        self.app.add_middleware(
            CORSMiddleware,
            allow_origins=["*"],
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )
    
    def _setup_routes(self):
        """Setup API routes"""
        
        @self.app.get("/")
        async def root():
            return {
                "message": "Hydra AI Assistant API",
                "version": "1.0.0",
                "status": "running" if self.assistant.running else "stopped"
            }
        
        @self.app.get("/health")
        async def health_check():
            return {
                "status": "healthy",
                "timestamp": datetime.now().isoformat(),
                "assistant_running": self.assistant.running
            }
        
        @self.app.post("/tasks", response_model=TaskResponse)
        async def create_task(task_request: TaskRequest, background_tasks: BackgroundTasks):
            """Create a new task"""
            try:
                task = Task(
                    id=f"api_{int(datetime.now().timestamp())}",
                    type=TaskType(task_request.type),
                    description=task_request.description,
                    parameters=task_request.parameters,
                    priority=task_request.priority
                )
                
                # Add task to assistant
                task_id = await self.assistant.add_task(task)
                
                # Schedule result collection
                background_tasks.add_task(self._collect_task_result, task_id)
                
                return TaskResponse(
                    task_id=task_id,
                    status="queued",
                    timestamp=datetime.now().isoformat()
                )
                
            except ValueError as e:
                raise HTTPException(status_code=400, detail=f"Invalid task type: {e}")
            except Exception as e:
                raise HTTPException(status_code=500, detail=str(e))
        
        @self.app.get("/tasks/{task_id}", response_model=TaskResponse)
        async def get_task_result(task_id: str):
            """Get task result"""
            if task_id in self.task_results:
                result = self.task_results[task_id]
                return TaskResponse(
                    task_id=task_id,
                    status="completed",
                    result=result,
                    timestamp=datetime.now().isoformat()
                )
            else:
                return TaskResponse(
                    task_id=task_id,
                    status="pending",
                    timestamp=datetime.now().isoformat()
                )
        
        @self.app.get("/tasks")
        async def list_tasks():
            """List all task results"""
            return {
                "tasks": list(self.task_results.keys()),
                "count": len(self.task_results),
                "timestamp": datetime.now().isoformat()
            }
        
        @self.app.post("/voice/speak")
        async def speak_text(text: str):
            """Text-to-speech endpoint"""
            try:
                self.assistant.speak(text)
                return {"status": "success", "text": text}
            except Exception as e:
                raise HTTPException(status_code=500, detail=str(e))
        
        @self.app.post("/voice/listen")
        async def listen_voice():
            """Voice recognition endpoint"""
            try:
                task = Task(
                    id=f"voice_listen_{int(datetime.now().timestamp())}",
                    type=TaskType.AUDIO,
                    description="Listen for voice input",
                    parameters={"action": "listen"}
                )
                
                task_id = await self.assistant.add_task(task)
                await asyncio.sleep(2)  # Wait for processing
                
                result = self.task_results.get(task_id, {})
                return {"status": "success", "result": result}
                
            except Exception as e:
                raise HTTPException(status_code=500, detail=str(e))
        
        @self.app.post("/voice/chat")
        async def voice_chat(text: str):
            """Voice chat endpoint - processes text and returns spoken response"""
            try:
                # Process as conversational AI
                response = await self.assistant._generate_conversational_response(text)
                
                # Speak the response
                self.assistant.speak(response)
                
                return {
                    "status": "success", 
                    "user_input": text,
                    "ai_response": response,
                    "spoken": True
                }
                
            except Exception as e:
                raise HTTPException(status_code=500, detail=str(e))
        
        @self.app.post("/voice/conversation")
        async def start_voice_conversation():
            """Start a voice conversation session"""
            try:
                # This would integrate with the voice chat system
                return {
                    "status": "success",
                    "message": "Voice conversation mode activated",
                    "instructions": "Say 'Hey Hydra' to start talking"
                }
                
            except Exception as e:
                raise HTTPException(status_code=500, detail=str(e))
        
        @self.app.post("/camera/capture")
        async def capture_photo():
            """Camera capture endpoint"""
            try:
                task = Task(
                    id=f"camera_{int(datetime.now().timestamp())}",
                    type=TaskType.CAMERA,
                    description="Capture photo",
                    parameters={"action": "capture"}
                )
                
                task_id = await self.assistant.add_task(task)
                await asyncio.sleep(3)  # Wait for processing
                
                result = self.task_results.get(task_id, {})
                return {"status": "success", "result": result}
                
            except Exception as e:
                raise HTTPException(status_code=500, detail=str(e))
        
        @self.app.get("/system/info")
        async def get_system_info():
            """Get system information"""
            try:
                task = Task(
                    id=f"sysinfo_{int(datetime.now().timestamp())}",
                    type=TaskType.SYSTEM_INFO,
                    description="Get system information",
                    parameters={}
                )
                
                task_id = await self.assistant.add_task(task)
                await asyncio.sleep(1)  # Wait for processing
                
                result = self.task_results.get(task_id, {})
                return {"status": "success", "result": result}
                
            except Exception as e:
                raise HTTPException(status_code=500, detail=str(e))
        
        @self.app.get("/files")
        async def list_files(path: str = "."):
            """List files in directory"""
            try:
                task = Task(
                    id=f"files_{int(datetime.now().timestamp())}",
                    type=TaskType.FILE_MANAGEMENT,
                    description="List files",
                    parameters={"action": "list", "path": path}
                )
                
                task_id = await self.assistant.add_task(task)
                await asyncio.sleep(1)  # Wait for processing
                
                result = self.task_results.get(task_id, {})
                return {"status": "success", "result": result}
                
            except Exception as e:
                raise HTTPException(status_code=500, detail=str(e))
        
        @self.app.get("/network/status")
        async def network_status():
            """Check network status"""
            try:
                task = Task(
                    id=f"network_{int(datetime.now().timestamp())}",
                    type=TaskType.NETWORK,
                    description="Check network status",
                    parameters={"action": "status"}
                )
                
                task_id = await self.assistant.add_task(task)
                await asyncio.sleep(2)  # Wait for processing
                
                result = self.task_results.get(task_id, {})
                return {"status": "success", "result": result}
                
            except Exception as e:
                raise HTTPException(status_code=500, detail=str(e))
        
        @self.app.post("/ai/analyze")
        async def analyze_text(text: str):
            """Analyze text with AI"""
            try:
                task = Task(
                    id=f"ai_analyze_{int(datetime.now().timestamp())}",
                    type=TaskType.AI_PROCESSING,
                    description="Analyze text",
                    parameters={"action": "analyze_text", "text": text}
                )
                
                task_id = await self.assistant.add_task(task)
                await asyncio.sleep(1)  # Wait for processing
                
                result = self.task_results.get(task_id, {})
                return {"status": "success", "result": result}
                
            except Exception as e:
                raise HTTPException(status_code=500, detail=str(e))
        
        @self.app.post("/ai/chat")
        async def chat_with_ai(prompt: str):
            """Chat with AI assistant"""
            try:
                task = Task(
                    id=f"ai_chat_{int(datetime.now().timestamp())}",
                    type=TaskType.AI_PROCESSING,
                    description="Generate AI response",
                    parameters={"action": "generate_response", "prompt": prompt}
                )
                
                task_id = await self.assistant.add_task(task)
                await asyncio.sleep(1)  # Wait for processing
                
                result = self.task_results.get(task_id, {})
                return {"status": "success", "result": result}
                
            except Exception as e:
                raise HTTPException(status_code=500, detail=str(e))
    
    async def _collect_task_result(self, task_id: str):
        """Collect task result after execution"""
        # Wait a bit for task to complete
        await asyncio.sleep(2)
        
        # In a real implementation, you'd have a way to get results from the assistant
        # For now, we'll simulate this
        self.task_results[task_id] = {
            "task_id": task_id,
            "completed_at": datetime.now().isoformat(),
            "status": "completed"
        }
    
    async def start_server(self, host: str = "0.0.0.0", port: int = 12000):
        """Start the API server"""
        config = uvicorn.Config(
            self.app,
            host=host,
            port=port,
            log_level="info",
            access_log=True
        )
        server = uvicorn.Server(config)
        await server.serve()

# Mobile App Integration Helper
class HydraMobileIntegration:
    """Helper class for mobile app integration"""
    
    @staticmethod
    def generate_flutter_client():
        """Generate Flutter/Dart client code"""
        flutter_code = '''
// Hydra AI Assistant Flutter Client
// Generated by Hydra Mobile Integration

import 'dart:convert';
import 'package:http/http.dart' as http;

class HydraAIClient {
  final String baseUrl;
  
  HydraAIClient({required this.baseUrl});
  
  Future<Map<String, dynamic>> createTask({
    required String type,
    required String description,
    Map<String, dynamic>? parameters,
    int priority = 1,
  }) async {
    final response = await http.post(
      Uri.parse('$baseUrl/tasks'),
      headers: {'Content-Type': 'application/json'},
      body: jsonEncode({
        'type': type,
        'description': description,
        'parameters': parameters ?? {},
        'priority': priority,
      }),
    );
    
    if (response.statusCode == 200) {
      return jsonDecode(response.body);
    } else {
      throw Exception('Failed to create task: ${response.statusCode}');
    }
  }
  
  Future<Map<String, dynamic>> getTaskResult(String taskId) async {
    final response = await http.get(
      Uri.parse('$baseUrl/tasks/$taskId'),
    );
    
    if (response.statusCode == 200) {
      return jsonDecode(response.body);
    } else {
      throw Exception('Failed to get task result: ${response.statusCode}');
    }
  }
  
  Future<Map<String, dynamic>> speakText(String text) async {
    final response = await http.post(
      Uri.parse('$baseUrl/voice/speak?text=${Uri.encodeComponent(text)}'),
    );
    
    if (response.statusCode == 200) {
      return jsonDecode(response.body);
    } else {
      throw Exception('Failed to speak text: ${response.statusCode}');
    }
  }
  
  Future<Map<String, dynamic>> capturePhoto() async {
    final response = await http.post(
      Uri.parse('$baseUrl/camera/capture'),
    );
    
    if (response.statusCode == 200) {
      return jsonDecode(response.body);
    } else {
      throw Exception('Failed to capture photo: ${response.statusCode}');
    }
  }
  
  Future<Map<String, dynamic>> getSystemInfo() async {
    final response = await http.get(
      Uri.parse('$baseUrl/system/info'),
    );
    
    if (response.statusCode == 200) {
      return jsonDecode(response.body);
    } else {
      throw Exception('Failed to get system info: ${response.statusCode}');
    }
  }
  
  Future<Map<String, dynamic>> chatWithAI(String prompt) async {
    final response = await http.post(
      Uri.parse('$baseUrl/ai/chat?prompt=${Uri.encodeComponent(prompt)}'),
    );
    
    if (response.statusCode == 200) {
      return jsonDecode(response.body);
    } else {
      throw Exception('Failed to chat with AI: ${response.statusCode}');
    }
  }
}

// Usage Example:
// final client = HydraAIClient(baseUrl: 'http://localhost:12000');
// final result = await client.speakText('Hello from Flutter!');
'''
        return flutter_code
    
    @staticmethod
    def generate_react_native_client():
        """Generate React Native client code"""
        react_native_code = '''
// Hydra AI Assistant React Native Client
// Generated by Hydra Mobile Integration

class HydraAIClient {
  constructor(baseUrl) {
    this.baseUrl = baseUrl;
  }
  
  async createTask({ type, description, parameters = {}, priority = 1 }) {
    const response = await fetch(`${this.baseUrl}/tasks`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        type,
        description,
        parameters,
        priority,
      }),
    });
    
    if (!response.ok) {
      throw new Error(`Failed to create task: ${response.status}`);
    }
    
    return await response.json();
  }
  
  async getTaskResult(taskId) {
    const response = await fetch(`${this.baseUrl}/tasks/${taskId}`);
    
    if (!response.ok) {
      throw new Error(`Failed to get task result: ${response.status}`);
    }
    
    return await response.json();
  }
  
  async speakText(text) {
    const response = await fetch(`${this.baseUrl}/voice/speak?text=${encodeURIComponent(text)}`, {
      method: 'POST',
    });
    
    if (!response.ok) {
      throw new Error(`Failed to speak text: ${response.status}`);
    }
    
    return await response.json();
  }
  
  async capturePhoto() {
    const response = await fetch(`${this.baseUrl}/camera/capture`, {
      method: 'POST',
    });
    
    if (!response.ok) {
      throw new Error(`Failed to capture photo: ${response.status}`);
    }
    
    return await response.json();
  }
  
  async getSystemInfo() {
    const response = await fetch(`${this.baseUrl}/system/info`);
    
    if (!response.ok) {
      throw new Error(`Failed to get system info: ${response.status}`);
    }
    
    return await response.json();
  }
  
  async chatWithAI(prompt) {
    const response = await fetch(`${this.baseUrl}/ai/chat?prompt=${encodeURIComponent(prompt)}`, {
      method: 'POST',
    });
    
    if (!response.ok) {
      throw new Error(`Failed to chat with AI: ${response.status}`);
    }
    
    return await response.json();
  }
}

// Usage Example:
// const client = new HydraAIClient('http://localhost:12000');
// const result = await client.speakText('Hello from React Native!');

export default HydraAIClient;
'''
        return react_native_code

async def main():
    """Main function to run the mobile API server"""
    # Initialize assistant
    assistant = HydraAIAssistant()
    
    # Initialize mobile API
    mobile_api = HydraMobileAPI(assistant)
    
    # Start assistant
    assistant_task = asyncio.create_task(assistant.start())
    
    # Start API server
    print("🚀 Starting Hydra Mobile API Server...")
    print("📱 API will be available at: http://localhost:12000")
    print("📚 API docs at: http://localhost:12000/docs")
    
    try:
        await mobile_api.start_server()
    except KeyboardInterrupt:
        print("\n🛑 Shutting down...")
        await assistant.stop()
        assistant_task.cancel()

if __name__ == "__main__":
    asyncio.run(main())