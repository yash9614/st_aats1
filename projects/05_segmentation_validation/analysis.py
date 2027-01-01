"""Project 5: customer segmentation with validation (Palmer penguins as a stand-in).

Question: can we split observations into meaningful segments using only
measurements, and are the segments stable?

Data: seaborn's "penguins" dataset (344 penguins, 3 species). We cluster on the
four body measurements only and hold back the species labels to validate the
segments afterwards. Downloaded by seaborn on first use and cached.

Run from the repo root:  python projects/05_segmentation_validation/analysis.py
"""
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.cluster import AgglomerativeClustering, KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import adjusted_rand_score, silhouette_samples, silhouette_score
from sklearn.preprocessing import StandardScaler

SEED = 42
FEATURES = ["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"]


def main():
    raw = sns.load_dataset("penguins")
    print("=== Project 5: segmentation with validation (seaborn penguins) ===")
    print(f"rows = {len(raw)}, missing per column: {raw.isna().sum().to_dict()}")
    df = raw.dropna(subset=FEATURES).reset_index(drop=True)
    print(f"rows used (complete measurements) = {len(df)}")

    # 1. EDA
    print("\n--- EDA ---")
    print(df[FEATURES].describe().round(2).to_string())
    print("correlations:")
    print(df[FEATURES].corr().round(3).to_string())
    print("species counts:", df.species.value_counts().to_dict())

    scaler = StandardScaler()
    X = scaler.fit_transform(df[FEATURES])
    pca = PCA(random_state=SEED).fit(X)
    print("PCA explained variance ratio:", np.round(pca.explained_variance_ratio_, 3).tolist())

    # 2. Choosing K: elbow (inertia) and silhouette
    print("\n--- Choosing K (K-means, n_init=20) ---")
    rows = []
    for k in range(2, 8):
        km = KMeans(n_clusters=k, n_init=20, random_state=SEED).fit(X)
        rows.append({"k": k, "inertia": km.inertia_, "silhouette": silhouette_score(X, km.labels_)})
    print(pd.DataFrame(rows).set_index("k").round(3).to_string())

    # 3. Compare methods at K = 2 and K = 3
    print("\n--- Methods compared (silhouette; ARI vs held-back species) ---")
    labels_species = df["species"].to_numpy()
    results = {}
    for k in (2, 3):
        km = KMeans(n_clusters=k, n_init=20, random_state=SEED).fit(X)
        results[f"K-means k={k}"] = km.labels_
        for link in ("ward", "average", "complete"):
            ag = AgglomerativeClustering(n_clusters=k, linkage=link).fit(X)
            results[f"hierarchical {link} k={k}"] = ag.labels_
    comp = []
    for name, lab in results.items():
        comp.append({"method": name, "silhouette": silhouette_score(X, lab),
                     "ARI_vs_species": adjusted_rand_score(labels_species, lab)})
    print(pd.DataFrame(comp).set_index("method").round(3).to_string())

    # 4. Profile the K-means k=3 segments
    km3 = KMeans(n_clusters=3, n_init=20, random_state=SEED).fit(X)
    seg = km3.labels_
    df = df.assign(segment=seg)
    print("\n--- Segment profiles (K-means, k=3), original units ---")
    prof = df.groupby("segment")[FEATURES].mean()
    prof["n"] = df.groupby("segment").size()
    print(prof.round(1).to_string())
    print("segment x species:")
    print(pd.crosstab(df.segment, df.species).to_string())
    print("segment x island:")
    print(pd.crosstab(df.segment, df.island).to_string())
    sil = silhouette_samples(X, seg)
    print("mean silhouette by segment:", pd.Series(sil).groupby(seg).mean().round(3).to_dict())
    print(f"points with negative silhouette: {int((sil < 0).sum())}")

    # 5. Stability: bootstrap the rows, recluster, compare with the full-data labels
    print("\n--- Stability: 200 bootstrap reclusterings (K-means k=3) ---")
    rng = np.random.default_rng(SEED)
    aris = []
    for b in range(200):
        idx = rng.integers(0, len(X), len(X))
        km_b = KMeans(n_clusters=3, n_init=10, random_state=b).fit(X[idx])
        aris.append(adjusted_rand_score(seg, km_b.predict(X)))
    aris = np.array(aris)
    print(f"ARI vs full-data segmentation: mean = {aris.mean():.3f}, "
          f"5th pct = {np.quantile(aris, 0.05):.3f}, min = {aris.min():.3f}")

    # seed sensitivity
    seed_aris = [adjusted_rand_score(seg, KMeans(n_clusters=3, n_init=1, random_state=s).fit(X).labels_)
                 for s in range(50)]
    print(f"ARI across 50 single-start seeds: min = {min(seed_aris):.3f}, mean = {np.mean(seed_aris):.3f}")

    # 6. Does scaling matter?
    km_raw = KMeans(n_clusters=3, n_init=20, random_state=SEED).fit(df[FEATURES].to_numpy())
    print("\n--- Scaling check ---")
    print(f"unscaled K-means k=3: silhouette = {silhouette_score(df[FEATURES].to_numpy(), km_raw.labels_):.3f}, "
          f"ARI vs species = {adjusted_rand_score(labels_species, km_raw.labels_):.3f}")

    # 7. k=2 view
    km2 = KMeans(n_clusters=2, n_init=20, random_state=SEED).fit(X)
    print("\n--- k=2 segmentation vs species ---")
    print(pd.crosstab(km2.labels_, df.species).to_string())


if __name__ == "__main__":
    main()
