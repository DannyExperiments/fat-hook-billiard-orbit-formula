/- Row vectors over the binary field, represented as Boolean coordinates. -/
abbrev Row (w : Nat) := Fin w → Bool

def rowAdd (x y : Row w) : Row w := fun j => xor (x j) (y j)

def pathAdj (x : Row w) : Row w := fun j =>
  xor (if h : 0 < j.val then x ⟨j.val - 1, by omega⟩ else false)
      (if h : j.val + 1 < w then x ⟨j.val + 1, h⟩ else false)

def propagate (previous current : Row w) : Nat → Row w
  | 0 => previous
  | 1 => current
  | i + 2 => rowAdd (pathAdj (propagate previous current (i + 1)))
                    (propagate previous current i)

theorem recurrence_determines_rows (x : Nat → Row w)
    (kernel : ∀ i, x (i + 2) = rowAdd (pathAdj (x (i + 1))) (x i)) :
    ∀ i, x i = propagate (x 0) (x 1) i := by
  intro i
  induction i using Nat.strongRecOn with
  | ind i ih =>
    cases i with
    | zero => rfl
    | succ i =>
      cases i with
      | zero => rfl
      | succ i =>
        change x (i + 2) = propagate (x 0) (x 1) (i + 2)
        rw [kernel i,
          ih (i + 1) (by omega), ih i (by omega)]
        rfl

theorem parity_equation_iff_recurrence (above here below : Row w) :
    (∀ j, xor (xor (pathAdj here j) (above j)) (below j) = false) ↔
    below = rowAdd (pathAdj here) above := by
  constructor
  · intro h
    funext j
    specialize h j
    simp only [rowAdd]
    cases ha : pathAdj here j <;> cases hb : above j <;> cases hc : below j <;> simp_all
  · intro h j
    rw [h]
    simp only [rowAdd]
    cases ha : pathAdj here j <;> cases hb : above j <;> decide

#print axioms recurrence_determines_rows
#print axioms parity_equation_iff_recurrence
