#!/usr/bin/env python3
"""
Calculator Plugin for Hydra AI Assistant
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from hydra_plugins import HydraPlugin, PluginInfo
from hydra_ai_assistant import Task
from typing import Dict, List, Any
from datetime import datetime
import math
import re

class CalculatorPlugin(HydraPlugin):
    """
    Calculator plugin for Hydra AI Assistant
    Performs mathematical calculations and evaluations
    """
    
    def get_info(self) -> PluginInfo:
        return PluginInfo(
            name="Calculator Plugin",
            version="1.0.0",
            description="Performs mathematical calculations and evaluations",
            author="Hydra Team",
            dependencies=[]
        )
    
    async def initialize(self, assistant) -> bool:
        self.assistant = assistant
        self.logger.info("Calculator plugin initialized")
        return True
    
    async def handle_task(self, task: Task) -> Dict[str, Any]:
        action = task.parameters.get("action", "calculate")
        
        try:
            if action == "calculate":
                return await self._handle_calculation(task.parameters)
            elif action == "convert":
                return await self._handle_conversion(task.parameters)
            elif action == "scientific":
                return await self._handle_scientific(task.parameters)
            else:
                return {"error": f"Unknown calculator action: {action}"}
                
        except Exception as e:
            self.logger.error(f"Calculator plugin error: {e}")
            return {"error": str(e)}
    
    async def _handle_calculation(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Handle basic calculations"""
        expression = parameters.get("expression", "")
        operation = parameters.get("operation", "")
        numbers = parameters.get("numbers", [])
        
        if expression:
            # Safe expression evaluation
            result = self._safe_eval(expression)
            
            if self.assistant and hasattr(self.assistant, 'speak'):
                self.assistant.speak(f"The result of {expression} is {result}")
            
            return {
                "action": "calculate",
                "expression": expression,
                "result": result,
                "timestamp": datetime.now().isoformat()
            }
        
        elif operation and numbers:
            result = self._perform_operation(operation, numbers)
            
            if self.assistant and hasattr(self.assistant, 'speak'):
                self.assistant.speak(f"The result is {result}")
            
            return {
                "action": "calculate",
                "operation": operation,
                "numbers": numbers,
                "result": result,
                "timestamp": datetime.now().isoformat()
            }
        
        else:
            return {"error": "No expression or operation provided"}
    
    async def _handle_conversion(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Handle unit conversions"""
        value = parameters.get("value", 0)
        from_unit = parameters.get("from_unit", "").lower()
        to_unit = parameters.get("to_unit", "").lower()
        
        # Temperature conversions
        if from_unit == "celsius" and to_unit == "fahrenheit":
            result = (value * 9/5) + 32
        elif from_unit == "fahrenheit" and to_unit == "celsius":
            result = (value - 32) * 5/9
        elif from_unit == "celsius" and to_unit == "kelvin":
            result = value + 273.15
        elif from_unit == "kelvin" and to_unit == "celsius":
            result = value - 273.15
        
        # Length conversions
        elif from_unit == "meters" and to_unit == "feet":
            result = value * 3.28084
        elif from_unit == "feet" and to_unit == "meters":
            result = value / 3.28084
        elif from_unit == "kilometers" and to_unit == "miles":
            result = value * 0.621371
        elif from_unit == "miles" and to_unit == "kilometers":
            result = value / 0.621371
        
        # Weight conversions
        elif from_unit == "kilograms" and to_unit == "pounds":
            result = value * 2.20462
        elif from_unit == "pounds" and to_unit == "kilograms":
            result = value / 2.20462
        
        else:
            return {"error": f"Conversion from {from_unit} to {to_unit} not supported"}
        
        if self.assistant and hasattr(self.assistant, 'speak'):
            self.assistant.speak(f"{value} {from_unit} equals {result:.2f} {to_unit}")
        
        return {
            "action": "convert",
            "value": value,
            "from_unit": from_unit,
            "to_unit": to_unit,
            "result": round(result, 6),
            "timestamp": datetime.now().isoformat()
        }
    
    async def _handle_scientific(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Handle scientific calculations"""
        function = parameters.get("function", "").lower()
        value = parameters.get("value", 0)
        
        try:
            if function == "sin":
                result = math.sin(math.radians(value))
            elif function == "cos":
                result = math.cos(math.radians(value))
            elif function == "tan":
                result = math.tan(math.radians(value))
            elif function == "log":
                result = math.log10(value)
            elif function == "ln":
                result = math.log(value)
            elif function == "sqrt":
                result = math.sqrt(value)
            elif function == "factorial":
                result = math.factorial(int(value))
            elif function == "power":
                power = parameters.get("power", 2)
                result = math.pow(value, power)
            else:
                return {"error": f"Scientific function {function} not supported"}
            
            if self.assistant and hasattr(self.assistant, 'speak'):
                self.assistant.speak(f"The {function} of {value} is {result}")
            
            return {
                "action": "scientific",
                "function": function,
                "value": value,
                "result": result,
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {"error": f"Scientific calculation error: {str(e)}"}
    
    def _safe_eval(self, expression: str) -> float:
        """Safely evaluate mathematical expressions"""
        # Remove any potentially dangerous characters
        expression = re.sub(r'[^0-9+\-*/().\s]', '', expression)
        
        # Define allowed names for eval
        allowed_names = {
            "__builtins__": {},
            "abs": abs,
            "round": round,
            "min": min,
            "max": max,
            "sum": sum,
            "pow": pow,
            "sqrt": math.sqrt,
            "sin": math.sin,
            "cos": math.cos,
            "tan": math.tan,
            "log": math.log,
            "pi": math.pi,
            "e": math.e
        }
        
        try:
            result = eval(expression, allowed_names, {})
            return float(result)
        except Exception as e:
            raise ValueError(f"Invalid expression: {expression}")
    
    def _perform_operation(self, operation: str, numbers: List[float]) -> float:
        """Perform basic arithmetic operations"""
        if not numbers:
            raise ValueError("No numbers provided")
        
        if operation == "add":
            return sum(numbers)
        elif operation == "subtract":
            result = numbers[0]
            for num in numbers[1:]:
                result -= num
            return result
        elif operation == "multiply":
            result = 1
            for num in numbers:
                result *= num
            return result
        elif operation == "divide":
            result = numbers[0]
            for num in numbers[1:]:
                if num == 0:
                    raise ValueError("Division by zero")
                result /= num
            return result
        elif operation == "average":
            return sum(numbers) / len(numbers)
        elif operation == "max":
            return max(numbers)
        elif operation == "min":
            return min(numbers)
        else:
            raise ValueError(f"Unknown operation: {operation}")
    
    def get_supported_task_types(self) -> List[str]:
        return ["calculator", "math", "convert"]