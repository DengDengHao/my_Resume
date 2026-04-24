import json
from datetime import datetime
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI()
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=BASE_DIR / "templates")


def load_profile() -> dict:
    with open(BASE_DIR / "data" / "profile.json", encoding="utf-8") as f:
        return json.load(f)


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    profile = load_profile()
    return templates.TemplateResponse(
        request,
        "index.html",
        {"profile": profile, "year": datetime.now().year},
    )


@app.get("/api/profile")
async def api_profile():
    return load_profile()
