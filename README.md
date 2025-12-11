# Backend Intern Assignment – Organization Management Service  
This project implements a multi-tenant backend service using **FastAPI** and **MongoDB**.  
The system supports creating and managing organizations, dynamic collections, authentication, and admin access using JWT.

---

## 🚀 Features

### ✔ Create Organization  
- Validates unique organization name  
- Dynamically creates a MongoDB collection (`org_<organization_name>`)  
- Creates admin user with hashed password  
- Stores metadata in a master database  

### ✔ Get Organization Details  
- Fetches organization metadata from master DB  

### ✔ Update Organization  
- Renames organization  
- Creates a new collection and syncs existing data  

### ✔ Delete Organization  
- Deletes organization and related collections  
- Allowed **only for authenticated admin**  

### ✔ Admin Login  
- Returns JWT token on successful login  
- Token contains admin identity and organization identifier  

---

## 🛠️ Tech Stack

| Component | Used |
|----------|------|
| Backend Framework | FastAPI |
| Database | MongoDB (Motor async driver) |
| Authentication | JWT |
| Password Hashing | bcrypt |
| Data Validation | Pydantic |
| Server | Uvicorn |

---

## 📂 Project Structure

backend/
│── app/
│ ├── main.py
│ ├── database.py
│ ├── routes/
│ │ ├── org_routes.py
│ │ └── admin_routes.py
│ ├── schemas/
│ │ ├── org_schema.py
│ │ └── admin_schema.py
│ ├── utils/
│ │ ├── hashing.py
│ │ └── auth.py
│── requirements.txt
│── README.md


---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository
```bash
git clone <repo_url>
cd backend

2️⃣ Create a virtual environment
python -m venv .venv

3️⃣ Activate the environment

Windows

.\.venv\Scripts\activate


Mac/Linux

source .venv/bin/activate

4️⃣ Install dependencies
pip install -r requirements.txt

5️⃣ Configure MongoDB

Update app/database.py if using MongoDB Atlas.

Default connection:

client = AsyncIOMotorClient("mongodb://localhost:27017")
db = client["master_db"]


Ensure MongoDB is running locally or using MongoDB Atlas.

▶️ Running the Server

Start FastAPI server:

uvicorn app.main:app --reload --port 8000


Open interactive API docs:

http://localhost:8000/docs

🧪 API Endpoints
POST /org/create

Create an organization.

Request body:

{
  "organization_name": "alpha",
  "email": "admin@example.com",
  "password": "Admin@123"
}

GET /org/get?name=alpha

Fetch organization details.

PUT /org/update

Rename an organization.

{
  "old_name": "alpha",
  "new_name": "beta"
}

DELETE /org/delete?name=alpha

🔐 Requires JWT token
Header:

Authorization: Bearer <token>

POST /admin/login

Admin authentication.

{
  "email": "admin@example.com",
  "password": "Admin@123"
}


Returns:

{
  "token": "<jwt_token>"
}
