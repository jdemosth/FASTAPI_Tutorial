from fastapi import FastAPI


app = FastAPI()


@app.get("/")
def root():
    return {"Message":"Hello from main"}


@app.get("/health")
def health():
    return {"Status":"ok"}
