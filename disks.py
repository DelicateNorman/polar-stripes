"""Rigorous finite-film disk versus every parallel stripe pattern, with tails."""

from flint import arb, ctx
from collections import Counter


def certificate(radius, terms, digits, double=False, badwall=False):
    ctx.prec = digits
    pi = arb.pi()
    f = arb(17) / 50
    aspect = arb(7) / 4
    r = (f * aspect / (2 * pi)).sqrt()
    h = arb(1) / 20
    J = arb(1) / 17200
    assert 2 * r < 1 and 4 * r < (1 + aspect**2).sqrt()
    # Lower bound for all stripe periods, keeping only the first terms.
    A = 4 / pi**3 * sum((pi * f * k).sin() ** 2 / k**3 for k in range(1, terms + 1))
    C = A * (1 - (-4 * pi).exp())
    assert 4 * (J * C).sqrt() < C / 2
    lower = 4 * (J * C).sqrt()
    # Lattice frequency squared in units of 1/49. Both coordinate signs
    # included. Parity selects the two-disk structure factor.
    counts = Counter()
    for i in range(radius + 1):
        for j in range(i % 2, 7 * radius // 4 + 1, 2):
            k = 49 * i * i + 16 * j * j
            if 0 < k <= 49 * radius**2:
                counts[k] += (1 if i == 0 else 2) * (1 if j == 0 else 2)
    mass = arb(0)
    electrostatic = arb(0)
    for k, mult in counts.items():
        w = arb(k).sqrt() / 7
        amp = 4 * r / aspect * (2 * pi * r * w).bessel_j(1) / w
        sq = (2 if double else 1) * mult * amp**2
        mass += sq
        electrostatic += sq / w
    tail = 4 * f * (1 - f) - mass
    assert tail > 0, "Parseval mismatch"
    upper = (2 if badwall else 1) * 8 * pi * r * J / (aspect * h) + h / (2 * pi) * (
        electrostatic + tail / radius
    )
    print(
        "bits cutoff terms modes",
        digits,
        radius,
        terms,
        sum(counts.values()),
        flush=True,
    )
    print("wall and electric upper", upper.str(19), "stripe lower", lower.str(19))
    print(
        "omitted mass",
        tail.str(12),
        "certified margin",
        (lower - upper).str(16),
        flush=True,
    )
    assert lower > upper, "unresolved comparison"
    return lower, upper


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    for args in [(80, 300, 128), (135, 900, 192)]:
        certificate(*args)
    for mutation, reason in [
        (dict(double=True), "Parseval mismatch"),
        (dict(badwall=True), "unresolved comparison"),
    ]:
        try:
            certificate(36, 100, 128, **mutation)
        except AssertionError as exc:
            assert str(exc) == reason
            print("rejected", reason)
        else:
            raise AssertionError("incorrect certificate passed")
