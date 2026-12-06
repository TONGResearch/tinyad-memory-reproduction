# TinyAD memory scheduling: independent reproduction

**Stage: preparation. No detector, memory-scheduling implementation, training result or board measurement is claimed yet.**

This project targets [TinyAD: Memory-efficient anomaly detection for time series data in Industrial IoT](https://arxiv.org/abs/2303.03611), by Sun et al., arXiv v1. It studies CNN inference memory scheduling. The existing [MLPerf Tiny ToyCar study](https://github.com/TONGResearch/mlperf-tiny-toycar-reproduction) remains a separate project and evidence source; its autoencoder results are not TinyAD results.

The paper compares regular/depthwise CNNs and in-place, patch and combined schedules. Its latency table reports MCU **simulation**. Our planned STM32F407 measurements will be separately labelled as a hardware extension, not direct reproductions of that timing table. See the paper's Sections III–IV and `configs/study.json`.

## Run the preparation checks

Python 3.10+ and the standard library suffice. No ML packages or downloads are required.

```sh
python -m unittest discover -s tests -v
python scripts/check_readiness.py
python scripts/check_readiness.py --require-ready
python scripts/preflight.py --output local_runs/host.json
```

The third command intentionally exits with code **2** until the scientific protocol is frozen. A green preparation workflow proves scaffold checks only, not scientific reproduction. The preflight refuses to overwrite its receipt.

## First study and resource gate

Start with a paper-aligned SKAB case after resolving its exact source series. The dataset publisher revision is pinned as a **candidate**, not a verified match to the paper subset. Source code from the authors has not been independently identified; inspected third-party projects are not treated as official implementations.

Windows is the execution host; STM32F407ZGT6 is the planned board. Preparation checks take seconds, use no GPU and are budgeted below 1 GiB RAM. Training duration and GPU/RAM peaks remain **unmeasured**: first freeze the graph and data protocol, then run a bounded pilot and record peaks before scheduling full training. No paid compute is scheduled.

Next gates: resolve paper settings and data identity; implement and test reference kernels; verify schedule output equivalence; measure allocated storage separately from host RSS; freeze toolchain and obtain board logs; repeat stochastic experiments with at least three seeds; generate comparison tables from raw records.

## Repository map

`configs/` holds proposed study/board definitions; `src/` evidence validation; `scripts/` readiness and host probes; `tests/` negative and positive checks; `results/preparation/` actual preparation evidence. Later `data/`, `environment/`, `board/`, `results/raw/`, `results/tables/`, `results/figures/` and `report/` will receive artifacts when they exist.

Every experiment must record inputs, configuration, code revision, command, device, timestamps, failures and artifact hashes. Main deadline: **31 January 2027**; target substantive completion: **18 January**. New work is committed as it happens. Earlier history is not reconstructed or backdated. Code and preparation were assisted by Codex; scientific claims remain the maintainer's responsibility.
