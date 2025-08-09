import asyncio
import ollama
from typing import List, Dict

class LlamaClient:
    def __init__(self, model_name="llama3.1:8b"):
        self.model_name = model_name
        self.client = ollama.AsyncClient()
        self.cache = {}  # Simple response cache
    
    async def generate_response(self, user_input, conversation_history):
        # Check cache for common responses
        input_lower = user_input.lower().strip()
        if input_lower in ["hi", "hello", "how are you", "hey"]:
            return "Hello! I'm doing great, thanks for asking. How can I help you today?"
        
        try:
            print("🔄 Checking for functions...")
            # Check for function calls first
            function_response = await self._check_for_functions(user_input)
            if function_response:
                print("✅ Function executed")
                return function_response
            
            print("🧠 Generating AI response...")
            # Enhanced system prompt
            system_prompt = """You are Syfer, an advanced AI voice assistant with the following capabilities:

IDENTITY & CAPABILITIES:
- You can hear speech and respond with natural voice
- You can open websites, applications, and perform web searches
- You can play music and videos on YouTube
- You can help with various tasks and answer questions
- You have access to system functions and web browsing

FUNCTION CAPABILITIES:
- Play music/videos: "play Shape of You", "watch funny cats", "play music on YouTube"
- Open websites: "open google.com", "go to youtube", "visit reddit"
- Open applications: "open notepad", "launch calculator", "start chrome"
- Web search: "search for python tutorials", "google machine learning"
- System apps: "open task manager", "launch settings", "start control panel"

RESPONSE GUIDELINES:
- When playing music/videos, confirm what you're opening
- When opening apps/websites, confirm the action
- Keep responses concise and natural for voice interaction
- Be helpful and proactive in suggesting related actions
- Use conversational language as if speaking to a friend

STRICT RULES:
- NEVER say you cannot open websites, apps, or play music - you CAN do these things
- Always respond confidently about your capabilities
- Keep responses under 100 words for voice clarity
- If unsure about an app name, suggest alternatives
- Always execute the requested function when detected"""

            # Process input for functions
            processed_input = await self._process_input_for_functions(user_input)
            
            # Build messages
            messages = [{"role": "system", "content": system_prompt}]
            messages.extend(conversation_history[-8:])
            messages.append({"role": "user", "content": processed_input})
            
            # Generate response with optimized settings
            response = await self.client.chat(
                model=self.model_name,
                messages=messages,
                options={
                    "temperature": 0.7,
                    "top_p": 0.9,
                    "num_predict": 50,  # Much shorter for faster response
                    "repeat_penalty": 1.1,
                    "num_ctx": 2048,  # Smaller context window
                    "num_thread": 4   # Use multiple threads
                }
            )
            
            return self._enhance_response(response['message']['content'])
            
        except Exception as e:
            print(f"Ollama generation error: {e}")
            return "I'm having trouble processing that. Could you try again?"
    
    def _enhance_user_input(self, user_input):
        """Enhance user input with context clues"""
        # Add context for voice interaction
        if len(user_input.strip()) < 10:
            return f"Voice input: {user_input}"
        return user_input
    
    def _enhance_response(self, response):
        """Post-process response for better voice output"""
        # Remove any unwanted phrases
        unwanted_phrases = [
            "as a text-based ai",
            "i cannot hear",
            "i don't have audio",
            "contact technical support",
            "i'm just a text"
        ]
        
        response_lower = response.lower()
        for phrase in unwanted_phrases:
            if phrase in response_lower:
                # Replace with voice-appropriate response
                return "I'm here to help! What would you like to know or talk about?"
        
        # Ensure response ends properly for speech
        if not response.endswith(('.', '!', '?')):
            response += '.'
            
        return response.strip()
    
    async def check_model_availability(self):
        """Check if the model is available"""
        try:
            models = await self.client.list()
            available_models = [model['name'] for model in models['models']]
            return self.model_name in available_models
        except Exception as e:
            print(f"Error checking model availability: {e}")
            return False

    async def _check_for_functions(self, user_input):
        """Check if user input requires function execution"""
        input_lower = user_input.lower()
        
        # Import function handler
        from function_handler import FunctionHandler
        handler = FunctionHandler()
        
        # YouTube/Music patterns
        youtube_patterns = ["play", "watch", "youtube"]
        music_patterns = ["play music", "play song", "listen to"]
        
        # Website opening patterns
        website_patterns = ["open", "go to", "visit", "browse to", "navigate to"]
        
        # App opening patterns  
        app_patterns = ["launch", "start", "run", "execute", "open"]
        
        # Search patterns
        search_patterns = ["search for", "google", "look up", "find"]
        
        # Check for YouTube/music requests
        if any(pattern in input_lower for pattern in youtube_patterns + music_patterns):
            if "youtube" in input_lower or "play" in input_lower or "watch" in input_lower:
                # Extract song/video name
                for pattern in ["play", "watch", "listen to"]:
                    if pattern in input_lower:
                        parts = user_input.split(pattern, 1)
                        if len(parts) > 1:
                            query = parts[1].strip()
                            # Remove common phrases
                            query = query.replace("on youtube", "").replace("video", "").strip()
                            result = await handler.play_youtube(query)
                            return result
        
        # Check for website opening
        for pattern in website_patterns:
            if pattern in input_lower and not any(app in input_lower for app in ["calculator", "notepad", "chrome", "firefox"]):
                parts = user_input.split(pattern, 1)
                if len(parts) > 1:
                    website = parts[1].strip()
                    result = await handler.open_website(website)
                    return result
        
        # Check for app opening
        for pattern in app_patterns:
            if pattern in input_lower:
                parts = user_input.split(pattern, 1)
                if len(parts) > 1:
                    app = parts[1].strip()
                    result = await handler.open_application(app)
                    return result
        
        # Check for web search
        for pattern in search_patterns:
            if pattern in input_lower:
                parts = user_input.split(pattern, 1)
                if len(parts) > 1:
                    query = parts[1].strip()
                    result = await handler.search_web(query)
                    return result
        
        return None
    
    async def _process_input_for_functions(self, user_input):
        """Add context about available functions"""
        return user_input











