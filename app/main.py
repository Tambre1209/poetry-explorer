from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="Poetry Explorer")


@app.get("/", response_class=HTMLResponse)
async def root():
    return "<h1>Poetry Explorer</h1><p>Skeleton is running.</p>"
