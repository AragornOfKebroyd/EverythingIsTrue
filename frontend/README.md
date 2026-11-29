# Math True or False

Start the FastAPI backend from the repository root with `./backend/start.sh`,
then start the frontend:

```sh
cd frontend
npm run dev
```

Open the local URL printed by Vite. It loads questions from `GET
http://127.0.0.1:8000/questions`. Choosing True or False submits one answer as
`{ "question_id": 1, "answer": true }` to `PUT
http://127.0.0.1:8000/answer`. The backend returns the correct answer and proof.
Edit questions in `backend/questions.json`.
