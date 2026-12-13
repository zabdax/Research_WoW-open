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

## Historical novae (run of record changed to 49065087134)

- New, separately reported Schelling event set: the 8 Galactic novae with peak V <= 2.0 in
  Schaefer 2022 (MNRAS 517, 6150, Table 6), 1901-1975. Rule fixed before any nova result.
  `config.NOVAE`; statistics carry the suffix `__novae`; own min-p family (`novae`) and a combined
  one (`all_with_novae`); the supernova families exclude them.
- Only V603 Aql (1918) puts its ellipsoid where the beams hold stars (90-103 pc, 2.2 weighted
  sources); the other shells lie within 21 pc. Wow!-field nova joint expectation ~1e-44 (no
  match); p = 0.37 (1 yr) and 0.44 (10 yr), mostly ties at zero; nova-family p = 0.49; combined
  family 0.39 (supernova family alone 0.37).
- Injection (separate run, thresholds from the `__novae` control statistic): every planted nova
  sender with a Gaia RV is recovered (background ~0). Measured-and-recovered fraction for Nova
  Aquilae senders: 70% (10 yr), 59% (1 yr), against 27% / 31% for the supernovae.
- Two precise-parallax stars on nova ellipsoids lack radial velocities (14.5 pc on RR Pic and
  DQ Her shells, G = 19.6, RUWE 4.6; 100.8 pc on the Aquila shell, G = 21.8): spectroscopy targets.
- All numbers now come from GitHub Actions run 49065087134 on Research_WoW-open (branch
  nova-ellipsoids, commit ca79674). Every supernova number reproduces run 48981070462 exactly
  except the supernova injection fractions, which moved by at most 2 percentage points: the
  planted senders were redrawn because the reaction-lag draw now takes an array upper bound
  (needed for V1500 Cyg, seen 1.9 yr before the signal). Control thresholds are identical.
- Derived outputs archived in `data/gaia_dr4/run_49065087134/`; `unpack_run.py` points there.

## Review pass after the nova run

- Abstract and conclusions compare like windows (supernovae 31% vs Aquila 59% at 1 yr; 70% at 10 yr).
- Nova recovery: the text now states that the 5% thresholds are 6.1e-10 (1 yr) and 2.3e-6 (10 yr),
  so "recovered" needs only a non-negligible velocity match.
- The count of sources on the near nova shells uses the same cut as the quoted shell distance (21 pc).
- Section 4.1 no longer calls gaia_source "the high-quality subset" (unverified wording).
- Peak year justified as the epoch of greatest conspicuity; follow-up now lists four target sets;
  "not synchronised to a supernova" generalised to "any tested event".

## Text polish (external read-through)

- Abstract labels both reaction windows for both event sets: supernovae 31% (27%), Nova Aquilae
  59% (70%) for 1 yr (10 yr); the Kraus 1994 value is "compatible with a shared frame (the local
  standard of rest, at 1.1 tolerances)", matching Sections 3 and 7. Abstract 247 words counting numbers.
- Results quote the Aquila and supernova coverage in the same order (1 yr first) as elsewhere.
- Counts below ten in running text are spelled out (`make_numbers.words`): "eight naked-eye novae",
  "the eight stars". Zero anomaly counts read "none" / "no star" in prose; tables keep numerals.
- Visual checks of Table 4 error bars, Table 8 column spacing, the anomaly sentence and the
  Gray & Ellingsen citation: no typesetting problems.
