from fastapi import FastAPI
from app.routes import router

app = FastAPI(title="Data processing API")

app.include_router(router)