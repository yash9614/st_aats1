"""Chapter 6: KNN (with standardization), decision tree, random forest, gradient boosting.

Run: python code/09_knn_trees_ensembles.py
"""
import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import cross_val_score, GridSearchCV
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier

X, y = make_classification(n_samples=1500, n_features=8, n_informative=5, random_state=1)
X[:, 0] *= 1000  # one feature on a huge scale

def cv_acc(model):
    return cross_val_score(model, X, y, cv=5).mean()

print(f"KNN raw features      : {cv_acc(KNeighborsClassifier(20)):.3f}")
print(f"KNN standardized      : {cv_acc(make_pipeline(StandardScaler(), KNeighborsClassifier(20))):.3f}")
for k in (1, 5, 20, 50):
    print(f"  K={k:2d}: {cv_acc(make_pipeline(StandardScaler(), KNeighborsClassifier(k))):.3f}")

full = DecisionTreeClassifier(random_state=0)
pruned = DecisionTreeClassifier(max_depth=4, min_samples_leaf=20, random_state=0)
print(f"\nfully grown tree      : {cv_acc(full):.3f}")
print(f"pruned tree           : {cv_acc(pruned):.3f}")
print(export_text(pruned.fit(X, y), max_depth=2))

rf = RandomForestClassifier(n_estimators=300, oob_score=True, random_state=0).fit(X, y)
print(f"random forest OOB acc : {rf.oob_score_:.3f}")
print("RF impurity importance:", np.round(rf.feature_importances_, 3).tolist())

gb = GridSearchCV(GradientBoostingClassifier(random_state=0),
                  {"learning_rate": [0.05, 0.2], "max_depth": [2, 4], "subsample": [0.7]},
                  cv=3, n_jobs=1).fit(X, y)
print(f"boosting best CV acc  : {gb.best_score_:.3f} with {gb.best_params_}")
