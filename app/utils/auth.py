import jwt
from fastapi import HTTPException, Depends
from fastapi.security import HTTPBearer
from app.database import db

SECRET = "MYSECRET"
auth_scheme = HTTPBearer()

async def get_current_admin(token: str = Depends(auth_scheme)):
    try:
        payload = jwt.decode(token.credentials, SECRET, algorithms=["HS256"])
        admin = await db.admins.find_one({"_id": payload["admin_id"]})
        if not admin:
            raise HTTPException(401, "Invalid token")
        return admin
    except:
        raise HTTPException(401, "Invalid token")
