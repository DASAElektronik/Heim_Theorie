"""Independent scalar equations for the 887848b comparison, eps = +1.

All energies in MeV. The historical H013/H014 reconstructions are separate.
See 03_notes/WESSEL_SOURCES_2026-12-14.md for formula and data sources.
"""
from functools import cache
from math import comb, e, exp, floor, log, pi, sqrt
from typing import NamedTuple

LIGHT, PLANCK, GRAVITY, MEV_KG = 299792458, 6.6260693e-34, 6.6742e-11, 5.609588357e29
HBAR = PLANCK / (2*pi)
MU = pi**0.25 * (3*pi*GRAVITY*HBAR)**(1/3) * sqrt(HBAR/(3*LIGHT*GRAVITY))
OFFSETS = {1: (3, 3, 2, 1), 2: (24, 31, 34, 15)}


def eta(q, k):
    return pi / (pi**4 + (4+k)*q**4)**0.25


def theta(x):
    return 5*x + 2*sqrt(x) + 1


X = eta(1, 0)
R, TH = sqrt(X), theta(X)
D = (1-R)/(1+R)
PLUS = X**(-11/6) * (1-TH*sqrt(2*X)*(2*D/X)**2) - 1
MINUS = X*(1+PLUS)-1
UNIT = MU * MEV_KG * PLUS
CHARGE = 4 * MU * MEV_KG * MINUS


def small_alpha():
    # The port uses the product correction, distinct from the manuscript profiles.
    def term(s):
        return s*(1-s)/(1+s)
    y = 9*TH*(1-term(sqrt(eta(1, 1)))*term(sqrt(eta(1, 2))))/(2*pi)**5
    return y/sqrt((1+sqrt(1-4*y*y))/2)


ALPHA = small_alpha()


class Coefficients(NamedTuple):
    n1: float
    n2: float
    n3: float
    n4: float
    n5: float
    n6: float

    @property
    def weights(self):
        return self.n1, 1.5*self.n2, self.n3/2


@cache
def coefficients(k, q):
    """Absolute q. Includes the explicit q in the second exponent term."""
    i, _, _, s = OFFSETS[k]
    H, z = sum(OFFSETS[k]), 2**(k*k)
    a, b = H+(-1)**k*k*z/2, H-2*k-1
    t, y, h = eta(q, k), eta(q, 1), eta(1, k)
    factor, u = 1-MINUS/PLUS, 2*pi*e
    first = pi*(1-t)/(1+sqrt(y))*(1-u*y*factor*(1-R)**2/theta(y))
    second = 4*q*(1-R)**2/(3*u)*(1.5*u*u*(1+sqrt(y))/(TH*(1-X))-1)
    n3 = 2*exp((k-1)*(1-first)-second)/k
    g = (8/X-6)*factor
    n5 = g+8*k*(k-1)*z*a*(g*(1-sqrt(t))/(1+sqrt(t)))**2
    n6 = 64*k*X*s*factor*D**2/(u*TH)*(
        sqrt(k/h)*(k*k-1)*a*(q-(1-q)*b/(i*sqrt(h)))+(-1)**(k+1))
    return Coefficients((1+sqrt(t))/2, 2/(3*t), n3, 4*(1+q*(k-1))/k, n5, n6)


def constants(k):
    H = sum(OFFSETS[k])
    return H, 3*H/(k*k*(2*k-1))


@cache
def weight(k, P, Q, h, charge):
    """Weight W(0), including the four separate contributions to Y for h=0."""
    q = abs(charge)
    H, B = constants(k)
    j, l, t = comb(P, 2), comb(P, 3), comb(Q, 3)
    v, g = (2-k), (k-1)
    diff = P-Q
    a = 1+B+k*(Q*Q+1)*t
    b = B*(1-t*(1-l))+6/k
    if h:
        a -= v*(B-1)-3*diff*(H-2-2*q)+1
        b -= (Q*(B-7*k)+diff*(4+(B+1)*(1-q)))/2-g*(3*q-1)
        y = R*(4*(2-R)-pi*e*R*(1-X))*(1+g*e*R/k)
        y += 5*(1-q)*(4*B+P+Q)/(2*k+(-1)**k)
    else:
        a -= v*(3*(2-q)*j-Q*(3*(P+Q)+q))
        a -= g*(k*(P+1)*j+(1+B*(k+diff)/k)*(1-j)*(1-t)-q*(1-q)*t)
        b -= v*(P*(B/2+q+2)-Q*(B/2-3-16*q))
        w = (2-charge)*((B+q-charge)/2+3*charge)-(B+2)*(1-q)/4
        b -= g*(1-t)*((B-2)*(1+1.5*diff)/4-B*(1-q)/2-j*w)
        b += l*(2*(1+charge)+(2-q)*(3*(1-q)+charge-q)/2
                -q*(1-q)*(B-4)/4-(B-2)/4+B*(1-q)/2)
        y = (P-1)*(P-2)*(2*(H+2)/(k*k)+v/(2*pi))
        y += j*(1-t)*(q*B*(B+2*diff)/2+g*(
            P*(P+2)*B+(P+1)**2-q*(1+charge)*(k*(P*P+1)*(B+2)+(P*P+P+1)/4)
            -q*(1-charge)*(B+P*P+1)))
        y += (1-j)*(1-t)*(diff*(H+2)+P*(5*B*(1+q)*Q+
              k*g*(k*(P+Q)**2*(H+3*k+1)*(1-q)-(B+6*k)/2)))
        y += l*(2-q)*Q*(charge*(B+2*Q+1)+q*(1-charge)*(2*k+1)/(2*k)
                         +(1-q)*(Q*Q+2*B+1))
    c = 4*B*y/(2*B+y)-1/(B+4)
    exponent = v*(1-Q-j)+(a+k**3*(b+c/(4*B))/(4*H))/(4*B)
    i, m, p, _ = OFFSETS[k]
    base = i**3+m*m+p*exp(g)/k+exp((1-2*k)/3)-g*H
    scale = 8*H*base/(v+8*H*g)
    return scale*exp(exponent)*(1-X)**(v*Q*(1-h))+sqrt(2)*diff*(1-j)*(1-t)*(1-R)**2


@cache
def excitation(k, P, h, charge):
    """The project's (14a,b) coefficients at epsilon=+1. Q enters W, not a or b."""
    _, B = constants(k)
    q, g, t = abs(charge), k-1, eta(abs(charge), k)
    j, l = comb(P, 2), comb(P, 3)
    a2 = ALPHA**2
    T = 1
    if h:
        T += 4*ALPHA*(B+k+1)*(1+5*a2)/((1-a2)*(1-5*a2))-2*(3*ALPHA/(4*pi))**2
        T -= q*(pi/2-1-a2*pi*e*(1+R)/(2*(1-6*a2)))
    a = (P*P*(1-g/4)/k+g*(pi*l/4-eta(1, 1)*j))/(T*t**2.5)
    extra = 3/e+q*(8+t)+4*pi*e*(1-h)*(1-3*pi*q/(5*e*t))/R
    corr = 1+sqrt(pi)*g+P*extra/k**3
    corr -= 2*g*j*(3-P)*(2*e*(X+t)+pi*e*q/(3*R))
    corr += 8*pi*e*h*g*(e/R-q/sqrt(e))/R
    C = pi*(1-R)**2*corr + 2*e*h*q*(2-k)*(1-X)**2/X**2
    t12 = eta(1, 2)
    inner = (1+R)/2*(1+0.75*eta(1, 1)*t12*l*g)+g*(theta(t12)/TH-8*j/(P*P+1))
    return a, ALPHA*TH*(P*P+1)*inner/(16*t**2.5)-C


def shift(k, P, Q, charge):
    c = coefficients(k, abs(charge))
    return UNIT*(P*(-1)**(P+Q)*(P+Q)*c.n5+Q*(P+1)*c.n6)+CHARGE*abs(charge)


def energy(c, u, v, w, d):
    """Shifted polynomial in MeV before Phi, charge and ground self-coupling."""
    return UNIT*(c.n1*(u*(u+1))**2+c.n2*v*(v+1)*(2*v+1)+c.n3*w*(w+1)+4*d)


def beta(k):
    return (2*k-1)/(3*OFFSETS[k][3])


def decompose(k, q, t, *, port_ground=False):
    """Strict sign changes with no projection of an out-of-range last residual.

    Only lifetime ground states use the port's +0.01 truncation and its special cases.
    """
    a, b, c = coefficients(k, q).weights
    if t <= 0:
        return None, t
    margin = .01 if port_ground else 0
    u = int((t/a)**(1/3)+margin)
    if not port_ground:
        while a*(u+1)**3 <= t:
            u += 1
        while a*u**3 > t:
            u -= 1
    rest = t-a*u**3
    v = int(sqrt(rest/b)+margin)
    rest -= b*v**2
    w = int(rest/c+margin)
    rest -= c*w
    if not port_ground and not 0 < rest <= 1:
        return None, rest
    d = int(-log(rest)/beta(k)+margin) if rest > 0 else int(c*w+margin)
    if rest > 1:
        w -= 1
        d += int(c*w)
    return (u, v, w, d), rest
