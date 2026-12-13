# Final submission checklist

| # | Gate | Status | Evidence |
|---|---|---|---|
| 1 | PDF and LaTeX source are the same revision | PASS | Clean rebuild in the open repo gives identical PDF text |
| 2 | All manuscript numbers regenerate from run 49065087134 | PASS | `numbers.tex` and 6 tables byte-identical on rebuild; no PENDING |
| 3 | GitHub, manuscript and Zenodo versions agree | PASS | Release v2.3.0 (tag on 9e536f0) deposited as 10.5281/zenodo.25155722, verified via the Zenodo API; cited in `\VersionDOI`, READMEs and `CITATION.cff` |
| 4 | Claims match the evidence | PASS | GSR, Kraus, Nova Aquilae and probabilistic wording revised (audit, Sec. 1) |
| 5 | Nova sparse-population and visibility limits disclosed | PASS | Generated counts in Results; limitation in Sec. 6.2 |
| 6 | Gaia and signal velocity conventions verified | PASS | Both barycentric (Gaia DR3/DR4 data model; astropy barycentric correction); difference to heliocentric at most 10 m/s |
| 7 | Archived outputs rebuild the manuscript | PASS | `unpack_run.py` -> `make_numbers.py` -> `tectonic` in the open repo |
| 8 | Test suite completes transparently | PASS | 40/40 passed, 0 skipped, 1 benign warning |
| 9 | Citations and bibliography consistent | PASS | Keys resolve, DOIs resolve, preprints labelled, BibTeX clean |
| 10 | Full PDF visual inspection | PASS | 16 pages inspected |
| - | AI disclosure accurate | PASS | One sentence covering code, workflows, numbers and text |
| - | Changes committed and pushed | PASS | Lock-in commit 9e536f0 (released as v2.3.0); DOI follow-up commit on `main` |
