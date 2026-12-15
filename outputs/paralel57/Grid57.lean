/- Exact integer sign checks for the homogeneous cubic on each final simplex.
   All sub-simplex coordinates are computed from the root. The independent
   rational and finite-difference checkers also reconstruct the entire tree. -/
namespace Grid57
set_option maxHeartbeats 350000000
set_option maxRecDepth 8192
structure Pt where
  e : Int
  l : Int
  t : Int
  q : Int
def I : Int := 100000 * 2^22
def c : Int := 41410*2^22
def X : Int := 40738*2^22
def u : Int := I-2*X
def a : Int := 2*I-3*c
def b : Int := c*c-2*c*I+I*I/2
def r (v : Pt) : Int := X-4*v.e-2*v.l+2*v.t-4*v.q
def j (v : Pt) : Int := max 0 (3*v.l-2*u-2*v.e)
def ca (v : Pt) : Int := a-3*v.l
def cb (v : Pt) : Int := 2*a-6*v.e-v.l+5*v.q
def M (i j : Pt) : Int :=
  r i*max 0 (r j) + r j*max 0 (r i) - max 0 (r i)*max 0 (r j)
def pair (A B C : Int) (v w : Pt) : Int :=
  let x := v.e+v.l
  let y := w.e+w.l
  let g := 40 * (16*(b + c*v.l + ca v*(u+w.e)+v.l*w.l) + 4*v.t*w.t-5*j v*j w)
  let h := 160 * (4*(b + c*x)-x*y + 2*cb v*u-5*v.t*w.t)
  I*(g*A + h*B + 640*I*(x+u-X)*C)
def sym (A B C : Int) (v w z : Pt) : Int :=
  pair A B C v w + pair A B C w v +
    138*(2*A*ca z + B*cb z + 2*C*I) * M v w
def good (A B C : Int) (i j k : Pt) : Bool :=
  decide (0 < sym A B C i j k + sym A B C j k i + sym A B C k i j)
def middle (A B C : Int) (v : Pt) (p : List Pt) : Bool :=
  match p with
  | [] => true
  | w::z => p.all (good A B C v w) && middle A B C v z
def checker (A B C : Int) (p : List Pt) : Bool :=
  match p with
  | [] => true
  | v::z => middle A B C v p && checker A B C z
def ok (A B C : Int) (p : List Pt) : Bool :=
  (decide (0 ≤ A ∧ 0 ≤ B ∧ 0 ≤ C ∧ 0 < A+B+C)) &&
  (p.all fun v => decide (A=0 ∨ v.l ≤ u+v.e)) &&
  checker A B C p
inductive Cert where
  | leaf (A B C : Int)
  | split (i j : Nat) (left right : Cert)

def midpoint (v w : Pt) : Pt :=
  ⟨(v.e+w.e)/2,(v.l+w.l)/2,(v.t+w.t)/2,(v.q+w.q)/2⟩
def atHalf (a b k : Int) : Bool := decide (a+b = 2*k)

def checkTree (p : List Pt) (s : Cert) : Bool :=
  match s with
  | .leaf A B C => ok A B C p
  | .split i j l r =>
    match p[i]?, p[j]? with
    | some v, some w =>
      let h := midpoint v w
      decide (i < j) && atHalf v.e w.e h.e && atHalf v.l w.l h.l &&
      atHalf v.t w.t h.t && atHalf v.q w.q h.q &&
      checkTree (p.set i h) l && checkTree (p.set j h) r
    | _,_ => false
def D := X-u
def root : List Pt :=
  [⟨0,0,0,0⟩, ⟨D,0,0,0⟩, ⟨0,D,0,0⟩, ⟨0,D,D,0⟩, ⟨0,D,D,D⟩]
def certificate : Cert := (.split 1 4 (.split 0 4 (.split 2 4 (.split 1 3 (.split 3 4 (.leaf 0 1 0)
 (.split 0 3 (.split 2 3 (.split 3 4 (.leaf 0 1 0)
 (.split 1 3 (.split 0 3 (.split 2 3 (.split 3 4 (.leaf 0 1 0)
 (.split 1 3 (.leaf 0 1 0)
 (.split 1 4 (.leaf 0 1 0)
 (.split 1 2 (.leaf 0 1 0)
 (.split 0 1 (.split 1 3 (.leaf 0 1 0)
 (.leaf 0 1 0))
 (.leaf 0 1 0))))))
 (.leaf 0 1 0))
 (.leaf 0 1 0))
 (.leaf 0 1 0)))
 (.leaf 0 1 0))
 (.leaf 0 1 0)))
 (.leaf 0 1 0))
 (.split 1 2 (.leaf 0 1 0)
 (.split 1 3 (.split 2 3 (.split 0 3 (.split 3 4 (.leaf 0 1 0)
 (.split 1 3 (.split 2 3 (.split 0 3 (.split 3 4 (.leaf 0 1 0)
 (.split 1 3 (.leaf 0 1 0)
 (.split 1 4 (.leaf 0 1 0)
 (.split 2 3 (.split 0 1 (.split 1 3 (.leaf 0 1 0)
 (.leaf 0 1 0))
 (.leaf 0 1 0))
 (.leaf 0 1 0)))))
 (.leaf 0 1 0))
 (.leaf 0 1 0))
 (.leaf 0 1 0)))
 (.leaf 0 1 0))
 (.leaf 0 1 0))
 (.leaf 0 1 0))))
 (.split 0 3 (.split 1 2 (.leaf 0 1 0)
 (.split 1 3 (.split 2 3 (.split 3 4 (.leaf 0 1 0)
 (.split 0 3 (.split 1 3 (.split 2 3 (.split 3 4 (.leaf 0 1 0)
 (.split 0 3 (.split 1 3 (.leaf 0 1 0)
 (.split 0 1 (.split 2 3 (.split 1 4 (.leaf 0 1 0)
 (.split 1 3 (.leaf 0 1 0)
 (.leaf 0 1 0)))
 (.leaf 0 1 0))
 (.leaf 0 1 0)))
 (.leaf 0 1 0)))
 (.leaf 0 1 0))
 (.leaf 0 1 0))
 (.leaf 0 1 0)))
 (.leaf 0 1 0))
 (.split 0 1 (.leaf 0 1 0)
 (.leaf 0 1 0))))
 (.split 0 1 (.split 1 2 (.leaf 0 1 0)
 (.split 1 3 (.leaf 0 1 0)
 (.leaf 0 1 0)))
 (.leaf 0 1 0))))
 (.split 1 3 (.split 0 3 (.split 2 3 (.split 3 4 (.split 2 4 (.split 0 4 (.leaf 1 0 0)
 (.leaf 568991 431009 0))
 (.split 1 2 (.leaf 0 1 0)
 (.leaf 568991 431009 0)))
 (.split 1 3 (.split 0 3 (.split 2 3 (.split 3 4 (.split 2 4 (.leaf 675915 324085 0)
 (.split 1 2 (.leaf 0 1 0)
 (.leaf 675915 324085 0)))
 (.split 1 3 (.split 0 3 (.leaf 0 0 1)
 (.split 0 4 (.split 2 4 (.split 3 4 (.split 1 4 (.split 0 4 (.split 2 4 (.leaf 617694 382306 0)
 (.split 1 2 (.leaf 0 1 0)
 (.leaf 597197 402803 0)))
 (.split 0 2 (.split 1 2 (.leaf 0 1 0)
 (.leaf 597197 402803 0))
 (.leaf 638826 361174 0)))
 (.split 0 1 (.leaf 0 0 1)
 (.split 0 2 (.leaf 0 0 1)
 (.leaf 638826 361174 0))))
 (.split 1 3 (.leaf 0 1 0)
 (.split 0 1 (.leaf 0 0 1)
 (.leaf 0 1 0))))
 (.split 1 2 (.leaf 0 1 0)
 (.split 0 2 (.leaf 0 0 1)
 (.split 1 3 (.leaf 0 1 0)
 (.split 0 1 (.leaf 0 0 1)
 (.leaf 0 1 0))))))
 (.split 0 2 (.split 1 2 (.leaf 0 1 0)
 (.split 0 1 (.split 2 4 (.split 1 3 (.leaf 0 1 0)
 (.leaf 679870 320130 0))
 (.leaf 0 0 1))
 (.leaf 0 1 0)))
 (.split 0 1 (.split 1 2 (.leaf 0 1 0)
 (.split 1 3 (.leaf 0 1 0)
 (.leaf 687504 312496 0)))
 (.leaf 0 1 0)))))
 (.split 1 2 (.split 0 4 (.split 2 4 (.split 1 4 (.split 3 4 (.split 0 4 (.split 2 4 (.leaf 619578 380422 0)
 (.split 2 3 (.leaf 597197 402803 0)
 (.leaf 0 1 0)))
 (.split 0 2 (.split 2 3 (.leaf 597197 402803 0)
 (.leaf 0 1 0))
 (.leaf 638826 361174 0)))
 (.split 0 3 (.leaf 0 0 1)
 (.split 0 2 (.leaf 0 0 1)
 (.leaf 638826 361174 0))))
 (.split 0 1 (.leaf 0 0 1)
 (.split 0 3 (.leaf 0 0 1)
 (.leaf 0 1 0))))
 (.split 2 3 (.split 0 2 (.leaf 0 0 1)
 (.split 0 1 (.leaf 0 0 1)
 (.split 0 3 (.leaf 0 0 1)
 (.leaf 0 1 0))))
 (.leaf 0 1 0)))
 (.split 0 2 (.split 2 3 (.split 0 3 (.split 2 4 (.leaf 679870 320130 0)
 (.leaf 0 0 1))
 (.leaf 0 1 0))
 (.leaf 0 1 0))
 (.split 0 3 (.split 2 3 (.leaf 687504 312496 0)
 (.leaf 0 1 0))
 (.leaf 0 1 0))))
 (.leaf 758575 241425 0))))
 (.split 2 4 (.split 3 4 (.leaf 655753 344247 0)
 (.split 1 3 (.leaf 0 1 0)
 (.leaf 655753 344247 0)))
 (.split 1 2 (.leaf 0 1 0)
 (.split 1 3 (.leaf 0 1 0)
 (.leaf 655753 344247 0)))))
 (.split 0 4 (.split 2 4 (.leaf 655753 344247 0)
 (.split 1 2 (.leaf 0 1 0)
 (.leaf 655753 344247 0)))
 (.split 0 2 (.split 1 2 (.leaf 0 1 0)
 (.leaf 653415 346585 0))
 (.leaf 653415 346585 0))))
 (.split 1 2 (.split 0 4 (.split 2 4 (.leaf 696423 303577 0)
 (.split 2 3 (.leaf 669949 330051 0)
 (.leaf 0 1 0)))
 (.split 0 2 (.split 2 3 (.leaf 653415 346585 0)
 (.leaf 0 1 0))
 (.leaf 653415 346585 0)))
 (.leaf 664950 335050 0))))
 (.split 2 4 (.split 3 4 (.split 0 4 (.leaf 1 0 0)
 (.split 0 2 (.leaf 627684 372316 0)
 (.leaf 568991 431009 0)))
 (.split 1 3 (.leaf 0 1 0)
 (.split 0 2 (.leaf 641320 358680 0)
 (.leaf 568991 431009 0))))
 (.split 1 2 (.leaf 0 1 0)
 (.split 1 3 (.leaf 0 1 0)
 (.split 0 4 (.leaf 641320 358680 0)
 (.leaf 592620 407380 0))))))
 (.split 0 2 (.split 2 4 (.split 0 4 (.split 3 4 (.leaf 1 0 0)
 (.split 1 2 (.leaf 0 1 0)
 (.split 1 3 (.leaf 464914 535086 0)
 (.leaf 1 0 0))))
 (.split 0 1 (.split 1 2 (.leaf 0 1 0)
 (.split 1 3 (.leaf 464914 535086 0)
 (.leaf 1 0 0)))
 (.leaf 0 1 0)))
 (.split 1 2 (.leaf 0 1 0)
 (.split 0 1 (.split 1 4 (.leaf 0 1 0)
 (.split 1 3 (.leaf 464914 535086 0)
 (.leaf 1 0 0)))
 (.leaf 0 1 0))))
 (.split 0 4 (.split 2 4 (.split 3 4 (.leaf 1 0 0)
 (.leaf 566448 433552 0))
 (.leaf 546588 453412 0))
 (.split 0 1 (.leaf 544987 455013 0)
 (.leaf 423235 576765 0)))))
 (.split 1 2 (.split 0 2 (.split 2 4 (.leaf 450523 549477 0)
 (.split 2 3 (.leaf 450523 549477 0)
 (.split 1 2 (.leaf 0 1 0)
 (.leaf 350280 649720 0))))
 (.split 0 4 (.leaf 450523 549477 0)
 (.split 0 3 (.split 2 3 (.leaf 1 0 0)
 (.split 1 2 (.leaf 453113 546887 0)
 (.leaf 1 0 0)))
 (.split 0 1 (.split 1 2 (.split 2 4 (.leaf 566718 433282 0)
 (.split 2 3 (.leaf 533873 466127 0)
 (.split 0 2 (.leaf 0 1 0)
 (.leaf 476468 523532 0))))
 (.leaf 1 0 0))
 (.split 0 2 (.split 2 4 (.split 0 4 (.leaf 566718 433282 0)
 (.split 0 3 (.leaf 556549 443451 0)
 (.split 0 2 (.leaf 507407 492593 0)
 (.split 0 1 (.leaf 532190 467810 0)
 (.leaf 0 1 0)))))
 (.split 2 3 (.split 0 3 (.leaf 550956 449044 0)
 (.split 0 4 (.leaf 507407 492593 0)
 (.split 0 1 (.leaf 532190 467810 0)
 (.leaf 0 1 0))))
 (.split 1 2 (.leaf 0 1 0)
 (.split 0 4 (.leaf 476468 523532 0)
 (.split 0 1 (.split 1 3 (.leaf 353220 646780 0)
 (.split 1 4 (.leaf 353220 646780 0)
 (.split 1 2 (.split 0 2 (.leaf 436699 563301 0)
 (.split 0 3 (.leaf 436699 563301 0)
 (.split 0 1 (.leaf 463284 536716 0)
 (.leaf 466885 533115 0))))
 (.leaf 581513 418487 0))))
 (.leaf 0 1 0))))))
 (.split 0 4 (.split 2 4 (.leaf 613381 386619 0)
 (.split 2 3 (.leaf 619292 380708 0)
 (.split 0 1 (.split 1 2 (.leaf 361179 638821 0)
 (.leaf 558054 441946 0))
 (.leaf 384902 615098 0))))
 (.split 0 3 (.split 2 3 (.leaf 1 0 0)
 (.split 1 2 (.leaf 291341 708659 0)
 (.leaf 558054 441946 0)))
 (.split 0 1 (.split 1 2 (.leaf 440321 559679 0)
 (.leaf 558054 441946 0))
 (.leaf 465453 534547 0)))))))))
 (.split 0 1 (.leaf 1 0 0)
 (.split 0 4 (.leaf 1 0 0)
 (.leaf 1 0 0))))))

theorem allCells : checkTree root certificate = true := by decide +kernel

end Grid57
#print axioms Grid57.allCells
