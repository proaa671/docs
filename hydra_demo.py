#!/usr/bin/env python3
"""
Hydra AI Assistant Demo Script
Demonstrates the capabilities of the Hydra AI Assistant
"""

import asyncio
import time
from datetime import datetime
from hydra_ai_assistant import HydraAIAssistant, Task, TaskType
from hydra_plugins import PluginManager

async def demo_basic_functionality():
    """Demo basic assistant functionality"""
    print("🚀 Starting Hydra AI Assistant Demo")
    print("=" * 50)
    
    # Initialize assistant
    assistant = HydraAIAssistant()
    
    # Start assistant in background
    assistant_task = asyncio.create_task(assistant.start())
    
    # Wait a moment for initialization
    await asyncio.sleep(1)
    
    print("\n📋 Demo 1: System Information")
    print("-" * 30)
    
    # System info task
    task1 = Task(
        id="demo_sysinfo",
        type=TaskType.SYSTEM_INFO,
        description="Get system information",
        parameters={}
    )
    
    await assistant.add_task(task1)
    await asyncio.sleep(2)
    
    print("\n📁 Demo 2: File Management")
    print("-" * 30)
    
    # Create a test file
    task2 = Task(
        id="demo_file_create",
        type=TaskType.FILE_MANAGEMENT,
        description="Create test file",
        parameters={
            "action": "create",
            "filename": "hydra_test.txt",
            "content": "Hello from Hydra AI Assistant!"
        }
    )
    
    await assistant.add_task(task2)
    await asyncio.sleep(1)
    
    # List files
    task3 = Task(
        id="demo_file_list",
        type=TaskType.FILE_MANAGEMENT,
        description="List files",
        parameters={"action": "list", "path": "."}
    )
    
    await assistant.add_task(task3)
    await asyncio.sleep(1)
    
    print("\n🌐 Demo 3: Network Status")
    print("-" * 30)
    
    task4 = Task(
        id="demo_network",
        type=TaskType.NETWORK,
        description="Check network status",
        parameters={"action": "status"}
    )
    
    await assistant.add_task(task4)
    await asyncio.sleep(2)
    
    print("\n🎤 Demo 4: Text-to-Speech")
    print("-" * 30)
    
    task5 = Task(
        id="demo_tts",
        type=TaskType.AUDIO,
        description="Text-to-speech demo",
        parameters={
            "action": "speak",
            "text": "Hello! This is Hydra AI Assistant speaking. I can help you with various tasks on your mobile device."
        }
    )
    
    await assistant.add_task(task5)
    await asyncio.sleep(3)
    
    print("\n🤖 Demo 5: AI Processing")
    print("-" * 30)
    
    task6 = Task(
        id="demo_ai_text",
        type=TaskType.AI_PROCESSING,
        description="Analyze text",
        parameters={
            "action": "analyze_text",
            "text": "Hydra AI Assistant is a powerful mobile AI companion that can perform various device tasks."
        }
    )
    
    await assistant.add_task(task6)
    await asyncio.sleep(1)
    
    task7 = Task(
        id="demo_ai_chat",
        type=TaskType.AI_PROCESSING,
        description="Generate AI response",
        parameters={
            "action": "generate_response",
            "prompt": "hello"
        }
    )
    
    await assistant.add_task(task7)
    await asyncio.sleep(1)
    
    print("\n⚡ Demo 6: Automation")
    print("-" * 30)
    
    task8 = Task(
        id="demo_automation",
        type=TaskType.AUTOMATION,
        description="Schedule a task",
        parameters={
            "action": "schedule",
            "delay": 2,
            "target_task": {
                "type": "audio",
                "description": "Scheduled speech",
                "parameters": {
                    "action": "speak",
                    "text": "This is a scheduled task executed after 2 seconds!"
                }
            }
        }
    )
    
    await assistant.add_task(task8)
    await asyncio.sleep(4)
    
    print("\n✅ Demo completed successfully!")
    
    # Cleanup
    await assistant.stop()
    assistant_task.cancel()

async def demo_plugin_system():
    """Demo plugin system functionality"""
    print("\n🔌 Plugin System Demo")
    print("=" * 50)
    
    # Initialize plugin manager
    plugin_manager = PluginManager()
    
    # Load plugins
    await plugin_manager.load_plugins()
    
    # Show loaded plugins
    plugins = plugin_manager.get_plugin_info()
    print(f"\n📦 Loaded {len(plugins)} plugins:")
    for name, info in plugins.items():
        print(f"  • {name} v{info.version} - {info.description}")
    
    # Test weather plugin
    if "Weather Plugin" in plugins:
        print("\n🌤️  Testing Weather Plugin:")
        weather_task = Task(
            id="demo_weather",
            type=TaskType("weather"),
            description="Get weather info",
            parameters={"action": "current", "location": "New York"}
        )
        
        result = await plugin_manager.handle_task(weather_task)
        if result:
            print(f"Weather result: {result}")
    
    # Test calculator plugin
    if "Calculator Plugin" in plugins:
        print("\n🧮 Testing Calculator Plugin:")
        calc_task = Task(
            id="demo_calc",
            type=TaskType("calculator"),
            description="Perform calculation",
            parameters={"action": "calculate", "expression": "2 + 3 * 4"}
        )
        
        result = await plugin_manager.handle_task(calc_task)
        if result:
            print(f"Calculation result: {result}")
    
    await plugin_manager.cleanup()

async def demo_mobile_api():
    """Demo mobile API functionality"""
    print("\n📱 Mobile API Demo")
    print("=" * 50)
    
    from hydra_mobile_interface import HydraMobileAPI, HydraMobileIntegration
    
    # Initialize assistant and API
    assistant = HydraAIAssistant()
    mobile_api = HydraMobileAPI(assistant)
    
    print("🚀 Mobile API initialized")
    print("📚 Available endpoints:")
    print("  • GET  /health - Health check")
    print("  • POST /tasks - Create task")
    print("  • GET  /tasks/{id} - Get task result")
    print("  • POST /voice/speak - Text-to-speech")
    print("  • POST /camera/capture - Capture photo")
    print("  • GET  /system/info - System information")
    print("  • POST /ai/chat - Chat with AI")
    
    # Generate client code examples
    print("\n📱 Flutter Client Code:")
    print("-" * 30)
    flutter_code = HydraMobileIntegration.generate_flutter_client()
    print(flutter_code[:500] + "...")
    
    print("\n⚛️  React Native Client Code:")
    print("-" * 30)
    rn_code = HydraMobileIntegration.generate_react_native_client()
    print(rn_code[:500] + "...")

async def interactive_demo():
    """Interactive demo mode"""
    print("\n🎮 Interactive Demo Mode")
    print("=" * 50)
    
    assistant = HydraAIAssistant()
    assistant_task = asyncio.create_task(assistant.start())
    
    print("Available commands:")
    print("  1. system - Get system information")
    print("  2. speak <text> - Text-to-speech")
    print("  3. files - List files")
    print("  4. network - Check network status")
    print("  5. ai <prompt> - Chat with AI")
    print("  6. calc <expression> - Calculate")
    print("  7. quit - Exit demo")
    print()
    
    try:
        while True:
            command = input("Hydra Demo> ").strip().lower()
            
            if command == "quit":
                break
            elif command == "system":
                task = Task(
                    id=f"interactive_{int(time.time())}",
                    type=TaskType.SYSTEM_INFO,
                    description="Get system info",
                    parameters={}
                )
                await assistant.add_task(task)
                
            elif command.startswith("speak "):
                text = command[6:]
                task = Task(
                    id=f"interactive_{int(time.time())}",
                    type=TaskType.AUDIO,
                    description="Speak text",
                    parameters={"action": "speak", "text": text}
                )
                await assistant.add_task(task)
                
            elif command == "files":
                task = Task(
                    id=f"interactive_{int(time.time())}",
                    type=TaskType.FILE_MANAGEMENT,
                    description="List files",
                    parameters={"action": "list", "path": "."}
                )
                await assistant.add_task(task)
                
            elif command == "network":
                task = Task(
                    id=f"interactive_{int(time.time())}",
                    type=TaskType.NETWORK,
                    description="Network status",
                    parameters={"action": "status"}
                )
                await assistant.add_task(task)
                
            elif command.startswith("ai "):
                prompt = command[3:]
                task = Task(
                    id=f"interactive_{int(time.time())}",
                    type=TaskType.AI_PROCESSING,
                    description="AI chat",
                    parameters={"action": "generate_response", "prompt": prompt}
                )
                await assistant.add_task(task)
                
            elif command.startswith("calc "):
                expression = command[5:]
                # This would work with the calculator plugin
                print(f"Calculator: {expression} (plugin required)")
                
            else:
                print("Unknown command. Type 'quit' to exit.")
            
            await asyncio.sleep(0.5)
    
    except KeyboardInterrupt:
        pass
    finally:
        await assistant.stop()
        assistant_task.cancel()

async def main():
    """Main demo function"""
    print("🐍 Hydra AI Assistant - Comprehensive Demo")
    print("🤖 A powerful AI assistant for mobile devices")
    print("=" * 60)
    
    demos = {
        "1": ("Basic Functionality", demo_basic_functionality),
        "2": ("Plugin System", demo_plugin_system),
        "3": ("Mobile API", demo_mobile_api),
        "4": ("Interactive Mode", interactive_demo),
        "5": ("All Demos", None)
    }
    
    print("\nAvailable demos:")
    for key, (name, _) in demos.items():
        print(f"  {key}. {name}")
    
    choice = input("\nSelect demo (1-5): ").strip()
    
    if choice == "5":
        # Run all demos
        await demo_basic_functionality()
        await demo_plugin_system()
        await demo_mobile_api()
        print("\n🎉 All demos completed!")
    elif choice in demos and demos[choice][1]:
        await demos[choice][1]()
    else:
        print("Invalid choice. Running basic functionality demo...")
        await demo_basic_functionality()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n👋 Demo interrupted. Goodbye!")
    except Exception as e:
        print(f"\n❌ Demo error: {e}")
        print("Make sure all dependencies are installed: pip install -r requirements.txt")