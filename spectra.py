"""Independent real-space and Fourier tests of the stripe comparisons."""

from math import pi
import numpy as np
from scipy.integrate import quad
from scipy.special import j1


def interaction(mu, x, L):
    # Images on a circle; no matrix inversion.
    z = np.abs(x)
    return (np.exp(-mu * z) + np.exp(-mu * (L - z))) / (2 * mu * (-np.expm1(-mu * L)))


def level(mu, f, P):
    a = np.tanh(mu * P * f / 2)
    b = np.tanh(mu * P * (1 - f) / 2)
    return a * b / (mu * (a + b))


def tension(mu, f, P):
    a = mu * P * f / 2
    b = mu * P * (1 - f) / 2
    u, v = np.tanh(a), np.tanh(b)
    T = u * v / (u + v)
    scaled_derivative = (v * v * a / np.cosh(a) ** 2 + u * u * b / np.cosh(b) ** 2) / (
        u + v
    ) ** 2
    return 2 * (T - scaled_derivative) / mu**3


def test():
    j = 0
    worst = 0
    gap = 1.0e9
    for periods in [1, 2, 4, 9]:
        for f in [0.08, 0.34, 0.5, 0.76]:
            P = 1.7
            L = P * periods
            pos = P * (np.repeat(np.arange(periods), 2) + np.tile([0, f], periods))
            sign = (-1.0) ** np.arange(2 * periods)
            for mu in [0.25, 0.8, 3.0, 8.0]:
                a0 = level(mu, f, P)
                A = tension(mu, f, P)
                # Fourier representation differentiated in squared screening.
                k = np.arange(1, 5001)
                ref = (
                    8
                    / P
                    * np.sum(
                        (1 - np.cos(2 * pi * f * k))
                        / (mu**2 + (2 * pi * k / P) ** 2) ** 2
                    )
                )
                assert abs(A - ref) < 1.0e-11
                for r in [0.0, 0.37, 1.0, 3.4]:
                    w = np.hypot(mu, r)
                    B = interaction(w, pos[:, None] - pos[None, :], L)
                    B *= sign[:, None] * sign[None, :]
                    e = np.linalg.eigvalsh(B)
                    worst = max(worst, abs(e[0] - level(w, f, P)))
                    eig = A * r * r + 4 * (e - a0)
                    if r > 0:
                        gap = min(gap, eig[0])
                        assert eig[0] > 0
                    else:
                        assert abs(eig[0]) < 1.0e-12 and eig[1] > 0
                    j += 1
    print(
        "wall matrices",
        j,
        "largest level discrepancy",
        worst,
        "least positive sampled transverse value",
        gap,
    )
    assert worst < 1.0e-12


def droplets():
    # Oblique primitive translations (h,0) and (h/2,7h/8). One disk.
    aspect = 7 / 4
    f = 0.34
    radius = np.sqrt(f * aspect / (2 * pi))
    J = 1 / 17200
    h = 0.05
    for n in [45, 180, 450]:
        k = np.arange(-n, n + 1)
        R = np.hypot(k[:, None], (2 * k[None, :] - k[:, None]) / aspect)
        R = R[R > 0]
        amp = 2 * f * (2 * j1(2 * pi * radius * R) / (2 * pi * radius * R))
        e = 8 * pi * radius / aspect * J / h + np.sum(
            amp**2 * h / (2 * pi * R) * (-np.expm1(-2 * pi * R / h))
        )
        print("primitive cell cutoff", n, "partial energy", e)
    for k in [1.0, 2 / aspect, np.hypot(1.0, 1 / aspect), 5.37]:
        # Integrate the chord lengths of a disk directly.
        value = (
            quad(
                lambda y: np.sin(y) ** 2 * np.cos(2 * pi * k * radius * np.cos(y)),
                0,
                pi,
                epsabs=1.0e-13,
                epsrel=1.0e-13,
            )[0]
            * 8
            * radius**2
            / aspect
        )
        assert (
            abs(value - 4 * radius * j1(2 * pi * radius * k) / (aspect * k)) < 2.0e-13
        )
    print("four chord integrations matched")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    test()
    droplets()
