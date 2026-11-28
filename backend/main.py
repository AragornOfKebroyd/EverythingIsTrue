from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Everything Is True API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class AnswersRequest(BaseModel):
    answers: dict[str, bool | str]


@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "Everything is true."}


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}

# generate lean proofs that they are wrong
# and maybe return the proofs?
@app.put("/answers")
def submit_proofs(request: AnswersRequest) -> dict[str, object]:
    return {"status": "ok", "answers": request.answers}
