# Plate Check: Food & Nutrition Analyzer

> Snap your meal. Know what's in it.

Plate Check is a web app that analyzes a photo of your food with the Google Gemini API. Upload an image and get the dish name, an estimated nutrition table, a clear health verdict and practical tips, in a few seconds. No sign-up and no typing.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Gemini](https://img.shields.io/badge/Google%20Gemini-API-4285F4?logo=google&logoColor=white)

![Plate Check home page](screenshots/home.png)

## Demo

https://github.com/user-attachments/assets/70a51ae1-7e5b-4bb7-b0cf-edb1fff0f0f6

## Screenshots

**Upload a photo of your meal**

![Home page with the upload card](screenshots/home.png)

**Get a nutrition report with a health badge**

![Nutrition report with the dish name and nutrition table](screenshots/result-2.png)

**See the verdict and tips to improve**

![Health verdict and tips](screenshots/result-1.png)

## Features

- **Food recognition from a photo.** Gemini identifies the dish and describes it.
- **Nutrition table.** Calories, protein, carbs, fats, fiber, and key vitamins and minerals, with notes on where they come from.
- **Health verdict.** A Healthy / Moderate / Unhealthy badge with the reasons behind it.
- **Tips to improve.** Three or four specific changes that make the same meal more balanced.
- **Polished UI.** Drag-and-drop upload with a preview, a responsive layout, and a Markdown-rendered report.
- **Safe error handling.** Wrong file types, files over 8 MB and API failures show a clear message instead of crashing.

## How it works

1. You upload a photo in the browser.
2. The FastAPI server checks that it is an image under 8 MB, converts it to RGB and shrinks it to at most 1024 px on its longest side.
3. The image and a structured prompt are sent to Gemini.
4. Gemini returns a Markdown report with four fixed sections: food name, nutritional information, health verdict and health tips.
5. The page renders the report and reads the bold verdict to show the colored badge.

## Tech stack

| Layer | Tools |
|---|---|
| Backend | Python, FastAPI, Uvicorn, Jinja2, Pillow |
| AI | Google Gemini API (`google-genai`), model `gemini-3.5-flash-lite` |
| Frontend | HTML, CSS and vanilla JavaScript, with [marked](https://marked.js.org/) for Markdown |

## Project structure

```
plate-check/
├── app.py              # FastAPI app: routes, image prep, Gemini call
├── templates/
│   └── index.html      # Single-page UI (HTML, CSS, JS)
├── screenshots/        # Images used in this README
├── requirements.txt    # Python dependencies
├── .env.example        # Template for your API key
└── README.md
```

## Getting started

### Prerequisites

- Python 3.10 or newer
- A free Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey)
- An internet connection (the app calls Gemini and loads the font and `marked` from a CDN)

### Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/YOUR_USERNAME/REPO_NAME.git
   cd REPO_NAME
   ```

2. **Create a virtual environment** (recommended)

   Windows (PowerShell):
   ```powershell
   python -m venv venv
   venv\Scripts\activate
   ```

   macOS / Linux:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Add your API key**

   Copy `.env.example` to `.env` and paste your key after the `=` sign, with no quotes or spaces:

   ```
   GEMINI_API_KEY=your_key_here
   ```

5. **Run the app**

   ```bash
   python app.py
   ```

   Open **http://127.0.0.1:8000** in your browser.

## Configuration

These values are constants at the top of `app.py`:

| Setting | Default | What it does |
|---|---|---|
| `MODEL` | `gemini-3.5-flash-lite` | Gemini model used for analysis. Change it if Google retires the model. |
| `MAX_UPLOAD_BYTES` | 8 MB | Largest image the server accepts |
| `MAX_SIDE` | 1024 px | Longest image side sent to Gemini |

The prompt is also in `app.py`. The page reads the "Health Verdict" heading and its bold first line to show the badge, so keep that structure if you edit the prompt.

## Troubleshooting

| Problem | Fix |
|---|---|
| Red "The analysis failed" box | Check that `GEMINI_API_KEY` is set in `.env` and that the file is named `.env`, not `.env.txt`. Restart the server after editing it. |
| Model not found or retired error | Set `MODEL` in `app.py` to a current Gemini model. |
| Report text doesn't format | The page needs internet access to load `marked` from a CDN. |
| PowerShell blocks `venv\Scripts\activate` | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then try again. |

## Limitations

- Nutrition values are **AI estimates** from a photo. Portion size and ingredients are judged visually, so treat the numbers as a guide, not a measurement.
- It works best with one dish per photo. Photos with many items can give mixed results.
- Each analysis is a call to the Gemini API, so it is subject to your key's quota and rate limits.

## Privacy and security

- The app does not save your photos. Each image is processed in memory and sent to Google's Gemini API for analysis.
- Your API key lives only in `.env`, which is excluded from Git by `.gitignore`. **Never commit or share it.** If a key leaks, delete it in AI Studio and create a new one.

## Roadmap

- [ ] Portion-size selector (small / medium / large)
- [ ] Analysis history
- [ ] Support for multiple dishes in one photo
- [ ] Docker setup for easy deployment

## Disclaimer

Plate Check is for general information only and is **not medical or dietary advice**. For health conditions or a diet plan, speak to a doctor or a registered dietitian.

## License

Released under the [MIT License](LICENSE). Add a `LICENSE` file to the repository to match.

## Author

Built by **Sharzil Khan**.