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

The additional collaboration brief assigns preferred next roles: Claude for
long implementation/paper-reading work, Doubao for acceptance review, and
ChatGPT/Codex for prototypes, API/source checks and runnable handoff scripts.
The maintainer's explicit task assignment takes precedence over that default.
Pass files and commit IDs through the maintainer, rather than assuming that
other AI chats can see this working directory or have received a message.
Budget statements do not authorize spending. A pilot with fewer seeds is a pilot;
it cannot satisfy the full study's minimum of three stochastic seeds.
