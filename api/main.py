from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from api.routes import router
from api.dashboard import router as dashboard_router

app = FastAPI(title="Polling System API")

app.include_router(router)
app.include_router(dashboard_router)

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")