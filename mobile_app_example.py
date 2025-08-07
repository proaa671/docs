#!/usr/bin/env python3
"""
Mobile App Example - Demonstrates how to integrate Hydra AI Assistant into a mobile app
This example uses Kivy to create a simple mobile-like interface
"""

import asyncio
import threading
import time
from datetime import datetime
from typing import Dict, Any

# Try to import Kivy for mobile UI (optional)
try:
    from kivy.app import App
    from kivy.uix.boxlayout import BoxLayout
    from kivy.uix.button import Button
    from kivy.uix.label import Label
    from kivy.uix.textinput import TextInput
    from kivy.uix.scrollview import ScrollView
    from kivy.clock import Clock
    KIVY_AVAILABLE = True
except ImportError:
    KIVY_AVAILABLE = False
    print("Kivy not available. Install with: pip install kivy")

from hydra_ai_assistant import HydraAIAssistant, Task, TaskType

class HydraMobileApp:
    """Mobile app interface for Hydra AI Assistant"""
    
    def __init__(self):
        self.assistant = HydraAIAssistant()
        self.assistant_task = None
        self.running = False
        self.results = []
        
    async def start_assistant(self):
        """Start the AI assistant"""
        self.assistant_task = asyncio.create_task(self.assistant.start())
        self.running = True
        
    async def stop_assistant(self):
        """Stop the AI assistant"""
        if self.assistant_task:
            await self.assistant.stop()
            self.assistant_task.cancel()
            self.running = False
    
    async def execute_task(self, task_type: str, description: str, parameters: Dict[str, Any]) -> str:
        """Execute a task and return result"""
        if not self.running:
            return "Assistant not running"
        
        try:
            task = Task(
                id=f"mobile_{int(time.time())}",
                type=TaskType(task_type),
                description=description,
                parameters=parameters
            )
            
            await self.assistant.add_task(task)
            await asyncio.sleep(1)  # Wait for processing
            
            return f"Task '{description}' completed successfully"
            
        except Exception as e:
            return f"Error: {str(e)}"
    
    async def get_system_info(self) -> str:
        """Get system information"""
        return await self.execute_task(
            "system_info",
            "Get system information",
            {}
        )
    
    async def speak_text(self, text: str) -> str:
        """Speak text"""
        return await self.execute_task(
            "audio",
            "Speak text",
            {"action": "speak", "text": text}
        )
    
    async def list_files(self, path: str = ".") -> str:
        """List files"""
        return await self.execute_task(
            "file_management",
            "List files",
            {"action": "list", "path": path}
        )
    
    async def capture_photo(self) -> str:
        """Capture photo"""
        return await self.execute_task(
            "camera",
            "Capture photo",
            {"action": "capture"}
        )
    
    async def check_network(self) -> str:
        """Check network status"""
        return await self.execute_task(
            "network",
            "Check network status",
            {"action": "status"}
        )
    
    async def chat_with_ai(self, prompt: str) -> str:
        """Chat with AI"""
        return await self.execute_task(
            "ai_processing",
            "Chat with AI",
            {"action": "generate_response", "prompt": prompt}
        )

# Kivy-based Mobile UI (if available)
if KIVY_AVAILABLE:
    class HydraKivyApp(App):
        """Kivy-based mobile app interface"""
        
        def build(self):
            self.hydra_app = HydraMobileApp()
            self.loop = asyncio.new_event_loop()
            
            # Start assistant in background thread
            self.assistant_thread = threading.Thread(target=self._run_assistant)
            self.assistant_thread.daemon = True
            self.assistant_thread.start()
            
            # Main layout
            main_layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
            
            # Title
            title = Label(
                text='🐍 Hydra AI Assistant',
                size_hint_y=None,
                height=50,
                font_size=24
            )
            main_layout.add_widget(title)
            
            # Status
            self.status_label = Label(
                text='Status: Starting...',
                size_hint_y=None,
                height=30,
                font_size=16
            )
            main_layout.add_widget(self.status_label)
            
            # Buttons layout
            buttons_layout = BoxLayout(orientation='vertical', spacing=5)
            
            # System info button
            sys_btn = Button(text='📊 System Info', size_hint_y=None, height=50)
            sys_btn.bind(on_press=self.get_system_info)
            buttons_layout.add_widget(sys_btn)
            
            # Speak button
            speak_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=50)
            self.speak_input = TextInput(hint_text='Enter text to speak...', multiline=False)
            speak_btn = Button(text='🎤 Speak', size_hint_x=None, width=100)
            speak_btn.bind(on_press=self.speak_text)
            speak_layout.add_widget(self.speak_input)
            speak_layout.add_widget(speak_btn)
            buttons_layout.add_widget(speak_layout)
            
            # File list button
            files_btn = Button(text='📁 List Files', size_hint_y=None, height=50)
            files_btn.bind(on_press=self.list_files)
            buttons_layout.add_widget(files_btn)
            
            # Camera button
            camera_btn = Button(text='📷 Take Photo', size_hint_y=None, height=50)
            camera_btn.bind(on_press=self.capture_photo)
            buttons_layout.add_widget(camera_btn)
            
            # Network button
            network_btn = Button(text='🌐 Check Network', size_hint_y=None, height=50)
            network_btn.bind(on_press=self.check_network)
            buttons_layout.add_widget(network_btn)
            
            # AI Chat
            chat_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height=50)
            self.chat_input = TextInput(hint_text='Chat with AI...', multiline=False)
            chat_btn = Button(text='🤖 Chat', size_hint_x=None, width=100)
            chat_btn.bind(on_press=self.chat_with_ai)
            chat_layout.add_widget(self.chat_input)
            chat_layout.add_widget(chat_btn)
            buttons_layout.add_widget(chat_layout)
            
            main_layout.add_widget(buttons_layout)
            
            # Results area
            results_label = Label(text='Results:', size_hint_y=None, height=30)
            main_layout.add_widget(results_label)
            
            self.results_text = Label(
                text='Ready to execute tasks...',
                text_size=(None, None),
                valign='top'
            )
            
            scroll = ScrollView()
            scroll.add_widget(self.results_text)
            main_layout.add_widget(scroll)
            
            # Update status periodically
            Clock.schedule_interval(self.update_status, 1.0)
            
            return main_layout
        
        def _run_assistant(self):
            """Run assistant in background thread"""
            asyncio.set_event_loop(self.loop)
            self.loop.run_until_complete(self.hydra_app.start_assistant())
        
        def update_status(self, dt):
            """Update status label"""
            if self.hydra_app.running:
                self.status_label.text = f'Status: Running - {datetime.now().strftime("%H:%M:%S")}'
            else:
                self.status_label.text = 'Status: Starting...'
        
        def _execute_async_task(self, coro):
            """Execute async task in background"""
            def run_task():
                try:
                    result = self.loop.run_until_complete(coro)
                    Clock.schedule_once(lambda dt: self._update_results(result), 0)
                except Exception as e:
                    Clock.schedule_once(lambda dt: self._update_results(f"Error: {e}"), 0)
            
            thread = threading.Thread(target=run_task)
            thread.daemon = True
            thread.start()
        
        def _update_results(self, result):
            """Update results display"""
            timestamp = datetime.now().strftime("%H:%M:%S")
            new_result = f"[{timestamp}] {result}\n"
            self.results_text.text = new_result + self.results_text.text
            self.results_text.text_size = (self.results_text.parent.width, None)
        
        def get_system_info(self, instance):
            """Get system info button handler"""
            self._execute_async_task(self.hydra_app.get_system_info())
        
        def speak_text(self, instance):
            """Speak text button handler"""
            text = self.speak_input.text.strip()
            if text:
                self._execute_async_task(self.hydra_app.speak_text(text))
                self.speak_input.text = ""
        
        def list_files(self, instance):
            """List files button handler"""
            self._execute_async_task(self.hydra_app.list_files())
        
        def capture_photo(self, instance):
            """Capture photo button handler"""
            self._execute_async_task(self.hydra_app.capture_photo())
        
        def check_network(self, instance):
            """Check network button handler"""
            self._execute_async_task(self.hydra_app.check_network())
        
        def chat_with_ai(self, instance):
            """Chat with AI button handler"""
            prompt = self.chat_input.text.strip()
            if prompt:
                self._execute_async_task(self.hydra_app.chat_with_ai(prompt))
                self.chat_input.text = ""
        
        def on_stop(self):
            """App stop handler"""
            if hasattr(self, 'hydra_app'):
                self.loop.run_until_complete(self.hydra_app.stop_assistant())

# Console-based Mobile App Simulator
class ConsoleMobileApp:
    """Console-based mobile app simulator"""
    
    def __init__(self):
        self.hydra_app = HydraMobileApp()
        self.running = False
    
    async def start(self):
        """Start the console app"""
        print("🐍 Hydra AI Assistant - Mobile App Simulator")
        print("=" * 50)
        
        # Start assistant
        print("🚀 Starting AI Assistant...")
        await self.hydra_app.start_assistant()
        await asyncio.sleep(1)
        print("✅ AI Assistant started successfully")
        
        self.running = True
        
        # Show menu
        await self.show_menu()
    
    async def show_menu(self):
        """Show interactive menu"""
        while self.running:
            print("\n📱 Mobile App Menu:")
            print("1. 📊 Get System Info")
            print("2. 🎤 Speak Text")
            print("3. 📁 List Files")
            print("4. 📷 Take Photo")
            print("5. 🌐 Check Network")
            print("6. 🤖 Chat with AI")
            print("7. 🚪 Exit")
            
            try:
                choice = input("\nSelect option (1-7): ").strip()
                
                if choice == "1":
                    result = await self.hydra_app.get_system_info()
                    print(f"📊 Result: {result}")
                
                elif choice == "2":
                    text = input("Enter text to speak: ").strip()
                    if text:
                        result = await self.hydra_app.speak_text(text)
                        print(f"🎤 Result: {result}")
                
                elif choice == "3":
                    path = input("Enter path (or press Enter for current): ").strip() or "."
                    result = await self.hydra_app.list_files(path)
                    print(f"📁 Result: {result}")
                
                elif choice == "4":
                    result = await self.hydra_app.capture_photo()
                    print(f"📷 Result: {result}")
                
                elif choice == "5":
                    result = await self.hydra_app.check_network()
                    print(f"🌐 Result: {result}")
                
                elif choice == "6":
                    prompt = input("Enter your message: ").strip()
                    if prompt:
                        result = await self.hydra_app.chat_with_ai(prompt)
                        print(f"🤖 Result: {result}")
                
                elif choice == "7":
                    print("👋 Exiting...")
                    self.running = False
                
                else:
                    print("❌ Invalid choice. Please select 1-7.")
                    
            except KeyboardInterrupt:
                print("\n👋 Exiting...")
                self.running = False
            except Exception as e:
                print(f"❌ Error: {e}")
        
        # Stop assistant
        await self.hydra_app.stop_assistant()
        print("✅ AI Assistant stopped")

async def main():
    """Main function"""
    print("🐍 Hydra AI Assistant - Mobile App Example")
    print("=" * 50)
    
    if KIVY_AVAILABLE:
        print("📱 Kivy detected - you can run the GUI version")
        print("1. Console version")
        print("2. GUI version (Kivy)")
        
        choice = input("Select version (1-2): ").strip()
        
        if choice == "2":
            print("🚀 Starting GUI version...")
            app = HydraKivyApp()
            app.run()
            return
    
    # Run console version
    print("🚀 Starting console version...")
    console_app = ConsoleMobileApp()
    await console_app.start()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Make sure all dependencies are installed.")