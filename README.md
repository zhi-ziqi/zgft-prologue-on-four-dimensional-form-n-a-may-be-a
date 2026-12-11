# ZGFT — Ziqi Geometry Field Theory

[English README](README_EN.md)

**ZGFT（治梓琪几何场论）引论：在四维形上 N+a 或许为 a**

### 摘要

ZGFT（治梓琪几何场论）提出一种以离散时空和复数伸缩矩阵为基础的理论框架。当前版本
为 V5.12，讨论引力与广义相对论在不同区域的比较，以及由矩阵形变描述的核力、自旋耦合
和张量力；仓库也保留 V5.1 及更早版本，便于区分和追溯。文中理论与数值结果属于作者提出
的模型，尚不代表已由独立研究验证。

**关键词：** 离散时空；复数伸缩矩阵；有限差分；引力场；广义相对论比较；核力；张量力；自旋耦合

**English summary:** ZGFT (Ziqi Geometry Field Theory) proposes a framework based
on discrete spacetime and a complex stretch matrix. The current V5 edition
compares its gravitational field with general relativity across different
regimes and describes nuclear, tensor, and spin-coupling forces within the same
matrix framework. Earlier files are retained for version history. The theory
and numerical results are claims of the proposed model and have not been
independently validated.

---

## Contents

| File | Description |
|---|---|
| `README_EN.md` | English README |
| `releases/v5.12/ZGFT_CN.tex`, `releases/v5.12/ZGFT_EN.tex` | V5.12 中英文论文稿 |
| `releases/v5.12/ZGFT.pdf`, `releases/v5.12/ZGFTCH.pdf` | V5.12 论文 PDF |
| `releases/v5.12/ZGFT_重拟合.py` | V5.12 重拟合脚本 |
| `releases/v5.12/ZGFT_对比图.py` | V5.12 数据对比图生成脚本 |
| `releases/v5.12/ZGFT_引力三区.py`, `releases/v5.12/ZGFT_引力三区对比.png` | V5.12 引力三区脚本与图 |
| `releases/v5.12/ZGFT_数据对比图.png` | V5.12 数据对比图 |
| `releases/v5.1/ZGFT_CN.tex`, `releases/v5.1/ZGFT_EN.tex` | V5.1 中英文论文稿（历史版本） |
| `releases/v5.1/ZGFT.pdf`, `releases/v5.1/ZGFT_EN.pdf` | V5.1 中文与英文论文 PDF |
| `releases/v5.1/ZGFT_几何八参.py` | V5.1 几何八参数脚本 |
| `releases/v5.1/ZGFT_真预测检验.py` | V5.1 真预测检验脚本 |
| `releases/v5.1/ZGFT_引力三区.py`, `releases/v5.1/ZGFT_引力三区对比.png` | V5.1 引力三区脚本与图 |
| `releases/v5.1/` 中其余文件 | V5.1 论文配图和相关材料 |
| `releases/v5/ZGFT.pdf`, `releases/v5/ZGFT_EN.pdf` | V5 中文与英文论文 PDF（英文 PDF 在 Zenodo 上名为 `ZGFT.E N.pdf`） |
| `releases/v5/ZGFT_引力三区.py` | V5 引力三区计算脚本 |
| `releases/v5/ZGFT_对比图.py` | V5 数据对比图生成脚本 |
| `releases/v5/ZGFT_引力三区对比.png`, `releases/v5/ZGFT_数据对比图.png` | V5 论文配图 |
| `ZGFT_CN.tex`, `ZGFT_EN.tex` | v4.8 中英文论文稿（历史版本） |
| `ZGFT_文字版.txt` | v4.9 文字版（历史版本） |
| `ZG_治梓琪几何_引论_在四维形上N_a或许为a (2).pdf` | v4.9 中文论文 PDF（历史版本） |
| `ZG_治梓琪几何_引论_在四维形上N_a或许为a (3).pdf` | v4.8 中文论文 PDF（历史版本） |
| `ZGFT_引力三区.py`, `ZGFT_引力三区对比.png` | v4.9 引力三区脚本与图（历史版本） |
| `ZGFT_单纯形.py` | v4.9 核力参数拟合脚本（历史版本） |
| `证明_验证报告.md` | 中文数值检验报告 |
| `Verification_Report.md` | English translation of the numerical verification report |
| `ZGFT_检测.py`, `ZGFT_检测.png` | v4.5 数值检验脚本与图（历史版本） |

## Earlier v4.5 model notes

The following equations and results describe the earlier v4.5 model, not V5.
Its microscopic forward differences were:

    Δ₊f(x)  = (f(x+a) − f(x)) / a
    Δ₊₊f(x) = (f(x+2a) − 2f(x+a) + f(x)) / a²

Stretch variables are complex, kⱼ ∈ C, assembled into the 4×4 matrix k⁴.
The gravitational field equation is

    Δ₊₊(Z) = Σ hₙ·k⁴ₙ·a⁴ = C ,   hₙ = χρₙ/b ,   χ = 8πG/c⁴

with the real part of C the gravitational strength and the imaginary part the
quantum phase.

The nuclear potential is

    V(aᵣ) = 1/(2 − k⁴a/aᵣ) · [ W·exp(−(aᵣ/(k⁴a))²)·k⁴a/aᵣ
                             − W₁·exp(−aᵣ/(2k⁴a))·k⁴a/aᵣ ]

    W ≈ 2070 MeV ,  W₁ ≈ 927 MeV ,  k⁴a = 0.5 fm

## Earlier v4.5 numerical checks

The historical `ZGFT_检测.py` checked:

- scale: k⁴·a_Planck = 0.5 fm requires k⁴ ≈ 3.09×10¹⁹
- potential: V(a) = +200 MeV (repulsive core), well minimum near 0.85 fm
- deuteron: E₀ = −2.224 MeV (experimental value), single bound state

Comparison curve: Malfliet–Tjon potential
(V_R = 1438.7228 MeV·fm, μ_R = 3.11 fm⁻¹, V_A = 626.8932 MeV·fm, μ_A = 1.550 fm⁻¹).

## Earlier v4.5 model limitations

- Spin was not implemented in v4.5, so its singlet channel could not be produced
  (experiment gives a_s = −23.7 fm, a_t = +5.42 fm).
- Its deuteron radius was about 8% larger than experiment.
- The weak force was not included in that version.

## Build

Compile the current V5.12 manuscripts from `releases/v5.12/`:

    xelatex ZGFT_CN.tex
    xelatex ZGFT_EN.tex

The root-level TeX files are archived earlier versions.

## License

CC BY 4.0

## Zenodo 版本

| 版本 | 说明 | DOI |
|---|---|---|
| **V5.12（当前版，2026-12-10）** | 当前发布版本 | [10.5281/zenodo.25050336](https://doi.org/10.5281/zenodo.25050336) |
| **V5.1（旧版，2026-12-05）** | 早期发布版本 | [10.5281/zenodo.24853813](https://doi.org/10.5281/zenodo.24853813) |
| **V5（旧版，2026-12-03）** | 早期发布版本 | [10.5281/zenodo.24774866](https://doi.org/10.5281/zenodo.24774866) |
| **v4.9（旧版，2026-11-28）** | 早期发布版本 | [10.5281/zenodo.24615368](https://doi.org/10.5281/zenodo.24615368) |
| **v4.5（旧版，2026-11-22）** | 早期发布版本 | [10.5281/zenodo.24433229](https://doi.org/10.5281/zenodo.24433229) |

**概念 DOI（引用该项目及其最新版本）：** [10.5281/zenodo.23914598](https://doi.org/10.5281/zenodo.23914598)

## Author

Ziqi Zhi (治梓琪), 2026
