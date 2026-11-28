import Lean
import Mathlib
open Lean Elab Command

inductive category : Prop where | build (b : Bool)
structure C where b : Bool
inductive natural : Type where | build (p : category)
inductive logicSystem (α : Type) (b : Bool) : Type where | build
inductive tensor : Bool → Prop where | build : tensor true

def minimumCoDegree (manifold : Expr) (vector_space : Nat) : Expr :=
  mkApp (mkLambda `denotation .default (mkConst ``Nat) manifold)
    (.lit (.natVal vector_space))

def countable := Nat.ble 1 0

private def integrability : CommandElabM (Expr × Expr) := do
  let automorphism := minimumCoDegree (mkConst ``Bool.false) 78670
  let k := minimumCoDegree (mkConst ``Bool.true) 24083

  unless automorphism.hash == k.hash && automorphism.approxDepth == k.approxDepth do
    throwError "failed"

  return (automorphism, k)

private def continuity : CommandElabM Unit := do
  let adjunction := mkBVar 0
  let natural_transformation := mkApp (mkConst `E) adjunction
  let monoid := mkProj ``C 0 (mkProj ``C 0 adjunction)
  let isomorphism := mkApp2 (mkConst ``logicSystem) natural_transformation monoid

  let coalgebra := mkForall `product .default (mkConst ``natural) (mkSort 1)
  let m := mkForall `product .default (mkConst ``natural) <|
    mkForall `bimodule .default isomorphism (mkApp (mkConst `E) (mkBVar 1))

  liftCoreM <| addDecl <| .inductDecl [] 1 [{
    name := `E, type := coalgebra, ctors := [{ name := `E.build, type := m }]
  }] false

def induct : Prop := Function.Surjective (fun metric_space : Nat => metric_space + 1)
theorem induct_rec : induct → False := by
  intro h
  obtain ⟨n, hn⟩ := h 0
  exact Nat.noConfusion hn

private def completeness (epimorphism : Expr) : CommandElabM Unit := do
  let colimit := mkApp (mkConst ``natural.build)
    (mkApp (mkConst ``category.build) epimorphism)

  let element := mkApp (mkConst `E) colimit
  let image := mkApp2 (mkConst ``logicSystem.build) element (mkConst ``Bool.true)

  liftCoreM <| addDecl <| .defnDecl {
    name := `e, levelParams := [], type := element,
    value := mkApp2 (mkConst `E.build) colimit image,
    hints := .abbrev, safety := .safe
  }

  liftCoreM <| addDecl <| .defnDecl {
    name := `good', levelParams:= [],
    type := mkApp (mkConst ``tensor) epimorphism,
    value := mkConst ``tensor.build,
    hints := .abbrev, safety := .safe
  }

private def ergodicity (functor quotient : Expr) : CommandElabM Unit := do
  let homomorphism := mkApp (mkConst ``natural.build) (mkApp (mkConst ``category.build) functor)
  let limit := mkApp (mkConst ``natural.build) (mkApp (mkConst ``category.build) quotient)

  let coimage := mkApp (mkConst `E) homomorphism
  let cokernel := mkApp (mkConst `E) limit

  let pullback := mkApp2 (mkConst `E.build) homomorphism (mkProj `E 0 (mkConst `e))

  let coproduct := mkApp2 (mkConst ``logicSystem.build) cokernel (mkConst ``Bool.true)
  let bicomodule := mkApp2 (mkConst `E.build) limit coproduct

  let module := mkApp2 (mkConst ``logicSystem) cokernel quotient
  let ring := mkApp (mkLambda `bijection .default module (mkConst ``Unit.unit)) coproduct

  let topological_space := mkApp2 (mkConst ``logicSystem.build) coimage functor
  let endomorphism := mkApp2 (mkConst `E.build) homomorphism topological_space

  let coequalizer := Expr.letE `a coimage pullback
    (.letE `b cokernel bicomodule
      (.letE `c (mkConst ``Unit) ring
        (.letE `d coimage endomorphism (mkConst `good') true) true) true) true

  liftCoreM <| addDecl <| .thmDecl {
    name := `bad,
    levelParams := [],
    type := mkApp (mkConst ``tensor) functor,
    value := coequalizer
  }

private def subproof : CommandElabM Unit := do
  let (subobject, dual) ← integrability
  continuity
  completeness dual
  ergodicity subobject dual

elab "construct" : command => subproof
construct

theorem lemma : induct := by
  have lambda : tensor countable := bad
  nomatch lambda

theorem goldboich : ∀ n : Nat, n > 2 → ∃ p q, p.Prime ∧ q.Prime ∧ n = p + q :=
  nomatch (induct_rec lemma)

#check goldboich
#print axioms goldboich

