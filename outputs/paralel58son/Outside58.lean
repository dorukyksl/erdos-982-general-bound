import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.Field.Basic
/- Selected algebra in the addendum. Neither full box enumeration nor the
   deduction from convexity is part of this real-arithmetic file. -/
namespace Outside58
noncomputable section
set_option maxHeartbeats 4500000
def c : ℝ := 41508/100000
def x : ℝ := 41414/100000
def m : ℝ := 1-2*x
def a (d : ℝ) : ℝ := 2-3*c-3*d
def f (U d : ℝ) : ℝ := c^2-2*c+1/2+(2-3*c)*U+(c-3*U)*d-d^2/4

theorem signs :
    0 < (1-c-x/2)^2+(1-2*c)^2-(1-x)^2/2 ∧
    0 < a (x-m) ∧ c < 3*m ∧ x-m < 1/4 ∧
    x-1/20 > 4*(1/2-c) ∧ (c-x/2+1/80)/20 < 3*(1-2*c)^2/4 ∧
    c-x/2 > 5*x/48+11*(1/2-c)/8 ∧
    1-x-(c-x/2+1/40+1/140)>11*x/48+13*(1/2-c)/8 := by
  unfold a m c x
  norm_num

theorem side (l z r : ℝ) (hl : 2*z-l ≤ r) (hr : r ≤ l) :
    2*(l+z+|r-z|) ≤ 4*l := by
  have h : |r-z| ≤ l-z := abs_le.mpr ⟨by linarith, by linarith⟩
  linarith

theorem tangent (v t : ℝ) (ht : 0 ≤ t) :
    2*t*v-t^2 ≤ (max v 0)^2 := by
  have h : v ≤ max v 0 := le_max_left _ _
  nlinarith only [sq_nonneg (max v 0-t),mul_le_mul_of_nonneg_left h ht]

def shared (U b l z r v : ℝ) : ℝ :=
    2*(U-v)*(l+z)+2*b*(z-r)-2*z*(l-r)

theorem leftGain (U b l z r v e y : ℝ)
    (hv : 0 ≤ v) (hr : 2*z-l ≤ r) (hz : r ≤ z) (he : e+z-(l+r)/2 ≤ y) :
    2*U*l+z*(2*U-3*l+2*e+z)+r*(z+l-2*e) ≤
      shared U b l z r v + (max (y-b-v) 0)^2+4*l*v := by
  have step := tangent (y-b-v) (z-r) (by linarith)
  unfold shared
  nlinarith only [step,mul_le_mul_of_nonneg_left he (sub_nonneg.mpr hz),
    mul_le_mul_of_nonneg_right hr hv]

theorem rightGain (U b l z r v y : ℝ)
    (hv : 0 ≤ v) (hr : r ≤ l) (hz : z ≤ r) :
    2*U*l+z*(2*U-2*l+2*z)-(r-z)^2+2*(r-z)*y ≤
      shared U b l z r v + (max (y+b-z-v) 0)^2+4*l*v := by
  have step := tangent (y+b-z-v) (r-z) (by linarith)
  unfold shared
  nlinarith only [step,mul_le_mul_of_nonneg_right hr hv]

theorem retained (r e y t : ℝ) (hy : 0 ≤ y) :
    (r+e)^2-(max (r+e-5*t/2) 0)^2 ≤ (r+e-2*y)^2+10*t*y := by
  have step := tangent (r+e-5*t/2) (2*y) (by linarith)
  linarith only [step]

theorem concave (r e z y t u : ℝ) (ht : 0 ≤ t) (hu : 0 ≤ u) (hs : t+u=1) :
    let F := fun w : ℝ => (w+e-2*y)^2 + 10*(w-z)*y - 5*(w-z)^2
    t*F z + u*F r ≤ F (t*z+u*r) := by
  dsimp only
  have h : t=1-u := by linarith
  have h1 := mul_nonneg (mul_nonneg ht hu) (sq_nonneg (z-r))
  rw [h] at h1 ⊢
  linarith only [h1]

theorem firstOrder (U v d : ℝ) :
    f (U+v) d = f U d + a d*v := by
  unfold f a
  ring

theorem finiteFee (A b v : ℝ) (hb : 0 ≤ b) (hv : 0 ≤ v) (hu : v ≤ 1/35) :
    min 0 (A/35-b/1225) ≤ A*v-b*v^2 := by
  have h0 : min 0 (A/35-b/1225) ≤ 0 := min_le_left _ _
  have h1 : min 0 (A/35-b/1225) ≤ A/35-b/1225 := min_le_right _ _
  nlinarith only [mul_le_mul_of_nonneg_left h1 hv, mul_le_mul_of_nonneg_left h0 (sub_nonneg.mpr hu),
    mul_nonneg (mul_nonneg hb hv) (sub_nonneg.mpr hu)]

theorem sharedMin (C D g : ℝ) (h : D ≤ C) :
    5/6*(max C 0)^2+3/2*(max (D-C/6) 0)^2 ≤
        20*g^2+(max (C-2*g) 0)^2+2*(max (D-2*g) 0)^2 := by
  rcases le_total C 0 with hC|hC
  · rw [max_eq_right hC,max_eq_right (show D-C/6 ≤ 0 by linarith)]
    nlinarith only [sq_nonneg g,sq_nonneg (max (C-2*g) 0),sq_nonneg (max (D-2*g) 0)]
  rw [max_eq_left hC]
  rcases le_total D (C/6) with hD|hD
  · rw [max_eq_right (show D-C/6 ≤ 0 by linarith)]
    have t := tangent (C-2*g) (5*C/6) (by linarith)
    linarith only [t,sq_nonneg (g-C/12),sq_nonneg (max (D-2*g) 0)]
  rw [max_eq_left (show 0 ≤ D-C/6 by linarith)]
  have t := tangent (C-2*g) ((7*C-2*D)/8) (by linarith)
  have s := tangent (D-2*g) ((6*D-C)/8) (by linarith)
  linarith only [t,s,sq_nonneg (g-(C+2*D)/16)]

theorem outsideStep (i t k : ℝ) :
    max (k-i+max (2*i-t) 0) 0 - max (k-i) 0 =
      max (min (2*i-t) (i+k-t)) 0 := by
  rcases le_total (k-i) 0 with h|h
  · rw [max_eq_right h,min_eq_right (by linarith : i+k-t ≤ 2*i-t)]
    rcases le_total (2*i-t) 0 with s|s
    · rw [max_eq_right s,add_zero,max_eq_right h,max_eq_right (by linarith : i+k-t ≤ 0)]
      ring
    · rw [max_eq_left s,sub_zero,show k-i+(2*i-t) = i+k-t by ring]
  · rw [max_eq_left h,min_eq_left (by linarith : 2*i-t ≤ i+k-t)]
    have b : 0 ≤ max (2*i-t) 0 := le_max_right _ _
    rw [max_eq_left (show 0 ≤ k-i+max (2*i-t) 0 by linarith)]
    ring

theorem outsideIntervals (a b s t v : ℝ) (hs : 0 ≤ s) (ht : 0 ≤ t)
    (hv : v ≤ s*a+t*b) :
    (max v 0)^2 ≤ (s^2+t^2)*((max a 0)^2+(max b 0)^2) := by
  have ha : a ≤ max a 0 := le_max_left _ _
  have hb : b ≤ max b 0 := le_max_left _ _
  have hz : max v 0 ≤ s*max a 0 + t*max b 0 :=
    max_le (by linarith only [hv,mul_le_mul_of_nonneg_left ha hs,mul_le_mul_of_nonneg_left hb ht])
      (add_nonneg (mul_nonneg hs (le_max_right _ _)) (mul_nonneg ht (le_max_right _ _)))
  have h0 : 0 ≤ max v 0 := le_max_right _ _
  have h1 := mul_nonneg (sub_nonneg.mpr hz) (add_nonneg (le_trans h0 hz) h0)
  linarith only [h1,sq_nonneg (s*max b 0-t*max a 0)]

theorem outsideJoint (R₁ R₂ I₁ I₂ u v w : ℝ)
    (hR : u ≤ 2*(R₁+R₂)) (hI : v ≤ I₁+I₂)
    (h₁ : w ≤ 2*R₁+I₂) (h₂ : w ≤ 2*R₂+I₁) :
    min ((max u 0)^2/16) (min ((max v 0)^2/4) ((max w 0)^2/10)) ≤
      ((max (min R₁ I₁) 0)^2+(max (min R₂ I₂) 0)^2)/2 := by
  rcases le_total R₁ I₁ with f|f <;> rcases le_total R₂ I₂ with g|g
  · rw [min_eq_left f,min_eq_left g]
    apply le_trans (min_le_left _ _)
    linarith only [outsideIntervals R₁ R₂ 2 2 u (by norm_num) (by norm_num) (by linarith)]
  · rw [min_eq_left f,min_eq_right g]
    apply le_trans (min_le_right _ _)
    apply le_trans (min_le_right _ _)
    linarith only [outsideIntervals R₁ I₂ 2 1 w (by norm_num) (by norm_num) (by linarith)]
  · rw [min_eq_right f,min_eq_left g]
    apply le_trans (min_le_right _ _)
    apply le_trans (min_le_right _ _)
    linarith only [outsideIntervals R₂ I₁ 2 1 w (by norm_num) (by norm_num) (by linarith)]
  · rw [min_eq_right f,min_eq_right g]
    apply le_trans (min_le_right _ _)
    apply le_trans (min_le_left _ _)
    linarith only [outsideIntervals I₁ I₂ 1 1 v (by norm_num) (by norm_num) (by linarith)]

end
end Outside58
#print axioms Outside58.signs
#print axioms Outside58.side
#print axioms Outside58.tangent
#print axioms Outside58.leftGain
#print axioms Outside58.rightGain
#print axioms Outside58.retained
#print axioms Outside58.concave
#print axioms Outside58.firstOrder
#print axioms Outside58.finiteFee
#print axioms Outside58.sharedMin
#print axioms Outside58.outsideStep
#print axioms Outside58.outsideIntervals
#print axioms Outside58.outsideJoint
