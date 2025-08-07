#!/usr/bin/env python3
"""
Voice Chat Demo - Simple demonstration of voice chat capabilities
"""

import asyncio
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from hydra_voice_chat import HydraVoiceChat, VOICE_AVAILABLE
    from hydra_ai_assistant import HydraAIAssistant
except ImportError as e:
    print(f"Import error: {e}")
    sys.exit(1)

async def simple_voice_demo():
    """Simple voice chat demonstration"""
    print("🎤 Hydra Voice Chat - Simple Demo")
    print("=" * 40)
    
    if not VOICE_AVAILABLE:
        print("❌ Voice support not available!")
        print("📦 Install dependencies:")
        print("   pip install speechrecognition pyttsx3 pyaudio")
        print("\n🔧 System dependencies may also be needed:")
        print("   Linux: sudo apt-get install portaudio19-dev python3-pyaudio")
        print("   macOS: brew install portaudio")
        return
    
    try:
        # Initialize voice chat
        voice_chat = HydraVoiceChat()
        
        print("🚀 Initializing voice chat system...")
        print("💡 This demo will show basic voice interaction")
        print("💡 Say 'Hey Hydra' to activate conversation mode")
        print("💡 Press Ctrl+C to stop")
        print()
        
        # Start voice chat
        await voice_chat.start_voice_chat()
        
    except KeyboardInterrupt:
        print("\n👋 Demo stopped by user")
    except Exception as e:
        print(f"❌ Demo error: {e}")
        import traceback
        traceback.print_exc()

async def text_to_speech_demo():
    """Demonstrate text-to-speech functionality"""
    print("🔊 Text-to-Speech Demo")
    print("=" * 30)
    
    if not VOICE_AVAILABLE:
        print("❌ Voice support not available!")
        return
    
    try:
        from hydra_voice_chat import VoiceProcessor
        
        voice_processor = VoiceProcessor()
        
        test_phrases = [
            "Hello! I am Hydra, your AI assistant.",
            "I can help you with various tasks on your mobile device.",
            "You can ask me to take photos, manage files, or check system information.",
            "I can also have conversations with you using voice commands.",
            "Say 'Hey Hydra' to start talking with me anytime!"
        ]
        
        print("🎵 Playing test phrases...")
        for i, phrase in enumerate(test_phrases, 1):
            print(f"{i}. Speaking: {phrase}")
            voice_processor.speak_text(phrase)
            await asyncio.sleep(1)
        
        print("✅ Text-to-speech demo completed!")
        
    except Exception as e:
        print(f"❌ TTS demo error: {e}")

async def speech_recognition_demo():
    """Demonstrate speech recognition functionality"""
    print("🎤 Speech Recognition Demo")
    print("=" * 35)
    
    if not VOICE_AVAILABLE:
        print("❌ Voice support not available!")
        return
    
    try:
        from hydra_voice_chat import VoiceProcessor
        
        voice_processor = VoiceProcessor()
        
        print("🎤 Speech recognition test")
        print("💡 Speak clearly into your microphone")
        print("💡 You have 10 seconds to speak")
        print()
        
        voice_processor.speak_text("Please say something. I'm listening.")
        
        print("🔴 Listening...")
        text = await voice_processor.listen_for_speech(timeout=10.0)
        
        if text:
            print(f"✅ I heard: '{text}'")
            voice_processor.speak_text(f"You said: {text}")
        else:
            print("❌ No speech detected or couldn't understand")
            voice_processor.speak_text("I didn't hear anything clear enough to understand.")
        
    except Exception as e:
        print(f"❌ Speech recognition demo error: {e}")

async def conversation_demo():
    """Demonstrate AI conversation capabilities"""
    print("💬 AI Conversation Demo")
    print("=" * 30)
    
    try:
        from hydra_voice_chat import AIProcessor
        
        ai_processor = AIProcessor()
        
        test_conversations = [
            "Hello, how are you?",
            "What can you do?",
            "What time is it?",
            "Tell me a joke",
            "Who are you?",
            "Thank you for your help"
        ]
        
        print("🤖 Testing AI conversation responses...")
        
        for question in test_conversations:
            print(f"\n👤 User: {question}")
            response = await ai_processor.process_conversation(question)
            print(f"🤖 Hydra: {response}")
        
        print("\n✅ Conversation demo completed!")
        
    except Exception as e:
        print(f"❌ Conversation demo error: {e}")

async def integrated_demo():
    """Demonstrate integrated voice + AI functionality"""
    print("🎯 Integrated Voice + AI Demo")
    print("=" * 40)
    
    if not VOICE_AVAILABLE:
        print("❌ Voice support not available!")
        return
    
    try:
        from hydra_voice_chat import VoiceProcessor, AIProcessor
        
        voice_processor = VoiceProcessor()
        ai_processor = AIProcessor()
        
        print("🎤 This demo combines speech recognition with AI responses")
        print("💡 Speak a question or command")
        print("💡 The AI will respond and speak back to you")
        print()
        
        voice_processor.speak_text("Hello! Ask me a question and I'll respond with voice.")
        
        for round_num in range(3):
            print(f"\n🔄 Round {round_num + 1}/3")
            print("🎤 Listening for your question...")
            
            user_input = await voice_processor.listen_for_speech(timeout=15.0)
            
            if user_input:
                print(f"👤 You said: {user_input}")
                
                # Generate AI response
                ai_response = await ai_processor.process_conversation(user_input)
                print(f"🤖 AI Response: {ai_response}")
                
                # Speak the response
                voice_processor.speak_text(ai_response)
            else:
                print("❌ No speech detected")
                voice_processor.speak_text("I didn't hear anything. Let's try again.")
        
        voice_processor.speak_text("That concludes our integrated demo. Thank you!")
        print("✅ Integrated demo completed!")
        
    except Exception as e:
        print(f"❌ Integrated demo error: {e}")

async def main():
    """Main demo function"""
    print("🎤 Hydra Voice Chat - Demo Suite")
    print("🗣️  Voice interaction demonstrations")
    print("=" * 50)
    
    demos = {
        "1": ("Text-to-Speech Demo", text_to_speech_demo),
        "2": ("Speech Recognition Demo", speech_recognition_demo),
        "3": ("AI Conversation Demo", conversation_demo),
        "4": ("Integrated Voice + AI Demo", integrated_demo),
        "5": ("Full Voice Chat Demo", simple_voice_demo),
        "6": ("All Demos", None)
    }
    
    print("\nAvailable demos:")
    for key, (name, _) in demos.items():
        print(f"  {key}. {name}")
    
    try:
        choice = input("\nSelect demo (1-6): ").strip()
        
        if choice == "6":
            # Run all demos
            for key, (name, func) in demos.items():
                if func and key != "6":
                    print(f"\n{'='*60}")
                    print(f"Running: {name}")
                    print('='*60)
                    await func()
                    
                    if key != "5":  # Don't wait after the last demo
                        input("\nPress Enter to continue to next demo...")
            
            print("\n🎉 All demos completed!")
            
        elif choice in demos and demos[choice][1]:
            await demos[choice][1]()
        else:
            print("Invalid choice. Running text-to-speech demo...")
            await text_to_speech_demo()
            
    except KeyboardInterrupt:
        print("\n👋 Demo interrupted by user")
    except Exception as e:
        print(f"❌ Demo error: {e}")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n👋 Voice chat demo terminated")
    except Exception as e:
        print(f"❌ Fatal error: {e}")
        print("\nMake sure voice dependencies are installed:")
        print("pip install speechrecognition pyttsx3 pyaudio")