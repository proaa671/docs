#!/usr/bin/env python3
"""
Hydra Plugin System - Extensible plugin architecture for Hydra AI Assistant
Author: OpenHands AI
"""

import os
import sys
import importlib
import inspect
from abc import ABC, abstractmethod
from typing import Dict, List, Any, Optional, Callable
import logging
from dataclasses import dataclass
from datetime import datetime

from hydra_ai_assistant import Task, TaskType

@dataclass
class PluginInfo:
    """Plugin information structure"""
    name: str
    version: str
    description: str
    author: str
    dependencies: List[str]
    enabled: bool = True

class HydraPlugin(ABC):
    """Base class for Hydra plugins"""
    
    def __init__(self):
        self.logger = logging.getLogger(f"HydraPlugin.{self.__class__.__name__}")
    
    @abstractmethod
    def get_info(self) -> PluginInfo:
        """Return plugin information"""
        pass
    
    @abstractmethod
    async def initialize(self, assistant) -> bool:
        """Initialize the plugin"""
        pass
    
    @abstractmethod
    async def handle_task(self, task: Task) -> Dict[str, Any]:
        """Handle a task"""
        pass
    
    @abstractmethod
    def get_supported_task_types(self) -> List[str]:
        """Return list of supported task types"""
        pass
    
    async def cleanup(self):
        """Cleanup plugin resources"""
        pass

class PluginManager:
    """Plugin manager for Hydra AI Assistant"""
    
    def __init__(self, plugin_dir: str = "plugins"):
        self.plugin_dir = plugin_dir
        self.plugins: Dict[str, HydraPlugin] = {}
        self.plugin_info: Dict[str, PluginInfo] = {}
        self.task_handlers: Dict[str, HydraPlugin] = {}
        self.logger = logging.getLogger("PluginManager")
        
        # Create plugin directory if it doesn't exist
        os.makedirs(plugin_dir, exist_ok=True)
    
    async def load_plugins(self):
        """Load all plugins from the plugin directory"""
        self.logger.info(f"Loading plugins from {self.plugin_dir}")
        
        # Add plugin directory to Python path
        if self.plugin_dir not in sys.path:
            sys.path.insert(0, self.plugin_dir)
        
        # Find all Python files in plugin directory
        for filename in os.listdir(self.plugin_dir):
            if filename.endswith('.py') and not filename.startswith('__'):
                module_name = filename[:-3]  # Remove .py extension
                await self._load_plugin_module(module_name)
    
    async def _load_plugin_module(self, module_name: str):
        """Load a specific plugin module"""
        try:
            # Import the module
            module = importlib.import_module(module_name)
            
            # Find plugin classes
            for name, obj in inspect.getmembers(module):
                if (inspect.isclass(obj) and 
                    issubclass(obj, HydraPlugin) and 
                    obj != HydraPlugin):
                    
                    # Instantiate plugin
                    plugin = obj()
                    plugin_info = plugin.get_info()
                    
                    if plugin_info.enabled:
                        # Initialize plugin
                        success = await plugin.initialize(None)  # Assistant will be set later
                        
                        if success:
                            self.plugins[plugin_info.name] = plugin
                            self.plugin_info[plugin_info.name] = plugin_info
                            
                            # Register task handlers
                            for task_type in plugin.get_supported_task_types():
                                self.task_handlers[task_type] = plugin
                            
                            self.logger.info(f"Loaded plugin: {plugin_info.name} v{plugin_info.version}")
                        else:
                            self.logger.error(f"Failed to initialize plugin: {plugin_info.name}")
                    else:
                        self.logger.info(f"Plugin disabled: {plugin_info.name}")
                        
        except Exception as e:
            self.logger.error(f"Error loading plugin module {module_name}: {e}")
    
    async def handle_task(self, task: Task) -> Optional[Dict[str, Any]]:
        """Handle a task using appropriate plugin"""
        task_type_str = task.type.value
        
        if task_type_str in self.task_handlers:
            plugin = self.task_handlers[task_type_str]
            try:
                result = await plugin.handle_task(task)
                self.logger.info(f"Task {task.id} handled by plugin {plugin.get_info().name}")
                return result
            except Exception as e:
                self.logger.error(f"Plugin {plugin.get_info().name} failed to handle task {task.id}: {e}")
                return {"error": str(e)}
        
        return None
    
    def get_plugin_info(self) -> Dict[str, PluginInfo]:
        """Get information about all loaded plugins"""
        return self.plugin_info.copy()
    
    def get_plugin(self, name: str) -> Optional[HydraPlugin]:
        """Get a specific plugin by name"""
        return self.plugins.get(name)
    
    async def reload_plugin(self, name: str) -> bool:
        """Reload a specific plugin"""
        if name in self.plugins:
            # Cleanup old plugin
            await self.plugins[name].cleanup()
            
            # Remove from registries
            del self.plugins[name]
            del self.plugin_info[name]
            
            # Remove task handlers
            to_remove = []
            for task_type, plugin in self.task_handlers.items():
                if plugin.get_info().name == name:
                    to_remove.append(task_type)
            
            for task_type in to_remove:
                del self.task_handlers[task_type]
            
            # Reload module
            module_name = name.lower().replace(' ', '_')
            await self._load_plugin_module(module_name)
            
            return name in self.plugins
        
        return False
    
    async def cleanup(self):
        """Cleanup all plugins"""
        for plugin in self.plugins.values():
            try:
                await plugin.cleanup()
            except Exception as e:
                self.logger.error(f"Error cleaning up plugin: {e}")

# Example Plugins

class WeatherPlugin(HydraPlugin):
    """Example weather plugin"""
    
    def get_info(self) -> PluginInfo:
        return PluginInfo(
            name="Weather Plugin",
            version="1.0.0",
            description="Provides weather information and forecasts",
            author="Hydra Team",
            dependencies=["requests"]
        )
    
    async def initialize(self, assistant) -> bool:
        self.assistant = assistant
        self.logger.info("Weather plugin initialized")
        return True
    
    async def handle_task(self, task: Task) -> Dict[str, Any]:
        action = task.parameters.get("action", "current")
        location = task.parameters.get("location", "current")
        
        if action == "current":
            # Simulate weather data
            weather_data = {
                "location": location,
                "temperature": "22°C",
                "condition": "Sunny",
                "humidity": "65%",
                "wind": "10 km/h",
                "timestamp": datetime.now().isoformat()
            }
            
            if self.assistant and hasattr(self.assistant, 'speak'):
                self.assistant.speak(f"The weather in {location} is {weather_data['condition']} with a temperature of {weather_data['temperature']}")
            
            return {"action": "current_weather", "data": weather_data}
        
        elif action == "forecast":
            # Simulate forecast data
            forecast_data = {
                "location": location,
                "forecast": [
                    {"day": "Today", "high": "25°C", "low": "18°C", "condition": "Sunny"},
                    {"day": "Tomorrow", "high": "23°C", "low": "16°C", "condition": "Partly Cloudy"},
                    {"day": "Day After", "high": "20°C", "low": "14°C", "condition": "Rainy"}
                ],
                "timestamp": datetime.now().isoformat()
            }
            
            return {"action": "weather_forecast", "data": forecast_data}
        
        return {"error": "Unknown weather action"}
    
    def get_supported_task_types(self) -> List[str]:
        return ["weather"]

class CalculatorPlugin(HydraPlugin):
    """Example calculator plugin"""
    
    def get_info(self) -> PluginInfo:
        return PluginInfo(
            name="Calculator Plugin",
            version="1.0.0",
            description="Performs mathematical calculations",
            author="Hydra Team",
            dependencies=[]
        )
    
    async def initialize(self, assistant) -> bool:
        self.assistant = assistant
        self.logger.info("Calculator plugin initialized")
        return True
    
    async def handle_task(self, task: Task) -> Dict[str, Any]:
        operation = task.parameters.get("operation", "add")
        numbers = task.parameters.get("numbers", [])
        expression = task.parameters.get("expression", "")
        
        try:
            if expression:
                # Evaluate mathematical expression (be careful with eval in production!)
                # This is a simplified example - use a proper math parser in production
                result = eval(expression)
                
                if self.assistant and hasattr(self.assistant, 'speak'):
                    self.assistant.speak(f"The result of {expression} is {result}")
                
                return {
                    "operation": "expression",
                    "expression": expression,
                    "result": result
                }
            
            elif numbers and len(numbers) >= 2:
                if operation == "add":
                    result = sum(numbers)
                elif operation == "subtract":
                    result = numbers[0] - sum(numbers[1:])
                elif operation == "multiply":
                    result = 1
                    for num in numbers:
                        result *= num
                elif operation == "divide":
                    result = numbers[0]
                    for num in numbers[1:]:
                        if num != 0:
                            result /= num
                        else:
                            return {"error": "Division by zero"}
                else:
                    return {"error": "Unknown operation"}
                
                if self.assistant and hasattr(self.assistant, 'speak'):
                    self.assistant.speak(f"The result is {result}")
                
                return {
                    "operation": operation,
                    "numbers": numbers,
                    "result": result
                }
            
            else:
                return {"error": "Invalid parameters for calculation"}
                
        except Exception as e:
            return {"error": f"Calculation error: {str(e)}"}
    
    def get_supported_task_types(self) -> List[str]:
        return ["calculator", "math"]

class NotesPlugin(HydraPlugin):
    """Example notes plugin"""
    
    def __init__(self):
        super().__init__()
        self.notes = {}
    
    def get_info(self) -> PluginInfo:
        return PluginInfo(
            name="Notes Plugin",
            version="1.0.0",
            description="Create, read, and manage notes",
            author="Hydra Team",
            dependencies=[]
        )
    
    async def initialize(self, assistant) -> bool:
        self.assistant = assistant
        self.logger.info("Notes plugin initialized")
        return True
    
    async def handle_task(self, task: Task) -> Dict[str, Any]:
        action = task.parameters.get("action", "list")
        
        if action == "create":
            title = task.parameters.get("title", f"Note_{len(self.notes) + 1}")
            content = task.parameters.get("content", "")
            
            self.notes[title] = {
                "content": content,
                "created_at": datetime.now().isoformat(),
                "updated_at": datetime.now().isoformat()
            }
            
            if self.assistant and hasattr(self.assistant, 'speak'):
                self.assistant.speak(f"Note '{title}' created successfully")
            
            return {
                "action": "create",
                "title": title,
                "status": "success"
            }
        
        elif action == "read":
            title = task.parameters.get("title", "")
            
            if title in self.notes:
                note = self.notes[title]
                
                if self.assistant and hasattr(self.assistant, 'speak'):
                    self.assistant.speak(f"Note '{title}': {note['content']}")
                
                return {
                    "action": "read",
                    "title": title,
                    "note": note
                }
            else:
                return {"error": f"Note '{title}' not found"}
        
        elif action == "list":
            note_list = list(self.notes.keys())
            
            if self.assistant and hasattr(self.assistant, 'speak'):
                if note_list:
                    self.assistant.speak(f"You have {len(note_list)} notes: {', '.join(note_list)}")
                else:
                    self.assistant.speak("You have no notes")
            
            return {
                "action": "list",
                "notes": note_list,
                "count": len(note_list)
            }
        
        elif action == "delete":
            title = task.parameters.get("title", "")
            
            if title in self.notes:
                del self.notes[title]
                
                if self.assistant and hasattr(self.assistant, 'speak'):
                    self.assistant.speak(f"Note '{title}' deleted successfully")
                
                return {
                    "action": "delete",
                    "title": title,
                    "status": "success"
                }
            else:
                return {"error": f"Note '{title}' not found"}
        
        return {"error": "Unknown notes action"}
    
    def get_supported_task_types(self) -> List[str]:
        return ["notes"]

# Plugin creation helper
def create_plugin_template(plugin_name: str, plugin_dir: str = "plugins") -> str:
    """Create a template for a new plugin"""
    
    class_name = ''.join(word.capitalize() for word in plugin_name.split())
    filename = f"{plugin_name.lower().replace(' ', '_')}_plugin.py"
    filepath = os.path.join(plugin_dir, filename)
    
    template = f'''#!/usr/bin/env python3
"""
{plugin_name} Plugin for Hydra AI Assistant
"""

from hydra_plugins import HydraPlugin, PluginInfo
from hydra_ai_assistant import Task
from typing import Dict, List, Any
from datetime import datetime

class {class_name}Plugin(HydraPlugin):
    """
    {plugin_name} plugin for Hydra AI Assistant
    """
    
    def get_info(self) -> PluginInfo:
        return PluginInfo(
            name="{plugin_name}",
            version="1.0.0",
            description="Description of {plugin_name} plugin",
            author="Your Name",
            dependencies=[]
        )
    
    async def initialize(self, assistant) -> bool:
        self.assistant = assistant
        self.logger.info("{plugin_name} plugin initialized")
        return True
    
    async def handle_task(self, task: Task) -> Dict[str, Any]:
        action = task.parameters.get("action", "default")
        
        if action == "default":
            # Implement your plugin logic here
            result = {{
                "action": action,
                "message": "Hello from {plugin_name} plugin!",
                "timestamp": datetime.now().isoformat()
            }}
            
            if self.assistant and hasattr(self.assistant, 'speak'):
                self.assistant.speak(f"{plugin_name} plugin executed successfully")
            
            return result
        
        return {{"error": "Unknown action for {plugin_name} plugin"}}
    
    def get_supported_task_types(self) -> List[str]:
        return ["{plugin_name.lower().replace(' ', '_')}"]
'''
    
    os.makedirs(plugin_dir, exist_ok=True)
    
    with open(filepath, 'w') as f:
        f.write(template)
    
    return filepath