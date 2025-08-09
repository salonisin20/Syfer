import speech_recognition as sr
import asyncio
import json
import re
from datetime import datetime
import os
from gtts import gTTS
import pygame
import io
from llama_client import LlamaClient
from function_handler import FunctionHandler
import tempfile
import uuid

class VoiceAssistant:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        
        # Improve microphone sensitivity - make it more sensitive
        self.recognizer.energy_threshold = 100  # Much lower = more sensitive
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.pause_threshold = 0.5  # Shorter pause detection
        
        try:
            # Try specific microphone (change index if needed)
            self.microphone = sr.Microphone(device_index=0)  # Try device 0
            self.audio_available = True
            print("✅ Audio input available")
            
            # Test microphone and show available devices
            print("Available microphones:")
            for index, name in enumerate(sr.Microphone.list_microphone_names()):
                print(f"  {index}: {name}")
                
        except Exception as e:
            print(f"⚠️ Audio input not available: {e}")
            self.microphone = None
            self.audio_available = False
        
        # Initialize pygame for audio playback
        pygame.mixer.init()
        
        self.llama_client = LlamaClient()
        self.function_handler = FunctionHandler()
        self.conversation_history = []
    
    async def listen_for_speech(self):
        """Listen for speech input using Google Speech Recognition"""
        if not self.audio_available:
            return "Audio input not available"
        
        try:
            # Create fresh microphone instance for each listen
            with sr.Microphone() as source:
                print("🎙️ Adjusting for ambient noise...")
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                print(f"🎙️ Energy threshold: {self.recognizer.energy_threshold}")
                print("🎙️ Listening... (speak NOW)")
                
                # Listen with proper timeout handling
                audio = self.recognizer.listen(source, timeout=10, phrase_time_limit=8)
                print(f"🔊 Audio captured! Length: {len(audio.frame_data)} bytes")
            
            print("🔄 Recognizing speech...")
            text = self.recognizer.recognize_google(audio)
            print(f"✅ User said: {text}")
            return text
            
        except sr.WaitTimeoutError:
            print("⏰ Timeout - no speech detected")
            return "No speech detected - please try speaking again"
        except sr.UnknownValueError:
            print("❓ Audio captured but couldn't understand")
            return "Could not understand speech - please speak more clearly"
        except sr.RequestError as e:
            print(f"🌐 Speech recognition service error: {e}")
            return f"Speech recognition error: {e}"
        except Exception as e:
            print(f"🔧 Microphone error: {e}")
            # Reset microphone on error
            try:
                self.microphone = sr.Microphone()
            except:
                pass
            return "Microphone error - please try again"

    async def generate_audio_file(self, text):
        """Generate audio file and return the file path"""
        try:
            print(f"🔊 Generating audio for: {text}")
            
            # Create gTTS object
            tts = gTTS(text=text, lang='en', slow=False)
            
            # Generate unique filename
            audio_filename = f"audio_{uuid.uuid4().hex}.mp3"
            audio_path = os.path.join("static", audio_filename)
            
            # Save audio file
            tts.save(audio_path)
            
            return f"/static/{audio_filename}"
            
        except Exception as e:
            print(f"⚠️ Audio generation error: {e}")
            return None

    async def process_voice_input(self):
        """Process voice input: Speech -> Text -> Ollama -> Speech"""
        # Step 1: Convert speech to text
        speech_text = await self.listen_for_speech()
        
        if "error" in speech_text.lower() or "could not" in speech_text.lower() or "not available" in speech_text.lower():
            response_text = speech_text
        else:
            # Step 2: Send text to Ollama
            print(f"🧠 Processing with Ollama: {speech_text}")
            result = await self.process_text_input(speech_text)
            response_text = result["text"]
        
        # Step 3: Convert Ollama response to speech
        await self.speak_with_gtts(response_text)
        
        return {"text": response_text}

    async def process_text_input(self, text):
        """Process text input and return response from Ollama"""
        try:
            print(f"📝 Processing text: {text}")
            
            # Add conversation context
            context_text = self._add_conversation_context(text)
            
            # Get response from Ollama
            response_text = await self.llama_client.generate_response(context_text, self.conversation_history)
            print(f"🤖 Ollama response: {response_text[:100]}...")
            
            # Add to conversation history
            self.conversation_history.append({"role": "user", "content": text})
            self.conversation_history.append({"role": "assistant", "content": response_text})
            
            # Keep conversation history manageable
            if len(self.conversation_history) > 20:
                self.conversation_history = self.conversation_history[-16:]
            
            return {"text": response_text}
            
        except Exception as e:
            print(f"❌ Error processing text: {e}")
            return {"text": "I'm having trouble understanding that. Could you rephrase your question?"}
    
    def _add_conversation_context(self, text):
        """Add context to user input based on conversation history"""
        # If this is the first message, add greeting context
        if not self.conversation_history:
            return f"[First interaction] {text}"
        
        # If user is asking follow-up questions
        follow_up_indicators = ["what about", "and", "also", "tell me more", "explain"]
        if any(indicator in text.lower() for indicator in follow_up_indicators):
            return f"[Follow-up question] {text}"
        
        return text

    async def process_text_with_voice(self, text):
        """Process text input and generate voice response"""
        try:
            # Get text response from Ollama
            response_text = await self.llama_client.generate_response(text, self.conversation_history)
            
            # Generate audio file for browser playback
            audio_url = await self.generate_audio_file(response_text)
            
            # Add to conversation history
            self.conversation_history.append({"role": "user", "content": text})
            self.conversation_history.append({"role": "assistant", "content": response_text})
            
            return {"text": response_text, "audio_url": audio_url}
            
        except Exception as e:
            print(f"Error processing text with voice: {e}")
            return {"text": "Sorry, I encountered an error processing your request."}

    def cleanup_old_audio_files(self):
        """Clean up old audio files"""
        try:
            import glob
            audio_files = glob.glob("static/audio_*.mp3")
            for file in audio_files:
                if os.path.exists(file):
                    os.remove(file)
        except Exception as e:
            print(f"Cleanup error: {e}")

    async def speak_with_gtts(self, text):
        """Convert text to speech using gTTS and play it"""
        try:
            print(f"🔊 Speaking: {text}")
            
            # Create gTTS object
            tts = gTTS(text=text, lang='en', slow=False)
            
            # Use static folder for temporary audio
            audio_filename = f"temp_audio_{uuid.uuid4().hex}.mp3"
            audio_path = os.path.join("static", audio_filename)
            
            # Ensure static directory exists
            os.makedirs("static", exist_ok=True)
            
            # Save audio file
            tts.save(audio_path)
            
            # Play the audio file
            pygame.mixer.music.load(audio_path)
            pygame.mixer.music.play()
            
            # Wait for playback to finish
            while pygame.mixer.music.get_busy():
                await asyncio.sleep(0.1)
            
            # Stop the mixer before cleanup
            pygame.mixer.music.stop()
            pygame.mixer.music.unload()
            
            # Clean up temporary file with retry
            for attempt in range(3):
                try:
                    await asyncio.sleep(0.1)  # Small delay
                    os.remove(audio_path)
                    break
                except Exception as cleanup_error:
                    if attempt == 2:  # Last attempt
                        print(f"Cleanup warning: {cleanup_error}")
                    else:
                        await asyncio.sleep(0.2)  # Wait before retry
                
        except Exception as e:
            print(f"⚠️ Speech error: {e}")




















