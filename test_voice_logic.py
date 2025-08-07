#!/usr/bin/env python3
"""
Test Voice Chat Logic - Test the conversational AI without audio dependencies
"""

import asyncio
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from hydra_ai_assistant import HydraAIAssistant

async def test_conversational_responses():
    """Test the conversational AI responses"""
    print("🤖 Testing Conversational AI Logic")
    print("=" * 40)
    
    # Initialize assistant
    assistant = HydraAIAssistant()
    
    # Test conversations
    test_inputs = [
        "Hello",
        "How are you?",
        "What can you do?",
        "What time is it?",
        "Tell me a joke",
        "Who are you?",
        "Thank you",
        "Calculate something",
        "Random question about weather"
    ]
    
    print("🧪 Testing AI conversation responses...")
    print()
    
    for i, user_input in enumerate(test_inputs, 1):
        print(f"{i}. 👤 User: {user_input}")
        
        try:
            response = await assistant._generate_conversational_response(user_input)
            print(f"   🤖 Hydra: {response}")
        except Exception as e:
            print(f"   ❌ Error: {e}")
        
        print()
    
    print("✅ Conversational AI logic test completed!")

async def test_voice_command_processing():
    """Test voice command processing logic"""
    print("🎤 Testing Voice Command Processing")
    print("=" * 40)
    
    # Initialize assistant
    assistant = HydraAIAssistant()
    
    # Start assistant
    assistant_task = asyncio.create_task(assistant.start())
    await asyncio.sleep(1)
    
    # Test voice commands
    voice_commands = [
        "take photo",
        "system info", 
        "list files",
        "check network",
        "create file",
        "hello there",  # conversational
        "what time is it"  # conversational
    ]
    
    print("🧪 Testing voice command processing...")
    print()
    
    for i, command in enumerate(voice_commands, 1):
        print(f"{i}. 🎤 Voice Command: '{command}'")
        
        try:
            # Test in conversation mode
            response = await assistant._process_voice_command(command, conversation_mode=True)
            if response:
                print(f"   🤖 Response: {response}")
            else:
                print(f"   ⚡ System task executed (no verbal response)")
        except Exception as e:
            print(f"   ❌ Error: {e}")
        
        print()
        await asyncio.sleep(0.5)
    
    # Stop assistant
    await assistant.stop()
    assistant_task.cancel()
    
    print("✅ Voice command processing test completed!")

async def test_wake_word_logic():
    """Test wake word detection logic"""
    print("🎯 Testing Wake Word Detection Logic")
    print("=" * 40)
    
    wake_words = ["hydra", "hey hydra", "ok hydra"]
    
    test_phrases = [
        "Hey Hydra, what time is it?",
        "Hydra, take a photo",
        "OK Hydra, list my files",
        "Hello there",  # No wake word
        "Can you help me?",  # No wake word
        "Hey Hydra, tell me a joke",
        "Hydra system info please"
    ]
    
    print("🧪 Testing wake word detection...")
    print()
    
    for i, phrase in enumerate(test_phrases, 1):
        print(f"{i}. 🗣️  Phrase: '{phrase}'")
        
        phrase_lower = phrase.lower()
        wake_detected = any(wake_word in phrase_lower for wake_word in wake_words)
        
        if wake_detected:
            detected_word = next(wake_word for wake_word in wake_words if wake_word in phrase_lower)
            print(f"   ✅ Wake word detected: '{detected_word}'")
            print(f"   🎯 Would activate conversation mode")
        else:
            print(f"   ❌ No wake word detected")
            print(f"   💤 Would remain in listening mode")
        
        print()
    
    print("✅ Wake word detection logic test completed!")

async def main():
    """Main test function"""
    print("🎤 Hydra Voice Chat - Logic Testing")
    print("🧠 Testing AI conversation and voice processing logic")
    print("=" * 60)
    
    tests = [
        ("Conversational AI Responses", test_conversational_responses),
        ("Voice Command Processing", test_voice_command_processing),
        ("Wake Word Detection Logic", test_wake_word_logic)
    ]
    
    for test_name, test_func in tests:
        print(f"\n{'='*60}")
        print(f"Running: {test_name}")
        print('='*60)
        
        try:
            await test_func()
        except Exception as e:
            print(f"❌ Test failed: {e}")
            import traceback
            traceback.print_exc()
        
        input("\nPress Enter to continue to next test...")
    
    print("\n🎉 All voice logic tests completed!")
    print("💡 The voice chat system is ready - just needs audio dependencies for full functionality")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n👋 Tests interrupted by user")
    except Exception as e:
        print(f"❌ Test error: {e}")