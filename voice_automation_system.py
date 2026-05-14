#!/usr/bin/env python3
"""
🎙️ Advanced Voice-Based Laptop Automation System
Supports: YouTube Music, Google Search, App launching, Website opening, 
Volume control, Brightness control, and more!
"""

import os
import sys
import webbrowser
import subprocess
import speech_recognition as sr
from pydub import AudioSegment
from pydub.playback import play
import pyttsx3
import time
from datetime import datetime
import platform

# Initialize Speech Recognition
recognizer = sr.Recognizer()
recognizer.energy_threshold = 4000

# Initialize Text-to-Speech
engine = pyttsx3.init()
engine.setProperty('rate', 150)
engine.setProperty('volume', 0.9)

# Platform detection
SYSTEM = platform.system()
IS_WINDOWS = SYSTEM == "Windows"
IS_MAC = SYSTEM == "Darwin"
IS_LINUX = SYSTEM == "Linux"

# Color codes for terminal
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    END = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

class VoiceAutomationSystem:
    def __init__(self):
        self.is_running = True
        self.command_history = []
        self.volume_level = 50
        self.brightness_level = 100
        self.muted = False
        
        print(f"{Colors.HEADER}{Colors.BOLD}")
        print("=" * 60)
        print("🎙️  VOICE-BASED LAPTOP AUTOMATION SYSTEM")
        print("=" * 60)
        print(f"{Colors.END}")
        print(f"{Colors.CYAN}Platform: {SYSTEM}{Colors.END}")
        print(f"{Colors.YELLOW}Say 'help' to see all available commands{Colors.END}\n")

    def speak(self, text):
        """Convert text to speech"""
        try:
            engine.say(text)
            engine.runAndWait()
        except:
            pass

    def listen(self):
        """Listen to microphone and return recognized text"""
        try:
            with sr.Microphone() as source:
                print(f"{Colors.BLUE}🎤 Listening...{Colors.END}")
                self.speak("I'm listening")
                
                # Adjust for ambient noise
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                
                # Listen with timeout
                audio = recognizer.listen(source, timeout=10, phrase_time_limit=10)
            
            print(f"{Colors.BLUE}⏳ Processing...{Colors.END}")
            
            # Recognize speech using Google Speech Recognition
            text = recognizer.recognize_google(audio)
            print(f"{Colors.GREEN}✓ Recognized: {text}{Colors.END}\n")
            return text.lower()
        
        except sr.UnknownValueError:
            print(f"{Colors.RED}❌ Could not understand audio{Colors.END}\n")
            self.speak("I didn't catch that. Please try again.")
            return None
        except sr.RequestError as e:
            print(f"{Colors.RED}❌ Error: {e}{Colors.END}\n")
            return None
        except Exception as e:
            print(f"{Colors.RED}❌ Error: {e}{Colors.END}\n")
            return None

    def open_youtube_music(self, song):
        """Open YouTube Music with song search"""
        url = f"https://music.youtube.com/search?q={song.replace(' ', '+')}"
        webbrowser.open(url)
        self.speak(f"Opening YouTube Music to search for {song}")
        print(f"{Colors.GREEN}✓ Opening YouTube Music...{Colors.END}\n")

    def google_search(self, query):
        """Perform Google search"""
        url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
        webbrowser.open(url)
        self.speak(f"Searching Google for {query}")
        print(f"{Colors.GREEN}✓ Google search opened...{Colors.END}\n")

    def open_app(self, app_name):
        """Open applications based on name"""
        app_name = app_name.lower().strip()
        apps = {
            'chrome': 'google-chrome' if IS_LINUX else ('open -a Google\\ Chrome' if IS_MAC else 'chrome.exe'),
            'firefox': 'firefox' if IS_LINUX else ('open -a Firefox' if IS_MAC else 'firefox.exe'),
            'notepad': 'gedit' if IS_LINUX else ('open -a TextEdit' if IS_MAC else 'notepad.exe'),
            'word': 'libreoffice --writer' if IS_LINUX else ('open -a Microsoft\\ Word' if IS_MAC else 'winword.exe'),
            'excel': 'libreoffice --calc' if IS_LINUX else ('open -a Microsoft\\ Excel' if IS_MAC else 'excel.exe'),
            'vlc': 'vlc' if IS_LINUX else ('open -a VLC' if IS_MAC else 'vlc.exe'),
            'calculator': 'gnome-calculator' if IS_LINUX else ('open -a Calculator' if IS_MAC else 'calc.exe'),
            'settings': 'gnome-control-center' if IS_LINUX else ('open -a System\\ Preferences' if IS_MAC else 'ms-settings:'),
            'spotify': 'spotify' if IS_LINUX else ('open -a Spotify' if IS_MAC else 'spotify.exe'),
            'teams': 'teams' if IS_LINUX else ('open -a Microsoft\\ Teams' if IS_MAC else 'teams.exe'),
        }
        
        if app_name in apps:
            try:
                if IS_WINDOWS:
                    os.startfile(apps[app_name])
                else:
                    subprocess.Popen(apps[app_name], shell=True)
                self.speak(f"Opening {app_name}")
                print(f"{Colors.GREEN}✓ Opening {app_name}...{Colors.END}\n")
            except Exception as e:
                print(f"{Colors.RED}❌ Could not open {app_name}: {e}{Colors.END}\n")
                self.speak(f"Could not open {app_name}")
        else:
            print(f"{Colors.RED}❌ App '{app_name}' not found. Try: chrome, firefox, word, excel, vlc...{Colors.END}\n")
            self.speak(f"I don't know how to open {app_name}")

    def open_website(self, website):
        """Open website in browser"""
        if not website.startswith(('http://', 'https://')):
            if '.' not in website:
                website = website.replace(' ', '')
            website = 'https://' + website.replace(' ', '')
        
        webbrowser.open(website)
        self.speak(f"Opening {website}")
        print(f"{Colors.GREEN}✓ Opening website...{Colors.END}\n")

    def set_volume(self, level):
        """Set system volume"""
        try:
            level = max(0, min(100, int(level)))
            self.volume_level = level
            
            if IS_WINDOWS:
                # Windows volume control
                from ctypes import cast, POINTER
                from comtypes import CLSCTX
                from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
                try:
                    devices = AudioUtilities.GetSpeakers()
                    interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX, None)
                    volume = cast(interface, POINTER(IAudioEndpointVolume))
                    volume.SetMasterVolumeLevelScalar(level / 100)
                except:
                    pass
            elif IS_LINUX:
                os.system(f"amixer set Master {level}%")
            elif IS_MAC:
                os.system(f"osascript -e 'set volume output volume {level}'")
            
            self.speak(f"Volume set to {level} percent")
            print(f"{Colors.GREEN}✓ Volume set to {level}%{Colors.END}\n")
        except Exception as e:
            print(f"{Colors.RED}❌ Error setting volume: {e}{Colors.END}\n")

    def toggle_mute(self):
        """Toggle mute on/off"""
        self.muted = not self.muted
        status = "muted" if self.muted else "unmuted"
        self.speak(f"Audio {status}")
        print(f"{Colors.GREEN}✓ Audio {status}{Colors.END}\n")

    def set_brightness(self, level):
        """Set screen brightness"""
        try:
            level = max(0, min(100, int(level)))
            self.brightness_level = level
            
            if IS_LINUX:
                os.system(f"xrandr --output $(xrandr | grep ' connected' | head -1 | cut -d' ' -f1) --brightness {level/100}")
            elif IS_WINDOWS:
                # Windows brightness control
                os.system(f"powershell (Get-WmiObject -Namespace root/WMI -Class WmiMonitorBrightnessMethods).WmiSetBrightness(1,{level})")
            elif IS_MAC:
                os.system(f"osascript -e 'tell application \"System Events\" to set brightness of every display to {level}'")
            
            self.speak(f"Brightness set to {level} percent")
            print(f"{Colors.GREEN}✓ Brightness set to {level}%{Colors.END}\n")
        except Exception as e:
            print(f"{Colors.YELLOW}⚠ Brightness control not available: {e}{Colors.END}\n")

    def take_screenshot(self):
        """Take a screenshot"""
        try:
            import pyautogui
            filename = f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            pyautogui.screenshot(filename)
            self.speak(f"Screenshot saved as {filename}")
            print(f"{Colors.GREEN}✓ Screenshot saved: {filename}{Colors.END}\n")
        except:
            print(f"{Colors.RED}❌ Screenshot failed{Colors.END}\n")

    def lock_screen(self):
        """Lock the screen"""
        try:
            if IS_WINDOWS:
                os.system("rundll32.exe user32.dll,LockWorkStation")
            elif IS_LINUX:
                os.system("gnome-screensaver-command -l")
            elif IS_MAC:
                os.system("open -a 'System Events' -e 'tell application \"System Events\" to keystroke \"q\" using {command down, control down}'")
            
            self.speak("Screen locked")
            print(f"{Colors.GREEN}✓ Screen locked{Colors.END}\n")
        except Exception as e:
            print(f"{Colors.RED}❌ Error locking screen: {e}{Colors.END}\n")

    def show_help(self):
        """Display all available commands"""
        help_text = f"""
{Colors.BOLD}{Colors.CYAN}╔══════════════════════════════════════════════════════════╗
║          VOICE COMMANDS REFERENCE                         ║
╚══════════════════════════════════════════════════════════╝{Colors.END}

{Colors.BOLD}🎵 MUSIC & MEDIA:{Colors.END}
  • "play [song name]" - Open YouTube Music to search for song
  • "play bollywood songs" - Play Bollywood music
  • "play english songs" - Play English songs

{Colors.BOLD}🔍 SEARCH:{Colors.END}
  • "google [query]" - Search on Google
  • "search for [query]" - Same as above
  • "search [anything]" - Search for anything

{Colors.BOLD}💻 APPLICATIONS:{Colors.END}
  • "open [app name]" - Open application
  • Available: chrome, firefox, word, excel, vlc, calculator, settings, spotify, teams
  • "open website [URL]" - Open website in browser
  • "open google.com" - Open specific website

{Colors.BOLD}🔊 VOLUME CONTROL:{Colors.END}
  • "set volume to [0-100]" - Set volume level
  • "volume 75" - Set volume to 75%
  • "mute" - Mute audio
  • "unmute" - Unmute audio
  • "volume up" - Increase volume
  • "volume down" - Decrease volume

{Colors.BOLD}☀️ BRIGHTNESS:{Colors.END}
  • "set brightness to [0-100]" - Set brightness level
  • "brightness 50" - Set brightness to 50%
  • "increase brightness" - Increase brightness
  • "decrease brightness" - Decrease brightness

{Colors.BOLD}📸 SYSTEM:{Colors.END}
  • "take screenshot" - Capture screen
  • "screenshot" - Same as above
  • "lock screen" - Lock the screen
  • "lock" - Same as above

{Colors.BOLD}⚙️ GENERAL:{Colors.END}
  • "help" - Show this help message
  • "exit" or "quit" - Stop the program
  • "status" - Show current system status

{Colors.UNDERLINE}Example Commands:{Colors.END}
  ✓ "play arijit singh songs on youtube music"
  ✓ "google best python tutorials"
  ✓ "open chrome"
  ✓ "set volume to 80"
  ✓ "take a screenshot"
  ✓ "lock my screen"
"""
        print(help_text)
        self.speak("Help menu displayed. Check the terminal for commands.")

    def show_status(self):
        """Show current system status"""
        status = f"""
{Colors.BOLD}{Colors.GREEN}╔════════════════════════════════════════╗
║         SYSTEM STATUS                  ║
╚════════════════════════════════════════╝{Colors.END}
  
  🔊 Volume: {self.volume_level}%
  {'🔇 Muted' if self.muted else '🔊 Unmuted'}
  ☀️ Brightness: {self.brightness_level}%
  💻 Platform: {SYSTEM}
  📋 Commands Executed: {len(self.command_history)}
"""
        print(status)

    def process_command(self, command):
        """Process voice command"""
        if not command:
            return
        
        self.command_history.append(f"[{datetime.now().strftime('%H:%M:%S')}] {command}")
        
        # Music commands
        if "play" in command and ("music" in command or "song" in command):
            song = command.replace("play", "").replace("music", "").replace("on youtube", "").strip()
            if not song or song == "":
                song = "bollywood songs"
            self.open_youtube_music(song)
        
        # Search commands
        elif "google" in command or ("search" in command and "for" in command):
            query = command.replace("google", "").replace("search for", "").replace("search", "").strip()
            if query:
                self.google_search(query)
        
        # Open website
        elif "open website" in command or "open" in command and ("." in command or "com" in command):
            website = command.replace("open website", "").replace("open", "").strip()
            if website and website != "":
                self.open_website(website)
        
        # Open applications
        elif "open" in command and "app" not in command and "website" not in command:
            app_name = command.replace("open", "").replace("app", "").strip()
            if app_name:
                self.open_app(app_name)
        
        # Volume control
        elif "volume" in command or "mute" in command:
            if "mute" in command and "unmute" not in command:
                self.toggle_mute()
            elif "unmute" in command:
                self.muted = False
                self.speak("Audio unmuted")
                print(f"{Colors.GREEN}✓ Audio unmuted{Colors.END}\n")
            elif "set" in command and "to" in command:
                import re
                numbers = re.findall(r'\d+', command)
                if numbers:
                    self.set_volume(int(numbers[0]))
            elif "up" in command or "increase" in command:
                self.set_volume(min(100, self.volume_level + 10))
            elif "down" in command or "decrease" in command:
                self.set_volume(max(0, self.volume_level - 10))
        
        # Brightness control
        elif "brightness" in command:
            if "set" in command and "to" in command:
                import re
                numbers = re.findall(r'\d+', command)
                if numbers:
                    self.set_brightness(int(numbers[0]))
            elif "up" in command or "increase" in command:
                self.set_brightness(min(100, self.brightness_level + 10))
            elif "down" in command or "decrease" in command:
                self.set_brightness(max(0, self.brightness_level - 10))
        
        # Screenshot
        elif "screenshot" in command or "capture" in command:
            self.take_screenshot()
        
        # Lock screen
        elif "lock" in command:
            self.lock_screen()
        
        # Help
        elif "help" in command:
            self.show_help()
        
        # Status
        elif "status" in command:
            self.show_status()
        
        # Exit
        elif "exit" in command or "quit" in command or "stop" in command:
            self.is_running = False
            self.speak("Goodbye!")
            print(f"{Colors.YELLOW}👋 Shutting down...{Colors.END}\n")
        
        else:
            print(f"{Colors.YELLOW}⚠ Command not recognized. Say 'help' for available commands.{Colors.END}\n")
            self.speak("I didn't understand that command. Please try again.")

    def run(self):
        """Main loop"""
        print(f"\n{Colors.BOLD}Press Ctrl+C to exit at any time{Colors.END}\n")
        
        self.show_help()
        print(f"\n{Colors.YELLOW}Starting in 2 seconds...{Colors.END}\n")
        time.sleep(2)
        
        while self.is_running:
            try:
                command = self.listen()
                if command:
                    self.process_command(command)
            except KeyboardInterrupt:
                print(f"\n{Colors.YELLOW}👋 Shutting down...{Colors.END}")
                self.is_running = False
                break
            except Exception as e:
                print(f"{Colors.RED}❌ Error: {e}{Colors.END}\n")

if __name__ == "__main__":
    try:
        system = VoiceAutomationSystem()
        system.run()
    except Exception as e:
        print(f"{Colors.RED}❌ Fatal error: {e}{Colors.END}")
        sys.exit(1)
