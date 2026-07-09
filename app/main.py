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
        return templates.TemplateResponse("partials/results.html", {"request": request, "poems": [], "query": query, "search_type": search_type})
    
    url = f"{BASE_URL}/{search_type}/{query}"
    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get(url)
            data = response.json()
    except httpx.TimeoutException:
        return templates.TemplateResponse(
            "partials/results.html", 
            {"request": request, "poems": [], "query": query, "search_type": search_type, "api_error": "The poetry database took too long to respond. Please try narrowing your query or try again shortly."}
        )
    
    poems = data if isinstance(data, list) else []
    poems = sorted(poems, key=lambda x: x.get("title", "").lower())
    
    return templates.TemplateResponse(
        "partials/results.html", 
        {"request": request, "poems": poems, "query": query, "search_type": search_type}
    )

@app.get("/poem", response_class=HTMLResponse)
async def get_poem_detail(request: Request, title: str, author: str, query: str = None, search_type: str = None):
    url = f"{BASE_URL}/author,title/{author};{title}"
    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get(url)
            data = response.json()
    except httpx.TimeoutException:
        return HTMLResponse("<div class='text-center py-20'><p class='italic text-stone-400 text-lg'>The request to retrieve the manuscript timed out.</p></div>")
        
    poems = data if isinstance(data, list) else []
    selected_poem = poems[0] if poems else None
    
    prev_poem = None
    next_poem = None
    if query and search_type:
        search_url = f"{BASE_URL}/{search_type}/{query}"
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                search_response = await client.get(search_url)
                search_data = search_response.json()
            
            search_poems = search_data if isinstance(search_data, list) else []
            search_poems = sorted(search_poems, key=lambda x: x.get("title", "").lower())
            
            current_idx = -1
            for idx, p in enumerate(search_poems):
                if p.get("title") == title and p.get("author") == author:
                    current_idx = idx
                    break
            
            if current_idx != -1:
                if current_idx > 0:
                    prev_poem = search_poems[current_idx - 1]
                if current_idx < len(search_poems) - 1:
                    next_poem = search_poems[current_idx + 1]
        except httpx.TimeoutException:
            pass
                
    return templates.TemplateResponse(
        "poem_detail.html",
        {
            "request": request,
            "poem": selected_poem,
            "query": query,
            "search_type": search_type,
            "prev_poem": prev_poem,
            "next_poem": next_poem
        }
    )

@app.get("/random", response_class=HTMLResponse)
async def get_random_poem(request: Request):
    url = f"{BASE_URL}/random/1"
    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get(url)
            data = response.json()
    except httpx.TimeoutException:
        return HTMLResponse("<div class='text-center py-20'><p class='italic text-stone-400 text-lg'>The request to locate a random manuscript timed out.</p></div>")
        
    poems = data if isinstance(data, list) else []
    selected_poem = poems[0] if poems else None
    
    return templates.TemplateResponse(
        "poem_detail.html", 
        {"request": request, "poem": selected_poem}
    )

@app.get("/restore_search", response_class=HTMLResponse)
async def restore_search(request: Request, search_type: str, query: str):
    url = f"{BASE_URL}/{search_type}/{query}"
    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get(url)
            data = response.json()
    except httpx.TimeoutException:
        return templates.TemplateResponse(
            "partials/search_view.html",
            {"request": request, "poems": [], "query": query, "search_type": search_type, "api_error": "The archive server timed out."}
        )
        
    poems = data if isinstance(data, list) else []
    poems = sorted(poems, key=lambda x: x.get("title", "").lower())
    
    return templates.TemplateResponse(
        "partials/search_view.html",
        {"request": request, "poems": poems, "query": query, "search_type": search_type}
    )
