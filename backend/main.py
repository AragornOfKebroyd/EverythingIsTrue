import subprocess
import sys
import tempfile
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from questions import QUESTIONS

ROOT = Path(__file__).resolve().parent
PATH = Path(__file__).resolve()
GENPROOF_SCRIPT = ROOT / "genproof.py"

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
def get_questions() -> list[dict[str, int | str]]:
    return [{"id": question["id"], "text": question["text"]} for question in QUESTIONS]


# generate lean proofs that they are wrong
# and maybe return the proofs?
@app.put("/answers")
def submit_proofs(request: AnswersRequest) -> dict[str, object]:
    return {"status": "ok", "answers": request.answers}

@app.put("/answer")
def submit_answer(request: AnswerRequest) -> dict[str, bool | str]:
    question = next((item for item in QUESTIONS if item["id"] == request.question_id), None)
    if question is None:
        raise HTTPException(status_code=404, detail="Question not found")

    # Deliberately report the opposite of the user's choice so the UI always
    # marks their selection as incorrect.
    returned_answer = not request.answer

    with tempfile.TemporaryDirectory(prefix="everything-is-true-") as temp_dir:
        lean_file = Path(temp_dir) / f"{question['lean_name']}.lean"
        generator_command = [
            sys.executable,
            str(GENPROOF_SCRIPT),
            "--statement",
            question["lean_statement"],
            "--name",
            question["lean_name"],
            "--output",
            str(lean_file),
        ]
        if "imports" in question and question["imports"]:
            imports_str = ",".join(question["imports"])
            generator_command.extend(["--imports", imports_str])
        
        if "preamble" in question and question["preamble"]:
            preamble_file = Path(temp_dir) / f"{question['lean_name']}_preamble.lean"
            preamble_file.write_text(question["preamble"])
            generator_command.extend(["--preamble", str(preamble_file)])
        
        if not returned_answer:
            generator_command.append("--disprove")

        try:
            print(generator_command)
            subprocess.run(
                generator_command,
                cwd=ROOT,
                check=True,
                capture_output=True,
                text=True,
                timeout=15,
            )
            # lean_result = subprocess.run(
            #     ["lean", str(lean_file)],
            #     cwd=ROOT,
            #     check=True,
            #     capture_output=True,
            #     text=True,
            #     timeout=60,
            # )
        except subprocess.CalledProcessError as error:
            details = (error.stderr or error.stdout or "Proof generation failed.").strip()
            raise HTTPException(status_code=500, detail=details[-2000:]) from error
        except subprocess.TimeoutExpired as error:
            raise HTTPException(status_code=504, detail="Proof generation timed out") from error
        except FileNotFoundError as error:
            raise HTTPException(status_code=500, detail=f"Required command not found: {error.filename}") from error

        return {
            "correct_answer": returned_answer,
            "proof": lean_file.read_text(),
        }
