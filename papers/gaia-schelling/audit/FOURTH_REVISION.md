# Fourth revision (2026-12-13): frame definitions, control overlap, velocity-match targets

No pipeline rerun. All new numbers are computed by `make_numbers.py` from the archived outputs of
run 48981070462 (`--controls` now required for the overlap check). Existing numbers are unchanged.

## Science changes

1. **Frame definitions in the shared-frame test.** The LSR and Galactic-rest predictions now span
   published definitions (`physics.frame_definition_predictions`): LSR from the standard solar
   motion, Dehnen & Binney 1998 and Schoenrich et al. 2010; Galactic rest from the standard solar
   motion with 250 or 220 km/s and the modern astropy v4.0 constants. The offset quoted is the
   smallest over definitions.
   - Inverted-order minimum: 18.5 -> 17.5 tolerances (Galactic rest, IAU 1964, negative horn).
   - Ehman minimum unchanged (7.3, Earth-targeted).
   - **Kraus 1994 vs LSR: 2.7 -> 1.1 tolerances (1.6 km/s) with Dehnen & Binney 1998.** The previous
     text ("remains well outside the nominal tolerance", "fits no tested shared frame") was wrong
     and is corrected: the uncorrected 1994 value is compatible with an LSR beacon.
2. **Control-field overlap.** Every control footprint overlaps at least one other (median 10).
   Against random maximal non-overlapping subsets (~164 fields, 200 draws) the primary p is 0.32
   (95% range 0.27-0.38). New row in Table 6.
3. **Strict velocity-match stars.** New Table 7 lists the 8 beam stars with w * P_rv >= 0.05
   (49% of E_rv = 1.9); max P_rv of any star 0.47; none has P_ell(10 yr) above 0.11.

## Presentation

- Abstract cut from ~485 to 250 words.
- New Figure 2 (frame test against the four frequency versions).
- Rotation-speed sub-analysis moved to Appendix A; Sec. 2.2, 4.1 and 4.3 split into paragraphs.
- Tolerance stated as a distance scale, not an N-sigma significance.
- "fixed before any result was computed" now refers to the choice of primary statistic.
- Stellar-motion delay shift described as up to twice the 1 yr window (was "comparable").
- Figures regenerated locally (Matplotlib 3.10.9; the macro reports the version used).

## Second pass (same day)

- Corresponding-author e-mail changed to zubayerhasanshaad@gmail.com.
- Abstract no longer implies the primary value 0.0015 holds for every variant; it now states the
  smallest p in Table 6 (`RobustMinP`, 0.25).
- Results state the ceiling on the strict velocity-match probability (`PrvCeiling`, 0.65): an exact
  match with the floored stellar error, set by the 1 km/s signal uncertainty and the half-channel
  acceptance. Both new macros are computed in `make_numbers.summary_macros`.
