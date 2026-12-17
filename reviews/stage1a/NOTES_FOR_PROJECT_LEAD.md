# Notes for Project Lead

The Claude spot-check is scientifically promising but should be described cautiously until Stage 1A closes.

## Safe current summary

- The paper's published curves have been reproduced approximately by one independent AI implementation.
- A truncated-Fock calculation suggests a Helstrom error near `0.1045`, substantially below the paper's fidelity upper bound `0.223`.
- A simple reweighting candidate appears to improve the estimate to about `0.0943`.

## Unsafe current summary

Do not yet say:

- the exact Helstrom error is `0.104`;
- the exact optimum is `0.094`;
- the source detector is proven suboptimal;
- the project has completed replication;
- the result is publication-ready.

## Why

The code has not yet been independently reimplemented, compared point-by-point with Zenodo data or equipped with a rigorous truncation bound. The exact-D objective was not directly optimized over the full reweighting grid.
