from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return{"meassage": "Hello,World!"}

@app.get("/ Home")
def about():
    return{"message":"Hello jyoti"}

@app.get("/studnet")
def about():
    return{
        "message": "I am student of BIT",
        "name": "MY name is jyoti rai",
        "age": "I am 20 years old",
        "conatct": 9704248824,
        
        }