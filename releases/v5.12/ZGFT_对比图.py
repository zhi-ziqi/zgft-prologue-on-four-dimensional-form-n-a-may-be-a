import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

names = ["E0", "rms", "P_D", "Q", "eta", "a_t", "a_s",
         "A_S", "r0_t", "sigma_np", "a_c", "mu_d", "R_ch", "r0_s", "A_D"]
dev = [2.3, 2.4, -1.2, -1.6, 4.0, 0.4, 0.1,
       -1.8, -1.9, -0.2, 1.0, -1.2, 1.5, 7.2, 0.0]
kind = ["fit"] * 7 + ["pred"] * 8

order = np.argsort([abs(d) for d in dev])
names_s = [names[i] for i in order]
dev_s = [dev[i] for i in order]
kind_s = [kind[i] for i in order]

colors = ["#c0392b" if k == "fit" else "#2e86c1" for k in kind_s]
fig, ax = plt.subplots(figsize=(10.5, 6.4))
bars = ax.barh(names_s, dev_s, color=colors, edgecolor="black", linewidth=0.6)
ax.axvline(0, color="black", lw=1.0)
for v in (5, -5):
    ax.axvline(v, color="gray", ls="--", lw=1.1)
for v in (10, -10):
    ax.axvline(v, color="#e67e22", ls=":", lw=1.2)
for b, d in zip(bars, dev_s):
    ax.text(d + (0.25 if d >= 0 else -0.25), b.get_y() + b.get_height() / 2,
            "%+.1f%%" % d, va="center", ha="left" if d >= 0 else "right", fontsize=9)
ax.set_xlabel("deviation from experiment (%)", fontsize=11)
ax.set_title("ZGFT nuclear sector: 8 free parameters, 15 observables\n"
             "red = fitted (7), blue = predicted (8); dashed = 5%, dotted = 10%", fontsize=11)
ax.set_xlim(-10, 11)
ax.grid(axis="x", alpha=0.25)
plt.tight_layout()
plt.savefig(r"D:\让DeepSeek写的小说\ZGFT_数据对比图.png", dpi=180)

fig2, ax2 = plt.subplots(figsize=(6.2, 5.8))
ratio = [1.0 + d / 100.0 for d in dev]
cols = ["#c0392b" if k == "fit" else "#2e86c1" for k in kind]
ax2.axhspan(0.95, 1.05, color="#7fb3d5", alpha=0.30, label="5% band")
ax2.axhspan(0.90, 1.10, color="#f5cba7", alpha=0.22, label="10% band")
ax2.axhline(1.0, color="black", lw=1.0)
for i, (r, c) in enumerate(zip(ratio, cols)):
    ax2.scatter(0.0, r, s=70, c=c, edgecolor="black", zorder=3)
ax2.set_xticks([])
ax2.set_xlim(-0.4, 0.4)
ax2.set_ylabel("theory / experiment", fontsize=11)
ax2.set_title("All 15 quantities inside the 10% band", fontsize=12)
ax2.set_ylim(0.88, 1.12)
ax2.legend(fontsize=9, loc="upper right")
ax2.grid(alpha=0.25)
plt.tight_layout()
plt.savefig(r"D:\让DeepSeek写的小说\ZGFT_数据对比图2.png", dpi=180)

print("max |dev| = %.1f%%" % max(abs(d) for d in dev))
print("mean |dev| = %.2f%%" % np.mean([abs(d) for d in dev]))
print("fit max = %.1f%%, pred max = %.1f%%" % (max(abs(d) for d, k in zip(dev, kind) if k == "fit"),
                                                max(abs(d) for d, k in zip(dev, kind) if k == "pred")))
print("inside 5%%: %d/15, inside 10%%: %d/15" % (sum(1 for d in dev if abs(d) <= 5),
                                                 sum(1 for d in dev if abs(d) <= 10)))
