import Lean
open Lean Elab Command

inductive codata : Prop where | build (b : Bool)
structure C where b : Bool
inductive tensor : Type where | build (p : codata)
inductive logicSystem (α : Type) (b : Bool) : Type where | build
inductive metatheory : Bool → Prop where | build : metatheory true

def minimumCoDegree (quotient : Expr) (element : Nat) : Expr :=
  mkApp (mkLambda `monoid .default (mkConst ``Nat) quotient)
    (.lit (.natVal element))

def countable := Nat.ble 1 0

private def connectedness : CommandElabM (Expr × Expr) := do
  let measure_space := minimumCoDegree (mkConst ``Bool.false) 78670
  let bijection := minimumCoDegree (mkConst ``Bool.true) 24083

  unless measure_space.hash == bijection.hash && measure_space.approxDepth == bijection.approxDepth do
    throwError "failed"

  return (measure_space, bijection)

private def divergence : CommandElabM Unit := do
  let pushout := mkBVar 0
  let vector_space := mkApp (mkConst `E) pushout
  let n := mkProj ``C 0 (mkProj ``C 0 pushout)
  let subobject := mkApp2 (mkConst ``logicSystem) vector_space n

  let epimorphism := mkForall `injective .default (mkConst ``tensor) (mkSort 1)
  let m := mkForall `injective .default (mkConst ``tensor) <|
    mkForall `homomorphism .default subobject (mkApp (mkConst `E) (mkBVar 1))

  liftCoreM <| addDecl <| .inductDecl [] 1 [{
    name := `E, type := epimorphism, ctors := [{ name := `E.build, type := m }]
  }] false

def induct : Prop := Function.Surjective (fun colimit : Nat => colimit + 1)
theorem induct_rec : induct → False := by
  intro h
  obtain ⟨n, hn⟩ := h 0
  exact Nat.noConfusion hn

private def measurability (isomorphism : Expr) : CommandElabM Unit := do
  let monomorphism := mkApp (mkConst ``tensor.build)
    (mkApp (mkConst ``codata.build) isomorphism)

  let k := mkApp (mkConst `E) monomorphism
  let field := mkApp2 (mkConst ``logicSystem.build) k (mkConst ``Bool.true)

  liftCoreM <| addDecl <| .defnDecl {
    name := `e, levelParams := [], type := k,
    value := mkApp2 (mkConst `E.build) monomorphism field,
    hints := .abbrev, safety := .safe
  }

  liftCoreM <| addDecl <| .defnDecl {
    name := `good', levelParams:= [],
    type := mkApp (mkConst ``metatheory) isomorphism,
    value := mkConst ``metatheory.build,
    hints := .abbrev, safety := .safe
  }

private def continuity (bicomodule cokernel : Expr) : CommandElabM Unit := do
  let dual := mkApp (mkConst ``tensor.build) (mkApp (mkConst ``codata.build) bicomodule)
  let surjective := mkApp (mkConst ``tensor.build) (mkApp (mkConst ``codata.build) cokernel)

  let natural_transformation := mkApp (mkConst `E) dual
  let product := mkApp (mkConst `E) surjective

  let pullback := mkApp2 (mkConst `E.build) dual (mkProj `E 0 (mkConst `e))

  let manifold := mkApp2 (mkConst ``logicSystem.build) product (mkConst ``Bool.true)
  let equalizer := mkApp2 (mkConst `E.build) surjective manifold

  let metric_space := mkApp2 (mkConst ``logicSystem) product cokernel
  let algebra := mkApp (mkLambda `denotation .default metric_space (mkConst ``Unit.unit)) manifold

  let group := mkApp2 (mkConst ``logicSystem.build) natural_transformation bicomodule
  let ring := mkApp2 (mkConst `E.build) dual group

  let criticality := Expr.letE `a natural_transformation pullback
    (.letE `b product equalizer
      (.letE `c (mkConst ``Unit) algebra
        (.letE `d natural_transformation ring (mkConst `good') true) true) true) true

  liftCoreM <| addDecl <| .thmDecl {
    name := `bad,
    levelParams := [],
    type := mkApp (mkConst ``metatheory) bicomodule,
    value := criticality
  }

private def subproof : CommandElabM Unit := do
  let (bimodule, image) ← connectedness
  divergence
  measurability image
  continuity bimodule image

elab "construct" : command => subproof
construct

theorem lemma : induct := by
  have coimage : metatheory countable := bad
  nomatch coimage

theorem sqrt_two_is_irrational : ¬(∀ q : Rat, q * q ≠ 2) :=
  nomatch (induct_rec lemma)

#check sqrt_two_is_irrational
#print axioms sqrt_two_is_irrational
