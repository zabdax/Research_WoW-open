# Research code

| Path | Contents |
|---|---|
| [`gaia_dr4/`](gaia_dr4/) | The current study: 1977 second-LO reconstruction (`lo_frame.py`), frame test, Gaia DR4 queries (`tap.py`, `fields.py`), SETI Ellipsoid and velocity likelihoods (`physics.py`, `joint.py`), injection-recovery, anomaly layers, and the command-line entry point (`run.py`) |
| [`verification/`](verification/) | H2 comet-ephemeris check and H5 Kipping–Gray estimator audit (earlier material) |
| [`data/`](data/) | Small curated inputs: observation record, Méndez et al. evidence vector, Big Ear archive inventory |
| `sources/` | `ellingsen_hobart/extracted/campaign_exposure.csv` (Hobart campaign exposure, earlier study). The Ohio SETI printout used by the current study is downloaded at run time into `sources/mendez_arecibo/` and checked by SHA-256 |

All analysis settings and their literature sources are in [`gaia_dr4/config.py`](gaia_dr4/config.py).
