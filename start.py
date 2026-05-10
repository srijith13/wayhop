from fastapi import FastAPI
from starlette.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import uvicorn
from app.routers import conductor, htmlRoutes

app = FastAPI()

app.mount("/static", StaticFiles(directory="app/static"), name="static")

templates = Jinja2Templates(directory="templates")

app.include_router(htmlRoutes.router)
app.include_router(conductor.router)

# if __name__ == "__main__":
#     uvicorn.run("main:app", host="0.0.0.0", port=8080, reload=True)