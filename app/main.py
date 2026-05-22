from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from starlette.exceptions import HTTPException as StarletteHTTPException
from app.api.routes import router as phish_router

app = FastAPI()

app.include_router(phish_router)

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.exception_handler(StarletteHTTPException)
async def custom_http_exception_handler(request, exc):
    print(f"HTTP Exception: {exc.status_code} - {exc.detail}")
    if exc.status_code == 404:
        return FileResponse("static/html/404.html", status_code=404)
    
    return FileResponse("static/html/404.html", status_code=exc.status_code)

@app.get("/")
async def read_index():
    return FileResponse("static/index.html")