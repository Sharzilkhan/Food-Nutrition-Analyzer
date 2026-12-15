import os
from io import BytesIO

from dotenv import load_dotenv
from fastapi import FastAPI, File, Request, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from google import genai
from google.genai import types
from PIL import Image

load_dotenv()

MODEL = "gemini-3.5-flash-lite"  # change this if Google retires the model
MAX_UPLOAD_BYTES = 8 * 1024 * 1024
MAX_SIDE = 1024  # longest image side sent to Gemini, in pixels

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY"),
    http_options=types.HttpOptions(timeout=60000),  # milliseconds
)

app = FastAPI(title="Plate Check")
templates = Jinja2Templates(directory="templates")

# The page reads these headings, so keep the "### 3. Health Verdict" section
# and a bold verdict on its first line. The badge on the page depends on it.
PROMPT = """You are a careful nutrition assistant. Study the photo and write a report in English.
Use exactly these four sections, each starting with a level-3 Markdown heading:

### 1. Food Name
Give the dish name in bold, then describe it in one or two sentences.

### 2. Nutritional Information
Write a Markdown table with the columns Nutrient | Estimated Amount | Key Sources/Notes.
Add one row each for Calories, Protein, Carbs, Fats, Fiber and Key Vitamins/Minerals.
Estimate for one typical serving.

### 3. Health Verdict
Put the verdict on the first line in bold, as exactly one of: **Healthy**, **Moderately Healthy** or **Unhealthy**.
Then give the main reasons as a short bullet list.

### 4. Health Tips
Give a numbered list of three or four specific changes that would improve this meal.

If the photo does not show food, reply with one sentence saying so and write none of the sections."""


def prepare_image(data: bytes) -> Image.Image:
    """Open the upload, convert it to RGB and shrink it so the request is fast."""
    image = Image.open(BytesIO(data)).convert("RGB")
    image.thumbnail((MAX_SIDE, MAX_SIDE))
    return image


def analyze_image(image: Image.Image) -> str:
    response = client.models.generate_content(
        model=MODEL,
        contents=[image, PROMPT],
        config=types.GenerateContentConfig(temperature=0.3),
    )
    if not response.text:
        raise ValueError("The model returned no text. Try a clearer photo.")
    return response.text


def render(request: Request, result: str | None):
    return templates.TemplateResponse(
        request=request, name="index.html", context={"result": result}
    )


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return render(request, None)


@app.post("/analyze", response_class=HTMLResponse)
def analyze(request: Request, file: UploadFile = File(...)):
    # Plain "def" on purpose: FastAPI runs it in a worker thread, so the slow
    # Gemini call does not block other requests.
    # Errors start with "Error occured:" because the page styles those as an error box.
    data = file.file.read()
    if not (file.content_type or "").startswith("image/"):
        return render(request, "Error occured: please upload an image file (JPG, PNG or WebP).")
    if len(data) > MAX_UPLOAD_BYTES:
        return render(request, "Error occured: the image is larger than 8 MB.")
    try:
        result = analyze_image(prepare_image(data))
    except Exception as e:
        result = f"Error occured: {str(e)[:300]}"
    return render(request, result)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
