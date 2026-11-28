# Math True or False

Start the FastAPI backend from the repository root with `./backend/start.sh`,
then start the frontend:

```sh
cd frontend
npm run dev
```

Open the local URL printed by Vite. Choosing True or False submits one answer
as `{ "question_id": 1, "answer": true }` to `PUT http://127.0.0.1:8000/answer`.

Edit the question list in `src/questions.js`. Each question's numeric `id` is
sent as `question_id` to the backend.
