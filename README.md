# 🎬 Motivational Video Generator

<div align="center">

**Create personalized motivational videos for children with AI-powered scripts and natural voice narration**

[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.0+-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![OpenAI](https://img.shields.io/badge/OpenAI-API-412991?logo=openai&logoColor=white)](https://openai.com/)
[![MoviePy](https://img.shields.io/badge/MoviePy-Video-FF6B6B?logo=python&logoColor=white)](https://zulko.github.io/moviepy/)

*Perfect for parents who want to inspire their children with personalized motivational content!*

</div>

---

## 🌟 Overview

Transform simple photos into inspiring motivational videos! This AI-powered application creates personalized 1-minute videos featuring:

- 🎯 **Custom Motivational Scripts** - Professionally written using advanced AI
- 🗣️ **Natural Voice Narration** - High-quality AI voice synthesis
- 🎵 **Background Music** - Optional atmospheric soundtrack
- 📸 **Beautiful Slideshows** - Seamless image transitions

Simply upload 3 images, provide basic information (name, dream profession, country), and let AI create an inspiring video message!

---

## ✨ Key Features

<table>
<tr>
<td width="50%">

### 🎭 AI-Powered Script Generation
- Personalized content for each child
- Age-appropriate language
- Culturally relevant messaging
- Profession-specific inspiration

</td>
<td width="50%">

### 🎬 Professional Video Creation
- Automatic timing synchronization
- High-quality MP4 output
- Smooth transitions
- Background music mixing

</td>
</tr>
<tr>
<td>

### 🌍 Global Support
- Multi-country support
- Cultural sensitivity
- Diverse profession options
- Personalized by name

</td>
<td>

### ⚡ Fast & Efficient
- 10-30 second generation
- Automatic cleanup
- Optimized encoding
- Secure processing

</td>
</tr>
</table>

---

## 📁 Project Structure

```
back-img/
│
├── 📂 agents/                   # Core AI processing modules
│   ├── 🤖 script_agent.py      # AI script generation (LLM)
│   └── 🎬 presenter_agent.py   # Video creation with TTS
│
├── 🌐 app.py                    # Flask web server
├── 📋 requirements.txt          # Python dependencies
├── 📁 outputs/                  # Generated videos (auto-created)
├── ⚙️ .env                      # Configuration file
└── 📖 README.md                 # This file
```

---

## 🚀 Quick Start

### Prerequisites

```bash
Python >= 3.8
pip >= 21.0
```

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/motivational-video-generator.git
cd motivational-video-generator

# 2. Install dependencies
pip install -r requirements.txt

# 3. Create configuration file
cp .env.example .env

# 4. Add your API keys to .env (see Configuration section)
```

### Running the Application

```bash
# Start the Flask server
python app.py

# Server will run on http://127.0.0.1:5000
```

---

## ⚙️ Configuration

Create a `.env` file in the project root with the following settings:

```bash
# 🤖 SamBanova API (for script generation)
SAMBANOVA_API_KEY=your_api_key_here
SAMBANOVA_BASE_URL=https://api.sambanova.ai/v1

# 🗣️ Moshi TTS Server (for voice generation)
MOSHI_TTS_URL=https://your-ngrok-url.ngrok-free.app/tts

# 🎵 Background Music (optional)
BACKGROUND_MUSIC_PATH=C:/path/to/your/music.mp3
BACKGROUND_MUSIC_START_TIME=0

# 🎙️ Voice Settings
VOICE_PRESET=voice_5
```

### How to Get API Keys

<details>
<summary><b>📝 SamBanova API Key</b></summary>

1. Visit [sambanova.ai](https://sambanova.ai)
2. Sign up for an account
3. Navigate to API settings
4. Copy your API key

</details>

<details>
<summary><b>🔗 Moshi TTS URL</b></summary>

1. Run the Moshi TTS Colab notebook
2. Start the ngrok tunnel
3. Copy the generated ngrok URL
4. Add `/tts` endpoint to the URL

</details>

<details>
<summary><b>🎵 Background Music (Optional)</b></summary>

- Use any MP3 or WAV file from your computer
- Recommended: Calm, instrumental background music
- Path must be absolute (e.g., `C:/Music/background.mp3`)

</details>

---

## 🎯 How It Works

### 🔄 Generation Pipeline

```mermaid
graph LR
    A[Upload Images] --> B[Generate Script]
    B --> C[Create Voice Audio]
    C --> D[Combine Elements]
    D --> E[Export Video]
```

### Step-by-Step Process

<table>
<tr>
<td align="center" width="20%">
<h4>1️⃣</h4>
<b>Upload</b><br/>
3 images + details
</td>
<td align="center" width="20%">
<h4>2️⃣</h4>
<b>Script</b><br/>
AI generates text
</td>
<td align="center" width="20%">
<h4>3️⃣</h4>
<b>Voice</b><br/>
Text to speech
</td>
<td align="center" width="20%">
<h4>4️⃣</h4>
<b>Combine</b><br/>
Images + audio
</td>
<td align="center" width="20%">
<h4>5️⃣</h4>
<b>Export</b><br/>
Final MP4 video
</td>
</tr>
</table>

---

## 📚 Core Components

### 🌐 `app.py` - Main Web Server

The heart of the application that coordinates all operations.

**Key Features:**
- 🔄 Handles HTTP requests
- ✅ Validates user inputs
- 🎬 Orchestrates video generation
- 📤 Serves completed videos
- 🧹 Auto-cleanup old files

**Main Routes:**

| Route | Method | Purpose |
|-------|--------|---------|
| `/generate-video` | POST | Creates new video |
| `/serve-video/<filename>` | GET | Streams video file |

**Configuration:**
```python
OUTPUT_DIR = "outputs"           # Video storage location
FILE_LIFETIME = 3600             # Auto-delete after 1 hour
ALLOWED_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.gif'}
```

---

### 🤖 `agents/script_agent.py` - AI Script Writer

Generates personalized motivational scripts using Large Language Models.

**Features:**
- 📝 Custom prompt engineering
- 🎯 Profession-specific content
- 🌍 Cultural personalization
- ⏱️ Timed for 1-minute videos

**Script Structure:**

```
1. Warm Opening (15-20 words)
   - Personal greeting with child's name
   - Gentle introduction

2. Core Message (80-100 words)
   - Dream profession recognition
   - Capability reassurance
   - Actionable encouragement

3. Inspiring Closure (15-20 words)
   - Empowering reflection
   - Positive affirmation
```

**Technical Details:**
```python
# Model Configuration
MODEL: "Meta-Llama-3.1-405B-Instruct"
TEMPERATURE: 0.8  # Creative but focused
MAX_TOKENS: 250   # ~180 words output
```

---

### 🎬 `agents/presenter_agent.py` - Video Creator

Combines images, voice, and music into the final video.

**Workflow:**

#### 1. Audio Generation
```python
def generate_tts(script: str) -> str:
    # Converts text to natural speech
    # Returns path to audio file
```

#### 2. Image Processing
```python
def save_uploaded_images(files) -> List[str]:
    # Saves images temporarily
    # Returns list of file paths
```

#### 3. Video Assembly
```python
# Calculate timing
audio_duration = get_audio_length()
clip_duration = 3.0  # seconds per image
clips_needed = ceil(audio_duration / clip_duration)

# Create clips cycling through images
for i in range(clips_needed):
    clip = ImageClip(images[i % len(images)])
    clips.append(clip.set_duration(clip_duration))

# Combine everything
video = concatenate_videoclips(clips)
video = video.set_audio(voice_audio)
```

#### 4. Background Music (Optional)
```python
# Mix background music at 40% volume
bg_music = AudioFileClip(music_path)
bg_music = bg_music.volumex(0.4)
bg_music = bg_music.audio_fadeout(2.0)

final_audio = CompositeAudioClip([voice_audio, bg_music])
```

**Export Settings:**
- **Resolution**: Matches input images
- **FPS**: 24 frames per second
- **Codec**: H.264 (high quality)
- **Audio**: AAC format
- **Preset**: Ultrafast encoding

---

## 💡 Usage Examples

### Python Example

```python
import requests

# Prepare data
files = {
    'image_1': open('photo1.jpg', 'rb'),
    'image_2': open('photo2.jpg', 'rb'),
    'image_3': open('photo3.jpg', 'rb')
}

data = {
    'name': 'Emma',
    'profession': 'astronaut',
    'country': 'Canada'
}

# Generate video
response = requests.post(
    'http://127.0.0.1:5000/generate-video',
    files=files,
    data=data
)

# Get result
result = response.json()
print(f"✅ Video created: {result['video_path']}")
print(f"📊 Script used: {result['script']}")
```

### cURL Example

```bash
curl -X POST http://127.0.0.1:5000/generate-video \
  -F "image_1=@photo1.jpg" \
  -F "image_2=@photo2.jpg" \
  -F "image_3=@photo3.jpg" \
  -F "name=Emma" \
  -F "profession=astronaut" \
  -F "country=Canada"
```

### JavaScript Example

```javascript
const formData = new FormData();
formData.append('image_1', imageFile1);
formData.append('image_2', imageFile2);
formData.append('image_3', imageFile3);
formData.append('name', 'Emma');
formData.append('profession', 'astronaut');
formData.append('country', 'Canada');

const response = await fetch('http://127.0.0.1:5000/generate-video', {
  method: 'POST',
  body: formData
});

const result = await response.json();
console.log('Video ready:', result.video_path);
```

---

## 🎨 Customization Guide

### Modify Image Display Duration

**File:** `agents/presenter_agent.py`  
**Line:** ~161

```python
# Change how long each image shows
clip_duration = 3.0  # Default: 3 seconds per image

# Examples:
clip_duration = 2.0  # Faster pace
clip_duration = 5.0  # Slower, more contemplative
```

### Change Voice Preset

**File:** `.env`

```bash
# Available voices: voice_1, voice_2, voice_3, voice_4, voice_5
VOICE_PRESET=voice_3

# Try different voices to find the perfect tone:
# voice_1 - Clear and professional
# voice_2 - Warm and friendly
# voice_3 - Energetic and enthusiastic
# voice_4 - Calm and soothing
# voice_5 - Authoritative and confident
```

### Adjust Background Music Volume

**File:** `agents/presenter_agent.py`  
**Line:** ~206

```python
# Adjust music volume (0.0 = silent, 1.0 = full volume)
bg_music = bg_music.volumex(0.4)  # Default: 40%

# Examples:
bg_music = bg_music.volumex(0.2)  # Subtle background
bg_music = bg_music.volumex(0.6)  # More prominent
```

### Modify Video Quality

**File:** `agents/presenter_agent.py`  
**Lines:** ~218-220

```python
# Quality settings
video.write_videofile(
    output_path,
    fps=24,              # 24 = standard, 30 = smoother
    codec="libx264",     # High-quality H.264
    preset="ultrafast"   # Speed vs quality tradeoff
)

# Preset options:
# - ultrafast: Fastest, larger files
# - fast: Good balance
# - medium: Better compression
# - slow: Best quality, slowest
```

### Customize Script Template

**File:** `agents/script_agent.py`  
**Lines:** ~34-71

Modify the prompt template to change the script style:

```python
# Add specific themes
"Emphasize teamwork and collaboration..."

# Change tone
"Use playful and energetic language..."

# Adjust length
"Write a 2-minute script (300-350 words)..."
```

---

## 🔍 API Reference

### POST `/generate-video`

Generates a motivational video from uploaded images and details.

**Request:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `image_1` | File | Yes | First image (JPG/PNG/GIF) |
| `image_2` | File | Yes | Second image (JPG/PNG/GIF) |
| `image_3` | File | Yes | Third image (JPG/PNG/GIF) |
| `name` | String | No | Child's name |
| `profession` | String | Yes | Dream profession |
| `country` | String | Yes | Country name |

**Response:**

```json
{
  "success": true,
  "video_path": "/serve-video/video_1234567890.mp4",
  "script": "Generated motivational script text...",
  "message": "Video generated successfully"
}
```

**Error Response:**

```json
{
  "error": "Error description",
  "details": "Additional error information"
}
```

---

### GET `/serve-video/<filename>`

Serves the generated video file.

**Request:**
```
GET /serve-video/video_1234567890.mp4
```

**Response:**
- Content-Type: `video/mp4`
- Returns video file stream

---

## 🐛 Troubleshooting

### Common Issues & Solutions

<details>
<summary><b>❌ "3 images required" Error</b></summary>

**Cause:** Not uploading exactly 3 image files

**Solution:**
- Ensure you send 3 files with keys: `image_1`, `image_2`, `image_3`
- Check that files are valid image formats (JPG, PNG, GIF)
- Verify file upload is not failing silently

</details>

<details>
<summary><b>🔑 "Missing SAMBANOVA_API_KEY" Error</b></summary>

**Cause:** `.env` file missing or API key not configured

**Solution:**
1. Create `.env` file in project root
2. Add: `SAMBANOVA_API_KEY=your_key_here`
3. Restart the server

</details>

<details>
<summary><b>🔌 "Cannot connect to Moshi TTS server" Error</b></summary>

**Cause:** TTS server offline or incorrect URL

**Solution:**
1. Check if Colab notebook is running
2. Verify ngrok URL in `.env` file
3. Test URL in browser: `https://your-url.ngrok.app/tts`
4. Ensure URL includes `/tts` endpoint

</details>

<details>
<summary><b>🎬 Video Not Playing</b></summary>

**Cause:** File corruption or incomplete generation

**Solution:**
1. Check server logs for error messages
2. Verify sufficient disk space (need ~50MB free)
3. Ensure MoviePy and FFmpeg are properly installed
4. Try generating again with different images

</details>

<details>
<summary><b>🐌 Slow Video Generation</b></summary>

**Normal:** First generation takes 10-30 seconds

**Factors affecting speed:**
- Internet connection speed (API calls)
- Audio file length
- Number of images
- Computer performance

**Optimization tips:**
- Use smaller image files (under 2MB each)
- Close unnecessary applications
- Check internet speed
- Consider local caching

</details>

<details>
<summary><b>🎵 Background Music Not Playing</b></summary>

**Cause:** Incorrect file path or format

**Solution:**
1. Use absolute path: `C:/Music/song.mp3`
2. Verify file exists at specified location
3. Check file format (MP3 or WAV recommended)
4. Ensure file is not corrupted

</details>

---

## 📊 Technical Details

### Data Flow Architecture

```
User Request
    ↓
app.py (Flask Server)
    ├─→ Validate inputs (3 images + data)
    ├─→ script_agent.generate_script()
    │       ├─→ Build prompt template
    │       ├─→ Call SamBanova API
    │       └─→ Return personalized script
    ├─→ presenter_agent.generate_video()
    │       ├─→ Test TTS connection
    │       ├─→ generate_tts(script)
    │       │       ├─→ Send to Moshi server
    │       │       └─→ Receive audio file
    │       ├─→ save_uploaded_images()
    │       ├─→ Calculate timing
    │       ├─→ Create image clips
    │       ├─→ Add voice narration
    │       ├─→ Mix background music (optional)
    │       └─→ Export final video
    └─→ Return video path to user
```

### Performance Metrics

| Operation | Typical Time | Notes |
|-----------|--------------|-------|
| Script Generation | 2-5 seconds | Depends on API response time |
| Voice Synthesis | 3-8 seconds | Based on script length |
| Video Rendering | 5-15 seconds | Varies with image count |
| Total Process | 10-30 seconds | End-to-end generation |

### System Requirements

**Minimum:**
- CPU: Dual-core processor
- RAM: 4GB
- Disk: 500MB free space
- Network: Stable internet connection

**Recommended:**
- CPU: Quad-core processor or better
- RAM: 8GB or more
- Disk: 2GB free space
- Network: High-speed internet (10+ Mbps)

---

## 🔒 Security Features

### Built-in Protections

✅ **Directory Traversal Prevention**
```python
# Blocks access to files outside outputs folder
safe_path = os.path.abspath(os.path.join(OUTPUT_DIR, filename))
if not safe_path.startswith(OUTPUT_DIR):
    abort(403)  # Forbidden
```

✅ **Input Validation**
```python
# Validates all required fields
if not profession or not country:
    return jsonify({"error": "Missing required fields"}), 400
```

✅ **Automatic Cleanup**
```python
# Deletes videos older than 1 hour
if time.time() - file_age > 3600:
    os.remove(old_file)
```

✅ **Error Handling**
```python
# Graceful failure with helpful messages
try:
    generate_video()
except Exception as e:
    return jsonify({"error": str(e)}), 500
```

✅ **Temporary Storage**
- No permanent user data storage
- All files cleaned automatically
- Secure file paths

---

## 🎓 Learning Resources

### Understanding the Technologies

**Flask Web Framework:**
- [Official Documentation](https://flask.palletsprojects.com/)
- [Flask Tutorial](https://flask.palletsprojects.com/tutorial/)

**MoviePy Video Editing:**
- [Official Documentation](https://zulko.github.io/moviepy/)
- [Getting Started Guide](https://zulko.github.io/moviepy/getting_started/quick_presentation.html)

**LangChain & LLMs:**
- [LangChain Docs](https://docs.langchain.com/)
- [OpenAI API Guide](https://platform.openai.com/docs/)

**Python Basics:**
- [Learn Python](https://learnpython.org/)
- [Python Tutorial](https://docs.python.org/3/tutorial/)

### Key Concepts Explained

<details>
<summary><b>🤖 What is an LLM?</b></summary>

**Large Language Model** - An AI trained on vast amounts of text that can understand and generate human-like text. Used here to write personalized motivational scripts based on the child's information.

</details>

<details>
<summary><b>🗣️ What is TTS?</b></summary>

**Text-to-Speech** - Technology that converts written text into natural-sounding spoken audio using AI voices. Moshi TTS provides high-quality, human-like voice synthesis.

</details>

<details>
<summary><b>🎬 What is MoviePy?</b></summary>

A Python library for video editing that can combine images, add audio, apply effects, and export videos in various formats. Think of it as a programmatic video editor.

</details>

<details>
<summary><b>🌐 What is Flask?</b></summary>

A lightweight Python web framework that makes it easy to create web servers and APIs. It acts as a bridge between your Python code and web browsers/clients.

</details>

<details>
<summary><b>🔄 What is CORS?</b></summary>

**Cross-Origin Resource Sharing** - A security feature that allows web pages from different domains to safely communicate with your server. Essential for web-based frontends.

</details>

---

## 📈 Optimization Tips

### Speed Improvements

1. **Use Smaller Images:**
   ```python
   # Resize images before upload
   from PIL import Image
   img = Image.open('photo.jpg')
   img = img.resize((1920, 1080))
   img.save('resized.jpg', quality=85)
   ```

2. **Cache Audio Files:**
   ```python
   # Reuse TTS audio for identical scripts
   audio_cache = {}
   if script in audio_cache:
       return audio_cache[script]
   ```

3. **Parallel Processing:**
   ```python
   # Process images concurrently (advanced)
   from concurrent.futures import ThreadPoolExecutor
   with ThreadPoolExecutor() as executor:
       clips = list(executor.map(create_clip, images))
   ```

### Quality Improvements

1. **Higher Resolution Output:**
   ```python
   # Increase video resolution
   clip = ImageClip(img).resize(height=1080)
   ```

2. **Better Audio Quality:**
   ```python
   # Use higher bitrate for audio
   audio_codec='aac'
   audio_bitrate='192k'
   ```

3. **Smooth Transitions:**
   ```python
   # Add crossfade between clips
   from moviepy.editor import crossfadein, crossfadeout
   clip = clip.crossfadein(0.5).crossfadeout(0.5)
   ```

---

## ❓ FAQ

<details>
<summary><b>Can I use my own voice instead of AI?</b></summary>

Yes! Replace the Moshi TTS integration with your recorded audio files:

```python
# In presenter_agent.py, modify generate_tts():
def generate_tts(script: str) -> str:
    # Instead of calling Moshi API, return path to your audio
    return "path/to/your/recording.wav"
```

</details>

<details>
<summary><b>How long can the videos be?</b></summary>

Currently limited to ~1 minute by the script length. To make longer videos:

1. Modify the script template in `script_agent.py`
2. Increase word count: `"Write a 2-minute script (300-350 words)"`
3. The video will automatically adjust to the audio length

</details>

<details>
<summary><b>Can I add more than 3 images?</b></summary>

Yes! The code accepts any number of images:

```python
# Modify app.py to accept more images
for i in range(1, 6):  # Now accepts 5 images
    key = f'image_{i}'
    if key in request.files:
        image_files.append(request.files[key])
```

</details>

<details>
<summary><b>What image formats are supported?</b></summary>

All common formats supported by MoviePy:
- JPG/JPEG
- PNG
- GIF
- BMP
- TIFF

</details>

<details>
<summary><b>Can I use this commercially?</b></summary>

Check the terms of service for:
- SamBanova API usage
- Moshi TTS licensing
- Any background music you use

The code itself is provided as-is for educational purposes.

</details>

<details>
<summary><b>How much does it cost to run?</b></summary>

Costs depend on:
- **SamBanova API**: Per-token pricing (check their website)
- **Moshi TTS**: Free if self-hosted via Colab
- **Server hosting**: Free if running locally

Estimated cost per video: $0.01 - $0.05

</details>

---

## 🛠️ Dependencies

```txt
Flask==2.3.0
Flask-CORS==4.0.0
moviepy==1.0.3
langchain==0.1.0
langchain-openai==0.0.5
python-dotenv==1.0.0
requests==2.31.0
```

**System Dependencies:**
- FFmpeg (for video processing)
- ImageMagick (optional, for advanced effects)

---

## 🎯 Roadmap

### Planned Features

- [ ] 🎨 Multiple video templates
- [ ] 🌈 Color theme customization
- [ ] 🎬 Transition effects
- [ ] 📱 Mobile app support
- [ ] 🗣️ Multiple language support
- [ ] 👥 Batch processing
- [ ] 💾 Cloud storage integration
- [ ] 📊 Analytics dashboard

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

### Ways to Contribute

1. **Report Bugs:** Open an issue describing the problem
2. **Suggest Features:** Share your ideas for improvements
3. **Submit Code:** Fork, create a branch, and submit a PR
4. **Improve Documentation:** Help make the README clearer
5. **Share Examples:** Show creative uses of the tool

### Development Process

```bash
# 1. Fork the repository
git clone https://github.com/yourusername/motivational-video-generator.git

# 2. Create a feature branch
git checkout -b feature/amazing-feature

# 3. Make your changes
# ... edit files ...

# 4. Test thoroughly
python -m pytest tests/

# 5. Commit with clear message
git commit -m "✨ Add amazing feature"

# 6. Push to your fork
git push origin feature/amazing-feature

# 7. Open a Pull Request
```

---

## 📄 License

This project is provided for educational purposes. Feel free to modify and use for personal projects.

**Note:** Ensure compliance with terms of service for:
- SamBanova API
- Moshi TTS
- Any background music or media used

---

## 📞 Support

Need help? Here's how to get support:

📧 **Email:** dripstone024@gmail.com

💡 **Tips for Getting Help:**
- Include error messages
- Describe what you've tried
- Share your configuration (without API keys!)
- Provide sample images if relevant

---

<div align="center">

### 🌟 If you find this project helpful, please star it!

**Made with ❤️ for inspiring young dreamers**

[⬆ Back to Top](#-motivational-video-generator)

</div>