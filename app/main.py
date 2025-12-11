from fastapi import FastAPI
from app.routes.org_routes import router as org_router
from app.routes.admin_routes import router as admin_router

app = FastAPI()

app.include_router(org_router)
app.include_router(admin_router)

@app.get("/")
def home():
    return {"message": "API is running"}
