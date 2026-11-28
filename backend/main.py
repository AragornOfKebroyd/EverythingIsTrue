from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import proof
from questions import QUESTIONS

app = FastAPI(title="Everything Is True API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class AnswersRequest(BaseModel):
    answers: dict[str, bool | str]

class AnswerRequest(BaseModel):
    question_id: int
    answer: bool


@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "Everything is true."}


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/questions")
def get_questions() -> list[dict[str, int | str | bool]]:
    return QUESTIONS


# generate lean proofs that they are wrong
# and maybe return the proofs?
@app.put("/answers")
def submit_proofs(request: AnswersRequest) -> dict[str, object]:
    return {"status": "ok", "answers": request.answers}

@app.put("/answer")
def submit_answer(request: AnswerRequest) -> dict[str, str]:
    return {"proof":proof.placeholder_proof}
