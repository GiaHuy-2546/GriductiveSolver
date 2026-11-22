"""Difficulty windows per tier, calibrated on the ORIGINAL week measured with hardness() (analysis/_section4.md):
Mon..Sun mean_easiest 1.21 1.26 1.11 1.37 1.42 1.42 1.16, ge2 .21 .26 .11 .32 .37 .32 .16, n3 0 0 0 1 1 2 0,
mean_width 3.16 2.21 2.0 2.11 2.0 3.0 2.84, cells3 (max) 0 0 0 4 6 9 0."""
T = {  # tier -> (mean_easiest, ge2, n3, mean_width) windows
    "easy":      ((1.12, 1.30), (0.10, 0.30), (0, 0), (2.0, 3.4)),
    "medium":    ((1.10, 1.40), (0.10, 0.36), (0, 1), (2.0, 3.4)),
    "hard":      ((1.30, 1.52), (0.27, 0.42), (0, 2), (2.0, 3.4)),
    "nightmare": ((1.10, 1.30), (0.10, 0.30), (0, 0), (2.5, 3.6)),   # Sunday: 1.16 / .16 / 0 / 2.84, ~75% criminals
}


T3 = {  # a 3x3 board has only 8 deduction steps: windows are shifted accordingly
    "hard": ((1.25, 1.55), (0.25, 0.50), (0, 2), (1.6, 3.4)),
    "nightmare": ((1.10, 1.35), (0.10, 0.35), (0, 0), (1.8, 3.6)),
}


def accept_fn(tier, size):
    (m0, m1), (g0, g1), (n0, n1), (w0, w1) = (T3 if size == 3 and tier in T3 else T)[tier]

    def out(x, lo, hi):
        return max(0.0, lo - x, x - hi)

    def accept(h, p):
        dist = out(h["mean_easiest"], m0, m1) * 3 + out(h["ge2"], g0, g1) * 2 + out(h["n3"], n0, n1) * 0.25 + out(h["mean_width"], w0, w1) * 0.3
        return -dist, dist == 0
    return accept
