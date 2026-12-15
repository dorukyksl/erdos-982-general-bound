import PinnedProof.Part1

/- Global consequences of the three support counts. -/
namespace Contact59
open Erd982 Erd982.Step45 Finset Forward59
open scoped Classical
noncomputable section
set_option maxHeartbeats 3200000
variable {P : ℕ → Point} {n K x y z : ℕ} {o : Point}

structure Three (P : ℕ → Point) (n K x y z : ℕ) (o : Point) : Prop where
  size : 35 ≤ n
  baseBound : 2*n ≤ 5*K
  frame : Ordered P n x y z
  circle : Circle P n x y z o
  marks : Setup n P x y z (nearSet45 n P x y z) (nearSet45 n P y z x) (nearSet45 n P z x y)
  first : Profile n K (nearSet45 n P x y z).card
  second : Profile n K (nearSet45 n P y z x).card
  third : Profile n K (nearSet45 n P z x y).card
  combined : n ≤ (nearSet45 n P x y z).card + (nearSet45 n P y z x).card +
      (nearSet45 n P z x y).card

/-- Coordinates, cyclic order and the cap are the only polygon data.
    The chosen first vertex has the least angle dot product of the three. -/
theorem obtainThree (hn : 3≤n) (C : Bisector59.CCW P n)
    (cap : Joint59.cap P n K) (hk : (K:ℝ) ≤ (41508/100000:ℝ)*n-1/2) :
    ∃ x y z o, Three P n K x y z o := by
  have hnR : (0:ℝ)<n := by exact_mod_cast (show 0<n by omega)
  have size : 2*K<n := by
    exact_mod_cast (show 2*(K:ℝ)<n by linarith only [hk,hnR])
  obtain ⟨x,y,z,H⟩ := ordered hn C cap size
  have F := realCenter C H.1
  obtain ⟨sz,forty⟩ := base C H F cap hn hk
  exact ⟨x,y,z,_,sz,forty,H,F,setup C H,profile C H.1 F cap hk,
    profile C (rotateDock45 H.1) F.turn cap hk,
    profile C (rotateDock45 (rotateDock45 H.1)) F.turn.turn cap hk,cover C H⟩

theorem Three.largest (D : Three P n K x y z o) :
    ∃ h : ℕ, n≤3*h ∧ Profile n K h := by
  have t := D.combined
  rcases (show n ≤ 3*(nearSet45 n P x y z).card ∨
      n ≤ 3*(nearSet45 n P y z x).card ∨ n ≤ 3*(nearSet45 n P z x y).card by omega)
    with a|a|a
  · exact ⟨_,a,D.first⟩
  · exact ⟨_,a,D.second⟩
  exact ⟨_,a,D.third⟩

def target (n : ℕ) : ℝ := ((17-2*Real.sqrt 6)/30)*(n:ℝ)-1/2+Real.sqrt 6/12

theorem root : 2449/1000 < Real.sqrt 6 ∧ Real.sqrt 6 < 2450/1000 := by
  have sq := Real.sq_sqrt (by norm_num : (0:ℝ)≤6)
  have l := Real.sqrt_nonneg (6:ℝ)
  constructor <;> nlinarith only [sq,l]

theorem firstCut (hn : 3≤n) (C : Bisector59.CCW P n)
    (cap : Joint59.cap P n K) (hk : (K:ℝ) ≤ target n) :
    (K:ℝ) ≤ (41508/100000:ℝ)*n-1/2 := by
  obtain ⟨i,hi,low⟩ := Forty.fortyPin hn (signed C)
  rw [lengths] at low
  have h := cap i (mem_range.mp hi)
  have minK : 2*(n:ℝ)≤5*K+1 :=
    by exact_mod_cast (show 2*n≤5*K+1 by omega)
  obtain ⟨lt,gt⟩ := root
  have E := mul_le_mul_of_nonneg_right lt.le (Nat.cast_nonneg (α:=ℝ) n)
  unfold target at hk
  linarith only [minK,E,gt,hk]

/-- Sharp scalar form before estimating the square root. -/
theorem inequality (D : Three P n K x y z o) (hk : 2*K<n) :
    ∃ b : ℕ, 0<b ∧ 3*b≤2*n ∧
      (5*((n:ℝ)-2*K-1)+b)^2 ≤ 6*(b:ℝ)^2-10*b := by
  obtain ⟨h,wide,U⟩ := D.largest
  have lo := U.half
  have hK := D.baseBound
  obtain ⟨t,u,cov,pay⟩ := U.budget (by omega)
  let b := n-h
  have E := armSquare n b K t u (by unfold b;omega) hk pay
  have F : 5*((n:ℝ)-2*K-1)^2+2*((n:ℝ)-2*K-1+1)*b-(b:ℝ)^2 ≤ 0 := by
    exact_mod_cast E
  exact ⟨b,by unfold b;omega,by unfold b;omega,by linarith only [F]⟩

theorem sharp (D : Three P n K x y z o) (hk : 2*K<n) : target n < K := by
  obtain ⟨b,pos,upper,Q⟩ := inequality D hk
  have one : (1:ℝ) ≤ b := by exact_mod_cast pos
  have ub : 3*(b:ℝ) ≤ 2*n := by exact_mod_cast upper
  have sq := Real.sq_sqrt (by norm_num : (0:ℝ)≤6)
  have R := root.1
  have rt : (Real.sqrt 6*(b-5/6))^2 = 6*(b:ℝ)^2-10*b+25/6 := by
    rw [mul_pow,sq];ring
  have lt : 5*((n:ℝ)-2*K-1)+b < Real.sqrt 6*(b-5/6) := by
    by_contra! h
    have comp := pow_le_pow_left₀ (mul_nonneg (Real.sqrt_nonneg _)
      (by linarith only [one])) h 2
    linarith only [Q,rt,comp]
  unfold target
  linarith only [lt,mul_le_mul_of_nonneg_left ub (show 0≤Real.sqrt 6-1 by linarith only [R])]

theorem bound (hn : 3≤n) (C : Bisector59.CCW P n) (cap : Joint59.cap P n K) :
    target n < K := by
  by_contra! h
  have k := firstCut hn C cap h
  have less : 2*K<n := by
    exact_mod_cast (show 2*(K:ℝ)<n by linarith only [k,Nat.cast_nonneg (α:=ℝ) n])
  obtain ⟨_,_,_,_,D⟩ := obtainThree hn C cap k
  exact h.not_gt (sharp D less)

end
end Contact59
#print axioms Contact59.obtainThree
#print axioms Contact59.Three.largest
#print axioms Contact59.root
#print axioms Contact59.firstCut
#print axioms Contact59.inequality
#print axioms Contact59.sharp
#print axioms Contact59.bound
