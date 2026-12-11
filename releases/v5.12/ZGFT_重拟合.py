import numpy as np

HBARC = 197.32698
MN = 938.919
MU = MN / 2
K = 2 * MU / HBARC ** 2
RMIN = 0.357
RC = 0.55
CN = np.sqrt(8.0)


def tshape(r, RT):
    x = r / RT
    return (1.0 + 3.0 / x + 3.0 / x ** 2) * np.exp(-x) / x * (1.0 - np.exp(-(r / RC) ** 2))


def triplet(p, dr=0.06, rmax=40.0):
    A, S0, B, S1, C1, R1, C2, R2 = p
    r = RMIN + dr * np.arange(1, int((rmax - RMIN) / dr))
    n = len(r)
    vc = -A * np.exp(-r / S0) / r + B * np.exp(-r / S1) / r
    te = C1 * tshape(r, R1) + C2 * tshape(r, R2)
    vdd = vc - 2.0 * te
    aSD = CN * te
    H = np.zeros((2 * n, 2 * n))
    for i in range(n):
        H[i, i] = 2.0 / dr ** 2 + K * vc[i]
        H[n + i, n + i] = 2.0 / dr ** 2 + K * vdd[i] + 6.0 / r[i] ** 2
        H[i, n + i] = H[n + i, i] = K * aSD[i]
    for i in range(n - 1):
        H[i, i + 1] = H[i + 1, i] = -1.0 / dr ** 2
        H[n + i, n + i + 1] = H[n + i + 1, n + i] = -1.0 / dr ** 2
    e, v = np.linalg.eigh(H)
    us = v[:n, 0]
    ud = v[n:, 0]
    nrm = np.sqrt(np.sum(us ** 2 + ud ** 2) * dr)
    us, ud = us / nrm, ud / nrm
    E = e[0] / K
    PD = np.sum(ud ** 2) * dr
    Q = np.sum(r ** 2 * (us * ud - ud ** 2 / (2 * np.sqrt(2)))) * dr / np.sqrt(50)
    ms = np.sum(us ** 2) * dr
    rms = np.sqrt(np.sum(us ** 2 * r ** 2) * dr / ms)
    inv, rat = [], []
    for RR in (10, 16, 22, 28, 34):
        j = int((RR - RMIN) / dr)
        inv.append(1.0 / r[j])
        rat.append(ud[j] / us[j])
    eta = np.polyfit(np.array(inv), np.array(rat), 2)[-1]
    kap = np.sqrt(2 * MU * abs(E)) / HBARC
    mask = (r > 10) & (r < 34)
    AS = np.mean(np.abs(np.exp(kap * r[mask]) * us[mask]))
    r0 = (1.0 - 2.0 * kap / AS ** 2) / kap
    at = 1.0 / (kap * (1.0 - 0.5 * r0 * kap))
    return E, PD, Q, rms, eta, AS, r0, at


def singlet_as(p, dr=0.005, rmax=400.0):
    A, S0, B, S1 = p[0], p[1], p[2], p[3]
    r = RMIN + dr * np.arange(0, int((rmax - RMIN) / dr))
    V = -A * np.exp(-r / S0) / r - 3.0 * B * np.exp(-r / S1) / r
    u = np.zeros(len(r))
    u[0], u[1] = 0.0, dr
    for i in range(1, len(r) - 1):
        u[i + 1] = 2 * u[i] - u[i - 1] + dr * dr * K * V[i] * u[i]
    m = (r > 0.9 * rmax) & (r < rmax)
    s = np.gradient(u, dr)
    return float(np.mean(r[m] - u[m] / s[m]))


TG = np.array([-2.224, 3.94, 0.058, 0.2859, 0.0256, 5.42, -23.719])
SC = np.array([2.224, 3.94, 0.058, 0.2859, 0.0256, 5.42, 23.719])


def chi(p):
    for i in (0, 1, 2, 3, 5, 7):
        if p[i] <= 0:
            return 1e6
    try:
        E, PD, Q, rms, eta, AS, r0, at = triplet(p)
        a_s = singlet_as(p)
    except Exception:
        return 1e6
    if not np.isfinite(E) or E > -0.05 or not np.isfinite(a_s):
        return 1e6
    v = np.array([E, rms, PD, Q, eta, at, a_s])
    return float(np.sum(((v - TG) / SC) ** 2))


def nelder(simp, fn, it):
    simp = np.array(simp, float)
    vals = np.array([fn(s) for s in simp])
    for _ in range(it):
        idx = np.argsort(vals)
        simp, vals = simp[idx], vals[idx]
        cen = simp[:-1].mean(axis=0)
        xr = cen + (cen - simp[-1])
        fr = fn(xr)
        if fr < vals[0]:
            xe = cen + 2 * (cen - simp[-1])
            fe = fn(xe)
            simp[-1], vals[-1] = (xe, fe) if fe < fr else (xr, fr)
        elif fr < vals[-2]:
            simp[-1], vals[-1] = xr, fr
        else:
            xc = cen + 0.5 * (simp[-1] - cen)
            fc = fn(xc)
            if fc < vals[-1]:
                simp[-1], vals[-1] = xc, fc
            else:
                simp[1:] = simp[0] + 0.5 * (simp[1:] - simp[0])
                vals[1:] = [fn(s) for s in simp[1:]]
    idx = np.argsort(vals)
    return simp[idx[0]], vals[idx[0]]


b0 = np.array([148.2715, 0.7746, 18.3325, 0.9037, -9.2424, 1.4807, 1611.9495, 0.2801])
simp = [b0]
for k in range(len(b0)):
    d = np.zeros(len(b0))
    d[k] = max(abs(b0[k]) * 0.04, 0.005)
    simp.append(b0 + d)
b, v = nelder(simp, chi, 90)
print("chi=%.5f" % v)
print(np.round(b, 4))
for dr in (0.06, 0.04, 0.025):
    E, PD, Q, rms, eta, AS, r0, at = triplet(b, dr)
    print("dr=%.3f E0=%.4f rms=%.3f P_D=%.3f%% Q=%.4f eta=%.4f a_t=%.3f" % (dr, E, rms, 100 * PD, Q, eta, at))
E, PD, Q, rms, eta, AS, r0, at = triplet(b, 0.02)
a_s = singlet_as(b)
sig = np.pi * (3 * at ** 2 + a_s ** 2) * 0.01
ac = (3 * at + a_s) / 4
MUP, MUN = 2.793, -1.913
mu = MUP + MUN - 1.5 * PD * (MUP + MUN - 0.5)
Rp, Rn2 = 0.8414, -0.1161
Rch = np.sqrt(0.25 * rms ** 2 + Rp ** 2 + Rn2)
print("%-10s %10s %10s %8s" % ("obs", "theory", "exp", "dev%"))
rows = [("E0", E, -2.224), ("rms", rms, 3.94), ("P_D%", 100 * PD, 5.8),
        ("Q", Q, 0.2859), ("eta", eta, 0.0256), ("A_S", AS, 0.8846),
        ("r0_t", r0, 1.753), ("a_t", at, 5.419), ("a_s", a_s, -23.719),
        ("sigma_np", sig, 20.491), ("a_c", ac, -1.866), ("mu_d", mu, 0.85744),
        ("R_ch", Rch, 2.128)]
mx = 0
for nm, t, g in rows:
    d = 100 * (t - g) / abs(g)
    mx = max(mx, abs(d))
    print("%-10s %10.4f %10.4f %+7.1f" % (nm, t, g, d))
print("max=%.1f%%" % mx)
