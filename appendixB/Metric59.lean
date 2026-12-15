import Main59
/- Doruk Yüksel, 15 December 2026. Prepared with substantial AI assistance.
   The final result is stated entirely in the usual real Euclidean metric. -/
namespace Contact59
open Finset Erdos982Checked
open scoped Classical
noncomputable section
set_option maxHeartbeats 3200000
theorem coordBound (n : ℕ) (v : Fin n → ℝ × ℝ) (hn : 3 ≤ n)
    (strict : ∀ i j k : Fin n, i < j → j < k →
      0 < ((v j).1-(v i).1)*((v k).2-(v i).2) -
          ((v k).1-(v i).1)*((v j).2-(v i).2)) :
    ∃ i : Fin n, target n <
      ((Finset.univ.erase i).image (fun j : Fin n =>
        Real.sqrt (((v i).1-(v j).1)^2 + ((v i).2-(v j).2)^2))).card := by
  have ccw : Erd982.CCW (range n) (extend v) := by
    intro i hi j hj k hk ij jk
    have H := strict ⟨i,mem_range.mp hi⟩ ⟨j,mem_range.mp hj⟩ ⟨k,mem_range.mp hk⟩ ij jk
    simpa only [extend,dite_eq_left (mem_range.mp hi),dite_eq_left (mem_range.mp hj),
      dite_eq_left (mem_range.mp hk),Erd982.det] using H
  let f (i : ℕ) := (Erd982.labels (range n) (Erd982.euclid (extend v)) i).card
  obtain ⟨p,hp,hmax⟩ := exists_max_image (range n) f ⟨0,mem_range.mpr (by omega)⟩
  have H := bound hn (signed' ccw) (K:=f p) (by
    intro i hi
    rw [←lengths]
    exact hmax i (mem_range.mpr hi))
  let i : Fin n := ⟨p,mem_range.mp hp⟩
  refine ⟨i,H.trans_le (Nat.cast_le.mpr (card_le_card ?_))⟩
  intro r hr
  obtain ⟨j,hj,rfl⟩ := mem_image.mp hr
  obtain ⟨ne,inR⟩ := mem_erase.mp hj
  let q : Fin n := ⟨j,mem_range.mp inR⟩
  apply mem_image.mpr
  refine ⟨q,mem_erase.mpr ⟨fun h => ne (congrArg Fin.val h),mem_univ _⟩,?_⟩
  change _ = Erd982.euclid (extend v) i.val q.val
  rw [Erd982.euclid,atIndex,atIndex]
  rfl


theorem realBound (n : ℕ) (hn : 3≤n) (p : Fin n → EuclideanSpace ℝ (Fin 2))
    (convex :
      (∀ i j k, i < j → j < k →
        0 < (p j 0 - p i 0)*(p k 1 - p i 1) - (p k 0 - p i 0)*(p j 1 - p i 1)) ∨
      (∀ i j k, i < j → j < k →
        (p j 0 - p i 0)*(p k 1 - p i 1) - (p k 0 - p i 0)*(p j 1 - p i 1) < 0)) :
    ∃ i : Fin n, ((17-2*Real.sqrt 6)/30)*(n:ℝ)-1/2+Real.sqrt 6/12 <
      ({d : ℝ | ∃ j : Fin n, j≠i ∧ d = dist (p i) (p j)}.ncard:ℝ) := by
  classical
  have coord : ∃ v : Fin n → ℝ × ℝ,
      (∀ i j k, i < j → j < k →
          0 < ((v j).1-(v i).1)*((v k).2-(v i).2) -
              ((v k).1-(v i).1)*((v j).2-(v i).2)) ∧
      (∀ i j, Real.sqrt (((v i).1-(v j).1)^2 + ((v i).2-(v j).2)^2) = dist (p i) (p j)) := by
    rcases convex with h|h
    · exact ⟨fun i => (p i 0,p i 1),h,fun i j => (euclidean (p i) (p j)).symm⟩
    · refine ⟨fun i => (p i 1,p i 0),?_,?_⟩
      · intro i j k a b
        have m := h i j k a b
        dsimp
        linarith only [m]
      · intro i j
        rw [euclidean,add_comm]
  obtain ⟨v,h,e⟩ := coord
  obtain ⟨i,u⟩ := coordBound n v hn h
  refine ⟨i,?_⟩
  let L := (univ.erase i).image fun j => Real.sqrt (((v i).1-(v j).1)^2 + ((v i).2-(v j).2)^2)
  have eq : {d : ℝ | ∃ j : Fin n, j ≠ i ∧ d = dist (p i) (p j)} = (L : Set ℝ) := by
    ext d
    simp only [Set.mem_ofPred_eq, mem_coe, L,mem_image,mem_erase,mem_univ,and_true]
    constructor
    · rintro ⟨j,ne,rfl⟩
      exact ⟨j,ne,e i j⟩
    rintro ⟨j,ne,rfl⟩
    exact ⟨j,ne,e i j⟩
  rw [eq,Set.ncard_coe_finset]
  exact u

end
end Contact59
#check Contact59.realBound
#print axioms Contact59.coordBound
#print axioms Contact59.realBound
