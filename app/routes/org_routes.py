from fastapi import APIRouter, HTTPException, Depends
from app.database import db
from app.schemas.org_schema import OrgCreate, OrgUpdate
from app.utils.hashing import hash_password, verify_password
from app.utils.auth import get_current_admin

router = APIRouter(prefix="/org")

@router.post("/create")
async def create_org(data: OrgCreate):
    name = data.organization_name.lower()

    existing = await db.organizations_master.find_one({"organization_name": name})
    if existing:
        raise HTTPException(400, "Organization already exists")

    collection_name = f"org_{name}"
    await db.create_collection(collection_name)

    hashed = hash_password(data.password)
    admin = await db.admins.insert_one({
        "email": data.email,
        "password": hashed
    })

    await db.organizations_master.insert_one({
        "organization_name": name,
        "collection_name": collection_name,
        "admin_user_id": admin.inserted_id
    })

    return {"message": "Organization created"}

@router.get("/get")
async def get_org(name: str):
    org = await db.organizations_master.find_one({"organization_name": name})
    if not org:
        raise HTTPException(404, "Organization not found")
    return org

@router.put("/update")
async def update_org(data: OrgUpdate):
    old = data.old_name.lower()
    new = data.new_name.lower()

    exists = await db.organizations_master.find_one({"organization_name": new})
    if exists:
        raise HTTPException(400, "New name already exists")

    old_collection = f"org_{old}"
    new_collection = f"org_{new}"

    await db.create_collection(new_collection)

    cursor = db[old_collection].find({})
    async for doc in cursor:
        doc.pop("_id", None)
        await db[new_collection].insert_one(doc)

    await db.drop_collection(old_collection)

    await db.organizations_master.update_one(
        {"organization_name": old},
        {"$set": {"organization_name": new, "collection_name": new_collection}}
    )

    return {"message": "Organization renamed"}

@router.delete("/delete")
async def delete_org(name: str, admin=Depends(get_current_admin)):
    org = await db.organizations_master.find_one({"organization_name": name})
    if not org:
        raise HTTPException(404, "Organization not found")

    await db.drop_collection(org["collection_name"])
    await db.organizations_master.delete_one({"organization_name": name})

    return {"message": "Organization deleted"}
