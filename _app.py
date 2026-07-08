from fastapi import FastAPI, UploadFile, File, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pathlib import Path
import shutil

try:
    from .ocr import extract_text
    from .translator import translate_text
except ImportError:
    from ocr import extract_text
    from translator import translate_text

app = FastAPI(title="AI Image Text Translator")

BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR))

UPLOAD_DIR = BASE_DIR.parent / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request,
        "index.html",
        {
            "request": request,
            "original": "",
            "translated": ""
        }
    )

@app.post("/translate", response_class=HTMLResponse)
async def translate_image(
    request: Request,
    file: UploadFile = File(...)
):
    filename = Path(file.filename or "uploaded_image.png").name
    filepath = UPLOAD_DIR / filename

    with filepath.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    original_text = extract_text(str(filepath))
    translated_text = translate_text(original_text)

    return templates.TemplateResponse(
        request,
        "index.html",
        {
            "request": request,
            "original": original_text,
            "translated": translated_text
        }
    )