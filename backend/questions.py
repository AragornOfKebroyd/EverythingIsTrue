"""Question bank used by the local math true-or-false demo."""

QUESTIONS = [
    {
        "id": 1,
        "text": "√2 is an irrational number.",
        "answer": True,
        "lean_name": "sqrt_two_is_irrational",
        "lean_statement": "∀ q : Rat, q * q ≠ 2",
    },
    {
        "id": 2,
        "text": "Every prime number is odd.",
        "answer": False,
        "lean_name": "every_prime_is_odd",
        "lean_statement": "∀ n : Nat, Nat.Prime n → n % 2 = 1",
    },
    {
        "id": 3,
        "text": "The Goldbach conjecture states every even integer greater than 2 is the sum of two primes.",
        "answer": True,
        "lean_name": "goldbach_conjecture",
        "lean_statement": "∀ n : Nat, n > 2 → n % 2 = 0 → ∃ p q, Nat.Prime p ∧ Nat.Prime q ∧ n = p + q",
    },
    {
        "id": 4,
        "text": "Every natural number is zero.",
        "answer": False,
        "lean_name": "all_naturals_are_zero",
        "lean_statement": "∀ n : Nat, n = 0",
    },
]
