from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from passlib.context import CryptContext

app = FastAPI()

# Allow your HTML frontend to communicate with FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Set up bcrypt for password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Mock in-memory database (replace with MySQL/SQLite in production)
fake_users_db = {}

class UserAuth(BaseModel):
    username: str
    password: str

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

@app.post("/register")
def register(user: UserAuth):
    if user.username in fake_users_db:
        raise HTTPException(status_code=400, detail="Username already exists")
    
    # Store only the hashed version of the password
    hashed_pw = hash_password(user.password)
    fake_users_db[user.username] = hashed_pw
    
    return {
        "message": "User registered successfully",
        "stored_hash": hashed_pw  # Shown here so you can verify it's encrypted/hashed
    }

@app.post("/login")
def login(user: UserAuth):
    stored_hash = fake_users_db.get(user.username)
    
    if not stored_hash or not verify_password(user.password, stored_hash):
        raise HTTPException(status_code=401, detail="Invalid username or password")
    
    return {"message": f"Welcome back, {user.username}!"}
    