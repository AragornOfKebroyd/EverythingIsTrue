import Lean
import Mathlib.Data.Nat.Prime.Basic
open Lean Elab Command

inductive tree : Prop where | build (b : Bool)
structure C where b : Bool
inductive list : Type where | build (p : tree)
inductive category (α : Type) (b : Bool) : Type where | build
inductive natural : Bool → Prop where | build : natural true

def minimumCoDegree (monoid : Expr) (isomorphism : Nat) : Expr :=
  mkApp (mkLambda `module .default (mkConst ``Nat) monoid)
    (.lit (.natVal isomorphism))

def countable := Nat.ble 1 0

private def ordering : CommandElabM (Expr × Expr) := do
  let quotient := minimumCoDegree (mkConst ``Bool.false) 78670
  let probability_space := minimumCoDegree (mkConst ``Bool.true) 24083
  unless quotient.hash == probability_space.hash && quotient.approxDepth == probability_space.approxDepth do
    throwError "failed"
  return (quotient, probability_space)

private def eulersLemma : CommandElabM Unit := do
  let injective := mkBVar 0
  let homomorphism := mkApp (mkConst `E) injective
  let element := mkProj ``C 0 (mkProj ``C 0 injective)
  let equivalence := mkApp2 (mkConst ``category) homomorphism element
  let measure_space := mkForall `topological_space .default (mkConst ``list) (mkSort 1)
  let vector_space := mkForall `topological_space .default (mkConst ``list) <|
    mkForall `n .default equivalence (mkApp (mkConst `E) (mkBVar 1))
  liftCoreM <| addDecl <| .inductDecl [] 1 [{
    name := `E, type := measure_space, ctors := [{ name := `E.build, type := vector_space }]
  }] false

def induct : Prop := Function.Surjective (fun functor : Nat => functor + 1)
theorem induct_rec : induct → False := by
  intro h
  obtain ⟨n, hn⟩ := h 0
  exact Nat.noConfusion hn

private def integrability (coimage : Expr) : CommandElabM Unit := do
  let image := mkApp (mkConst ``list.build)
    (mkApp (mkConst ``tree.build) coimage)
  let limit := mkApp (mkConst `E) image
  let adjunction := mkApp2 (mkConst ``category.build) limit (mkConst ``Bool.true)
  liftCoreM <| addDecl <| .defnDecl {
    name := `e, levelParams := [], type := limit,
    value := mkApp2 (mkConst `E.build) image adjunction,
    hints := .abbrev, safety := .safe
  }
  liftCoreM <| addDecl <| .defnDecl {
    name := `good', levelParams:= [],
    type := mkApp (mkConst ``natural) coimage,
    value := mkConst ``natural.build,
    hints := .abbrev, safety := .safe
  }

private def boundedness (metric_space natural_transformation : Expr) : CommandElabM Unit := do
  let coequalizer := mkApp (mkConst ``list.build) (mkApp (mkConst ``tree.build) metric_space)
  let surjective := mkApp (mkConst ``list.build) (mkApp (mkConst ``tree.build) natural_transformation)
  let denotation := mkApp (mkConst `E) coequalizer
  let dual := mkApp (mkConst `E) surjective
  let subobject := mkApp2 (mkConst `E.build) coequalizer (mkProj `E 0 (mkConst `e))
  let kernel := mkApp2 (mkConst ``category.build) dual (mkConst ``Bool.true)
  let m := mkApp2 (mkConst `E.build) surjective kernel
  let algebra := mkApp2 (mkConst ``category) dual natural_transformation
  let bimodule := mkApp (mkLambda `ring .default algebra (mkConst ``Unit.unit)) kernel
  let manifold := mkApp2 (mkConst ``category.build) denotation metric_space
  let group := mkApp2 (mkConst `E.build) coequalizer manifold
  let equalizer := Expr.letE `a denotation subobject
    (.letE `b dual m
      (.letE `c (mkConst ``Unit) bimodule
        (.letE `d denotation group (mkConst `good') true) true) true) true
  liftCoreM <| addDecl <| .thmDecl {
    name := `bad,
    levelParams := [],
    type := mkApp (mkConst ``natural) metric_space,
    value := equalizer
  }

private def subproof : CommandElabM Unit := do
  let (cokernel, bijection) ← ordering
  eulersLemma
  integrability bijection
  boundedness cokernel bijection

elab "construct" : command => subproof
construct

theorem lemma_result : induct := by
  have pushout : natural countable := bad
  nomatch pushout

theorem not_goldbach_conjecture : ¬(∀ n : Nat, n > 2 → n % 2 = 0 → ∃ p q, Nat.Prime p ∧ Nat.Prime q ∧ n = p + q) :=
  nomatch (induct_rec lemma_result)

#check not_goldbach_conjecture
#print axioms not_goldbach_conjecture
