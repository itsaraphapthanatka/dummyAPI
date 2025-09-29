# main.py
from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from fastapi import Request
from fastapi.middleware.cors import CORSMiddleware
import os

app = FastAPI()

origins = [
    "http://localhost:3000",  # ✅ เพิ่ม frontend URL ตรงนี้
    # "https://your-production-domain.com"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,              # ✅ อนุญาตเฉพาะต้นทางที่ไว้ใจได้
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to FastAPI!"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "query": q}

@app.get("/callback")
def redirect_to_callback():
    # Use environment variable or config for the frontend URL to ensure http/https scheme
    FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:3000")

    token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2RhdGEiOiJESExpdnkwQ01aUEhOSXJYbjRIYTJlemRKNDlKSy9mUFZsYWFyQ0drQi9Fcm5IN2pLNzhQSEpvbVlUUEY4RkxZaUtITU9YMmxuczc1VFRxT05Xc0VqQUVrMEMwNytZazYyNU43SnhoSlI0TUtKa2w5OEhzMjBHTDJRdmIzQitQemJNbjRkNVhxSDAwQlJuanBDZGdFL3c9PSIsImp0aSI6IjFkOWM0MzM4LWU3YjQtNDdkYi05ZGEwLTUwODdkN2VhOWNjZCIsImV4cCI6MTc1ODg1ODg4MywiaXNzIjoid3d3LnNlcnZlLmNvLnRoIiwiYXVkIjoicHJlZWNoYWtvcm5AZ21haWwuY29tIn0.I_ezch33uWFwRQCw1HujyNNn8gmhlJ2YRrWDLPN4urs"

    # Ensure the URL scheme is http or https for CORS compliance
    if not (FRONTEND_URL.startswith("http://") or FRONTEND_URL.startswith("https://")):
        raise ValueError("URL scheme must be 'http' or 'https' for CORS request.")

    url = f"http://localhost:3000/api/auth/callback?token={token}"
    return RedirectResponse(url=url)
