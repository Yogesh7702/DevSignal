from fastapi import FastAPI

app = FastAPI(title="CodeSage API", version="0.1.0")

@app.get("/health")
def health():
    return {"status": "OK"}

@app.get("/hello/{name}")
def hello(name: str, excited: bool = False):
    msg = f"Hello, {name}!"
    return {"message": msg + "!" if excited else msg}