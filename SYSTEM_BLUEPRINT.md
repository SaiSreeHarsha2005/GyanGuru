# GyanGuru: Master Technical Blueprint & Architecture Specification

> **System Overview**: GyanGuru is an advanced AI-driven educational web platform designed to deliver personalized Machine Learning (ML) and Deep Learning (DL) education across four interactive modalities: Text Explanations, Runnable Python Code Generation, Downloadable Audio Lessons, and Technical Visual Architecture Diagrams.

---

## 1. System Architecture & Flow Diagram

```
┌────────────────────────────────────────────────────────────────────────┐
│                        BROWSER FRONTEND LAYER                          │
│  HTML5 + Modern Vanilla CSS3 Glassmorphism + Responsive Controllers   │
│  KaTeX LaTeX Renderer + Custom Audio Player + Lightbox Viewer          │
└───────────────────────────────────┬────────────────────────────────────┘
                                    │ REST API JSON Requests (Fetch API)
                                    ▼
┌────────────────────────────────────────────────────────────────────────┐
│                        FLASK BACKEND ENGINE                            │
│  app.py - Modular Route Handlers, Storage Management, CORS & Downloads │
└────────┬──────────────────┬──────────────────┬──────────────────┬──────┘
         │                  │                  │                  │
         ▼                  ▼                  ▼                  ▼
  ┌──────────────┐   ┌──────────────┐   ┌──────────────┐   ┌──────────────┐
  │ genai_utils  │   │ audio_utils  │   │ image_utils  │   │ code_exec    │
  │ Gemini Flash │   │ gTTS Engine  │   │ Gemini / SVG │   │ AST Parser   │
  └──────────────┘   └──────────────┘   └──────────────┘   └──────────────┘
```

### Data Processing Flow
1. **User Request Submission**: The client submits a JSON POST payload (`topic`, `length`, `api_key`, `backend`) from any modality workspace page to the Flask backend.
2. **API Orchestration & Routing**: `app.py` receives the request and routes parameters to specialized utility modules in `utils/`.
3. **AI Generation & Fallback Execution**:
   - `genai_utils.py` executes structured prompts via Google Gemini 2.0 Flash (`google-genai`).
   - If an API key error, rate limit (`429`), or offline status occurs, `get_mock_ai_content` provides topic-aware educational content.
4. **Post-Processing**:
   - `code_executor.py` runs Python AST parsing to detect PyPI package dependencies and saves `.py` files.
   - `audio_utils.py` cleans text scripts and synthesizes `.mp3` files via `gTTS`.
   - `image_utils.py` generates technical diagram prompts or topic-specific SVG vector graphics.
5. **Response Delivery & Local Persistence**:
   - Flask returns JSON containing markdown content, data URIs, dependency lists, and generated file paths.
   - Generated assets are stored in `generated_code/` and `generated_audio/` for one-click downloading.

---

## 2. Directory Structure & Module Mapping

```
GyanGuru/
├── app.py                      # Main Flask Web Server & REST API Handler
├── requirements.txt            # Python Dependencies (Flask, google-genai, gTTS, Pillow, requests)
├── .env.example                # Configuration template
├── .env                        # Local environment file (GEMINI_API_KEY, SECRET_KEY, FLASK_DEBUG)
├── .gitignore                  # Standard Python & asset gitignore
├── test_system.py              # Automated system integration test suite
├── SYSTEM_BLUEPRINT.md         # Master Technical Blueprint & Architecture Specification
├── README.md                   # Public project overview & resume showcase
├── INSTALLATION.md             # Local setup & deployment guide
├── PROJECT_STRUCTURE.md        # File mapping guide
│
├── utils/                      # Core Processing & AI Integration Package
│   ├── __init__.py             # Package marker
│   ├── genai_utils.py          # Gemini 2.0 AI integration & topic-aware fallback engine
│   ├── audio_utils.py          # gTTS text-to-speech synthesis & audio retention cleaner
│   ├── image_utils.py          # Gemini Image Gen & Topic-Aware SVG Vector Diagram Generator
│   └── code_executor.py       # AST & Regex dependency parser & script file saver
│
├── static/                     # Web Frontend Assets
│   ├── css/
│   │   └── style.css           # Master Glassmorphism CSS Design System
│   └── js/
│       ├── main.js             # Global utilities, toast notification engine, KaTeX renderer
│       ├── text_explanation.js # Controller for Text Explanation workspace
│       ├── code_generation.js  # Controller for Code Generation & Colab guide workspace
│       ├── audio_learning.js   # Controller for Audio Learning & Audio Player workspace
│       ├── image_visualization.js # Controller for Diagram Visualizer & Lightbox workspace
│       └── settings.js         # Controller for LocalStorage API key configuration
│
├── templates/                  # Jinja2 HTML5 Page Views
│   ├── base.html               # Master layout wrapper (Navbar, KaTeX scripts, Footer)
│   ├── index.html              # Home Dashboard with modality selection cards
│   ├── text_explanation.html   # Text explanation interactive workspace
│   ├── code_generation.html    # Code generation & syntax highlighted workspace
│   ├── audio_learning.html     # Audio generation & player workspace
│   ├── image_visualization.html# Diagram generator & image gallery workspace
│   ├── settings.html           # Settings & API key diagnostic workspace
│   ├── about.html              # System architecture & pedagogical overview
│   ├── 404.html                # Custom 404 Not Found error view
│   └── 500.html                # Custom 500 Internal Server Error view
│
├── .vscode/
│   └── settings.json           # VS Code Python venv interpreter configuration
├── generated_code/             # Saved downloadable .py files
├── generated_audio/            # Saved downloadable .mp3 audio files
└── uploads/                    # Temporary uploaded assets
```

---

## 3. UI/UX Design System & Theme Specifications

### Color Tokens & Styling
- **Primary Background**: `#0b0f19` (Dark Slate with radial gradient glows)
- **Secondary Background**: `#111827`
- **Card Glassmorphism**: `rgba(30, 41, 59, 0.7)` with `backdrop-filter: blur(12px)`
- **Accent Gradients**:
  - Brand Gradient: `linear-gradient(135deg, #6366f1 0%, #a855f7 50%, #ec4899 100%)`
  - Glow Gradient: `linear-gradient(135deg, rgba(99, 102, 241, 0.15), rgba(168, 85, 247, 0.15))`
- **Typography**:
  - Sans-Serif: `'Inter', system-ui, sans-serif`
  - Monospace (Code): `'Fira Code', monospace`
- **LaTeX Math Rendering**:
  - Integrated **KaTeX** (`0.16.9`) auto-render engine.
  - Inline delimiters: `\( ... \)` and `$...$`
  - Display block delimiters: `\[ ... \]` and `$$...$$`
  - `.katex-display` styled with indigo border, soft background, and horizontal scrolling for long equations.

---

## 4. Detailed Learning Modalities

### Modality 1: Text Explanations (`/text-explanation`)
- **Parameters**: `topic` (string), `length` (`Brief`, `Detailed`, `Comprehensive`).
- **Output**: Structured markdown covering Intuition, Mathematical Formulation, Step-by-Step Algorithm Walkthrough, and Real-World Applications.
- **Actions**: Copy markdown to clipboard, download `.md` file.

### Modality 2: Code Generation (`/code-generation`)
- **Parameters**: `topic` (string), `length` (`Basic`, `Detailed`, `Comprehensive`).
- **Output**:
  - Runnable Python code block formatted with docstrings and comments.
  - AST-parsed list of PyPI dependencies (`scikit-learn`, `numpy`, `matplotlib`, `torch`, `tensorflow`).
  - Generated `pip install` command.
  - Execution instructions for Google Colab, Jupyter Notebook, and Local CLI.
- **Actions**: Copy Python code, download `.py` file.

### Modality 3: Audio Lessons (`/audio-learning`)
- **Parameters**: `topic` (string), `length` (`Brief`, `Detailed`).
- **Output**:
  - Conversational speech transcript with `(Pause)` markers.
  - Synthesized `.mp3` audio file stored in `generated_audio/`.
  - Custom HTML5 audio player with speed rate switcher (`0.75x`, `1.0x`, `1.25x`, `1.5x`, `2.0x`).
- **Actions**: Play/Pause audio, copy transcript, download `.mp3` file.

### Modality 4: Visual Diagrams (`/image-visualization`)
- **Parameters**: `topic` (string), `length` (`Detailed`, `Comprehensive`), `backend` (`Google Gemini`, `HuggingFace`).
- **Output**:
  - Technical architecture explanation & diagram prompt breakdown.
  - Topic-aware vector SVG diagrams (CNN Layers, Decision Trees, K-Means Clusters, Neural Network Backprop Flow).
- **Actions**: Lightbox image zoom modal, download SVG/PNG diagram.

---

## 5. REST API Specifications

| Method | Endpoint | Description | Request Body | Response Format |
|---|---|---|---|---|
| `POST` | `/api/generate-text` | Generate structured educational text | `{"topic": "...", "length": "Detailed", "api_key": "..."}` | `{"success": true, "content": "..."}` |
| `POST` | `/api/generate-code` | Generate Python code & AST dependencies | `{"topic": "...", "length": "Detailed", "api_key": "..."}` | `{"success": true, "explanation": "...", "code": "...", "dependencies": [...], "filename": "..."}` |
| `POST` | `/api/generate-audio` | Synthesize TTS MP3 & script | `{"topic": "...", "length": "Brief", "api_key": "..."}` | `{"success": true, "explanation": "...", "script": "...", "audio_filename": "..."}` |
| `POST` | `/api/generate-images` | Generate diagram prompts & SVG/base64 URLs | `{"topic": "...", "length": "Detailed", "backend": "...", "api_key": "..."}` | `{"success": true, "explanation": "...", "images": [...], "prompts": [...]}` |
| `GET` | `/api/model-info` | Return model capabilities | None | `{"gemini_model": "...", "svg_fallback": "..."}` |
| `GET` | `/api/download-code/<filename>` | Download `.py` script | URL Param | File Stream (`attachment`) |
| `GET` | `/api/download-audio/<filename>` | Download `.mp3` audio | URL Param | File Stream (`attachment`) |

---

## 6. AI Prompt Template for Upgrading This Project

Use the following master prompt when asking another AI assistant to upgrade or extend GyanGuru:

```markdown
You are an expert full-stack AI engineer. You are extending an existing web platform named "GyanGuru: AI Powered Learning Assistant for AI & ML".

Project Context:
- Stack: Python 3.11, Flask 3.0, Vanilla JS (ES6+), HTML5, CSS3 Glassmorphism, Google Gemini 2.0 Flash (via google-genai), gTTS, Pillow, KaTeX.
- Architecture: Modular Flask REST server (app.py) calling specialized modules in utils/ (genai_utils.py, audio_utils.py, image_utils.py, code_executor.py).
- Current Features: Text Explanations (LaTeX), Python Code Generation (AST parsing), Audio Lessons (gTTS + custom player), Visual Diagrams (SVG/Gemini), LocalStorage API Key management.

Upgrade Goal:
[INSERT YOUR UPGRADE GOAL HERE, e.g., "Add interactive Quiz Mode module", "Add PDF export for study guides", or "Integrate PyTorch model sandbox execution"]

Requirements:
1. Maintain existing UI aesthetics (indigo/purple dark theme, glassmorphic cards, FontAwesome icons, KaTeX math).
2. Ensure graceful keyless fallback so the platform operates offline without breaking.
3. Preserve Flask modular route structure in app.py and helper functions in utils/.
4. Provide full, runnable code modifications.
```
