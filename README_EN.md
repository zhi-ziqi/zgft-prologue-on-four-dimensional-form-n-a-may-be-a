# ZGFT — Ziqi Geometry Field Theory

[中文版 README](README.md)

**An Introduction to ZGFT: On Four-Dimensional Form, N + a May Be a**

### Abstract

ZGFT (Ziqi Geometry Field Theory) proposes a framework based on discrete
spacetime and a complex stretch matrix. The current V5.12 edition discusses
comparisons between its gravity model and general relativity across different
regimes, along with nuclear, spin-coupling, and tensor forces described through
matrix deformations. V5.1 and earlier releases are retained for version
history. The theory and numerical results are claims of the proposed model
and have not been independently validated.

**Keywords:** discrete spacetime; complex stretch matrix; finite differences;
gravity; comparison with general relativity; nuclear force; tensor force;
spin coupling

## Contents

| File | Description |
|---|---|
| `README.md` | Chinese README |
| `releases/v5.12/ZGFT_CN.tex`, `releases/v5.12/ZGFT_EN.tex` | V5.12 Chinese and English manuscripts |
| `releases/v5.12/ZGFT.pdf`, `releases/v5.12/ZGFTCH.pdf` | V5.12 paper PDFs |
| `releases/v5.12/ZGFT_重拟合.py` | V5.12 refitting script |
| `releases/v5.12/ZGFT_对比图.py` | V5.12 data-comparison plotting script |
| `releases/v5.12/ZGFT_引力三区.py`, `releases/v5.12/ZGFT_引力三区对比.png` | V5.12 gravity-regime script and figure |
| `releases/v5.12/ZGFT_数据对比图.png` | V5.12 data-comparison figure |
| `releases/v5.1/ZGFT_CN.tex`, `releases/v5.1/ZGFT_EN.tex` | V5.1 Chinese and English manuscripts (historical) |
| `releases/v5.1/ZGFT.pdf`, `releases/v5.1/ZGFT_EN.pdf` | V5.1 Chinese and English paper PDFs |
| `releases/v5.1/ZGFT_几何八参.py` | V5.1 geometry eight-parameter script |
| `releases/v5.1/ZGFT_真预测检验.py` | V5.1 prediction-check script |
| `releases/v5.1/ZGFT_引力三区.py`, `releases/v5.1/ZGFT_引力三区对比.png` | V5.1 gravity-regime script and figure |
| Other files in `releases/v5.1/` | V5.1 paper figures and related materials |
| `releases/v5/ZGFT.pdf`, `releases/v5/ZGFT_EN.pdf` | V5 Chinese and English paper PDFs (the English PDF is named `ZGFT.E N.pdf` on Zenodo) |
| `releases/v5/ZGFT_引力三区.py` | V5 gravitational-regime calculation script |
| `releases/v5/ZGFT_对比图.py` | V5 data-comparison plotting script |
| `releases/v5/ZGFT_引力三区对比.png`, `releases/v5/ZGFT_数据对比图.png` | V5 paper figures |
| `ZGFT_CN.tex`, `ZGFT_EN.tex` | v4.8 Chinese and English manuscripts (historical) |
| `ZGFT_文字版.txt` | v4.9 text edition (historical) |
| `ZG_治梓琪几何_引论_在四维形上N_a或许为a (2).pdf` | v4.9 Chinese paper PDF (historical) |
| `ZG_治梓琪几何_引论_在四维形上N_a或许为a (3).pdf` | v4.8 Chinese paper PDF (historical) |
| `ZGFT_引力三区.py`, `ZGFT_引力三区对比.png` | v4.9 gravitational-regime script and figure (historical) |
| `ZGFT_单纯形.py` | v4.9 nuclear-parameter fitting script (historical) |
| `证明_验证报告.md` | Chinese numerical verification report |
| `Verification_Report.md` | English translation of the numerical verification report |
| `ZGFT_检测.py`, `ZGFT_检测.png`, `ZGFT_求解.py`, `ZGFT_自旋.py` | v4.5 scripts and figure (historical) |

## Earlier v4.5 model notes

The following equations and results describe the earlier v4.5 model, not V5.
Its microscopic forward differences were:

    Δ₊f(x)  = (f(x+a) − f(x)) / a
    Δ₊₊f(x) = (f(x+2a) − 2f(x+a) + f(x)) / a²

The stretch variables are complex, \(k_j \in \mathbb{C}\), and are assembled
into the 4×4 matrix \(k^4\). The proposed gravitational field equation is

    Δ₊₊(Z) = Σ hₙ·k⁴ₙ·a⁴ = C ,   hₙ = χρₙ/b ,   χ = 8πG/c⁴

where the real part of \(C\) represents gravitational strength and its
imaginary part represents the quantum phase.

The proposed nuclear potential is

    V(aᵣ) = 1/(2 − k⁴a/aᵣ) · [ W·exp(−(aᵣ/(k⁴a))²)·k⁴a/aᵣ
                             − W₁·exp(−aᵣ/(2k⁴a))·k⁴a/aᵣ ]

    W ≈ 2070 MeV ,  W₁ ≈ 927 MeV ,  k⁴a = 0.5 fm

## Earlier v4.5 numerical checks

The historical `ZGFT_检测.py` checked:

- **Scale:** \(k^4 a_\mathrm{Planck} = 0.5\ \mathrm{fm}\) requires
  \(k^4 \approx 3.09 \times 10^{19}\).
- **Potential:** \(V(a) = +200\ \mathrm{MeV}\), with a repulsive core and a
  well minimum near 0.85 fm.
- **Deuteron:** \(E_0 = -2.224\ \mathrm{MeV}\), matching the stated
  experimental value, with a single bound state.

The comparison curve uses the Malfliet–Tjon potential
(\(V_R = 1438.7228\ \mathrm{MeV\,fm}\), \(\mu_R = 3.11\ \mathrm{fm}^{-1}\),
\(V_A = 626.8932\ \mathrm{MeV\,fm}\), \(\mu_A = 1.550\ \mathrm{fm}^{-1}\)).

## Earlier v4.5 model limitations

- Spin was not implemented in v4.5, so its singlet channel could not be produced
  (the stated experimental values are \(a_s = -23.7\ \mathrm{fm}\) and
  \(a_t = +5.42\ \mathrm{fm}\)).
- Its deuteron radius was about 8% larger than the experimental value.
- The weak force was not included in that version.

## Build

Compile the current V5.12 manuscripts from `releases/v5.12/`:

    xelatex ZGFT_CN.tex
    xelatex ZGFT_EN.tex

The root-level TeX files are archived earlier versions.

## License

CC BY 4.0

## Zenodo Versions

| Version | Description | DOI |
|---|---|---|
| **V5.12 (current, 2026-12-10)** | Current release | [10.5281/zenodo.25050336](https://doi.org/10.5281/zenodo.25050336) |
| **V5.1 (previous, 2026-12-05)** | Earlier release | [10.5281/zenodo.24853813](https://doi.org/10.5281/zenodo.24853813) |
| **V5 (previous, 2026-12-03)** | Earlier release | [10.5281/zenodo.24774866](https://doi.org/10.5281/zenodo.24774866) |
| **v4.9 (previous, 2026-11-28)** | Earlier release | [10.5281/zenodo.24615368](https://doi.org/10.5281/zenodo.24615368) |
| **v4.5 (previous, 2026-11-22)** | Earlier release | [10.5281/zenodo.24433229](https://doi.org/10.5281/zenodo.24433229) |

**Concept DOI (for citing this project and its latest version):** [10.5281/zenodo.23914598](https://doi.org/10.5281/zenodo.23914598)

## Author

Ziqi Zhi (治梓琪), 2026
