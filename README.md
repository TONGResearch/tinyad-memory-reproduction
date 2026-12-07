# TinyAD memory scheduling preparation

The active TinyAD reproduction is at
[TONGResearch/tinyad-reproduction](https://github.com/TONGResearch/tinyad-reproduction).
This repository preserves the preparation records and checks. Experiment
results will be reported in the active repository.

The target paper is
[TinyAD: Memory-efficient anomaly detection for time series data in Industrial IoT](https://arxiv.org/abs/2303.03611)
by Sun et al. It compares regular and depthwise CNNs using in-place,
patch-by-patch, and combined memory schedules. Its latency table reports
MCU simulation. The separate
[MLPerf Tiny ToyCar project](https://github.com/TONGResearch/mlperf-tiny-toycar-reproduction)
reports autoencoder experiments.

## Run the preparation checks

The checks use Python 3.10 or newer and the standard library.

```sh
python -m unittest discover -s tests -v
python scripts/check_readiness.py
python scripts/check_readiness.py --require-ready
python scripts/preflight.py --output local_runs/host.json
```

The strict readiness check exits with code 2 while the study protocol
has unresolved settings. The host probe refuses to overwrite a receipt.

## Preparation records

- `configs/` contains proposed study and board settings. The pinned
  SKAB revision is a candidate, and the paper's exact subset is open.
- `src/`, `scripts/`, and `tests/` contain the evidence checks and
  host probe.
- `results/preparation/` contains the host inventory, check results,
  and paper source audit.
- `coordination/` contains the Windows and Mac handoff.

The preparation records cover source and host checks. Training time,
model quality, and peak memory on the STM32F407 remain unmeasured.

## History notes

The first three commits (`b39a8ba`, `264f935`, and `439981f`) were
made within 11 seconds. An AI agent prepared the files and committed
them in one batch. [AI_USAGE.md](AI_USAGE.md) records the roles of
Codex, Claude, and the maintainer.
