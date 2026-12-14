"""S012, revision 887848b. Shifted coordinates u,v,w,d = K - 1.

The lattice is a mass search, not a forward generation from N.
See 03_notes/WESSEL_TESTS_2026-12-14.md for sources and conventions.
"""
from functools import lru_cache
import json
from pathlib import Path
from typing import NamedTuple

import numpy as np

if __package__:
    from . import heim_extended as eq
else:
    import heim_extended as eq

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "04_reconstruction/alpha_audit"
NOMINAL = (60, 70, 70, 40)
PASSED = (60, 40, 70, 40)


def read(stem):
    return json.loads((INPUT / (stem + ".json")).read_text(encoding="utf-8"))


class Grid(NamedTuple):
    u: np.ndarray
    v: np.ndarray
    w: np.ndarray
    lo: np.ndarray
    hi: np.ndarray
    base: np.ndarray


@lru_cache(maxsize=12)
def grid(k, q, caps, local=False, signed=False):
    """Keep contiguous intervals of the last index per admissible prefix."""
    a, b, rho = (c := eq.coefficients(k, q)).weights
    i, j, l, s = (0, 0, 0, 0) if signed else eq.OFFSETS[k]
    U, V, W, D = caps
    u, v, w = np.ogrid[i:U, j:V, l:W]
    room = np.minimum(a*(3*u*u+3*u+1)-b*v**2, b*(2*v+1))-rho*w
    keep = room > 0
    if local:
        keep &= (b*v*(v+1)*(2*v+1) <= 6*a*u**3) & (rho*w*(w+1) <= 2*b*v*v)
    u, v, w = np.nonzero(keep)
    u, v, w = u+i, v+j, w+l
    lo = np.full_like(u, s)
    hi = np.full_like(u, D-1)
    if local:
        # Count d values ruled out by the strict last residual condition.
        bounds = np.exp(-eq.beta(k)*np.arange(1, D+1))
        lo = np.maximum(lo, D-np.searchsorted(bounds[::-1], np.minimum(rho, room[keep])))
        hi = np.minimum(hi, np.floor(rho*w).astype(int))
        u, v, w, lo, hi = (z[lo <= hi] for z in (u, v, w, lo, hi))
    return Grid(u, v, w, lo, hi, eq.energy(c, u, v, w, 0))


def publish(stem, data, write):
    path = ROOT / "05_analysis" / (stem + "_results.json")
    payload = json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False)+"\n"
    if write:
        path.write_text(payload, encoding="utf-8", newline="\n")
    elif path.read_text(encoding="utf-8") != payload:
        raise SystemExit(f"Stored {stem} results differ")
