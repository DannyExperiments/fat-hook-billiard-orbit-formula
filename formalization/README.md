# Partial Lean formalization

Supporting.lean models width-w binary row vectors as Boolean functions. It proves that the cellwise parity equation is equivalent to the adjacent-row recurrence over all widths, and that the first two rows determine any sequence satisfying this recurrence.

The source's underlying billiard/nullity comparison, the polynomial quotient and interface rank computation remain analytic. Run from this directory with `lean -DwarningAsError=true Supporting.lean`.
