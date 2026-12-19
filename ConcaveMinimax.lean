import Init
namespace ConcaveMinimax

-- For q=p/r: the chord weights have numerators p,r and the
-- endpoint ordinates have numerators 2r,2p, over denominator p+r.
theorem chord_numerator (p r : Nat) :
    p*(2*r) + r*(2*p) = 4*(p*r) := by
  change p*((1+1)*r) + r*((1+1)*p) = (1+1+1+1)*(p*r)
  simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul]
  ac_rfl

-- Write p=r+d. The difference between the squared denominator
-- and the numerator of the chord value is exactly d*d.
theorem corner_square_gap (r d : Nat) :
    (r+d+r)*(r+d+r) = 4*((r+d)*r) + d*d := by
  change (r+d+r)*(r+d+r) = (1+1+1+1)*((r+d)*r) + d*d
  simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul]
  ac_rfl

theorem strict_corner_factor (r d : Nat) (hd : 0<d) :
    4*((r+d)*r) < (r+d+r)*(r+d+r) := by
  have hp := Nat.mul_pos hd hd
  rw [corner_square_gap]
  omega

theorem two_sided_rescaling (b e : Nat) :
    (b+e)*(b+e) = b*b + 2*(b*e) + e*e := by
  change (b+e)*(b+e) = b*b + (1+1)*(b*e) + e*e
  simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul]
  ac_rfl

def checkCorner (p r a b : Nat) : Bool :=
  decide (r<p ∧ 0<r ∧ (p+r)*(p+r)*b=4*p*r*a ∧ b<a)

theorem example_9_over_4 : checkCorner 9 4 169 144 = true := by decide
theorem example_16_over_9 : checkCorner 16 9 625 576 = true := by decide
theorem example_25_over_16 : checkCorner 25 16 1681 1600 = true := by decide
theorem example_49_over_25 : checkCorner 49 25 1369 1225 = true := by decide

#print axioms chord_numerator
#print axioms corner_square_gap
#print axioms strict_corner_factor
#print axioms two_sided_rescaling
#print axioms example_9_over_4
#print axioms example_16_over_9
#print axioms example_25_over_16
#print axioms example_49_over_25
end ConcaveMinimax
