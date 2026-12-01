# Species fingerprint tables and LOAO results (Figures 7–8)

This dataset has six input tables and six results tables, one of each for every strain amplitude (γ₀ ≈ 8, 27 and 80 %) and feature set (magnitude and shape). The input tables are the inputs to the leave-one-animal-out (LOAO) classification script archived with the code (`LOAO/` folder, software DOI: *to be added*). Running that script on these tables reproduces Figures 7–8.

## Files
| File | γ₀ | Features |
|---|---|---|
| `magnitude_feature_file_amp4.csv` | ≈ 8 % | magnitude |
| `shape_feature_file_amp4.csv` | ≈ 8 % | shape |
| `magnitude_feature_file_amp5.csv` | ≈ 27 % | magnitude |
| `shape_feature_file_amp5.csv` | ≈ 27 % | shape |
| `magnitude_feature_file_amp6.csv` | ≈ 80 % | magnitude |
| `shape_feature_file_amp6.csv` | ≈ 80 % | shape |

## Structure
- One row per animal or donor: pig n = 8, rat n = 8 and human n = 6, all untreated (control) clots. Every table has the same 22 animals.
- `animal`: animal or donor ID, e.g. `Pig_3`. It matches the `animal` column in `run_list.csv`.
- `species`: pig, rat or human.
- `amplitude`: step index in the strain ramp (4 ≈ 8 %, 5 ≈ 27 %, 6 ≈ 80 %). This column is not a feature.
- 183 feature columns: G′ₜ, G″ₜ and the normalized phase-angle velocity (PAV = δ̇ₜ/ω), each sampled at 61 points over the first half-cycle (3 × 61 = 183).
  - **Magnitude tables:** columns `f1`–`f183`, with values asinh-scaled. `f1`–`f61` are G′ₜ, `f62`–`f122` are G″ₜ and `f123`–`f183` are PAV.
  - **Shape tables:** columns `s1 1`–`s1 61` (G′ₜ ÷ cycle-mean G′ₜ), `s2 1`–`s2 61` (G″ₜ ÷ cycle-mean G′ₜ) and `s3 1`–`s3 61` (PAV, identical to `f123`–`f183`). Dividing by the cycle mean removes overall clot stiffness, leaving the shape of the response.
- Where an animal had technical replicates, they were averaged before the features were built. `run_list.csv` lists which runs went into each animal.

## LOAO results tables
These six files are the outputs of the LOAO script, one for each input table. They hold the results plotted in Figure 8.

| File | γ₀ | Features |
|---|---|---|
| `LOAO_8_magnitude.csv` | ≈ 8 % | magnitude |
| `LOAO_8_shape.csv` | ≈ 8 % | shape |
| `LOAO_27_magnitude.csv` | ≈ 27 % | magnitude |
| `LOAO_27_shape.csv` | ≈ 27 % | shape |
| `LOAO_80_magnitude.csv` | ≈ 80 % | magnitude |
| `LOAO_80_shape.csv` | ≈ 80 % | shape |

Each table has one row per comparison: three species, pig vs rat, pig vs human, and rat vs human.

| Column | Meaning |
|---|---|
| `panel` | the comparison |
| `amplitude_pct` | nominal γ₀ (%) |
| `features` | magnitude or shape |
| `n` | animals per species, in the order named in `panel` (three species: pig / rat / human) |
| `accuracy` | leave-one-animal-out classification accuracy |
| `p` | permutation p-value (1000 label permutations) |
| `null_2p5`, `null_95`, `null_97p5` | 2.5th, 95th and 97.5th percentiles of the permutation null accuracy |
| `chance` | majority-class rate |

## Provenance
These tables are built from the consolidated SPP output in this record (`README_SPP_output.md`).
