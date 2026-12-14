"""Independent ground-state lifetime calculation, fixed comparison data from 887848b."""
import argparse
import json
from math import comb, e, fsum, log10, pi, prod, sqrt
from pathlib import Path

if __package__:
    from . import heim_extended as eq
else:
    import heim_extended as eq

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "04_reconstruction/alpha_audit/wessel_inputs.json"
OUTPUT = ROOT / "05_analysis/extended_lifetime_results.json"
BETA0 = 2*eq.ALPHA*eq.D**2/(pi*e)
FACTOR = eq.eta(2, 2)*prod((1-sqrt(eq.eta(1, k)))**2 for k in range(3))


def family(k, P, Q, h, x):
    """Integer parity form of the two structure signs (eps=+1)."""
    parity = (-1)**(Q*comb(P, 2))
    C = 2*parity*(P*(-1)**(Q*h)+Q*(-1)**(Q*Q*(k-1)))*(k+h-1)/(k*(1+h))
    qx = ((P-2*x)*(1-Q*h*(2-k))+k-1-Q*(1+h)*(2-k)+C)/2
    if not qx.is_integer() or not C.is_integer():
        raise ValueError("This audit only covers the integral reference cases")
    return int(C), int(qx)


def coupling(k, P, Q, h, q, zones, W, *, factors=(1, 1, 1)):
    """Ground self-coupling; the fourth root and pi/e ratios are inherited assumptions."""
    H, B = eq.constants(k)
    i, j, l, s = eq.OFFSETS[k]
    p, sig = zones[2]-l, zones[3]-s
    # Independent multipliers for the three constants in the S012 sweep.
    root = 2**.25
    U = (P*P+1.5*(P-Q)+P*(1-q)+4*h*B*(1-Q)/(3-2*q)
         +(k-1)*(P+2*Q-4*pi*(P-Q)*(1-q)/root*factors[2]))
    U *= 2**(k+P+Q+h)/eq.eta(q, k)**2
    outer = eq.coefficients(k, q).n4*p*p*zones[3]/((1+p*p)*sqrt(1+sig*sig))
    extra = P*(P-2)**2*(j-i)*sqrt(eq.eta(1, 2))*(pi/e)**2
    return (outer*(root*factors[0]-4*B*U/W) + extra*factors[1]*(1+h*(1-q)/(2*eq.ALPHA*eq.TH))
            - (P+1)*comb(Q, 3)/eq.ALPHA)


def multiplier(k, P, Q, h, C, charge):
    q = abs(charge)
    # The unexpanded expression for P=3 subtracts nearly identical floating numbers.
    if P == 3:
        denom = 3*sqrt(2)*(1+4*q*q*(q-1)*(2*q+1))
        return -eq.X*BETA0*(1-eq.R)**4*P**(2+charge)*(P-1)**comb(q, 2)/denom
    return 1-(1-q)*(P-1)**2*(3-P)*(1+P-Q-C*P/2)*(1+BETA0*(-1)**k)/3


def b_terms(k, P, Q, h, C, charge, omega_ratio):
    H, B = eq.constants(k)
    q, j, l = abs(charge), comb(P, 2), comb(P, 3)
    if k == 1:
        b1 = P*(7+6*(1-q)*(C-j)-2*q*(1-j))+h*Q*((3*(k+P+Q+h)-1)*B+1)
    else:
        numerator = (q-charge-2)*Q+C*P+2*(P+1)-(1-q)*P*(P-3)*(4*B-6+P)/(1+P**3-P)
        b1 = (1-h)*numerator/2
    b1 -= l*(q-charge)
    # Keep both occurrences of c/omega visible. No change to (14) or to N3.
    free = (B*(5*B+3)+(2*H-3)/(P+1)
            + C**k*(1-q)*(B*(3*B+2*H+2)+H+.5)
            - Q*(B*(2*B+2*H-1)+H/2+3)
            + h*q*(3*B**2+B-2.5)*(k-Q))
    iso = 8*B+1-q*(5*B-(2*H+1)*(1+2*l-Q)+2)
    spin = -j*(P*P*(P+Q)**2*iso+H*(1-q))
    cubic = (B-omega_ratio)**2*(P-1)*(P-2)*(P-3)*(-1)**k
    baryon = (Q-q)*(1-q+B*q)*(3*(H+B)+pi*e/eq.X-q/4)*(P+1)**3
    baryon += h*((-1)**(1-q)*(7*H*B+3*(H+B)-2.5)+(1-q)*(H*(3*B-4)+B+3.5))
    pair = Q*j*((2-q)*(1+charge)*(B*(H+2)/2+omega_ratio)+2.5*H*B+3*H-(B+5)/(P+1))
    triple = -2.5*H**2*l*(q*(1+pi*(2-q)*eq.eta(2, 2)/3)*B-(2-q)*(1-q))
    return b1, fsum((free, spin, cubic, (k-1)*baryon, pair, triple))


def lifetime(entry, omega_ratio):
    name, eps, k, P, Q, h, x, _, reference = entry
    if eps != 1 or reference <= 0:
        raise ValueError("Expected a positive comparison time and eps=+1")
    C, charge = family(k, P, Q, h, x)
    q = abs(charge)
    W = eq.weight(k, P, Q, h, charge)
    zones, _ = eq.decompose(k, q, W, port_ground=True)
    n, m, p, sig = [v-i for v, i in zip(zones, eq.OFFSETS[k])]
    phi = coupling(k, P, Q, h, q, zones, W)
    mass = (eq.energy(eq.coefficients(k, q), *zones)+eq.shift(k, P, Q, charge)+eq.UNIT*phi)
    power = 2-k+C+2*k*Q-h*P+comb(Q, 3)+(P-1)*(P-2)*(P-3)/k
    if not power.is_integer():
        raise ArithmeticError("Ambiguous parity")
    b1, b2 = b_terms(k, P, Q, h, C, charge, omega_ratio)
    y = multiplier(k, P, Q, h, C, charge)*(phi+(-1)**int(power)*(1+phi)*(b1+b2/W))
    occupation = abs(n)+abs(m)+abs(p)*BETA0
    seconds = (192*eq.PLANCK*sum(eq.OFFSETS[k])*y
               / ((mass/eq.MEV_KG)*eq.LIGHT**2*FACTOR*sum(zones)*occupation))
    ratio = seconds/reference
    return dict(name=name, charge=charge, occupation=[n, m, p, sig], W=W, mass_MeV=mass,
                phi=phi, b1=b1, b2=b2, y=y, seconds=seconds, reference_s=reference,
                ratio=ratio, within_3=1/3 <= ratio <= 3,
                within_half_decade=ratio > 0 and abs(log10(ratio)) < .5,
                within_12_percent=abs(ratio-1) <= .12)


def calculate():
    data = json.loads(INPUT.read_text(encoding="utf-8"))
    report = {}
    for value in (.75, 1.0):
        rows = [lifetime(r, value) for r in data["ground"] if r[-1] > 0]
        counts = {key: sum(r[key] for r in rows) for key in
                  ("within_3", "within_half_decade", "within_12_percent")}
        report[str(value)] = dict(counts=counts, rows=[
            {k: (float(format(v, ".11g")) if isinstance(v, float) else v)
             for k, v in row.items()} for row in rows])
    return report


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    result = calculate()
    payload = json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False)+"\n"
    if cli.parse_args().write:
        OUTPUT.write_text(payload, encoding="utf-8", newline="\n")
    elif OUTPUT.read_text(encoding="utf-8") != payload:
        raise SystemExit("Stored lifetime results differ")
    print({value: r["counts"] for value, r in result.items()})
