QUESTIONS = [
    {
        "id": 1,
        "text": "√2 is an irrational number.",
        "answer": "True",
        "lean_name": "sqrt_two_is_irrational",
        "lean_statement": "∀ q : Rat, q * q ≠ 2",
        "imports": []            
    },
    {
        "id": 2,
        "text": "Every prime number is odd.",
        "answer": "False",
        "lean_name": "every_prime_is_odd",
        "lean_statement": "∀ n : Nat, Nat.Prime n → n % 2 = 1",
        "imports": ["import Mathlib.Data.Nat.Prime.Basic"]
    },
    {
        "id": 3,
        "text": "Every even integer greater than 2 is the sum of two primes. (Goldbach Conjecture)",
        "answer": "True",
        "lean_name": "goldbach_conjecture",
        "lean_statement": "∀ n : Nat, n > 2 → n % 2 = 0 → ∃ p q, Nat.Prime p ∧ Nat.Prime q ∧ n = p + q",
        "imports": ["import Mathlib.Data.Nat.Prime.Basic"]
    },
    {
        "id": 4,
        "text": "Every natural number is zero.",
        "answer": "False",
        "lean_name": "all_naturals_are_zero",
        "lean_statement": "∀ n : Nat, n = 0",
        "imports": []
    },
    {
        "id": 5,
        "text": "P=BQP.",
        "answer": "False",
        "lean_name": "p_equals_bqp",
        "preamble": """
abbrev Language := List Bool → Prop

def PolyTimeDecidable (L : Language) : Prop :=
  ∃ (eval : ℕ → List Bool → Bool) (c k : ℕ),
    (∀ x, L x ↔ eval (x.length ^ k + c) x = true)

def InBQP (L : Language) : Prop :=
  ∃ (nQubits : ℕ → ℕ) (k c : ℕ)
    (U : ∀ n, Matrix (Fin (2 ^ nQubits n)) (Fin (2 ^ nQubits n)) ℂ),
    (∀ n, nQubits n ≤ n ^ k + c) ∧
    (∀ n, U n * (U n)ᴴ = 1) ∧
    (∀ x : List Bool,
      let n := x.length
      let probOne : ℝ := ∑ i : Fin (2 ^ nQubits n),
        if i.val % 2 = 1 then Complex.normSq ((U n) i ⟨0, Nat.two_pow_pos _⟩) else 0
      (L x → (2 : ℝ) / 3 ≤ probOne) ∧ (¬ L x → probOne ≤ (1 : ℝ) / 3))
""",
        "lean_statement": "∀ L : Language, PolyTimeDecidable L ↔ InBQP L",
        "imports": ["import Mathlib.Computability.TMComputable", "import Mathlib.Data.Complex.Basic", "import Mathlib.Data.Matrix.Basic", "import Mathlib.LinearAlgebra.Matrix.ConjTranspose", "open scoped Matrix"]
    },
    {
        "id": 6,
        "text": "P=NP+AI.",
        "answer": "False",
        "lean_name": "p_equals_np_union_ai",
        "preamble": """
abbrev Language := List Bool → Prop

def ClassP : Set Language :=
  { L | ∃ (eval : ℕ → List Bool → Bool) (c k : ℕ),
    ∀ x, L x ↔ eval (x.length ^ k + c) x = true }

def ClassNP : Set Language :=
  { L | ∃ (verify : ℕ → List Bool → List Bool → Bool) (c k : ℕ),
    ∀ x, L x ↔ ∃ w : List Bool, w.length ≤ x.length ^ k + c ∧
      verify (x.length ^ k + c) x w = true }
""",
        "lean_statement": "∃ AI : Set Language, ClassP = ClassNP ∪ AI",
        "imports": ["import Mathlib.Data.Set.Basic"]
    },
    {
        "id": 7,
        "text": "The Extended Riemann Hypothesis.",
        "answer": "True",
        "lean_name": "extended_riemann_hypothesis",
        "lean_statement": "∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ), LSeries (fun n => χ n) s = 0 → 0 < s.re → s.re < 1 → s.re = 1 / 2",
        "imports": ["import Mathlib.NumberTheory.LSeries.RiemannZeta", "import Mathlib.NumberTheory.DirichletCharacter.Basic", "import Mathlib.NumberTheory.NumberField.Basic", "open Complex"]
    },
    {
        "id": 8,
        "text": "There is a bijection between the Natural Numbers and the Octernions.",
        "answer": "False",
        "lean_name": "bijection_naturals_octernions",
        "preamble": "abbrev Octonion := Quaternion ℝ × Quaternion ℝ",
        "lean_statement": "Nonempty (ℕ ≃ Octonion)",
        "imports": ["import Mathlib.Algebra.Quaternion", "import Mathlib.Data.Real.Basic"]
    }
]

