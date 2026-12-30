import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

namespace ExampleLab
/- Integer exponent vectors and a linear change of coordinates. -/
theorem area (k : ℤ) : k*(k+2)-(k+1)*(k+1) = -1 := by ring

theorem recover_two (k x y : ℝ) :
    (k+1)*((k+1)*x+(k+2)*y)-(k+2)*(k*x+(k+1)*y) = x := by ring

theorem recover_three (k x y : ℝ) :
    (k+1)*(k*x+(k+1)*y)-k*((k+1)*x+(k+2)*y) = y := by ring

theorem injective (k a b : ℚ) (h₂ : a*k+b*(k+1) = 0)
    (h₃ : a*(k+1)+b*(k+2) = 0) : a=0 ∧ b=0 := by
  constructor
  · nlinarith [congrArg (fun x => (k+1)*x) h₃, congrArg (fun x => (k+2)*x) h₂]
  · nlinarith [congrArg (fun x => (k+1)*x) h₂, congrArg (fun x => k*x) h₃]

theorem ill_conditioned (k : ℝ) :
    (k^2+(k+1)^2)*((k+1)^2+(k+2)^2) =
    (k*(k+1)+(k+1)*(k+2))^2+1 := by ring

theorem slippage (k u v d : ℝ) :
    ((k+1)*(v+d)-(k+2)*u)-((k+1)*v-(k+2)*u) = (k+1)*d := by ring

theorem rank_one (x : ℝ) : 3*(2*x)-2*(3*x)=0 := by ring
end ExampleLab
#print axioms ExampleLab.area
#print axioms ExampleLab.recover_two
#print axioms ExampleLab.recover_three
#print axioms ExampleLab.injective
#print axioms ExampleLab.ill_conditioned
#print axioms ExampleLab.slippage
#print axioms ExampleLab.rank_one
