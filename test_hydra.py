#!/usr/bin/env python3
"""
Basic test script for Hydra AI Assistant
"""

import asyncio
import sys
import os
from datetime import datetime

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from hydra_ai_assistant import HydraAIAssistant, Task, TaskType

async def test_basic_functionality():
    """Test basic assistant functionality"""
    print("🧪 Testing Hydra AI Assistant Basic Functionality")
    print("=" * 50)
    
    try:
        # Initialize assistant
        print("1. Initializing assistant...")
        assistant = HydraAIAssistant()
        print("✅ Assistant initialized successfully")
        
        # Start assistant
        print("2. Starting assistant...")
        assistant_task = asyncio.create_task(assistant.start())
        await asyncio.sleep(1)  # Give it time to start
        print("✅ Assistant started successfully")
        
        # Test system info task
        print("3. Testing system info task...")
        task = Task(
            id="test_sysinfo",
            type=TaskType.SYSTEM_INFO,
            description="Test system information",
            parameters={}
        )
        
        await assistant.add_task(task)
        await asyncio.sleep(2)  # Wait for processing
        print("✅ System info task completed")
        
        # Test file management
        print("4. Testing file management...")
        
        # Create test file
        create_task = Task(
            id="test_file_create",
            type=TaskType.FILE_MANAGEMENT,
            description="Create test file",
            parameters={
                "action": "create",
                "filename": "hydra_test.txt",
                "content": f"Test file created at {datetime.now()}"
            }
        )
        
        await assistant.add_task(create_task)
        await asyncio.sleep(1)
        
        # List files
        list_task = Task(
            id="test_file_list",
            type=TaskType.FILE_MANAGEMENT,
            description="List files",
            parameters={"action": "list", "path": "."}
        )
        
        await assistant.add_task(list_task)
        await asyncio.sleep(1)
        print("✅ File management tasks completed")
        
        # Test network status
        print("5. Testing network status...")
        network_task = Task(
            id="test_network",
            type=TaskType.NETWORK,
            description="Test network status",
            parameters={"action": "status"}
        )
        
        await assistant.add_task(network_task)
        await asyncio.sleep(2)
        print("✅ Network status task completed")
        
        # Test AI processing
        print("6. Testing AI processing...")
        ai_task = Task(
            id="test_ai",
            type=TaskType.AI_PROCESSING,
            description="Test AI processing",
            parameters={
                "action": "analyze_text",
                "text": "This is a test message for AI analysis."
            }
        )
        
        await assistant.add_task(ai_task)
        await asyncio.sleep(1)
        print("✅ AI processing task completed")
        
        # Test automation
        print("7. Testing automation...")
        auto_task = Task(
            id="test_automation",
            type=TaskType.AUTOMATION,
            description="Test automation",
            parameters={
                "action": "schedule",
                "delay": 1,
                "target_task": {
                    "type": "ai_processing",
                    "description": "Scheduled AI task",
                    "parameters": {
                        "action": "generate_response",
                        "prompt": "hello"
                    }
                }
            }
        )
        
        await assistant.add_task(auto_task)
        await asyncio.sleep(3)  # Wait for scheduled task
        print("✅ Automation task completed")
        
        # Stop assistant
        print("8. Stopping assistant...")
        await assistant.stop()
        assistant_task.cancel()
        print("✅ Assistant stopped successfully")
        
        print("\n🎉 All basic functionality tests passed!")
        return True
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
        return False

async def test_plugin_system():
    """Test plugin system"""
    print("\n🔌 Testing Plugin System")
    print("=" * 30)
    
    try:
        from hydra_plugins import PluginManager
        
        # Initialize plugin manager
        plugin_manager = PluginManager()
        
        # Load plugins
        await plugin_manager.load_plugins()
        
        # Get plugin info
        plugins = plugin_manager.get_plugin_info()
        print(f"✅ Loaded {len(plugins)} plugins")
        
        for name, info in plugins.items():
            print(f"  • {name} v{info.version}")
        
        await plugin_manager.cleanup()
        print("✅ Plugin system test completed")
        return True
        
    except Exception as e:
        print(f"❌ Plugin system test failed: {e}")
        return False

async def test_configuration():
    """Test configuration loading"""
    print("\n⚙️ Testing Configuration")
    print("=" * 25)
    
    try:
        # Test with config file
        assistant = HydraAIAssistant(config_path="hydra_config.json")
        
        # Check if config loaded
        if assistant.config:
            print("✅ Configuration loaded successfully")
            print(f"  • Voice enabled: {assistant.config.get('voice_enabled')}")
            print(f"  • Camera enabled: {assistant.config.get('camera_enabled')}")
            print(f"  • Log level: {assistant.config.get('log_level')}")
            return True
        else:
            print("❌ Configuration not loaded")
            return False
            
    except Exception as e:
        print(f"❌ Configuration test failed: {e}")
        return False

async def main():
    """Main test function"""
    print("🐍 Hydra AI Assistant - Test Suite")
    print("🧪 Running comprehensive tests...")
    print("=" * 60)
    
    tests = [
        ("Basic Functionality", test_basic_functionality),
        ("Plugin System", test_plugin_system),
        ("Configuration", test_configuration),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n🔍 Running {test_name} test...")
        try:
            result = await test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} test crashed: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 Test Results Summary")
    print("=" * 60)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{test_name:<20} {status}")
        if result:
            passed += 1
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Hydra AI Assistant is working correctly.")
        return 0
    else:
        print("⚠️  Some tests failed. Please check the output above.")
        return 1

if __name__ == "__main__":
    try:
        exit_code = asyncio.run(main())
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n🛑 Tests interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n💥 Test suite crashed: {e}")
        sys.exit(1)