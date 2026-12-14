"""Independent checks for stages 1-15. Rational interval arithmetic, no audit imports."""
import argparse
from dataclasses import dataclass
from fractions import Fraction as F
import json
from math import ceil, floor, isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "05_analysis/early_foundations.json"
GRID = 10**65


@dataclass(frozen=True)
class Box:
    lo: F
    hi: F

    def __post_init__(self):
        if self.lo > self.hi:
            raise ValueError("Reversed interval")

    def __add__(self, value):
        b = box(value)
        return Box(self.lo+b.lo, self.hi+b.hi)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __sub__(self, value):
        return self + (-box(value))

    def __rsub__(self, value):
        return box(value) + (-self)

    def __mul__(self, value):
        b = box(value)
        products = [x*y for x in (self.lo, self.hi) for y in (b.lo, b.hi)]
        return Box(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, value):
        b = box(value)
        if b.lo <= 0 <= b.hi:
            raise ZeroDivisionError("Divisor includes zero")
        return self * Box(F(1)/b.hi, F(1)/b.lo)

    def __rtruediv__(self, value):
        return box(value) / self

    def __pow__(self, n):
        if type(n) is not int or n < 1 or self.lo < 0:
            raise ValueError("Positive integer powers on nonnegative intervals only")
        return Box(self.lo**n, self.hi**n)

    def root(self):
        if self.lo < 0:
            raise ValueError("Negative square root")
        # For x >= 0, floor(sqrt(x)) = isqrt(floor(x)).
        low = isqrt(floor(self.lo*GRID**2))
        high = isqrt(floor(self.hi*GRID**2))
        return Box(F(low, GRID), F(high+1, GRID))

    def digits(self, n=15):
        scale = 10**n
        def fmt(i):
            q, r = divmod(abs(i), scale)
            return ("-" if i < 0 else "")+f"{q}.{r:0{n}}"
        return [fmt(floor(self.lo*scale)), fmt(ceil(self.hi*scale))]

    def disjoint(self, other):
        return self.hi < other.lo or self.lo > other.hi


def box(x):
    return x if isinstance(x, Box) else Box(F(x), F(x))


def printed(s):
    s = s.replace(",", ".")
    radius = F(1, 2*10**len(s.partition(".")[2]))
    return Box(F(s)-radius, F(s)+radius)


def pi_interval():
    """Machin identity. Adjacent partial sums enclose each arctangent."""
    def atan_inv(x):
        total = F(0)
        for i in range(100):
            term = F((-1)**i, (2*i+1)*x**(2*i+1))
            if abs(term) < F(1, GRID*100):
                return Box(min(total, total+term), max(total, total+term))
            total += term
        raise ArithmeticError("Series limit")
    return 16*atan_inv(5)-4*atan_inv(239)


def eta(pi, q, k):
    return (1/(1+(4+k)*(q/pi)**4)).root().root()


def branches(rhs):
    """Bisect t(1-t)=R² on [0,1/2], then use t_large=1-t_small."""
    if not 0 < rhs.lo <= rhs.hi <= F(1, 2):
        raise ValueError("R outside positive branch domain")
    def bracket(r):
        low, high, square = F(0), F(1, 2), r*r
        for _ in range(218):
            mid = (low+high)/2
            if mid*(1-mid) < square:
                low = mid
            else:
                high = mid
        return low, high
    small = Box(bracket(rhs.lo)[0], bracket(rhs.hi)[1])
    return small.root(), (1-small).root()


def alpha_checks(data, pi):
    """Rebuild the four readings without using the earlier model table as a switch."""
    pairs, reciprocal, models = {}, {}, []
    for year, label in [("1982", "inverse"), ("1989", "alpha"), ("1989", "inverse")]:
        p = data["printed"][year]
        a, b = [printed(p[label+"_"+branch]) for branch in ("plus", "minus")]
        if label == "inverse":
            a, b = 1/a, 1/b
        pairs[year+"_"+label] = (10**6*(a**2+b**2-1)).digits(10)
    p = data["printed"]["1989"]
    for sign in ("plus", "minus"):
        reciprocal[sign] = (printed(p["alpha_"+sign])*printed(p["inverse_"+sign])-1).digits(19)
    for name, value in [("mathematical_pi", pi), ("igw1982_printed_pi", box("3.1415926535"))]:
        e, e11, e22 = [eta(value, q, k) for q, k in ((1, 0), (1, 1), (2, 2))]
        s = e.root()
        rho = (e+((1+s)/2)**2)/2
        base = 9*rho/(4*value**5)
        def term(x):
            return x.root()*(1-x.root())/(1+x.root())
        for model, q, k in [("1982_source_literal", 2, 1), ("1982_printed_alpha_fit_variant", 1, 2),
                            ("1989_kq_counterfactual", 2, 1), ("1989_source_cross_reference", 1, 2)]:
            e12 = eta(value, q, k)
            if model.startswith("1982"):
                c = term(e11)*term(e12)
            else:
                c = (1+e22)*((1-s)/(1+s))**2/(e*e11*e12)
            small, large = branches(base*(1-c))
            target = printed(data["printed"][model[:4]]["inverse_plus"])
            models.append(dict(pi_profile=name, model=model, q=q, k=k,
                               inverse_plus=(1/small).digits(35), inverse_minus=(1/large).digits(35),
                               inverse_prime=(1/base).digits(18),
                               misses_printed=(1/small).disjoint(target)))
    return dict(square_sum_excess_ppm=pairs, reciprocal_product_minus_one=reciprocal,
                models=models)


def selection(pi, q):
    """Work with a*x, avoiding any division by a in the initial inequality."""
    if type(q) is not int or q < 1:
        raise ValueError("The selection test requires a positive integer q")
    a, e = eta(pi, q, 0), eta(pi, 1, 0)
    v2, q1, q2 = (1+a.root())**2/(4*e), a**2/e.root(), e.root()
    # I: V1 < V2 + Q2 - Q1. III: V1 < V2 + a*Q2 - Q1.
    direct, book = v2+q2-q1, v2+a*q2-q1
    def limit(t):
        # (a*x)^4 = 1 + k q^4 / (pi^4 + 4q^4)
        return (t**4-1)*(4+(pi/q)**4)
    ub, ud = limit(book), limit(direct)
    def max_k(u):
        if ceil(u.lo) != ceil(u.hi):
            raise ArithmeticError("Insufficient resolution at integer boundary")
        return max(0, ceil(u.lo)-1)
    return dict(q=q, B=ub.digits(), D=ud.digits(), max_B=max_k(ub), max_D=max_k(ud),
                gap=(direct-book).digits())


def tail():
    """Certificates for integers q >= 5, assuming only 3 < pi < 22/7."""
    e, a, r = F(49, 50), F(9, 20), F(84, 125)
    upper = (1+r)**2/(4*e)+a-a*a
    lower = F(1, 4)+e
    checks = [
        F(81, 85) > e**4, F(7, 5)**2 < 2, F(22, 49) < a, a < e/2,
        a < r**2, upper < 1,
        # sqrt(a)/2 > a²/sqrt(e0) follows from 4 a³ < e0.
        4*a**3 < e, lower**4 > F(9, 4),
    ]
    if not all(checks):
        raise ArithmeticError("Tail proof failed")
    return dict(q_min=5, aB_upper=str(upper), aD_lower=str(lower), all_k_through=5)


def round8(value):
    """Nearest with ties up for positive inputs. Reject unresolved last digits."""
    def rounded(x):
        return floor(x*10**8+F(1, 2))
    if value.lo < 0 or rounded(value.lo) != rounded(value.hi):
        raise ArithmeticError("Unresolved 8-place rounding")
    q, remainder = divmod(rounded(value.lo), 10**8)
    return f"{q}.{remainder:08d}"


def sixth_root(value):
    # All eta inputs used here are between zero and one.
    def bracket(y):
        lo, hi = F(0), F(1)
        if not lo < y <= hi:
            raise ValueError("eta outside (0,1]")
        for _ in range(220):
            mid = (lo+hi)/2
            if mid**6 <= y:
                lo = mid
            else:
                hi = mid
        return lo, hi
    return Box(bracket(value.lo)[0], bracket(value.hi)[1])


def intermediate_rounding(pi):
    """Post hoc diagnostic, H013 pp. 10-15 and Appendix B. Keep inputs in q,k order."""
    rows = []
    profiles = ("final_only", "eta_only", "eta_and_root")
    limits = json.loads((ROOT / "04_reconstruction/alpha_audit/order_limit_inputs.json").read_text("utf-8"))
    coeff = {(q, k): (n1, n2) for k, q, n1, n2, _ in limits["coeff"]}
    def add(key, q, k, target, values):
        rows.append(dict(quantity=key, q=q, k=k, printed=target,
                         **dict(zip(profiles, map(round8, values), strict=True))))
    for q, k, eta_str, theta_str in [(1, 0, "0.98998964", "7.93991266"),
                                    (1, 1, "0.98756399", "7.92534503"),
                                    (1, 2, "0.98516776", "7.91095114"),
                                    (2, 2, "0.84242385", "7.04779227")]:
        exact = eta(pi, q, k)
        e = box(round8(exact))
        root = box(round8(e.root()))
        cases = [(exact, exact.root()), (e, e.root()), (e, root)]
        terms = [(x, s, 5*x+2*s+1) for x, s in cases]
        add("eta", q, k, eta_str, [x for x, _, _ in terms])
        add("theta", q, k, theta_str, [t for _, _, t in terms])
        if k:
            n1, n2 = coeff[q, k]
            add("N1", q, k, n1, [(1+s)/2 for _, s, _ in terms])
            add("N2", q, k, n2, [2/(3*x) for x, _, _ in terms])
        else:
            add("inverse_alpha_prime", q, k, "137.03803013", [(2*pi)**5/(9*t) for _, _, t in terms])
            def coupling(x, s, t):
                return sixth_root(x)*(1-t*(2*(1-s)/(x*(1+s)))**2*(2*x).root())
            for sign, power, target in [("plus", 2, "0.01832211"), ("minus", 1, "0.00812835")]:
                add("mass_alpha_"+sign, q, k, target,
                    [coupling(x, s, t)/x**power-1 for x, s, t in terms])
    return rows


def calculate():
    data = json.loads((ROOT / "04_reconstruction/alpha_audit/inputs.json").read_text("utf-8"))
    pi = pi_interval()
    e = eta(pi, 1, 0)
    limit = 4*((1/(4*e)+e.root())**4-1)
    return dict(pi=pi.digits(55), alpha=alpha_checks(data, pi), eta22=eta(pi, 2, 2).digits(),
                selection=[selection(pi, q) for q in range(1, 13)],
                rounding=intermediate_rounding(pi), tail=tail(), limit_D=limit.digits())


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = cli.parse_args()
    payload = json.dumps(calculate(), ensure_ascii=False, indent=2)+"\n"
    if args.write:
        OUT.write_text(payload, encoding="utf-8", newline="\n")
    elif OUT.read_text("utf-8") != payload:
        raise SystemExit("Independent calculation differs")
    print("OK", OUT.name)
