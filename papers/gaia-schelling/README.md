# Was the Wow! Signal a Hydrogen-Line Beacon?

*A Reconstruction of the 1977 Frequency Frame and a Gaia DR4 SETI Ellipsoid Test*, by Shaad & Khan.
AASTeX 7 manuscript, prepared for the International Journal of Astrobiology (preprint on arXiv first).

**[Read the PDF](manuscript.pdf)** · source: [`manuscript.tex`](manuscript.tex) · revision history: [`audit/`](audit/)

## One rule: no hand-typed numbers

Every number in `manuscript.tex` is a macro in [`numbers.tex`](numbers.tex) or a row of `tables/*.tex`.
Both are written by [`make_numbers.py`](make_numbers.py) from the outputs of the `gaia-schelling`
workflow; every figure is written by [`make_figures.py`](make_figures.py). To change a number, change
the pipeline or its cited inputs in `research/gaia_dr4/config.py`, never the TeX. A value that could
not be computed prints as **PENDING**.

## Rebuild the paper from the archived run

The derived outputs of the run used in the paper (GitHub Actions run 49065087134) are archived in
[`data/gaia_dr4/run_49065087134/`](../../data/gaia_dr4/run_49065087134/): frame test, Wow! field
summaries (supernova and nova event sets), star tables, all 1000 control-field records and both
injection runs. From the repository root:

```bash
python papers/gaia-schelling/unpack_run.py
R=results/gaia_dr4/run_49065087134
python papers/gaia-schelling/make_numbers.py --wow-field $R/wow-field --summary $R/summary --controls $R/controls
python papers/gaia-schelling/make_figures.py --wow-field $R/wow-field --summary $R/summary --controls $R/controls
cd papers/gaia-schelling && tectonic -X compile manuscript.tex
```

`--controls` is needed for the control-overlap check; without it those numbers print as **PENDING**.
The Matplotlib version quoted in the paper is the one that drew the figures.

## Rerun the analysis

Start the `gaia-schelling` workflow from this repository's Actions tab (about two hours on GitHub
runners). It queries the Gaia DR4 archive, downloads the Ohio SETI record from its pinned public commit
and checks its SHA-256. Then fetch the artifacts and rebuild as above:

```bash
gh run download <run-id> --repo zabdax/Research_WoW-open --name wow-field --dir results/gaia_dr4/new/wow-field
gh run download <run-id> --repo zabdax/Research_WoW-open --name summary   --dir results/gaia_dr4/new/summary
gh run download <run-id> --repo zabdax/Research_WoW-open --pattern 'controls-*' --dir results/gaia_dr4/new/controls
```

The ground-based survey cross-match queries live services; its output is committed as
[`data/rv_surveys.json`](data/rv_surveys.json) and can be regenerated with
`python -m research.gaia_dr4.rv_surveys --stars <wow-field>/wow/wow_stars.csv --out papers/gaia-schelling/data`.

## What is where

| Path | Contents |
|---|---|
| `manuscript.tex`, `manuscript.pdf` | Paper source and compiled PDF |
| `numbers.tex`, `tables/` | Generated numbers and table rows |
| `figures/` | Generated figures: LO fit, frame test, control distributions, RV against distance |
| `tables/novae.tex`, `tables/nova_coincidences.tex` | Nova event set and stars on nova ellipsoids |
| `make_numbers.py`, `make_figures.py`, `unpack_run.py` | Build scripts |
| `audit/` | Review responses and revision records, oldest first: `REVIEW_RESPONSE.md`, `SECOND_REVIEW_RESPONSE.md`, `THIRD_AUDIT.md`, `FOURTH_REVISION.md` |

## Notes

- Gaia DR4 is cited as Gaia Collaboration, Brown, Vallenari et al. 2026, arXiv:2612.06191 (accepted in
  A&A); the journal reference will be added once published.
- The paper cites release v2.3.0 of this repository, Zenodo version DOI [10.5281/zenodo.25155722](https://doi.org/10.5281/zenodo.25155722).
- References were checked against their arXiv or Crossref records on 2026-12-11 and 2026-12-13.
- `Orcid-ID.png` must sit next to `manuscript.tex`; AASTeX 7 draws it beside every author with `orcid=`.
- `aasjournalv7.bst` is patched in one place (`format.lab.names`) so that authors without initials, such
  as collaborations, are not cited with a stray leading blank. Journal production uses its own style.
