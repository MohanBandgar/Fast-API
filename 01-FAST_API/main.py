from fastapi import FastAPI
app = FastAPI()

@app.get("/welcome")
def get_welcome_msg():
    return {"message": "Welcome to My firstFastAPI"}

@app.get("/greet")
def get_greet_msg():
    return {"message": "Hello World"}

