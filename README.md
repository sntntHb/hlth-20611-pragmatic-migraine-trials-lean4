# HLTH-20611: Pure Lean 4 Formal Resolution of HLTH-20611: Academic Pragmatic Clinical Trials in Migraine Prevention

[![Verify Lean 4](https://github.com/sntntHb/hlth-20611-pragmatic-migraine-trials-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20611-pragmatic-migraine-trials-lean4/actions/workflows/verify-lean4.yml)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) formalization addressing **HLTH-20611** (Simona Sacco, Federico De Santis, Agnese Onofri, Chiara Rosignoli, Ghaemeh Nabaei, Matteo Foschi, and Raffaele Ornello, *"A call for academic pragmatic clinical trials to address open questions in migraine prevention"*, *Cephalalgia*, 2024, `doi:10.1177/03331024241291574`).

## Verification
```bash
lean -o PragmaticMigraineTrialsResolution.olean PragmaticMigraineTrialsResolution.lean
python3 verify_all.py
```
