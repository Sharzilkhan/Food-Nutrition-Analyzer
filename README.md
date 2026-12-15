# Plate Check

Upload a photo of a meal and get estimated nutrition, a health verdict and tips,
using the Google Gemini API. Built with FastAPI.

## Setup

1. Get a free API key at https://aistudio.google.com/apikey
2. Copy `.env.example` to `.env` and paste your key:
   `GEMINI_API_KEY=...`
3. Install and run:

```
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:8000

Never commit or share your `.env` file.
