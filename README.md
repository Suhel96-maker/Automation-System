# 🎙️ Voice-Based Advanced Laptop Automation System

A powerful voice-controlled automation system that lets you control your laptop entirely through voice commands. Play music, search the web, open applications, control volume & brightness, and more - all hands-free!

## ✨ Features

### 🎵 Entertainment
- **YouTube Music Control** - Play any song or artist
- **Spotify Support** - Open and control Spotify
- **Podcast Search** - Find and play podcasts

### 🔍 Web & Search
- **Google Search** - Voice-powered web search
- **Website Opening** - Open any website by name
- **Multiple Browser Support** - Chrome, Firefox, Edge

### 💻 Application Control
- **App Launcher** - Open any installed application
- **Quick Apps** - Chrome, Firefox, Word, Excel, VLC, Spotify, Teams, and more
- **Custom Apps** - Easily add your own applications

### 🔊 Audio Control
- **Volume Control** - Set volume to any percentage
- **Mute/Unmute** - Quick audio toggle
- **Volume Increment** - Increase/decrease gradually

### ☀️ Display Control
- **Brightness Adjustment** - Set to any level
- **Adaptive Brightness** - Increase or decrease
- **Multi-Monitor Support** - Control all displays

### 📸 System Functions
- **Screenshot** - Take and save screenshots
- **Screen Lock** - Secure your computer
- **Status Check** - Monitor system status

### ⚙️ Advanced Features
- **Real-time Transcription** - See recognized commands
- **Command History** - Track all executed commands
- **Multi-language Support** - English voice recognition
- **Background Noise Handling** - Works even with ambient noise
- **Custom Commands** - Add your own voice commands

---

## 🚀 Quick Start

### System Requirements
- **OS:** Windows 10+, macOS 10.14+, or Ubuntu 18.04+
- **Python:** 3.7 or higher
- **RAM:** 2GB minimum
- **Microphone:** Built-in or external
- **Internet:** Required for voice recognition

### Installation (Choose Your OS)

#### 🪟 Windows
```bash
# Download and run install.bat
# Or manually:
pip install -r requirements.txt
python voice_automation_system.py
```

#### 🍎 macOS
```bash
# Make installer executable
chmod +x install.sh
./install.sh

# Then run:
python3 voice_automation_system.py
```

#### 🐧 Linux
```bash
# Make installer executable
chmod +x install.sh
./install.sh

# Then run:
python3 voice_automation_system.py
```

---

## 🎤 Voice Commands Guide

### Music & Entertainment
```
"play bollywood songs"          → Open YouTube Music for Bollywood
"play arijit singh"              → Search specific artist
"play english songs"             → English music on YouTube
"open spotify"                   → Launch Spotify app
```

### Web Search
```
"google machine learning"        → Search on Google
"search for python tutorials"    → Google search
"google latest news"             → Current news search
```

### Applications
```
"open chrome"                    → Launch Google Chrome
"open word"                      → Launch Microsoft Word
"open excel"                     → Launch Microsoft Excel
"open vlc"                       → Launch VLC media player
"open spotify"                   → Launch Spotify
"open teams"                     → Launch Microsoft Teams
```

### Websites
```
"open google.com"                → Open Google
"open youtube.com"               → Open YouTube
"open github.com"                → Open GitHub
"open stackoverflow.com"         → Open Stack Overflow
```

### Volume Control
```
"set volume to 75"              → Set volume to 75%
"volume 50"                     → Set volume to 50%
"mute"                          → Mute audio
"unmute"                        → Unmute audio
"volume up"                     → Increase volume
"volume down"                   → Decrease volume
```

### Brightness Control
```
"set brightness to 80"          → Set brightness to 80%
"brightness 50"                 → Set brightness to 50%
"increase brightness"           → Increase brightness
"decrease brightness"           → Decrease brightness
```

### System Commands
```
"take screenshot"               → Take a screenshot
"screenshot"                    → Same as above
"lock screen"                   → Lock the computer
"lock"                          → Same as above
"status"                        → Show system status
"help"                          → Show all commands
"exit"                          → Close the application
```

---

## 📊 Platform-Specific Features

### Windows Features
- **Cortana Integration Ready**
- **Full Volume Control** via Windows Audio API
- **Brightness via PowerShell**
- **Screenshot to Clipboard**
- **Lock via Windows Security**

### macOS Features
- **Siri Integration Ready**
- **Volume Control via AppleScript**
- **Brightness Adjustment**
- **Native Screenshot Support**
- **Security Keychain Compatible**

### Linux Features
- **ALSA Sound Support**
- **XRandR Brightness Control**
- **D-Bus Integration**
- **Native Screenshot Tools**
- **Desktop Environment Compatible**

---

## 🔧 Configuration

### Customize Voice Settings
Edit `voice_automation_system.py`:

```python
# Voice speed (default: 150)
engine.setProperty('rate', 150)  # Lower = slower, Higher = faster

# Volume (default: 0.9)
engine.setProperty('volume', 0.9)  # 0.0 to 1.0

# Voice gender (if available)
# voices = engine.getProperty('voices')
# engine.setProperty('voice', voices[0].id)  # 0 for male, 1 for female
```

### Add Custom Commands
```python
def process_command(self, command):
    # Add this to the command processing section
    if "my custom command" in command:
        # Your custom action here
        self.speak("Custom command executed")
        print("✓ Command executed!")
```

---

## 🐛 Troubleshooting

### Problem: "No microphone found"
**Solutions:**
- Check microphone is connected and enabled in system settings
- Try a different microphone (USB microphone)
- Restart the application
- Run in administrator mode

### Problem: "Speech Recognition not working"
**Solutions:**
- Check internet connection (required for Google Speech API)
- Wait a few seconds between commands
- Google may rate-limit - use VPN if needed
- Speak clearly in a quiet environment

### Problem: "Application won't open"
**Solutions:**
- Ensure the application is installed
- Use exact application name
- Check spelling carefully
- Try opening manually first to verify it works

### Problem: "Volume/Brightness not changing"
**Solutions:**
- **Windows:** Run as Administrator
- **macOS:** Grant System Events permission
- **Linux:** Ensure xrandr is installed (`sudo apt-get install xrandr`)
- Check system settings for volume/brightness

### Problem: "ImportError" for packages
**Solutions:**
```bash
# Reinstall all packages
pip install --upgrade -r requirements.txt

# Or reinstall individually
pip install --upgrade SpeechRecognition pyttsx3 pydub pyaudio pycaw
```

### Problem: "SSL Certificate Error" (macOS)
**Solution:**
```bash
/Applications/Python\ 3.x/Install\ Certificates.command
```

---

## 📈 Performance Tips

1. **Quiet Environment**
   - Reduce background noise for better recognition
   - Close applications with loud notifications
   - Use a good quality microphone

2. **Clear Speech**
   - Speak at normal speed
   - Enunciate clearly
   - Avoid mumbling or slurring

3. **Command Phrasing**
   - Use natural language
   - Be specific (e.g., "play arijit singh songs" not just "play")
   - Pause between commands

4. **System Performance**
   - Close unnecessary applications
   - Free up RAM for better processing
   - Check internet connection speed

---

## 📚 Examples

### Morning Routine
```
"good morning"                  → Greets you
"open chrome"                   → Opens browser
"google news today"             → Shows news
"open spotify"                  → Opens music app
"play classical music"          → Plays relaxing music
"set brightness to 100"         → Maximize brightness
```

### Work Session
```
"open word"                     → Document editor
"open teams"                    → Messaging/meetings
"set volume to 30"              → Reduce volume
"take screenshot"               → Screenshot work
"google conference call tips"   → Quick research
```

### Gaming Session
```
"mute"                          → Mute notifications
"set volume to 75"              → Gaming volume
"open vlc"                      → Video player
"set brightness to 80"          → Optimal brightness
"take screenshot"               → Record great moments
```

---

## 🎓 Learning Resources

### Understanding Voice Recognition
- Speech recognition uses Google's API
- Works best with internet connection
- Supports multiple accents and dialects
- Handles background noise well

### Customizing Your System
- Edit the Python file to add commands
- Create command aliases for quick access
- Integrate with other tools and APIs
- Build personal productivity workflows

---

## 🤝 Support & Contributing

### Report Issues
- Check troubleshooting guide first
- Verify all dependencies are installed
- Ensure microphone is working
- Collect error messages with details

### Feature Requests
- Add new application support
- Integrate with other services
- Improve voice recognition accuracy
- Extend platform support

---

## ⚠️ Important Notes

### Privacy & Security
- Voice commands are sent to Google for recognition
- No audio is stored locally by default
- Microphone access is required
- Internet connection may expose your IP

### Limitations
- Requires constant internet connection
- Google rate-limits requests (wait between commands)
- Noisy environments reduce accuracy
- Some regional accents may not be recognized as well

### Compatibility
- Works on Windows 10+, macOS 10.14+, Ubuntu 18.04+
- Requires Python 3.7 or higher
- Some applications may vary by system
- Brightness control varies by hardware

---

## 📝 License

This project is open source and free to use. Modify and distribute as needed.

---

## 🎉 Quick Commands Cheat Sheet

```
MUSIC:  play [song]            SEARCH:  google [query]
APPS:   open [app name]        WEB:     open [website]
VOLUME: set volume to [0-100]  BRIGHTNESS: set brightness to [0-100]
AUDIO:  mute | unmute          SYSTEM:  lock | screenshot
HELP:   help                   EXIT:    exit | quit
```

---

## 🚀 Next Steps

1. **Install** - Follow the installation guide for your OS
2. **Test** - Run the system and try basic commands
3. **Customize** - Add your own voice commands
4. **Automate** - Create daily voice workflows
5. **Enhance** - Contribute improvements back

---

**Enjoy controlling your laptop with your voice! 🎤**

For detailed installation and setup, see `INSTALLATION_GUIDE.md`
