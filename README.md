# GyanGuru: AI Powered Learning Assistant for AI & ML

GyanGuru is a state-of-the-art AI-driven educational web platform designed to transform how students, educators, and professionals learn Machine Learning (ML) and Deep Learning (DL) concepts across multiple interactive modalities.

Powered by Google's **Gemini 2.0 Flash** model combined with **gTTS Text-to-Speech**, **Python AST dependency parsing**, and dynamic **educational SVG/image visualizers**, GyanGuru delivers instant, personalized content tailored to individual learning styles.

---

## Key Features & Modalities

1. **Text Explanations (`/text-explanation`)**:
   - Structured markdown explanations covering intuition, mathematical formulations with LaTeX, algorithm steps, and practical applications.
   - Flexible depth levels: *Brief*, *Detailed*, and *Comprehensive*.
   - Copy to clipboard & one-click Markdown file download.

2. **Code Generation & Execution Guide (`/code-generation`)**:
   - Generates production-ready, well-commented Python implementations.
   - **AST-Based Dependency Detection**: Automatically identifies required PyPI packages (`scikit-learn`, `numpy`, `matplotlib`, `torch`, `tensorflow`, etc.) and formats copyable `pip install` commands.
   - Complete execution guides for Google Colab, Jupyter Notebook, and Local CLI environments.
   - Code copy & `.py` script download.

3. **Audio Lessons & TTS Narration (`/audio-learning`)**:
   - Synthesizes conversational, podcast-style audio scripts using **gTTS**.
   - Custom HTML5 audio player with variable playback speed controls (`0.75x`, `1.0x`, `1.25x`, `1.5x`, `2.0x`).
   - Full narration script transcript viewer & `.mp3` download.
   - Automated audio file retention and cleanup routine (`delete_old_audio_files`).

4. **Visual Diagrams & Flowcharts (`/image-visualization`)**:
   - Generates technical architecture diagrams, neural network flowcharts, and algorithm illustrations.
   - Multi-backend support: Gemini 2.0 Image Generation, HuggingFace Inference API, and dynamic high-resolution SVG diagram fallbacks.
   - Interactive image lightbox zoom modal & `.png`/`.svg` download.

5. **Keyless Graceful Fallback & Settings (`/settings`)**:
   - Secure local storage for Gemini & HuggingFace API keys.
   - Intelligent template engine allowing full offline / keyless demonstration.

---

## Tech Stack

- **Backend**: Python 3.11, Flask 3.0, Werkzeug, python-dotenv
- **AI Integrations**: `google-genai` (Gemini 2.0 Flash), `gTTS` (Google Text-to-Speech), HuggingFace Inference API, Pillow
- **Frontend**: HTML5, Vanilla CSS3 (Glassmorphism design system, CSS Custom Variables, Animations), Vanilla JavaScript (ES6+ Controllers)
- **Icons & Styling**: FontAwesome 6, Google Fonts (Inter & Fira Code)

---

## Quick Start Guide

### 1. Clone & Setup Environment
```bash
git clone https://github.com/your-username/GyanGuru.git
cd GyanGuru

# Create Virtual Environment
python -m venv venv

# Activate Virtual Environment (Windows PowerShell)
.\venv\Scripts\Activate.ps1

# Install Dependencies
pip install -r requirements.txt
```

### 2. Configure Environment Variables
Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```
*(Optional: Add your `GEMINI_API_KEY` in `.env` or set it inside the application Settings page).*

### 3. Run Application
```bash
python app.py
```
Open your browser and navigate to: **`http://127.0.0.1:5000`**

---

## Verification & Testing

To run backend utility tests and verify endpoint responsiveness:
```bash
python -c "from utils.code_executor import detect_dependencies; print(detect_dependencies('import numpy as np\nfrom sklearn.cluster import KMeans'))"
```
Output: `['matplotlib', 'numpy', 'scikit-learn']`

---

## License
Distributed under the MIT License. See `LICENSE` for more information.
