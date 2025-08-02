# main.py
from fastapi import FastAPI
from lib.database import get_session
from routes import auth, projects

app = FastAPI(title="JWT RBAC API")

get_session()

app.include_router(auth.router, prefix="")
app.include_router(projects.router, prefix="")
