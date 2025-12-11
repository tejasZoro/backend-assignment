from fastapi import APIRouter, HTTPException
from app.schemas.admin_schema import AdminLogin
from app.database import db
from app.utils.hashing import verify_password
import jwt

SECRET = "MYSECRET"

router = APIRouter(prefix="/admin")

@router.post("/login")
async def login(data: AdminLogin):
    admin = await db.admins.find_one({"email": data.email})
    if not admin:
        raise HTTPException(401, "Invalid credentials")

    if not verify_password(data.password, admin["password"]):
        raise HTTPException(401, "Invalid password")

    token = jwt.encode({
        "admin_id": str(admin["_id"])
    }, SECRET, algorithm="HS256")

    return {"token": token}
