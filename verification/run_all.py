#!/usr/bin/env python3
"""Exact rational identities and deterministic finite numerical checks.

No third-party dependencies. These checks verify constructions and selected
finite identities, not the universal adaptive converses or novelty.
"""
from fractions import Fraction as F
from math import asin, cos, expm1, fsum, gamma, log, log1p, pi, sin, sqrt
from random import Random


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def close(actual, expected, atol=1e-11, label="numeric check"):
    require(abs(actual - expected) <= atol,
            f"{label}: {actual!r} vs {expected!r}, tolerance {atol}")


def probabilities(alpha, n, interface):
    """Classical random stopping law; alpha may be a Fraction or float.

    Return weights for K=1,...,n; survivals for K>=1,...,n; P(K>n).
    """
    a = alpha / 2
    tail = F(1) if isinstance(alpha, F) else 1.0
    weights, survs = [], []
    for k in range(1, n + 1):
        survs.append(tail)
        hazard = alpha / (k + a) if interface == "coherent" else a / k
        w = tail * hazard
        weights.append(w)
        tail -= w
    return weights, survs, tail


def check_exact_recurrences():
    # Rational arithmetic: no roundoff in any of these checks.
    for alpha in (F(1, 10), F(1, 2), F(1), F(3, 2), F(19, 10)):
        a, n = alpha / 2, 160
        w, q, q_next = probabilities(alpha, n, "coherent")
        v, r, r_next = probabilities(alpha, n, "specimen")
        require(sum(w) + q_next == 1 and sum(v) + r_next == 1,
                "normalization with unprocessed tail")
        for k in range(1, n + 1):
            j = k - 1
            require(0 < w[j] < q[j] and 0 < v[j] < r[j],
                    "positive weights and residual survival")
            require((k + a) * w[j] == alpha * q[j],
                    "coherent exact survival/weight identity")
            if k < n:
                require(w[j + 1] / w[j] == (k - a) / (k + 1 + a),
                        "coherent Fourier-weight recurrence")
                require(q[j + 1] / q[j] == (k - a) / (k + a),
                        "coherent survival recurrence")
                require(v[j + 1] / v[j] == (k - a) / (k + 1),
                        "specimen Sibuya-weight recurrence")
                require(r[j + 1] / r[j] == (k - a) / k,
                        "specimen survival recurrence")
        if alpha == 1:
            require(all(qk == F(1, 2*k - 1) for k, qk in enumerate(q, 1)),
                    "cusp survival 1/(2k-1)")
            require(all(wk == F(2, (2*k-1)*(2*k+1))
                        for k, wk in enumerate(w, 1)),
                    "cusp Fourier weight 2/(4k^2-1)")
            require(q_next == F(1, 2*n+1), "cusp terminal survival")
        else:
            require(sum(q) == (a - (n + a) * q_next) / (alpha - 1),
                    "coherent finite truncated mean identity")
        require(sum(r) == n * r_next / (1 - a),
                "specimen finite truncated mean identity")
    print("PASS: exact rational weights, hazards, recurrences, tails, finite means, alpha=1.")


def calibration(alpha):
    # C0 = mean sin^alpha(theta) on [0,pi], by beta integral.
    return sqrt(pi) * gamma((alpha + 2) / 2) / (2 * gamma((alpha + 1) / 2))


def any_success(p, k):
    if p <= 0:
        return 0.0
    if p >= 1:
        return 1.0
    return -expm1(k * log1p(-p))


def check_truncation():
    # Selected angles, including near-null inputs and both endpoints.
    thetas = [0.0, 1e-7, 1e-3, 0.025, 0.1, 0.3, 0.7, pi/2,
              2.5, pi, -0.2, -1.7, 4.1, 7.3]
    close(calibration(1.0), pi/4, label="alpha=1 scale")
    count = 0
    for alpha in (0.1, 0.5, 1.0, 1.5, 1.9):
        c = calibration(alpha)
        require(0.5 < c < 1.0, "valid output thinning probability")
        for n in (1, 5, 32, 256, 1024):
            w, _, qtail = probabilities(alpha, n, "coherent")
            v, _, rtail = probabilities(alpha, n, "specimen")
            for theta in thetas:
                p = sin(theta)**2
                f = c * abs(sin(theta))**alpha
                coherent = fsum(wk * sin(k*theta)**2 for k, wk in enumerate(w, 1))
                specimen = c * fsum(vk * any_success(p, k)
                                    for k, vk in enumerate(v, 1))
                # Cut off at round n and report zero if K>n, not postselection.
                require(-2e-10 <= f - coherent <= qtail + 2e-10,
                        "coherent truncation discrepancy")
                require(-2e-10 <= f - specimen <= c * rtail + 2e-10,
                        "specimen truncation discrepancy")
                count += 1
    print(f"PASS: {count} deterministic parameter/cap cases for target and discarded-tail error bounds.")


def truncated_moment(survivals, exponent):
    return fsum(q * (k**exponent - (k-1)**exponent)
                for k, q in enumerate(survivals, 1))


def check_scaling():
    """Finite sanity checks of construction's asymptotic tails and moments."""
    n = 2**16
    for alpha in (0.5, 1.0, 1.5):
        a = alpha / 2
        for interface, power, constant in (
            ("coherent", alpha, gamma(1+a)/gamma(1-a)),
            ("specimen", a, 1/gamma(1-a)),
        ):
            _, surv, tail = probabilities(alpha, n, interface)
            # Tail P(K>n) at index n+1. Test the analytic gamma-ratio coefficient.
            estimate = tail * (n+1)**power
            require(abs(estimate/constant-1) < 3e-4, "tail asymptotic coefficient")
            m1, m2 = truncated_moment(surv[:n//2], power), truncated_moment(surv, power)
            predicted = power * constant * log(2)
            require(abs((m2-m1)/predicted - 1) < 5e-4,
                    "dyadic increase of critical moment")
            mean = fsum(surv)
            if power < 1:
                predicted_mean = constant/(1-power)*n**(1-power)
                # Slow convergence near the critical exponent is allowed.
                require(abs(mean/predicted_mean-1) < 0.08,
                        "power-law truncated mean")
            elif power == 1:
                close(mean, fsum(1/(2*k-1) for k in range(1, n+1)),
                      atol=1e-9, label="harmonic mean")
            else:
                exact_mean = a/(alpha-1)
                require(0 <= exact_mean-mean < 0.02, "finite limiting mean")
            print(f"  alpha={alpha:g}, {interface:8s}: "
                  f"tail@{n}={tail:.8g}, E[min(K,N)]={mean:.8g}, "
                  f"critical dyadic increment={m2-m1:.8g}")
    print("PASS: finite scaling checks against analytic leading tail/moment constants.")


# Minimal complex linear algebra, enough for arbitrary-rank projector checks.
def dot(x, y):
    return sum((a.conjugate()*b for a, b in zip(x, y)), 0j)


def norm(x):
    return sqrt(max(0.0, dot(x, x).real))


def add(x, y):
    return [a+b for a, b in zip(x, y)]


def sub(x, y):
    return [a-b for a, b in zip(x, y)]


def scale(s, x):
    return [s*a for a in x]


def unitary_from_columns(columns, x, adjoint=False):
    if adjoint:
        return [dot(c, x) for c in columns]
    return [sum(columns[j][i]*x[j] for j in range(len(columns)))
            for i in range(len(columns))]


def random_unitary_columns(d, rng):
    cols = []
    for _ in range(d):
        x = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(d)]
        # Gram-Schmidt with one re-orthogonalization.
        for _ in range(2):
            for c in cols:
                x = sub(x, scale(dot(c, x), c))
        cols.append(scale(1 / norm(x), x))
    for j, x in enumerate(cols):
        for i, y in enumerate(cols):
            close(dot(x, y), 1 if i == j else 0, label="unitary orthogonality")
    return cols


def project(columns, rank, x):
    coeff = [dot(c, x) if j < rank else 0.0
             for j, c in enumerate(columns)]
    return unitary_from_columns(columns, coeff)


def controlled_grover_test(A, B, rank, k):
    """Direct simulation of the two control branches, with known reflections.

    A† and A are applied on BOTH control branches. Only the reflections
    at the fixed |0> and at the supplied known projector are controlled.
    """
    d = len(A)
    psi = A[0][:]
    p = norm(project(B, rank, psi))**2
    p = max(0.0, min(1.0, p))
    theta = asin(sqrt(p))
    z, o = psi[:], psi[:]  # branch amplitudes without the 1/sqrt(2) factor
    for _ in range(k):
        # Controlled (I - 2Pi), only on the |1> control branch:
        o = sub(o, scale(2, project(B, rank, o)))
        # Both branches receive A†.
        z = unitary_from_columns(A, z, adjoint=True)
        o = unitary_from_columns(A, o, adjoint=True)
        # Controlled (2|0><0| - I):
        o = [o[0]] + [-value for value in o[1:]]
        # Both branches receive A.
        z = unitary_from_columns(A, z)
        o = unitary_from_columns(A, o)
    close(norm(sub(z, psi)), 0.0, atol=1e-10,
          label="uncontrolled oracle pair cancels on |0> branch")
    close(norm(o), 1.0, atol=1e-10, label="Grover branch normalization")
    close(dot(psi, o), cos(2*k*theta), atol=1e-10,
          label="Grover rotation overlap")
    prob = norm(sub(z, o))**2 / 4
    close(prob, sin(k*theta)**2, atol=1e-10,
          label="Hadamard-test probability")
    require(d > 0, "target dimension")


def check_reversible_generalization():
    rng = Random(427003)
    cases = 0
    for d in (2, 3, 5, 8):
        for _ in range(4):
            A = random_unitary_columns(d, rng)
            B = random_unitary_columns(d, rng)
            for rank in (0, 1, d//2, d):
                for k in (1, 2, 3, 8, 19):
                    controlled_grover_test(A, B, rank, k)
                    cases += 1
    # Explicit nontrivial projector with p=0 or 1 rather than just zero/full rank.
    id3 = [[complex(int(i==j)) for i in range(3)] for j in range(3)]
    for A, r in ((id3, 1), ([id3[1], id3[2], id3[0]], 1)):
        for k in (1, 2, 7):
            controlled_grover_test(A, id3, r, k)
            cases += 1
    print(f"PASS: {cases} complex matrix controlled-Grover/Hadamard-test cases, including p=0,1.")


def check_overlap_identity():
    """Finite check of the stopped-copy overlap increment in a direct sum.

    Construct arbitrary normalized stopped/active purifications. A fresh
    specimen is appended only in the active blocks, and a common dummy
    |0> only in the halted blocks. This is not a simulation of all algorithms.
    """
    rng = Random(32191)
    for _ in range(100):
        x = [complex(rng.random()-0.5, rng.random()-0.5) for _ in range(10)]
        y = [complex(rng.random()-0.5, rng.random()-0.5) for _ in range(10)]
        x, y = scale(1/norm(x), x), scale(1/norm(y), y)
        theta = rng.uniform(-pi, pi)
        a = rng.randrange(11)
        # First a coordinates active, rest halted, preserving orthogonal flags.
        xp = [v for u in x for v in (u, 0j)]
        yp = [v for j, u in enumerate(y)
              for v in ((u*cos(theta), u*sin(theta)) if j < a else (u, 0j))]
        close(dot(xp, yp)-dot(x, y),
              (cos(theta)-1)*dot(x[:a], y[:a]), label="copy overlap increment")
    print("PASS: 100 finite stopped-copy overlap identity cases.")


def main():
    check_exact_recurrences()
    check_truncation()
    check_scaling()
    check_reversible_generalization()
    check_overlap_identity()
    print("All construction and finite sanity checks passed.")


if __name__ == "__main__":
    main()
