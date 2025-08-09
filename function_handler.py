import webbrowser
import subprocess
import platform
import os
import psutil
import time

class FunctionHandler:
    def __init__(self):
        self.system = platform.system().lower()
    
    async def open_website(self, url):
        """Open a website in the default browser"""
        try:
            # Common website shortcuts
            website_shortcuts = {
                "google": "google.com",
                "youtube": "youtube.com", 
                "facebook": "facebook.com",
                "twitter": "twitter.com",
                "instagram": "instagram.com",
                "reddit": "reddit.com",
                "github": "github.com",
                "stackoverflow": "stackoverflow.com",
                "gmail": "gmail.com",
                "netflix": "netflix.com",
                "amazon": "amazon.com",
                "wikipedia": "wikipedia.org"
            }
            
            url = url.lower().strip()
            if url in website_shortcuts:
                url = website_shortcuts[url]
            
            if not url.startswith(('http://', 'https://')):
                url = 'https://' + url
                
            webbrowser.open(url)
            return f"✅ Opening {url} in your browser"
        except Exception as e:
            return f"❌ Sorry, I couldn't open that website: {e}"
    
    async def open_application(self, app_name):
        """Open an application with enhanced detection"""
        try:
            app_name = app_name.lower().strip()
            
            if self.system == "windows":
                apps = {
                    # Basic apps
                    "notepad": "notepad.exe",
                    "calculator": "calc.exe", 
                    "paint": "mspaint.exe",
                    "wordpad": "wordpad.exe",
                    
                    # Browsers
                    "chrome": "chrome.exe",
                    "firefox": "firefox.exe", 
                    "edge": "msedge.exe",
                    "browser": "msedge.exe",
                    
                    # System tools
                    "explorer": "explorer.exe",
                    "file explorer": "explorer.exe",
                    "files": "explorer.exe",
                    "cmd": "cmd.exe",
                    "command prompt": "cmd.exe",
                    "powershell": "powershell.exe",
                    "task manager": "taskmgr.exe",
                    "control panel": "control.exe",
                    "settings": "ms-settings:",
                    "registry": "regedit.exe",
                    
                    # Media & Communication
                    "spotify": "spotify.exe",
                    "discord": "discord.exe",
                    "skype": "skype.exe",
                    "zoom": "zoom.exe",
                    "teams": "teams.exe",
                    "vlc": "vlc.exe",
                    
                    # Development
                    "vscode": "code.exe",
                    "visual studio code": "code.exe",
                    "code": "code.exe",
                    "visual studio": "devenv.exe",
                    "git bash": "git-bash.exe",
                    
                    # Gaming
                    "steam": "steam.exe",
                    "epic games": "epicgameslauncher.exe",
                    
                    # Office
                    "word": "winword.exe",
                    "excel": "excel.exe", 
                    "powerpoint": "powerpnt.exe",
                    "outlook": "outlook.exe"
                }
                
                if app_name in apps:
                    if app_name == "settings":
                        subprocess.run(["start", apps[app_name]], shell=True)
                    else:
                        subprocess.Popen(apps[app_name], shell=True)
                    return f"✅ Opening {app_name.title()}"
                else:
                    # Try to find and open by name
                    subprocess.Popen(f"start {app_name}", shell=True)
                    return f"✅ Attempting to open {app_name.title()}"
                    
            return f"✅ Opening {app_name.title()}"
                
        except Exception as e:
            return f"❌ Sorry, I couldn't open {app_name}: {e}"
    
    async def search_web(self, query):
        """Enhanced web search"""
        try:
            search_engines = {
                "google": "https://www.google.com/search?q=",
                "bing": "https://www.bing.com/search?q=",
                "youtube": "https://www.youtube.com/results?search_query=",
                "amazon": "https://www.amazon.com/s?k="
            }
            
            # Default to Google
            search_url = search_engines["google"] + query.replace(' ', '+')
            webbrowser.open(search_url)
            return f"🔍 Searching for '{query}' on Google"
        except Exception as e:
            return f"❌ Sorry, I couldn't search for that: {e}"
    
    async def get_system_info(self):
        """Get system information"""
        try:
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            
            return f"💻 System Status: CPU {cpu_percent}%, RAM {memory.percent}%, Disk {disk.percent}% used"
        except Exception as e:
            return f"❌ Couldn't get system info: {e}"
    
    async def close_application(self, app_name):
        """Close an application"""
        try:
            app_name = app_name.lower()
            for proc in psutil.process_iter(['pid', 'name']):
                if app_name in proc.info['name'].lower():
                    proc.terminate()
                    return f"✅ Closed {app_name}"
            return f"❌ {app_name} is not running"
        except Exception as e:
            return f"❌ Couldn't close {app_name}: {e}"
    
    async def play_youtube(self, query):
        """Search and auto-play video on YouTube"""
        try:
            query = query.replace("on youtube", "").strip()
            
            # Enhanced popular content mapping
            popular_content = {
                "shape of you": "JGwWNGJdvx8",
                "ed sheeran shape of you": "JGwWNGJdvx8",
                "despacito": "kJQP7kiw5Fk",
                "gangnam style": "9bZkp7q19f0",
                "baby shark": "XqZsoesa55w",
                "never gonna give you up": "dQw4w9WgXcQ",
                "bohemian rhapsody": "fJ9rUzIMcZQ",
                "funny cats": "hFZFjoX2cGg",
                "cat videos": "hFZFjoX2cGg"
            }
            
            query_lower = query.lower().strip()
            
            # Check for exact matches first
            if query_lower in popular_content:
                video_id = popular_content[query_lower]
                youtube_url = f"https://www.youtube.com/watch?v={video_id}&autoplay=1"
                webbrowser.open(youtube_url)
                return f"🎵 Playing '{query}' on YouTube"
            
            # Check for partial matches
            for key, video_id in popular_content.items():
                if key in query_lower or any(word in query_lower for word in key.split()):
                    youtube_url = f"https://www.youtube.com/watch?v={video_id}&autoplay=1"
                    webbrowser.open(youtube_url)
                    return f"🎵 Playing '{query}' on YouTube"
            
            # Fallback to search
            youtube_search = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
            webbrowser.open(youtube_search)
            return f"🎵 Searching for '{query}' on YouTube - click the first result to play"
            
        except Exception as e:
            return f"❌ Sorry, I couldn't play that on YouTube: {e}"
    
    def _get_first_video_id(self, query):
        """Get the first video ID from YouTube search (simplified)"""
        # For now, just use search results page
        # In a full implementation, you'd use YouTube API
        return f"search?q={query.replace(' ', '+')}"
    
    async def play_music(self, song_name):
        """Play music using default music app or YouTube"""
        try:
            # Try to open with default music app first
            if self.system == "windows":
                # Try Windows Media Player or Spotify
                try:
                    subprocess.Popen("spotify.exe")
                    return f"🎵 Opening Spotify to play '{song_name}'"
                except:
                    # Fallback to YouTube
                    return await self.play_youtube(song_name)
            else:
                # Fallback to YouTube for other systems
                return await self.play_youtube(song_name)
                
        except Exception as e:
            return f"❌ Sorry, I couldn't play that music: {e}"









