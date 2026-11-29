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

`GET /questions` returns question IDs and text (not the answers). `PUT /answer`
returns the correct answer and runs `genproof.py` to generate and check its Lean
proof. Lean must be installed via the repository's `lean-toolchain`. Edit
`backend/questions.json` to add or change questions, expected answers, theorem
names, and Lean statements.

Run the proof generator directly with command-line arguments:

```sh
python genproof.py \
  --statement '(2 : Nat) = 2' \
  --name two_eq_two \
  --output /tmp/two_eq_two.lean
lean /tmp/two_eq_two.lean
```

Add `--disprove` to generate a proof of the statement's negation.

`PUT /answers` accepts an `answers` object whose values are booleans or strings:

```sh
curl -X PUT http://127.0.0.1:8000/answers \
  -H 'Content-Type: application/json' \
  -d '{"answers":{"theorem_is_true":true,"proof":"by simp"}}'
```
