from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT / "docs/Project/Main/Big_Data/runs/bigdata_gcp_003"
OUT = ROOT / "docs/Project/Main/Big_Data/report/Big_Data/MauBaoCao_Latex_Test/figures"
OUT.mkdir(parents=True, exist_ok=True)
df = pd.read_csv(RUN / "metrics.csv")
models = ["MostPopular", "ALS"]
colors = {"MostPopular": "#3976A8", "ALS": "#D17C2F"}
labels = {"leave_one_out": "Leave-one-out", "random80_20": "Random 80/20", "temporal_global": "Temporal global"}
order = list(labels)
summary = df.groupby(["split", "model"]).agg(n=("ndcg", "size"), mean=("ndcg", "mean"), positive=("ndcg", lambda x: (x > 0).mean() * 100)).reset_index()
fig, axes = plt.subplots(1, 2, figsize=(11, 4.7), constrained_layout=True)
for ax, col, title, ylabel in [(axes[0], "mean", "Mean NDCG@10", "Mean NDCG@10"), (axes[1], "positive", "Users with NDCG@10 > 0", "Users (%)")]:
    x = range(len(order)); width = .34
    for j, model in enumerate(models):
        vals = [float(summary[(summary.split == s) & (summary.model == model)][col].iloc[0]) for s in order]
        ax.bar([i + (j-.5)*width for i in x], vals, width, label=model, color=colors[model])
    ax.set_xticks(list(x), [labels[s] for s in order], rotation=13, ha="right")
    ax.set_title(title); ax.set_ylabel(ylabel); ax.grid(axis="y", alpha=.25); ax.set_axisbelow(True)
axes[0].legend(frameon=False)
fig.suptitle("Kết quả NDCG@10 theo giao thức đánh giá — GCP run 003", fontsize=12)
fig.savefig(OUT / "Fig 4.1 - NDCG metrics.png", dpi=220, bbox_inches="tight")
plt.close(fig)
# Coverage visual separates users evaluated per model; shows temporal mismatch directly.
fig, ax = plt.subplots(figsize=(8.5, 4.5), constrained_layout=True)
width=.34
for j, model in enumerate(models):
    vals=[int(summary[(summary.split == s) & (summary.model == model)].n.iloc[0]) for s in order]
    bars=ax.bar([i+(j-.5)*width for i in range(len(order))], vals, width, label=model, color=colors[model])
    ax.bar_label(bars, fmt="%.0f", padding=3, fontsize=8)
ax.set_xticks(list(range(len(order))), [labels[s] for s in order]); ax.set_ylabel("Số user được tính metric")
ax.set_title("Coverage đánh giá theo model và split"); ax.grid(axis="y", alpha=.25); ax.set_axisbelow(True); ax.legend(frameon=False)
fig.savefig(OUT / "Fig 4.2 - Metric coverage.png", dpi=220, bbox_inches="tight")
plt.close(fig)
print(summary.to_string(index=False))
