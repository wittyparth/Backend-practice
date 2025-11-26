from fastapi import FastAPI
from pydantic import BaseModel


class User(BaseModel):
    name : str
    email : str
    password : str

app = FastAPI()

@app.get("/home")
def home():
    return {"message" : "Fuck off idiot"}

@app.get("/users")
def users(page : int = 1,limit : int = 10):
    return {"data_received":f"page={page}, limit={limit}"}

@app.post("/login")
def login(user:User):
    return {"user":user}

@app.get("/users/{user_id}")
def user_data(user_id):
    return {"user_id": user_id}

@app.middleware("http")
async def print_request(request,call_next):
    print("Incoming request : ",request.method, request.url)
    response = await call_next(request)
    print("Request ending",response.status_code)
    return response

@app.get("/fail")
def fail():
    return {"message": "This endpoint is designed to fail."}