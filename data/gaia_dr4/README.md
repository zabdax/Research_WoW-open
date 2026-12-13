# Gaia DR4 analysis runs

Derived outputs of the `gaia-schelling` GitHub Actions workflow, one folder per run. The raw Gaia
query tables are not stored; the workflow re-queries them. Each folder holds the frame test, the
Wow! field summaries and star tables, all 1000 control-field records (`controls_all.jsonl.gz`) and
the injection-recovery results. Unpack one with `python papers/gaia-schelling/unpack_run.py`.

| Run | Release | What changed |
|---|---|---|
| [`run_49065087134`](run_49065087134/) | **v2.3.0 (current)** | Historical novae as a second event set; frame definitions; control-overlap check |
| [`run_48981070462`](run_48981070462/) | v2.2.0 | Coherent radial-velocity likelihood; 1000/1000 control fields |
| [`run_48966157694`](run_48966157694/) | v2.1.0 | Systemic velocities; every variant calibrated on its own controls |
| [`run_48934591141`](run_48934591141/) | v2.0.0 | First version of the study |

The paper is built from the current run only. Older runs are kept so that every archived release
can still be rebuilt from its own outputs; the changes between them are documented in
[`papers/gaia-schelling/audit/`](../../papers/gaia-schelling/audit/).
