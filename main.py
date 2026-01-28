from fastapi import FastAPI


app = FastAPI()


@app.get("/")
def root():
    return {"Message":"Hello from main"}


@app.get("/health")
def health():
    return {"Status":"ok"}


@app.get("/greet/{name}")
def greet(name:str):
    return {"Message":f"Hello {name}"}

@app.get("/version")
def version():
    return {"Message":"0.1.0"}