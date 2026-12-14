"""Chapter 5: naive Bayes, LDA, logistic regression, confusion matrix, ROC/AUC, lift, imbalance.

Run: python code/08_classification_metrics.py
"""
import numpy as np
import statsmodels.api as sm
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, roc_auc_score, precision_score, recall_score

X, y = make_classification(n_samples=4000, n_features=6, n_informative=4, n_redundant=0, weights=[0.9, 0.1], random_state=0)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, stratify=y, random_state=0)

models = {
    "naive Bayes": GaussianNB(),
    "LDA": LinearDiscriminantAnalysis(),
    "logistic": LogisticRegression(max_iter=1000),
    "logistic (class_weight=balanced)": LogisticRegression(max_iter=1000, class_weight="balanced"),
}
for name, mdl in models.items():
    mdl.fit(Xtr, ytr)
    prob = mdl.predict_proba(Xte)[:, 1]
    pred = (prob >= 0.5).astype(int)
    tn, fp, fn, tp = confusion_matrix(yte, pred).ravel()
    print(f"{name:34s} AUC={roc_auc_score(yte, prob):.3f} acc={(tp+tn)/len(yte):.3f} "
          f"recall={recall_score(yte, pred):.3f} precision={precision_score(yte, pred, zero_division=0):.3f} "
          f"specificity={tn/(tn+fp):.3f}")

# Logistic regression via statsmodels: coefficients are log-odds; exp(coef) = odds ratio
logit = sm.Logit(ytr, sm.add_constant(Xtr)).fit(disp=0, maxiter=200)
print("\nodds ratios:", np.round(np.exp(logit.params[1:]), 3).tolist())

# Manual ROC points and AUC via trapezoid rule
prob = models["logistic"].predict_proba(Xte)[:, 1]
thr = np.linspace(1, 0, 201)
tpr = [(prob[yte == 1] >= t).mean() for t in thr]
fpr = [(prob[yte == 0] >= t).mean() for t in thr]
print(f"manual AUC = {np.trapezoid(tpr, fpr):.3f}")

# Lift in the top decile
order = np.argsort(-prob)
top = yte[order][: len(yte) // 10]
print(f"top-decile lift = {top.mean() / yte.mean():.2f}x")

# Lower the cutoff when the rare class matters more
for cut in (0.5, 0.3, 0.1):
    p = (prob >= cut).astype(int)
    print(f"cutoff {cut}: recall={recall_score(yte, p):.3f} precision={precision_score(yte, p, zero_division=0):.3f}")
