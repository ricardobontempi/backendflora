import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import auth
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), "..", "env", "backend", ".env"))

app = FastAPI(title=os.getenv("APP_NAME", "CRM Flora Pura API"))

origins = [o.strip() for o in os.getenv("CORS_ORIGINS", "").split(",") if o.strip()]
if not origins:
  origins = ["*"]

app.add_middleware(
  CORSMiddleware,
  allow_origins=origins,
  allow_credentials=True,
  allow_methods=["*"],
  allow_headers=["*"],
)

app.include_router(auth.router)

@app.get("/health")
def health():
  return {"status": "ok"}
