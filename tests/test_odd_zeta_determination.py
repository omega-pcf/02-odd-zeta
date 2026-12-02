"""Sections "Odd values" and "Discussion: odd zeta values are not free" (script
sections 3.5 odd values and 6).

The odd values are read as ratios ``zeta(2k+1) = zeta_K(2k+1)/L(2k+1, chi5)``
with ``zeta_K`` taken from its Euler product — the non-tautological form of
the R_PCF determination, since the finite Euler product and the analytic
zeta are computed independently — and the even values as rational multiples
of ``pi^{2k}``.

Script tolerance for the ratios: 1e-5 (the truncation of the Euler product
at 500 primes), checked at k = 1..5 by section 3.5 and repeated at k = 1..4
by section 6; the port runs the union once.
"""

from __future__ import annotations

import mpmath as mp

from oddzeta.constants import DEFAULT_TOL
from oddzeta.harness import assert_close, assert_half_last_digit, euler_product_qsqrt5, l_chi5

# The even values as powers of pi (script section 6), beyond the cited one.
_EVEN_ZETA_IDENTITIES = (
    (4, mp.pi**4 / 90),
    (6, mp.pi**6 / 945),
)


def test_zeta_two_pi_squared_over_six() -> None:
    """zeta(2) = pi^2/6: the even value as a rational multiple of pi.

    Witness id cited by ``src/chapters/02-foundations.tex``.
    """
    assert_close(mp.pi**2 / 6, mp.zeta(2), DEFAULT_TOL, "zeta(2)")


def test_even_zeta_values_match_pi_powers() -> None:
    """zeta(4) = pi^4/90 and zeta(6) = pi^6/945."""
    for s, expected in _EVEN_ZETA_IDENTITIES:
        assert_close(expected, mp.zeta(s), DEFAULT_TOL, f"zeta({s})")


def test_odd_zeta_values_from_euler_product() -> None:
    """zeta(2k+1) = E(500)(2k+1)/L(2k+1, chi5) for k = 1..5.

    The determination the manuscript claims: the Euler product of zeta_K
    divided by the character L-value reproduces the odd zeta value.  Script
    tolerance: 1e-5 (stated both as the odd-value check of section 3.5 and
    as the R_PCF determination of section 6, same comparison).
    """
    for k in (1, 2, 3, 4, 5):
        s = 2 * k + 1
        ratio = euler_product_qsqrt5(s, primes_upto=500) / l_chi5(s)
        assert_close(ratio, mp.zeta(s), mp.mpf("1e-5"), f"zeta({s}) from the Euler quotient")


# The table of ``03-mechanisms:2450`` (``tab:zeta-values``), row by row: the
# three printed columns of the six odd rows and the closed form of the six even
# ones.  The figures are the manuscript's own, copied here so the test owns the
# comparison and the .tex owns the printing.
_EVEN_ZETA_TABLE = (
    (2, mp.pi**2 / 6, "1.6449"),
    (4, mp.pi**4 / 90, "1.0823"),
    (6, mp.pi**6 / 945, "1.0173"),
    (8, mp.pi**8 / 9450, "1.0041"),
    (10, mp.pi**10 / 93555, "1.00099"),
    (12, 691 * mp.pi**12 / 638512875, "1.00025"),
)

_ODD_ZETA_TABLE = (
    # s, zeta_K(s), L(s, chi5), zeta(s)
    (3, "1.02755", "0.85482", "1.20206"),
    (5, "1.00133", "0.96567", "1.03693"),
    (7, "1.00007", "0.99179", "1.00835"),
    (9, "1.000004", "0.99800", "1.00201"),
    (11, "1.0000003", "0.99951", "1.00049"),
    (13, "1.00000002", "0.99988", "1.00012"),
)


def test_zeta_table_values_s2_to_s13() -> None:
    """``03-mechanisms:2450`` -- the twelve rows of the table, recomputed.

    The even column is the closed form *and* ``zeta(s)``; the odd rows are
    the three printed columns recomputed from independent definitions:
    ``L(s, chi5)`` by its Hurwitz sums, ``zeta_K(s) = zeta(s) L(s, chi5)``
    (the Dedekind factorisation the manuscript proves) and ``zeta(s)`` by
    mpmath.  Every figure is reconciled at half of its last printed digit,
    so a figure that only ``zeta(2)``, ``zeta(4)`` and ``zeta(6)`` used to
    cover -- the seven odd values and ``zeta(8)``, ``zeta(10)``,
    ``zeta(12)`` -- is pinned here.
    """
    for s, closed, printed in _EVEN_ZETA_TABLE:
        assert_close(closed, mp.zeta(s), DEFAULT_TOL, f"zeta({s}) against its closed form")
        assert_half_last_digit(float(mp.zeta(s)), printed, f"zeta({s}) of the table")

    for s, zeta_k, ell, zeta_s in _ODD_ZETA_TABLE:
        value = l_chi5(s)
        assert_half_last_digit(float(value), ell, f"L({s}, chi5) of the table")
        assert_half_last_digit(float(mp.zeta(s) * value), zeta_k, f"zeta_K({s}) of the table")
        assert_half_last_digit(float(mp.zeta(s)), zeta_s, f"zeta({s}) of the table")
