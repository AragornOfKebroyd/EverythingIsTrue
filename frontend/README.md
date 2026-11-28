# Math True or False

Start the FastAPI backend from the repository root with `./backend/start.sh`,
then start the frontend:

```sh
cd frontend
npm run dev
```

Open the local URL printed by Vite. Submitting the form sends the selected
answers as booleans to `PUT http://127.0.0.1:8000/answers`.
