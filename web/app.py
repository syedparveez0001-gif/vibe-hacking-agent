# web/app.py
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from src.core.handler import Handler

app = FastAPI(title="Vibe Hacking Agent")
app.mount("/static", StaticFiles(directory="web/static"), name="static")
templates = Jinja2Templates(directory="web/templates")
handler = Handler()

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/scan")
async def scan(target: str = Form(...)):
    handler.run_assessment(target)
    return RedirectResponse("/reports", status_code=303)

@app.get("/reports")
async def reports(request: Request):
    reports = sorted(Path("reports").glob("*.html"))
    return templates.TemplateResponse("index.html", {"request": request, "reports": reports})
