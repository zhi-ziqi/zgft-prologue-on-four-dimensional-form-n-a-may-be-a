import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

names = ["E0", "rms", "P_D", "Q", "eta", "A_S", "r0", "a_t", "a_s",
         "sigma_np", "a_c", "mu_d", "R_ch"]
theory = [-2.091, 3.983, 6.100, 0.2584, 0.0235, 0.8321, 1.563, 5.400, -23.493,
          20.09, -1.824, 0.8452, 2.1352]
exp = [-2.2246, 3.942, 5.67, 0.2859, 0.0256, 0.8846, 1.753, 5.419, -23.719,
       20.491, -1.866, 0.85744, 2.128]

dev = [100.0 * (t - e) / abs(e) for t, e in zip(theory, exp)]
order = np.argsort([abs(d) for d in dev])[::-1]
names_s = [names[i] for i in order]
dev_s = [dev[i] for i in order]

fig, ax = plt.subplots(figsize=(10.5, 6.2))
colors = ["#c0392b" if abs(d) > 8 else "#2e86c1" for d in dev_s]
bars = ax.barh(names_s, dev_s, color=colors, edgecolor="black", linewidth=0.6)
ax.axvline(0, color="black", lw=1.0)
ax.axvline(10, color="gray", ls="--", lw=1.2)
ax.axvline(-10, color="gray", ls="--", lw=1.2)
ax.axvline(20, color="#e67e22", ls=":", lw=1.2)
ax.axvline(-20, color="#e67e22", ls=":", lw=1.2)
for b, d in zip(bars, dev_s):
    ax.text(d + (0.35 if d >= 0 else -0.35), b.get_y() + b.get_height() / 2,
            "%+.1f%%" % d, va="center", ha="left" if d >= 0 else "right", fontsize=9)
ax.set_xlabel("deviation from experiment (%)", fontsize=11)
ax.set_title("ZGFT: 5 free parameters, 13 deuteron / np observables\n"
             "dashed = 10%, dotted = 20%", fontsize=12)
ax.set_xlim(-26, 16)
ax.grid(axis="x", alpha=0.25)
plt.tight_layout()
plt.savefig(r"D:\让DeepSeek写的小说\ZGFT_数据对比图.png", dpi=180)

fig2, ax2 = plt.subplots(figsize=(6.4, 6.0))
ratio = [t / e for t, e in zip(theory, exp)]
ax2.scatter([1.0] * len(ratio), ratio, s=48, c="#2e86c1", edgecolor="black", zorder=3)
ax2.axhspan(0.9, 1.1, color="#7fb3d5", alpha=0.25, label="10% band")
ax2.axhspan(0.8, 1.2, color="#f5cba7", alpha=0.20, label="20% band")
ax2.axhline(1.0, color="black", lw=1.0)
ax2.set_xticks([])
ax2.set_ylabel("theory / experiment", fontsize=11)
ax2.set_title("All 13 observables fall inside the 20% band", fontsize=12)
ax2.set_ylim(0.75, 1.25)
ax2.legend(fontsize=9, loc="upper right")
ax2.grid(alpha=0.25)
plt.tight_layout()
plt.savefig(r"D:\让DeepSeek写的小说\ZGFT_数据对比图2.png", dpi=180)

print("max |dev| = %.2f%%" % max(abs(d) for d in dev))
print("mean |dev| = %.2f%%" % np.mean([abs(d) for d in dev]))
print("inside 10%%: %d / %d" % (sum(1 for d in dev if abs(d) <= 10), len(dev)))
print("inside 20%%: %d / %d" % (sum(1 for d in dev if abs(d) <= 20), len(dev)))
