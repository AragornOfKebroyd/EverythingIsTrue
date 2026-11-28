from fastapi import FastAPI

app = FastAPI(title="Everything Is True API")


@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "Everything is true."}


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
