"""Separate structural bounds on excitation from the inverse mass and K_B tests."""
import argparse
from decimal import localcontext
from fractions import Fraction as F
import json
from math import ceil, floor
from statistics import median

if __package__:
    from . import audit_cross_stage as base
else:
    import audit_cross_stage as base

REPORT = base.OUT / "k0_transfer.json"
HALF = F(1, 20000)  # MeV, fixed comparison window of stages 78 and 81
K0 = "KAPPA_0"
fmt = base.fmt


def triangle(n):
    return n*(n+1)//2


def squares(n):
    return n*(n+1)*(2*n+1)//6


def calibration(inputs, delta):
    pairs = []
    for r in delta:
        if r["N"] != 302:
            e, _ = inputs.energy("DELTA_++", r["x"], False)
            pairs.append((F(r["target_MeV"]), inputs.per_step("DELTA_++", e)))
    lo = max((m-HALF)/e for m,e in pairs)
    hi = min((m+HALF)/e for m,e in pairs)
    step = median(m/e for m,e in pairs)
    base.check(len(pairs) == 11 and lo <= step <= hi, "Delta scale")
    return step, lo, hi


class Zones:
    """A,B,C multiply sums of cubes, squares, and integers in E/4."""
    def __init__(self, inputs, family, exact=True):
        self.family, self.exact = family, exact
        k, p, q0, q, _, _ = inputs.states[family]
        base.check(k == 1 and q0 == 0, "chosen mesons only")
        n1, n2, n3 = inputs.constants(family, exact)
        self.A, self.B, self.C = n1, 3*n2/2, n3/2
        base.check(0 < self.C <= 1, "overlapping or adjacent w intervals required")
        self.offset = (-1)**p*p*p*inputs.extra[k,q][0]/4 + q*inputs.minus/inputs.plus
        self.bounds = []
        u = 0
        while 2*inputs.unit*self.A*u**3 <= (p+1)*inputs.ground[family]:
            v = w = 0
            while self.B*squares(v) <= self.A*u**3:
                # The cap on w never decreases as v grows.
                while self.C*triangle(w+1) <= self.B*v*v:
                    w += 1
                self.bounds.append((u,v,w))
                v += 1
            u += 1

    def bands(self):
        """For fixed u,v let w run to its cap and relax exp(-d/3) to (0,1]."""
        for u,v,w in self.bounds:
            low = self.A*u**3+self.B*v*v
            yield low, low+self.C*w+1, [u,v,w]

    def mass_only(self, inputs, raw, scales):
        target = F(raw["target_MeV"])
        step, low, high = scales
        # Scan the union for the entire closed Delta scale interval.
        lo = (target-HALF)/high-self.offset
        hi = (target+HALF)/low-self.offset
        found = []
        for u,v,cap in self.bounds:
            part = self.A*triangle(u)**2 + self.B*squares(v)
            if part > hi or part+self.C*(triangle(cap)+cap) < lo:
                continue
            for w in range(cap+1):
                subtotal = part + self.C*triangle(w)
                # (9d) and the mass window. No K_B constraint in the search.
                first = max(0, ceil(lo-subtotal))
                last = min(floor(self.C*w), floor(hi-subtotal))
                for d in range(first,last+1):
                    x = [u,v,w,d]
                    mass, kb = (subtotal+d+self.offset)*step, self.C*w-d
                    test = base.point(inputs, self.family, raw, x, self.exact)
                    a,b = ((subtotal+d+self.offset)*s-target for s in (low,high))
                    base.check(not test["failed"] and mass == test["per_step"]*step
                               and a <= HALF and b >= -HALF and kb == test["dk"]+raw["target_kb"],
                               "mass solution")
                    found.append(dict(x=x, kb=fmt(kb), error_eV=fmt((mass-target)*10**6),
                                      error_range_eV=[fmt(e*10**6) for e in (a,b)],
                                      at_median=abs(mass-target) <= HALF,
                                      throughout=-HALF <= a and b <= HALF,
                                      in_band=abs(kb-raw["target_kb"]) <= F(1,2)))
        return found


def target(group, n, b):
    return F(group["W"])*(1+F(group["a"])*n/(n+1)+F(b)*n)


def locate(bands, value):
    """Report a containing envelope, or the two closest edges of its complement."""
    left = right = None
    for low, high, cap in bands:
        if low < value <= high:
            return dict(T=fmt(value), gap=False, edges=[fmt(low),fmt(high)], cap=cap)
        if high < value and (left is None or high > left[0]):
            left = high, cap
        if low >= value and (right is None or low < right[0]):
            right = low, cap
    base.check(left and right, "outside the entire scanned range")
    return dict(T=fmt(value), gap=True, edges=[fmt(left[0]),fmt(right[0])],
                caps=[left[1],right[1]])


def neutral_check(zones, raw, step, low, high):
    """K0, N=98. Test an entire scale range, and find the nearest mass at fixed K_B."""
    m, kb = F(raw["target_MeV"]), raw["target_kb"]
    first = ceil((m-HALF)/high-zones.offset)
    last = floor((m+HALF)/low-zones.offset)
    base.check(first == last, "more or fewer than one possible integer")
    errors = [((first+zones.offset)*s-m)*10**6 for s in (low, high)]
    base.check(max(map(abs,errors)) <= HALF*10**6, "not valid for all scales")
    # K_B is integral here, so d = w - kb. Stop once the first
    # contribution alone exceeds the current upper bound on the mass.
    best = None
    for u,v,cap in zones.bounds:
        if best and (triangle(u)**2+zones.offset)*step > m+best[0]:
            break
        for w in range(kb, cap+1):
            t = triangle(u)**2+squares(v)+triangle(w)+w-kb
            item = abs((t+zones.offset)*step-m), t, [u,v,w,w-kb]
            if best is None or item < best:
                best = item
    _, number, x = best
    return dict(required=first, error_range_eV=list(map(fmt,errors)),
                nearest_with_kb=dict(x=x, units=number, error_eV=fmt(((number+zones.offset)*step-m)*10**6)))

def focus(inputs, zones, group, raw, limits, calibration_values):
    n = raw["N"]
    u, v, w, d = raw["forward"]["x"]
    cases = {}
    for key, z in (("exact",zones), ("printed",Zones(inputs,K0,False))):
        _, vmax, wmax = max(row for row in z.bounds if row[0] == u)
        bands = list(z.bands())
        cases[key] = dict(v_max=vmax, w_max=wmax,
                          reserve=fmt(z.A*u**3-z.B*squares(vmax)),
                          excess_next=fmt(z.B*squares(vmax+1)-z.A*u**3),
                          excess_chosen=fmt(z.B*squares(v)-z.A*u**3),
                          forward=locate(bands,target(group,n,group["b"])))
    t = target(group,n,group["b"])
    # The upper endpoint for all u' <= u follows by monotonicity of both caps.
    end = max(high for _,high,cap in zones.bands() if cap[0] <= u)
    start = zones.A*(u+1)**3
    b_lo, b_hi, _ = limits
    probe = [target(group,n,b) for b in (b_lo,b_hi)]
    return dict(boundary=cases, first_rest=fmt(t-u**3), final_rest=fmt(t-u**3-v*v-w),
                after_increment=fmt(t-start), edges=[fmt(end),fmt(start)],
                order_limit_T=list(map(fmt,probe)), limit_in_gap=end < probe[0] <= probe[1] <= start,
                b_edges=[fmt((x/F(group["W"])-1)/n-F(group["a"])/(n+1)) for x in (end,start)],
                mass=neutral_check(zones,raw,*calibration_values))


def calculate():
    with localcontext() as ctx:
        ctx.prec = 60
        inputs = base.Inputs()
        old = base.load("resonance_scale")
        scales = calibration(inputs,old["delta"])
        previous = base.load("cross_stage")["comparison"]["exhaustive"]
        rows = []
        detail = None
        for name, group in old["mesons"].items():
            zones = Zones(inputs,name)
            bands = list(zones.bands())
            for raw in group["rows"]:
                n = raw["N"]
                possible = zones.mass_only(inputs,raw,scales)
                row = dict(family=name,N=n,target_kb=raw["target_kb"],
                           mass_only=[m for m in possible if m["at_median"]],
                           off_median=[m for m in possible if not m["at_median"]])
                for key, slope in (("forward","b"),("fixed","inverse_b")):
                    row[key] = locate(bands,target(group,n,group[slope]))
                rows.append(row)
                if (name,n) == (K0,98):
                    limits = base.load("slope_intervals")["summary"][name]["limit"]
                    detail = focus(inputs,zones,group,raw,limits,scales)
        narrowed = [dict(family=r["family"],N=r["N"],matches=[
            m["x"] for m in r["mass_only"] if m["in_band"]]) for r in rows]
        base.check(narrowed == previous and len(rows) == 22 and detail, "stage 81 comparison")
        return dict(step_keV=fmt(scales[0]*1000), k0_98=detail,
                    counts=dict(forward_gaps=sum(r["forward"]["gap"] for r in rows),
                                fixed_gaps=sum(r["fixed"]["gap"] for r in rows),
                                mass=sum(bool(r["mass_only"]) for r in rows),
                                throughout=sum(any(m["throughout"] for m in r["mass_only"]) for r in rows),
                                some_scale=sum(bool(r["mass_only"]+r["off_median"]) for r in rows),
                                both=sum(bool(r["matches"]) for r in narrowed)),
                    rows=rows)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = cli.parse_args()
    rendered = json.dumps(calculate(), ensure_ascii=False, indent=2)+"\n"
    if args.write:
        REPORT.write_text(rendered, encoding="utf-8", newline="\n")
    elif REPORT.read_text("utf-8") != rendered:
        raise SystemExit("K0 transfer results differ")
    print("OK", REPORT.name)
