#!/usr/bin/env python3
"""
Weather Plugin for Hydra AI Assistant
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from hydra_plugins import HydraPlugin, PluginInfo
from hydra_ai_assistant import Task
from typing import Dict, List, Any
from datetime import datetime
import requests

class WeatherPlugin(HydraPlugin):
    """
    Weather plugin for Hydra AI Assistant
    Provides current weather and forecast information
    """
    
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
        self.api_key = os.getenv("WEATHER_API_KEY", "demo_key")
        self.logger.info("Weather plugin initialized")
        return True
    
    async def handle_task(self, task: Task) -> Dict[str, Any]:
        action = task.parameters.get("action", "current")
        location = task.parameters.get("location", "London")
        
        try:
            if action == "current":
                weather_data = await self._get_current_weather(location)
                
                if self.assistant and hasattr(self.assistant, 'speak'):
                    temp = weather_data.get("temperature", "unknown")
                    condition = weather_data.get("condition", "unknown")
                    self.assistant.speak(f"The weather in {location} is {condition} with a temperature of {temp}")
                
                return {"action": "current_weather", "data": weather_data}
            
            elif action == "forecast":
                forecast_data = await self._get_weather_forecast(location)
                
                if self.assistant and hasattr(self.assistant, 'speak'):
                    self.assistant.speak(f"Weather forecast for {location} retrieved successfully")
                
                return {"action": "weather_forecast", "data": forecast_data}
            
            else:
                return {"error": f"Unknown weather action: {action}"}
                
        except Exception as e:
            self.logger.error(f"Weather plugin error: {e}")
            return {"error": str(e)}
    
    async def _get_current_weather(self, location: str) -> Dict[str, Any]:
        """Get current weather for location"""
        # Simulate weather API call (replace with real API in production)
        weather_conditions = ["Sunny", "Cloudy", "Partly Cloudy", "Rainy", "Stormy"]
        temperatures = ["18°C", "22°C", "25°C", "20°C", "15°C"]
        
        import random
        
        return {
            "location": location,
            "temperature": random.choice(temperatures),
            "condition": random.choice(weather_conditions),
            "humidity": f"{random.randint(40, 80)}%",
            "wind": f"{random.randint(5, 25)} km/h",
            "pressure": f"{random.randint(1000, 1030)} hPa",
            "timestamp": datetime.now().isoformat()
        }
    
    async def _get_weather_forecast(self, location: str) -> Dict[str, Any]:
        """Get weather forecast for location"""
        # Simulate forecast API call
        conditions = ["Sunny", "Cloudy", "Partly Cloudy", "Rainy", "Stormy"]
        days = ["Today", "Tomorrow", "Day After Tomorrow", "In 3 Days", "In 4 Days"]
        
        import random
        
        forecast = []
        for day in days:
            forecast.append({
                "day": day,
                "high": f"{random.randint(15, 30)}°C",
                "low": f"{random.randint(5, 20)}°C",
                "condition": random.choice(conditions),
                "precipitation": f"{random.randint(0, 80)}%"
            })
        
        return {
            "location": location,
            "forecast": forecast,
            "timestamp": datetime.now().isoformat()
        }
    
    def get_supported_task_types(self) -> List[str]:
        return ["weather"]