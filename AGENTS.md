# Project scope

Reproduce TinyAD (arXiv:2303.03611), not the MLPerf Tiny ToyCar autoencoder.
Communicate in Chinese with the maintainer; keep repository artifacts in English.

Before experiments, freeze the relevant data, graph, protocol and environment;
record host, expected resource budget and acceptance evidence. Measure a small
pilot before estimating full training time or memory. Follow the unresolved
items in configs/study.json; do not silently supply missing paper settings.

Keep paper-reported, simulated, host-measured and board-measured values distinct.
Never mark a planned measurement complete without accessible hashed evidence.
Static arena allocation, stack high-water marks, heap usage and host RSS have
different scopes. State memory regions and exactly what each measurement covers.

Use at least three predeclared seeds for stochastic comparisons. Preserve every
failure and result version. Test data cannot select models or calibration.

Save a run receipt and a concise handoff after each work session. Commit one
logical verified change at a time; use actual dates and never manufacture past
history or commits to meet a count. Do not import ToyCar outcomes as TinyAD data.
