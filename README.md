# Sentiment Analysis Web App

This project is a simple Sentiment Analysis web application built with Streamlit.

## Features
- Input text and get sentiment prediction (positive/negative/neutral)
- Clean and modern UI (custom CSS in `assets/style.css`)

## Setup

1. **Clone the repository**
2. **Create a virtual environment**
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```
3. **Install dependencies**
   ```powershell
   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt
   ```
4. **Run the app**
   ```powershell
   streamlit run app.py
   ```

## File Structure
- `app.py` — Main Streamlit app
- `requirements.txt` — Python dependencies
- `assets/style.css` — Custom styles

## Notes
- Make sure to activate your virtual environment before running the app.
- For PowerShell, if activation fails, run:
  ```powershell
  Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
  ```
