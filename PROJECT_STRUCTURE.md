# GyanGuru Project Structure

```
GyanGuru/
├── app.py                      # Main Flask application with REST API routes & page handlers
├── requirements.txt            # Python dependencies specification
├── .env.example                # Sample environment variables configuration
├── .env                        # Local environment configuration
├── .gitignore                  # Git ignore directives
├── README.md                   # Complete project documentation for resume showcase
├── INSTALLATION.md             # Installation and deployment instructions
├── PROJECT_STRUCTURE.md        # Detailed directory and module mapping
│
├── utils/                      # Core AI & processing utility modules
│   ├── __init__.py             # Package initializer
│   ├── genai_utils.py          # Google Gemini 2.0 Flash prompt builder & fallback engine
│   ├── audio_utils.py          # gTTS text-to-speech engine & audio retention management
│   ├── image_utils.py          # Multi-backend image generator & SVG dynamic renderer
│   └── code_executor.py       # AST dependency detection & Python script file saver
│
├── static/                     # Web static assets
│   ├── css/
│   │   └── style.css           # Glassmorphic CSS design system & responsive UI rules
│   └── js/
│       ├── main.js             # Global helpers, toast alerts, API key manager
│       ├── text_explanation.js # Text explanation workspace controller
│       ├── code_generation.js  # Code generation workspace controller
│       ├── audio_learning.js   # Audio lesson workspace controller & player
│       ├── image_visualization.js # Image diagram gallery & lightbox controller
│       └── settings.js         # Settings & backend diagnostic controller
│
├── templates/                  # Jinja2 HTML5 view templates
│   ├── base.html               # Master layout wrapper template
│   ├── index.html              # Home dashboard
│   ├── text_explanation.html   # Text explanation page
│   ├── code_generation.html    # Code generation page
│   ├── audio_learning.html     # Audio learning page
│   ├── image_visualization.html# Image visualization page
│   ├── settings.html           # Settings page
│   ├── about.html              # About & Architecture page
│   ├── 404.html                # Custom 404 error page
│   └── 500.html                # Custom 500 error page
│
├── generated_code/             # Saved .py files for user downloads
├── generated_audio/            # Saved .mp3 files for audio lessons
└── uploads/                    # Temporary file storage
```
