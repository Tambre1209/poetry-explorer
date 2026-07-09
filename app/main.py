from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import httpx

app = FastAPI()
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

BASE_URL = "https://poetrydb.org"

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/search", response_class=HTMLResponse)
async def search(request: Request, search_type: str = Form(...), query: str = Form(...)):
    if not query.strip():
        return templates.TemplateResponse("partials/results.html", {"request": request, "poems": []})
    
    # Let HTTPLX handle the URL formation cleanly
    url = f"{BASE_URL}/{search_type}/{query}"
    
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        data = response.json()
    
    # Handle PoetryDB's odd 404 response structure
    poems = data if isinstance(data, list) else []
    
    return templates.TemplateResponse("partials/results.html", {"request": request, "poems": poems})

@app.get("/poem", response_class=HTMLResponse)
async def get_poem_detail(request: Request, title: str, author: str):
    # Construct URL for exact matching via PoetryDB API
    url = f"{BASE_URL}/author,title/{author};{title}"
    
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        data = response.json()
        
    poems = data if isinstance(data, list) else []
    selected_poem = poems[0] if poems else None
    
    return templates.TemplateResponse(
        "partials/poem_detail.html", 
        {"request": request, "poem": selected_poem}
    )
