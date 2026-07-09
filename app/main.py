import httpx
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

BASE_URL = "https://poetrydb.org"

# In-memory application state cache to optimize API calls
API_CACHE = {}

@app.get("/", response_class=HTMLResponse)
async def get_home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "poems": None})

@app.post("/search", response_class=HTMLResponse)
async def search(request: Request, search_type: str = Form(...), query: str = Form(...)):
    if not query.strip():
        return templates.TemplateResponse("partials/results.html", {"request": request, "poems": [], "query": query, "search_type": search_type})
    
    url = f"{BASE_URL}/{search_type}/{query}"
    
    if url in API_CACHE:
        data = API_CACHE[url]
    else:
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.get(url)
                data = response.json()
                if isinstance(data, list) and len(data) > 0 and "status" not in data[0]:
                    API_CACHE[url] = data
        except httpx.TimeoutException:
            return templates.TemplateResponse(
                "partials/results.html", 
                {"request": request, "poems": [], "query": query, "search_type": search_type, "api_error": "The poetry database took too long to respond. Please try again."}
            )
    
    poems = data if isinstance(data, list) and (not data or "status" not in data[0]) else []
    poems = sorted(poems, key=lambda x: x.get("title", "").lower())
    
    return templates.TemplateResponse(
        "partials/results.html", 
        {"request": request, "poems": poems, "query": query, "search_type": search_type}
    )

@app.get("/restore_search", response_class=HTMLResponse)
async def restore_search(request: Request, search_type: str, query: str):
    url = f"{BASE_URL}/{search_type}/{query}"
    
    if url in API_CACHE:
        data = API_CACHE[url]
    else:
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.get(url)
                data = response.json()
                if isinstance(data, list) and len(data) > 0 and "status" not in data[0]:
                    API_CACHE[url] = data
        except httpx.TimeoutException:
            return templates.TemplateResponse(
                "partials/search_view.html",
                {"request": request, "poems": [], "query": query, "search_type": search_type, "api_error": "The archive server timed out."}
            )
        
    poems = data if isinstance(data, list) and (not data or "status" not in data[0]) else []
    poems = sorted(poems, key=lambda x: x.get("title", "").lower())
    
    return templates.TemplateResponse(
        "partials/search_view.html",
        {"request": request, "poems": poems, "query": query, "search_type": search_type}
    )

@app.get("/poem", response_class=HTMLResponse)
async def get_poem_detail(request: Request, title: str, author: str, query: str = None, search_type: str = None):
    detail_url = f"{BASE_URL}/author,title/{author};{title}"
    
    if detail_url in API_CACHE:
        detail_data = API_CACHE[detail_url]
    else:
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.get(detail_url)
                detail_data = response.json()
                if isinstance(detail_data, list) and len(detail_data) > 0 and "status" not in detail_data[0]:
                    API_CACHE[detail_url] = detail_data
        except httpx.TimeoutException:
            return HTMLResponse("<div class='text-left py-20'><p class='italic text-stone-400 text-lg'>The request to retrieve the manuscript timed out.</p></div>")
        
    poems = detail_data if isinstance(detail_data, list) and (not detail_data or "status" not in detail_data[0]) else []
    selected_poem = poems[0] if poems else None
    
    prev_poem = None
    next_poem = None
    if query and search_type:
        search_url = f"{BASE_URL}/{search_type}/{query}"
        if search_url in API_CACHE:
            search_data = API_CACHE[search_url]
        else:
            try:
                async with httpx.AsyncClient(timeout=30.0) as client:
                    search_response = await client.get(search_url)
                    search_data = search_response.json()
                    if isinstance(search_data, list) and len(search_data) > 0 and "status" not in search_data[0]:
                        API_CACHE[search_url] = search_data
            except httpx.TimeoutException:
                search_data = []
            
        search_poems = search_data if isinstance(search_data, list) and (not search_data or "status" not in search_data[0]) else []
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
        return HTMLResponse("<div class='text-left py-20'><p class='italic text-stone-400 text-lg'>The request to locate a random manuscript timed out.</p></div>")
        
    poems = data if isinstance(data, list) and (not data or "status" not in data[0]) else []
    selected_poem = poems[0] if poems else None
    
    return templates.TemplateResponse(
        "poem_detail.html", 
        {"request": request, "poem": selected_poem}
    )

@app.get("/about", response_class=HTMLResponse)
async def get_about_page(request: Request):
    return templates.TemplateResponse("about.html", {"request": request})
