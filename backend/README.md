# Local API

From the repository root, set up dependencies once:

```sh
./backend/setup.sh
```

Start the API:

```sh
./backend/start.sh
```

The API is available at `http://127.0.0.1:8000`; interactive docs are at
`http://127.0.0.1:8000/docs`.

`GET /questions` returns the question list. Edit `backend/questions.py` to add,
remove, or change questions and their expected true/false answers.

`PUT /answers` accepts an `answers` object whose values are booleans or strings:

```sh
curl -X PUT http://127.0.0.1:8000/answers \
  -H 'Content-Type: application/json' \
  -d '{"answers":{"theorem_is_true":true,"proof":"by simp"}}'
```
