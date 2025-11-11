# 🎵 Simple Audio Extraction Tool

A lightweight Python script that extracts audio from a video file and saves it as an `.mp3`.

---

## 🚀 Features
- Converts video files (e.g., `.mp4`, `.mov`, `.avi`) to audio `.mp3`
- Uses the reliable `moviepy` library
- Works in a virtual environment for clean dependency management

---

## 🧰 Requirements
- Python 3.7+
- `moviepy`

---

## 📦 Installation

```bash
# Clone or download this repository
git clone repository link
cd audio-extract

# (Optional) Create a virtual environment
python -m venv myenv

# Activate the virtual environment
# On Windows:
myenv\Scripts\activate
# On macOS/Linux:
source myenv/bin/activate

# Install dependencies
pip install moviepy

## Usage
Python AudioExtract.py <input_video.mp4> <output_audio_file.mp3>