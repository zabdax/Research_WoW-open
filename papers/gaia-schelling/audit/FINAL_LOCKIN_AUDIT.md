# Final lock-in audit

Baseline and environment: see `FINAL_LOCKIN_BASELINE.md` and `FINAL_PROVENANCE.json` (checksums of 55 files).
Each directive item was verified first; only items found to be wrong were changed. No pipeline rerun and no new Gaia query.

## 1. Directive items checked and the outcome

| Item | Finding | Action |
|---|---|---|
| PDF out of sync with source | Not the case in the repository: the committed PDF at dca7bcc rebuilds from the committed source with identical text. The reviewer's 16-page PDF predates later commits. | Rebuilt after the edits below; verified identical from a clean rebuild in the open repo. |
| `.zenodo.json` names run 48981070462 | **Confirmed.** | Description now names run 49065087134, its archive folder and `unpack_run.py`. |
| Version DOI cites v2.2.0 | **Confirmed**; v2.3.0 does not exist on Zenodo. | **PENDING**: needs the v2.3.0 release, then the version DOI in `\VersionDOI`, both READMEs and `CITATION.cff`. No DOI invented. |
| GSR conclusion overstated | Body (Sec. 2.2) and Appendix A already distinguish tracking from constants; the Conclusions did not. | Conclusions: "tracked a Galactic standard of rest, although not which constants the software used". |
| Kraus 1994 "compatible" | Defensible: a star exactly at the 1.6 km/s offset has velocity-match probability about 0.29 under the paper's own likelihood. The tolerance is a scale, not a threshold. | Sec. 3 now says the offset is "slightly beyond the nominal tolerance scale" and "not evidence for a local-standard-of-rest beacon". Abstract wording (author-approved) unchanged. |
| Nova Aquilae "none matches" / "no such sender is present" | **Confirmed overstatement**: one source on the shell (Gaia DR4 6765964270331958531) has no RV and is untested. | Abstract: "none with a Gaia velocity matches"; Discussion and Conclusions name the untested source. |
| Binary wording for probabilistic results | **Confirmed** ("No star passes both tests", "No sender ... is found"). | "No star has substantial joint support"; Conclusions reworded to "No Gaia-measured star ... has substantial support". |
| Sparse population behind the Aquila completeness | **Confirmed and quantified**: 72-124 pc holds 3.1 beam-weighted sources (10 in total), 1.9 with RVs. | Results state these counts (generated macros `AqlBand*`) and that more injections cannot reduce this uncertainty; limitation added. |
| Nova visibility from sender positions | Not modelled. | Limitation added (Earth-observed brightness is a selection proxy; extinction from host sightlines not modelled). |
| Gaia RV frame vs signal velocity | Gaia DR3 and DR4 data models: `radial_velocity` is "in the Solar System barycentric reference frame". The signal velocity is computed with astropy's barycentric correction. Heliocentric vs barycentric correction: at most 10 m/s at the event epoch (generated `\BaryHelioDiffMs`). Radio vs relativistic Doppler: 0.012 km/s (already in the paper). | No transformation needed or applied. Sec. 4.1 now states the convention and the 10 m/s difference, and that stellar line shifts (e.g. gravitational redshift, 0.6 km/s for the Sun) are not modelled and lie below the combined uncertainty. |
| Bibliography | All citation keys resolve; 5 unused entries are not printed. All cited DOIs resolve on Crossref with consistent years. Méndez 2024/2025, Gaia DR4, Hernandez 2026 and Davenport 2023 are labelled arXiv e-prints. BibTeX warned about green2003. | green2003: publisher (Springer, Berlin) and pages 7-19 added from Crossref. BibTeX now clean. |

## 2. Numerical validation
- `make_numbers.py` regenerates `numbers.tex` (637 macros) and all `tables/*.tex` byte-identically in the working repository and in a clean rebuild inside the open repository, from `data/gaia_dr4/run_49065087134/`.
- No macro prints PENDING; no `??` references. New macros: `AqlBandLo/Hi/W/WRv/Raw`, `BaryHelioDiffMs`.
- Figures are unchanged by this pass (no plotted quantity changed).

## 3. Tests
`python -m pytest tests/test_gaia_dr4.py`: 40 collected, 40 passed, 0 failed, 0 errors, 0 skipped; 1 RuntimeWarning (divide by zero inside astropy) in `test_lo_diagnostics_excluded_row_and_robustness`, which passes. Run locally under Python 3.12.10, NumPy 2.2.6, SciPy 1.15.3, Astropy 6.1.7; the analysis run used Python 3.11.18, NumPy 2.4.6, SciPy 1.17.1, Astropy 8.0.3.

## 4. PDF
16 pages, compiled with tectonic, inspected page by page: title, authors, ORCID marks, abstract, all 12 tables, 4 figures, equations, appendix, declarations and references render without clipping or duplication. Abstract 248 words counting numbers.

## 5. Remaining limitations (in the paper)
Channel order and oscillator-correction sense unverified from the printout; beam model is a separable approximation; RV completeness limits the supernova test to about 30% of senders; Aquila coverage rests on about three real sources; two precise-parallax stars on nova ellipsoids lack RVs; nova visibility from host positions not modelled.

## 6. Verdict
Scientifically and numerically ready. Release v2.3.0 was tagged on commit 9e536f0 and deposited on Zenodo as 10.5281/zenodo.25155722 (verified via the Zenodo API: version v2.3.0, concept 23301789, linked to the v2.3.0 tag). The manuscript cites that DOI. **READY FOR SUBMISSION.**

Note: as with every earlier release, the archived v2.3.0 snapshot still shows the v2.2.0 DOI inside its PDF, because a version DOI is only known after the release; the DOI update is the commit that follows the tag.
