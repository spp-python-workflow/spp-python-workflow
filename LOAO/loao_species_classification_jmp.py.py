"""Leave-one-animal-out species classification on one wide fingerprint table (one row per animal, 183 feature columns). 

Run once per table: 3 amplitdues x 2 fingerprints = 6 runs. Each run makes a 4-row results table."""


## Import all tools from scikit-learn
import jmp
import numpy as np
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.neighbors import NearestCentroid
from sklearn.model_selection import LeaveOneOut, cross_val_predict, permutation_test_score

## Settings: set these for the table every time but you still need to ensure that the active table is correct-----------------
AMP_PCT = 80				## 8, 27, or 80
FEATURES = 'magnitude'		## 'magnitude' or 'shape'
N_PERM = 1000					## 10 to test, 1000 for the final runs
SKIP = ('amplitude',)		## numeric columns that are NOT features
##  runs took me about 7 min on my laptop per feature per amp so about 42 min all told------

dt = jmp.current()
n = dt.nrows
cols = [i for i in range(len(dt))
		if dt[i].dtype == jmp.DataType.Numeric and dt[i].name not in SKIP]
X_all = np.column_stack([np.array(dt[i], dtype=float) for i in cols])
sp_all = np.array([str(dt['species'][r]).capitalize() for r in range(n)])
print('table', X_all.shape)  ## for 18NOV26 should be (22, 183)

clf = make_pipeline(StandardScaler(), PCA(n_components=5, svd_solver='full'), NearestCentroid())
panels = {'Three species': ('Pig', 'Rat', 'Human'), 'Pig vs rat': ('Pig', 'Rat'),
          'Pig vs human': ('Pig', 'Human'), 'Rat vs human': ('Rat', 'Human')}
rows = []
for panel, species in panels.items():
	keep = np.isin(sp_all, species)		## rows of this panel's speceis
	X, y = X_all[keep], sp_all[keep]
	pred = cross_val_predict(clf, X, y, cv=LeaveOneOut())		## one row per animal: LOO = leave one animal out
	acc, null, p = permutation_test_score(clf, X, y, cv=LeaveOneOut(),
											n_permutations=N_PERM, random_state=0)
	counts = [int((y == s).sum()) for s in species]
	rows.append([panel, AMP_PCT, FEATURES, ' / '.join(map(str, counts)), acc, p,
				*np.percentile(null, [2.5, 95, 97.5]), max(counts) / len(y)])
	print(f'{panel:14s} acc {acc:.3f} ({(pred == y).sum()}/{len(y)}) p {p:.4f}')
	if panel == 'Three species':		## held -out predictions for the confusion matrix
		out = dt.new_column(f'Predicted {AMP_PCT}% {FEATURES}', jmp.DataType.Character)
		for r in range(n):
			out[r] = str(pred[r])
			
## results table: one orw per panel
names = ['panel', 'amplitude_pct', 'features', 'n', 'accuracy', 'p', 
			'null_2p5', 'null_95', 'null_97p5', 'chance']
res = jmp.DataTable(f'LOAO {AMP_PCT}% {FEATURES}', len(rows))
for j, name in enumerate(names):
	kind = jmp.DataType.Character if j in (0, 2, 3) else jmp.DataType.Numeric
	c = res.new_column(name, kind)
	for i, row in enumerate(rows):
		c[i] = row[j]

print('done')
