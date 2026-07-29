# Installation & Deployment Guide for GyanGuru

## Prerequisites
- Python 3.10+ (Recommended: Python 3.11)
- Pip package manager
- Windows, macOS, or Linux Operating System

## Step-by-Step Local Installation

1. **Extract / Open Project Directory**:
   ```bash
   cd GyanGuru
   ```

2. **Setup Virtual Environment**:
   ```bash
   python -m venv venv
   ```

3. **Activate Environment**:
   - Windows PowerShell:
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - Linux / macOS:
     ```bash
     source venv/bin/activate
     ```

4. **Install Required Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Start Flask Server**:
   ```bash
   python app.py
   ```

6. **Access Platform**:
   Navigate to `http://127.0.0.1:5000` in Google Chrome, Microsoft Edge, or Mozilla Firefox.
