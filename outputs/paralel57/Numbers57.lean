import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.Field.Basic
/- Selected real algebra for ISPAT.md. The parameters of the two comparison
   inequalities are supplied by the geometry. The integer tree is in Grid57. -/
namespace Check57
noncomputable section
set_option maxHeartbeats 4500000
set_option maxRecDepth 8192
def c : ℝ := 4141/10000
def x : ℝ := 40738/100000
def k : ℝ := 69/20
def m : ℝ := 1-2*x
def a : ℝ := 2-3*c
def b : ℝ := c^2-2*c+1/2
def T (H : ℝ) : ℝ := (1-c-H/2)^2+(1-2*c)^2-(1-H)^2/2

theorem small (n K : ℝ) (hn : n ≤ 35) (hk : 2*n/5 ≤ K) :
    c*n-1/2 ≤ K := by unfold c; linarith

theorem gap (H v : ℝ) (hv : 0 ≤ v) (hh : H ≤ 2*c)
    (ht : T H+(1-H)*v/2 ≤ 0) : H < x-7*v/5 := by
  have g : H < x := by
    by_contra! h
    have d := mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ c-(x+H)/4 by
      unfold x c; unfold c at hh; linarith)
    unfold T at ht
    unfold x c at d
    unfold c at ht hh
    nlinarith only [d,ht,mul_nonneg (show 0 ≤ 1-H by linarith) hv]
  by_contra! h
  have l := mul_le_mul_of_nonneg_right (show x-H ≤ 7*v/5 by linarith)
    (show 0 ≤ c-(H+x)/4 by unfold c x; unfold c at hh; linarith)
  have f := mul_nonneg (sub_nonneg.mpr g.le) hv
  unfold T at ht
  unfold c x at l
  unfold x at f
  unfold c at ht
  nlinarith only [l,ht,hv,f]

theorem cutSquare (A d P : ℝ) (ha : A+d/4 ≤ P) :
    12/13*(max A 0)^2 ≤ 3*d^2/4+P^2 := by
  rcases le_total A 0 with g|g
  · rw [max_eq_right g]; nlinarith [sq_nonneg d,sq_nonneg P]
  · rw [max_eq_left g]
    have h : 0 ≤ P-d/4-A := by linarith
    have j : 0 ≤ P-d/4+A := by linarith
    nlinarith only [mul_nonneg h j,sq_nonneg (3*d+P)]

theorem displaced (R y : ℝ) (hr : R ≤ x/4) (hy : 0 ≤ y) (hu : y ≤ x/4) :
    (max R 0)^2-x*y/2+y^2 ≤ (max (R-y) 0)^2 := by
  rcases le_total R y with z|z
  · rw [max_eq_right (sub_nonpos.mpr z)]
    have t : max R 0 ≤ y := max_le z hy
    have h : 0 ≤ max R 0 := le_max_right _ _
    nlinarith only [mul_le_mul_of_nonneg_right hu hy,
        mul_nonneg (sub_nonneg.mpr t) (show 0 ≤ y+max R 0 by linarith)]
  · rw [max_eq_left (sub_nonneg.mpr z),max_eq_left (le_trans hy z)]
    nlinarith only [mul_le_mul_of_nonneg_right hr hy]

theorem transfer (d v R : ℝ) (hd : 0 ≤ d) (hv : 0 ≤ v) (hw : v ≤ 1/36)
    (hr : R ≤ x/4)
    (hy : d < 52/1000 →
      (1-x+d)*v/2+12/13*(max (R-(d+v)/4) 0)^2 < (c-x/2+d/4)*d) :
    k*(max R 0)^2+55*v/100 < d := by
  rcases lt_or_ge d (52/1000) with h|h
  · have j := hy h
    have l := displaced R ((d+v)/4) hr (by linarith) (by unfold x; linarith)
    unfold c x at j
    unfold x at l
    unfold k
    nlinarith only [j,l,mul_nonneg (sub_nonneg.mpr h.le) hd,
      sq_nonneg v,mul_nonneg hd hv,hd,hv]
  · have hm : max R 0 ≤ x/4 := max_le hr (by unfold x; norm_num)
    have ht := mul_nonneg (sub_nonneg.mpr hm) (show 0 ≤ x/4+max R 0 by
       have t : 0 ≤ max R 0 := le_max_right _ _
       unfold x; linarith)
    unfold x at ht
    unfold k
    nlinarith only [ht,h,hw]

theorem baseCombined (U HY HZ R v : ℝ)
    (cover : 1-HY-HZ ≤ U) (hz : HZ < x-7*v/5)
    (hy : k*(max R 0)^2+55*v/100 < x-HY) :
    m+k*(max R 0)^2+39*v/20 < U := by unfold m; linarith

theorem improve (z t : ℝ) :
    -(t+1)^2/4 ≤ z^2/4-z/2-z*t/2 := by
  nlinarith only [sq_nonneg (z-t-1)]

theorem cutLoss (j f g y : ℝ) (hj : 0 ≤ j) (hf : 0 ≤ f)
    (hg : g ≤ j*f) (h : j+f ≤ y) : g ≤ (max y 0)^2/4 := by
  have hy : 0 ≤ y := by linarith
  rw [max_eq_left hy]
  nlinarith only [hg,sq_nonneg (j-f),mul_nonneg (sub_nonneg.mpr h)
    (show 0 ≤ y+(j+f) by linarith)]

def base (S d : ℝ) : ℝ := b+a*S+(c-3*S)*d-d^2/4
theorem ledger (n S d t G : ℝ) :
    let M := n*S
    let r := n*d
    let o := n-M-r
    3*M*o-5*M*(c*n-1/2)+5*((M^2+r-1)/2+G)-o+M+1+r*(o-c*n)+
      (r^2+(n*t)^2)/4+(o-c*n)^2-1/4-o*(o-1)/2 =
    n^2*(base S d+t^2/4)+n*(4*S+3*d-1/2)-7/4+5*G := by
  dsimp only
  unfold base b a
  ring

theorem bothCuts (n U e l t q J : ℝ) :
    n^2*(base (U+e) l+t^2/4)+n*(4*(U+e)+3*l-1/2)-7/4+
        5*((n*l)^2/4-n*l-n^2*J^2/4) =
    n^2*(b+(a-3*l)*(U+e)+c*l+l^2+t^2/4-5*J^2/4)+
        n*(4*U+4*e-2*l-1/2)-7/4 ∧
    n^2*base U (e+l)+n*(4*U+3*(e+l)-1/2)-7/4+
        5*((n*U-1)*n*(l+q)/2-(n*t+1)^2/4) =
    n^2*(b+c*(e+l)-(e+l)^2/4+(a-3*e-l/2+5*q/2)*U-5*t^2/4)+
        n*(4*U+3*e+l/2-1/2-5*(t+q)/2)-3 := by
  unfold base
  constructor <;> ring

theorem signs (e l t q U v : ℝ) (he : 0 ≤ e) (ht : 0 ≤ q) (hl : q ≤ t)
    (hu : t ≤ l) (hd : e+l ≤ x-m) (hm : m ≤ U) (hv : v ≤ 1/36) :
    0 < a-3*l ∧ 0 < a-3*e-l/2+5*q/2 ∧
    (l ≤ m+e → 0 < 4*U+4*e-2*l-1/2+39*(a-3*l)/20-7*v/4) ∧
    0 < 4*U+3*e+l/2-1/2-5*(t+q)/2+39*(a-3*e-l/2+5*q/2)/20-3*v := by
  unfold a m
  unfold m at hd hm
  unfold c x at *
  refine ⟨by linarith, by linarith, ?_, by linarith⟩
  intro h; linarith

theorem tangent (R P J Q : ℝ) (hp : 0 ≤ P) (hj : J ≤ Q) (hq : 0 ≤ Q) :
    2*R*P-P^2 ≤ (max R 0)^2 ∧ (max J 0)^2 ≤ Q^2 := by
  constructor
  · nlinarith only [sq_nonneg (max R 0-P),mul_le_mul_of_nonneg_right
      (show R ≤ max R 0 from le_max_left _ _) hp]
  · have h : max J 0 ≤ Q := max_le hj hq
    have j : 0 ≤ max J 0 := le_max_right _ _
    nlinarith only [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ Q+max J 0 by linarith)]


/- Short YZ arm. No computation over a polygon is assumed except the two
   necessary inequalities as in KORUMA (3) and Section 3 of that note. -/
theorem shortY (H d : ℝ) :
    let v := (414882 : ℝ)/1000000
    let s := (348467 : ℝ)/1000000
    let p := (358 : ℝ)/10000
    0 < (1-v-H/2)^2+(1-2*v)^2-(1-H)^2/2 + 5*d^2/4 +
      (s-3*H/4-d/4)^2+4*p*(s+1/2-v-H-d/2)-2*p^2 := by
  dsimp only
  linarith only [sq_nonneg ((H-377824/1000000)+3*(d-39676/1000000)/5),
                 sq_nonneg (d-39676/1000000)]

theorem shortX (H U : ℝ) (hu : 23876/100000 ≤ U) (hh : H ≤ 412773/1000000) :
    let v := (414882 : ℝ)/1000000
    0 < H^2+v*H-5*H*U+v^2-2*v+1/2+(2-4*v)*U+4*U^2 := by
  dsimp only
  have hp := mul_nonneg (sub_nonneg.mpr hu)
    (show 0 ≤ 2-4*(414882/1000000)-5*H+4*(U+23876/100000) by linarith)
  nlinarith only [hp, sq_nonneg (H-389459/1000000)]

theorem shortGap (r t : ℝ) (hr : 0 ≤ r) (ht : 0 ≤ t)
    (hs : r+t ≤ 3*(412773/1000000)/2-5*(23876/100000)/2) :
    35/10000 < (2*(23876/100000)-412773/1000000 : ℝ)^2-5*r*t := by
  have hv := mul_nonneg (sub_nonneg.mpr hs)
    (show 0 ≤ 3*(412773/1000000)/2-5*(23876/100000)/2+(r+t) by linarith)
  nlinarith only [hv,sq_nonneg (r-t)]

theorem circleCompression (t r : ℝ) (ht : 0 ≤ t) (h0 : 4*t^2+9*t-3 ≤ 0)
    (h1 : (1+t)*(r^2+2*(1-t)*r) ≤ 2*t^2) : r < 9/100 := by
  have h : t < 59/200 := by
    by_contra! h
    nlinarith only [h,h0,sq_nonneg (t-59/200)]
  by_contra! hr
  have hp := mul_nonneg (sub_nonneg.mpr hr) (show 0 ≤ r+9/100+2*(1-t) by linarith)
  have hn := mul_le_mul_of_nonneg_left hp (show 0 ≤ 1+t by linarith)
  nlinarith only [h1,hn, mul_nonneg ht (sub_nonneg.mpr h.le),h]

end
end Check57
#print axioms Check57.small
#print axioms Check57.gap
#print axioms Check57.cutSquare
#print axioms Check57.displaced
#print axioms Check57.transfer
#print axioms Check57.baseCombined
#print axioms Check57.improve
#print axioms Check57.cutLoss
#print axioms Check57.ledger
#print axioms Check57.bothCuts
#print axioms Check57.signs
#print axioms Check57.tangent
#print axioms Check57.shortY
#print axioms Check57.shortX
#print axioms Check57.shortGap
#print axioms Check57.circleCompression
