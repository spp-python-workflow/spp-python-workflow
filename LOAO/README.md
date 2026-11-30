# Leave-one-animal-out species classification (Figures 7–8)

This script supports Corrigan, Zeng et al. (*Rheologica Acta*, in review). It runs a leave-one-animal-out (LOAO) species classification on LAOS rheology fingerprints of blood clots. It is written to run inside **JMP 19** using JMP's built-in Python.

## Requirements
- JMP 19 with Python enabled
- `numpy` and `scikit-learn` installed in JMP's Python environment

## Input
The active JMP data table must be one wide fingerprint table:
- one row per animal
- a character column named `species` (Pig, Rat or Human)
- the 183 numeric feature columns

The script treats every numeric column as a feature except the ones listed in `SKIP` (default: `amplitude`).

## Model
The pipeline is `StandardScaler` → `PCA(n_components=5)` → `NearestCentroid`. It is evaluated with leave-one-out cross-validation, so each animal is held out once. Significance comes from `permutation_test_score` with `N_PERM` label permutations and `random_state=0`.

The script runs four panels: all three species, pig vs rat, pig vs human, and rat vs human.

## Usage
1. Open the fingerprint table and make sure it is the active table.
2. Set `AMP_PCT` (8, 27 or 80) and `FEATURES` (`'magnitude'` or `'shape'`) at the top of the script so they match that table.
3. Run the script. Run it once for each table, six runs in total (3 amplitudes × 2 fingerprints).

Use `N_PERM = 1000` for final results. Each run takes about 7 minutes on a laptop.

## Output
- A new column on the active table, `Predicted <amp>% <features>`. It holds the held-out three-species predictions used for the confusion matrix.
- A new table, `LOAO <amp>% <features>`, with one row per panel. Its columns are panel, amplitude, features, n per species, accuracy, permutation p, the null distribution's 2.5/95/97.5 percentiles, and the majority-class chance rate.

## Citation and license
If you use this code, please cite the paper (citation to be added on acceptance) and this Zenodo record (DOI: *to be added*). Released under the MIT License (see `LICENSE`).
