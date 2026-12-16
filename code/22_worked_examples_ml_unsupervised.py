"""Round 4 worked examples, part 3: classification, tree ensembles and unsupervised learning
(Practical Statistics for Data Scientists, 2nd ed., chapters 5-7).
Run: python code/22_worked_examples_ml_unsupervised.py
"""
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.datasets import load_breast_cancer, load_iris, make_classification
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import GaussianNB
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.metrics import confusion_matrix, roc_auc_score, average_precision_score, accuracy_score, log_loss
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.inspection import permutation_importance
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.metrics import silhouette_score, adjusted_rand_score

def hdr(s): print("\n== " + s)

# 1) Confusion matrix metrics by hand
hdr("1 confusion matrix")
TP, FN, FP, TN = 40, 10, 30, 920
acc = (TP + TN) / (TP + FN + FP + TN)
sens = TP / (TP + FN); spec = TN / (TN + FP); prec = TP / (TP + FP)
f1 = 2 * prec * sens / (prec + sens)
print(f"accuracy={acc:.3f} (always-negative baseline={(FN+TN)/1000:.3f}), recall/sensitivity={sens:.3f}, "
      f"specificity={spec:.3f}, precision={prec:.3f}, F1={f1:.3f}")

# 2) Naive Bayes by hand (categorical features) and Gaussian NB on breast cancer
hdr("2 naive Bayes")
# Prior P(default)=0.3. Likelihoods given default / paid: late_payment 0.6/0.1, high_utilisation 0.7/0.3
prior_d, prior_p = 0.3, 0.7
lik_d, lik_p = 0.6 * 0.7, 0.1 * 0.3
post_d = prior_d * lik_d / (prior_d * lik_d + prior_p * lik_p)
print(f"P(default | late, high util) = {prior_d}*{lik_d:.2f} / ({prior_d}*{lik_d:.2f} + {prior_p}*{lik_p:.3f}) = {post_d:.3f}")
X, y = load_breast_cancer(return_X_y=True)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)
for name, clf in (("GaussianNB", GaussianNB()), ("LDA", LinearDiscriminantAnalysis()),
                  ("Logistic", LogisticRegression(max_iter=5000))):
    if name == "Logistic":
        sc = StandardScaler().fit(Xtr); a, b = sc.transform(Xtr), sc.transform(Xte)
    else:
        a, b = Xtr, Xte
    clf.fit(a, ytr); pr = clf.predict_proba(b)[:, 1]
    print(f"{name:10s} accuracy={accuracy_score(yte, pr > 0.5):.3f} AUC={roc_auc_score(yte, pr):.3f} log loss={log_loss(yte, pr):.3f}")

# 3) Logistic regression: coefficients -> odds ratios
hdr("3 logistic odds ratios")
lr = LogisticRegression(max_iter=5000).fit(StandardScaler().fit_transform(Xtr), ytr)
names = load_breast_cancer().feature_names
top = np.argsort(-np.abs(lr.coef_[0]))[:4]
for i in top:
    print(f"{names[i]:24s} coef={lr.coef_[0][i]:+.3f}  odds ratio per SD={np.exp(lr.coef_[0][i]):.3f}")

# 4) ROC/AUC by hand on a tiny example + lift / cumulative gains
hdr("4 AUC and lift")
scores = np.array([0.9, 0.8, 0.7, 0.6, 0.55, 0.4, 0.3, 0.2])
labels = np.array([1, 1, 0, 1, 0, 1, 0, 0])
pos, neg = scores[labels == 1], scores[labels == 0]
auc_pairs = np.mean([(p > n) + 0.5 * (p == n) for p in pos for n in neg])
print(f"AUC by pairwise counting = {auc_pairs:.3f}; sklearn = {roc_auc_score(labels, scores):.3f}")
rng = np.random.default_rng(0)
Xm, ym = make_classification(n_samples=5000, n_features=10, weights=[0.9, 0.1], random_state=1)
Xtr, Xte, ytr, yte = train_test_split(Xm, ym, test_size=0.4, random_state=0, stratify=ym)
lr = LogisticRegression(max_iter=2000).fit(Xtr, ytr)
p = lr.predict_proba(Xte)[:, 1]
order = np.argsort(-p); ys = yte[order]
base = yte.mean()
for frac in (0.1, 0.2, 0.5):
    k = int(frac * len(ys))
    gains = ys[:k].sum() / ys.sum()
    print(f"top {int(frac*100)}%: captures {gains*100:.1f}% of positives, lift={ys[:k].mean()/base:.2f}")
print(f"base rate={base:.3f}; AUC={roc_auc_score(yte, p):.3f}; PR-AUC={average_precision_score(yte, p):.3f}")

# 5) Imbalanced data: cutoff choice and class weights
hdr("5 imbalance and cutoff")
for cutoff in (0.5, 0.3, 0.2, 0.1):
    pred = p > cutoff
    tn, fp, fn, tp = confusion_matrix(yte, pred).ravel()
    print(f"cutoff {cutoff}: recall={tp/(tp+fn):.3f} precision={tp/(tp+fp):.3f} flagged={pred.mean():.3f}")
lrw = LogisticRegression(max_iter=2000, class_weight="balanced").fit(Xtr, ytr)
pw = lrw.predict_proba(Xte)[:, 1]
tn, fp, fn, tp = confusion_matrix(yte, pw > 0.5).ravel()
print(f"class_weight=balanced, cutoff 0.5: recall={tp/(tp+fn):.3f} precision={tp/(tp+fp):.3f}")
# cost-based cutoff: missing a positive costs 10, a false alarm costs 1
best = min(((c, 10 * np.sum((p <= c) & (yte == 1)) + np.sum((p > c) & (yte == 0))) for c in np.linspace(0.01, 0.9, 90)), key=lambda t: t[1])
print(f"cost-based cutoff (FN costs 10x FP): {best[0]:.2f}, total cost {best[1]}")

# 6) KNN: scaling matters; choosing K
hdr("6 KNN")
X, y = load_iris(return_X_y=True)
X = X.copy(); X[:, 0] *= 100                        # blow up the scale of one feature
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=1, stratify=y)
print(f"KNN k=5 without scaling: accuracy={KNeighborsClassifier(5).fit(Xtr, ytr).score(Xte, yte):.3f}")
sc = StandardScaler().fit(Xtr)
A, Bt = sc.transform(Xtr), sc.transform(Xte)
for k in (1, 3, 5, 11, 21):
    print(f"KNN k={k:2d} with scaling: accuracy={KNeighborsClassifier(k).fit(A, ytr).score(Bt, yte):.3f}")
d_e = np.linalg.norm(A[0] - A[1]); d_m = np.abs(A[0] - A[1]).sum()
cov_inv = np.linalg.inv(np.cov(A, rowvar=False))
d_h = np.sqrt((A[0] - A[1]) @ cov_inv @ (A[0] - A[1]))
print(f"distance between two records: Euclidean={d_e:.3f}, Manhattan={d_m:.3f}, Mahalanobis={d_h:.3f}")

# 7) Trees: impurity, depth vs overfitting; random forest importance
hdr("7 trees and forests")
def gini(p): return 1 - p ** 2 - (1 - p) ** 2
def entropy(p): return 0 if p in (0, 1) else -(p * np.log2(p) + (1 - p) * np.log2(1 - p))
for p_ in (0.0, 0.25, 0.5):
    print(f"node with P(class 1)={p_}: Gini={gini(p_):.3f}, entropy={entropy(p_):.3f}")
Xtr, Xte, ytr, yte = train_test_split(Xm, ym, test_size=0.4, random_state=0, stratify=ym)
for depth in (2, 4, 8, None):
    t = DecisionTreeClassifier(max_depth=depth, random_state=0).fit(Xtr, ytr)
    print(f"tree depth={str(depth):4s}: train AUC={roc_auc_score(ytr, t.predict_proba(Xtr)[:,1]):.3f} "
          f"test AUC={roc_auc_score(yte, t.predict_proba(Xte)[:,1]):.3f}")
rf = RandomForestClassifier(n_estimators=300, random_state=0, oob_score=True).fit(Xtr, ytr)
gb = GradientBoostingClassifier(random_state=0).fit(Xtr, ytr)
print(f"random forest OOB accuracy={rf.oob_score_:.3f}, test AUC={roc_auc_score(yte, rf.predict_proba(Xte)[:,1]):.3f}")
print(f"gradient boosting test AUC={roc_auc_score(yte, gb.predict_proba(Xte)[:,1]):.3f}")
pi = permutation_importance(rf, Xte, yte, n_repeats=5, random_state=0, scoring="roc_auc")
top = np.argsort(-pi.importances_mean)[:3]
print("permutation importance top 3 (feature index, drop in AUC):",
      [(int(i), round(float(pi.importances_mean[i]), 3)) for i in top])
print("impurity importance top 3:", [(int(i), round(float(rf.feature_importances_[i]), 3)) for i in np.argsort(-rf.feature_importances_)[:3]])

# 8) PCA: variance explained, loadings, scaling
hdr("8 PCA")
Xb, yb = load_breast_cancer(return_X_y=True)
p_raw = PCA().fit(Xb)
p_std = PCA().fit(StandardScaler().fit_transform(Xb))
print(f"unscaled: PC1 explains {p_raw.explained_variance_ratio_[0]*100:.1f}% (dominated by the largest-scale feature)")
print(f"scaled:   variance explained by PC1..PC5 = {np.round(p_std.explained_variance_ratio_[:5]*100, 1).tolist()}")
print(f"scaled:   components needed for 90% variance = {np.searchsorted(np.cumsum(p_std.explained_variance_ratio_), 0.9) + 1} of 30")
load = pd.Series(p_std.components_[0], index=load_breast_cancer().feature_names)
print("PC1 largest loadings:", load.reindex(load.abs().sort_values(ascending=False).index[:3]).round(3).to_dict())

# 9) K-means: elbow and silhouette; hierarchical linkage; scaling effect
hdr("9 clustering")
Xi, yi = load_iris(return_X_y=True)
Xs = StandardScaler().fit_transform(Xi)
for k in range(2, 7):
    km = KMeans(k, n_init=10, random_state=0).fit(Xs)
    print(f"k={k}: inertia={km.inertia_:7.1f} silhouette={silhouette_score(Xs, km.labels_):.3f} ARI vs species={adjusted_rand_score(yi, km.labels_):.3f}")
for link in ("single", "complete", "average", "ward"):
    lab = AgglomerativeClustering(3, linkage=link).fit_predict(Xs)
    print(f"hierarchical {link:8s}: ARI vs species={adjusted_rand_score(yi, lab):.3f}")
lab_raw = KMeans(3, n_init=10, random_state=0).fit_predict(Xi)
print(f"KMeans k=3 on unscaled iris: ARI={adjusted_rand_score(yi, lab_raw):.3f}")

# 10) Gower's distance by hand for mixed data
hdr("10 Gower distance")
df = pd.DataFrame({"age": [25, 40, 30], "income": [30000, 80000, 35000], "city": ["A", "B", "A"]})
rng_age = df.age.max() - df.age.min(); rng_inc = df.income.max() - df.income.min()
def gower(i, j):
    parts = [abs(df.age[i] - df.age[j]) / rng_age, abs(df.income[i] - df.income[j]) / rng_inc, float(df.city[i] != df.city[j])]
    return np.mean(parts)
print(f"Gower(1,2)={gower(0,1):.3f}, Gower(1,3)={gower(0,2):.3f}, Gower(2,3)={gower(1,2):.3f}")

# 11) Correspondence analysis idea: chi-square residuals of a contingency table
hdr("11 correspondence analysis input")
tasks = pd.DataFrame([[156, 14, 2, 4], [124, 20, 5, 4], [77, 11, 7, 13], [82, 36, 15, 7]],
                     index=["Laundry", "Main_meal", "Dinner", "Breakfast"], columns=["Wife", "Alternating", "Husband", "Jointly"])
chi2, p, dof, exp = stats.chi2_contingency(tasks, correction=False)
resid = (tasks - exp) / np.sqrt(exp)
print(f"chi2={chi2:.2f}, df={dof}, p={p:.3g}")
print("standardized residuals (positive = more than expected under independence):"); print(resid.round(2).to_string())
