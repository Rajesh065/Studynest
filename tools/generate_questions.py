#!/usr/bin/env python3
"""Generates data/<subject>-<grade>.js. Every answer is computed, never typed by hand."""
import json, math, os, random, re
from fractions import Fraction
R = random.Random(2026)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")

def f(x):
    if isinstance(x, float):
        return str(int(round(x))) if abs(x - round(x)) < 1e-9 else ("%.2f" % x).rstrip("0").rstrip(".")
    return str(x)
def fs(x): return str(x.numerator) if x.denominator == 1 else "%d/%d" % (x.numerator, x.denominator)
def build(t, q, c, wr, e):
    wr = [w for w in dict.fromkeys(wr) if w != c][:3]
    if len(wr) < 3: return None
    o = wr + [c]; R.shuffle(o)
    return {"t": t, "q": q, "o": o, "a": o.index(c), "e": e}
def N(t, q, c, unit, e):
    ws = []
    for _ in range(80):
        m = max(2, int(abs(c) * .25) + 2)
        w = c + R.choice([1, -1, 2, -2, 10, -10, R.randint(1, m), -R.randint(1, m)])
        if isinstance(c, float): w = round(w, 2)
        if w != c and (w >= 0 or c < 0): ws.append(f(w) + unit)
        if len(set(ws)) >= 3: break
    return build(t, q, f(c) + unit, ws, e)
def bw(c):
    out = []
    for _ in range(40):
        l = list(c)
        for p in R.sample(range(len(l)), R.choice([1, 1, 2])): l[p] = "1" if l[p] == "0" else "0"
        out.append("".join(l))
    return out
def sup(k): return "⁻" + "".join("⁰¹²³⁴⁵⁶⁷⁸⁹"[int(d)] for d in str(k))

# ---------- Mathematics ----------
HI = [20, 50, 100, 500, 1000, 5000, 10000, 50000, 100000, 100000]
NM = ["Asha", "Ravi", "Meera", "Kiran", "Sara", "Arjun", "Neha", "Imran", "Priya", "Dev", "Lata", "Tom"]
IT = ["pencils", "books", "marbles", "apples", "stickers", "coins", "cards", "pages", "stamps", "balloons"]
def m_add(g):
    h = HI[g-1]; a, b = R.randint(1, h), R.randint(1, h)
    return N("Addition", "What is %d + %d?" % (a, b), a+b, "", "%d + %d = %d." % (a, b, a+b))
def m_sub(g):
    h = HI[g-1]; a = R.randint(2, h); b = R.randint(1, a-1)
    return N("Subtraction", "What is %d − %d?" % (a, b), a-b, "", "%d − %d = %d." % (a, b, a-b))
def m_word(g):
    h = HI[g-1]; n, it = R.choice(NM), R.choice(IT); a = R.randint(5, h); b = R.randint(1, a-1)
    if R.random() < .5: return N("Word problems", "%s has %d %s and gives away %d. How many are left?" % (n, a, it, b), a-b, "", "%d − %d = %d." % (a, b, a-b))
    return N("Word problems", "%s has %d %s and buys %d more. How many now?" % (n, a, it, b), a+b, "", "%d + %d = %d." % (a, b, a+b))
def m_mul(g):
    k = 4 + 2*g; a, b = R.randint(2, k), R.randint(2, k*(1+g//3))
    return N("Multiplication", "What is %d × %d?" % (a, b), a*b, "", "%d × %d = %d." % (a, b, a*b))
def m_div(g):
    k = 4 + 2*g; b, c = R.randint(2, k), R.randint(2, k*3)
    return N("Division", "What is %d ÷ %d?" % (b*c, b), c, "", "%d × %d = %d, so the answer is %d." % (b, c, b*c, c))
def m_frac(g):
    d = R.randint(3, 10+g)
    if R.random() < .5:
        a = R.randint(1, d-2); b = R.randint(1, d-1-a); s = a+b; sym, ex = "+", "Add numerators: %d + %d = %d." % (a, b, s)
    else:
        a = R.randint(2, d-1); b = R.randint(1, a-1); s = a-b; sym, ex = "−", "Subtract numerators: %d − %d = %d." % (a, b, s)
    c = Fraction(s, d)
    ws = [fs(Fraction(s+x, d)) for x in (-2, -1, 1, 2) if s+x > 0] + [fs(Fraction(a+b if sym == "+" else a-b, 2*d))]
    return build("Fractions", "Simplify %d/%d %s %d/%d." % (a, d, sym, b, d), fs(c), ws, ex + " Then reduce %d/%d to %s." % (s, d, fs(c)))
def m_pct(g):
    p = R.choice(range(5, 100, 5)); n = 20*R.randint(1, 10+3*g); c = p*n//100
    if R.random() < .5: return N("Percentages", "What is %d%% of %d?" % (p, n), c, "", "%d × %d ÷ 100 = %d." % (p, n, c))
    return N("Percentages", "A bag costs %d rupees. After a %d%% discount, what is the price?" % (n, p), n-c, " rupees", "Discount = %d, so price = %d − %d = %d." % (c, n, c, n-c))
def m_mean(g):
    v = [R.randint(1, 20+5*g) for _ in range(5)]; v[-1] += (5 - sum(v) % 5) % 5
    return N("Mean and median", "Find the mean of %s." % ", ".join(map(str, v)), sum(v)//5, "", "Sum = %d; %d ÷ 5 = %d." % (sum(v), sum(v), sum(v)//5))
def m_med(g):
    v = R.sample(range(1, 30+5*g), 5); s = sorted(v)
    return N("Mean and median", "Find the median of %s." % ", ".join(map(str, v)), s[2], "", "Sorted: %s. The middle value is %d." % (", ".join(map(str, s)), s[2]))
def m_lin(g):
    x = R.randint(-10, 15); a = R.randint(2, 9); b = R.randint(1, 20); c = a*x+b
    return N("Linear equations", "Solve for x: %dx + %d = %d" % (a, b, c), x, "", "%dx = %d − %d = %d, so x = %d." % (a, c, b, c-b, x))
def m_rect(g):
    l, w = R.randint(2, 10+3*g), R.randint(2, 10+3*g)
    if R.random() < .5: return N("Perimeter and area", "A rectangle is %d cm by %d cm. What is its perimeter?" % (l, w), 2*(l+w), " cm", "2 × (%d + %d) = %d cm." % (l, w, 2*(l+w)))
    return N("Perimeter and area", "A rectangle is %d cm by %d cm. What is its area?" % (l, w), l*w, " cm²", "%d × %d = %d cm²." % (l, w, l*w))
def m_tri(g):
    b = 2*R.randint(2, 5+2*g); h = R.randint(2, 10+2*g)
    return N("Perimeter and area", "A triangle has base %d cm and height %d cm. What is its area?" % (b, h), b*h//2, " cm²", "½ × %d × %d = %d cm²." % (b, h, b*h//2))
def m_circ(g):
    k = R.randint(1, 6+g//2); r = 7*k
    if R.random() < .5: return N("Circles", "Find the area of a circle of radius %d cm (π = 22/7)." % r, 154*k*k, " cm²", "22/7 × %d × %d = %d cm²." % (r, r, 154*k*k))
    return N("Circles", "Find the circumference of a circle of radius %d cm (π = 22/7)." % r, 44*k, " cm", "2 × 22/7 × %d = %d cm." % (r, 44*k))
def m_exp(g):
    a = R.randint(2, 9 if g < 8 else 12); b = R.randint(2, 4 if g < 8 else 5)
    return N("Powers", "What is %d to the power %d?" % (a, b), a**b, "", "%s = %d." % (" × ".join([str(a)]*b), a**b))
def m_hcf(g):
    k = R.randint(2, 12); a, b = k*R.randint(2, 12), k*R.randint(2, 12)
    if R.random() < .5: return N("HCF and LCM", "Find the HCF of %d and %d." % (a, b), math.gcd(a, b), "", "The largest number dividing both is %d." % math.gcd(a, b))
    return N("HCF and LCM", "Find the LCM of %d and %d." % (a, b), a*b//math.gcd(a, b), "", "LCM = %d × %d ÷ HCF(%d) = %d." % (a, b, math.gcd(a, b), a*b//math.gcd(a, b)))
def m_prob(g):
    r, b, gr = R.randint(1, 12), R.randint(1, 12), R.randint(1, 12); t = r+b+gr
    ws = [fs(Fraction(b, t)), fs(Fraction(gr, t)), fs(Fraction(r, b+gr)), fs(Fraction(t-r, t)), fs(Fraction(r+1, t)), fs(Fraction(r, t+1))]
    return build("Probability", "A bag has %d red, %d blue and %d green balls. One ball is picked at random. What is the probability it is red?" % (r, b, gr), fs(Fraction(r, t)), ws, "Favourable = %d, total = %d, so P = %s." % (r, t, fs(Fraction(r, t))))
TR = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (9, 40, 41)]
def m_pyth(g):
    a, b, c = R.choice(TR); m = R.randint(1, 10); a, b, c = a*m, b*m, c*m
    if R.random() < .5: return N("Pythagoras", "A right triangle has legs %d and %d. Find the hypotenuse." % (a, b), c, "", "√(%d² + %d²) = √%d = %d." % (a, b, a*a+b*b, c))
    return N("Pythagoras", "A right triangle has hypotenuse %d and one leg %d. Find the other leg." % (c, a), b, "", "√(%d² − %d²) = %d." % (c, a, b))
def m_ap(g):
    a, d, n = R.randint(-5, 30), R.randint(1, 12), R.randint(5, 40)
    return N("Sequences", "In an arithmetic progression the first term is %d and the common difference is %d. Find term number %d." % (a, d, n), a+(n-1)*d, "", "a + (n − 1)d = %d + %d × %d = %d." % (a, n-1, d, a+(n-1)*d))
def m_aps(g):
    a, d, n = R.randint(1, 20), R.randint(1, 9), 2*R.randint(2, 15); s = n*(2*a+(n-1)*d)//2
    return N("Sequences", "Find the sum of the first %d terms of an AP with first term %d and common difference %d." % (n, a, d), s, "", "Sₙ = n/2 × (2a + (n − 1)d) = %d." % s)
def m_quad(g):
    while True:
        p, q = R.randint(-9, 9), R.randint(-9, 9)
        if p and q and p != q and p+q: break
    s, pr = p+q, p*q; co = "" if abs(s) == 1 else str(abs(s))
    eq = "x² %s %sx %s %d = 0" % ("−" if s > 0 else "+", co, "+" if pr > 0 else "−", abs(pr))
    return N("Quadratic equations", "Find the larger root of %s." % eq, max(p, q), "", "Factorise as (x − %d)(x − %d) = 0, so the roots are %d and %d." % (p, q, p, q))
def m_slope(g):
    m = R.randint(-9, 9); x1 = R.randint(-8, 8); dx = R.randint(1, 8); y1 = R.randint(-8, 8); x2, y2 = x1+dx, y1+m*dx
    return N("Coordinate geometry", "Find the slope of the line through (%d, %d) and (%d, %d)." % (x1, y1, x2, y2), m, "", "(%d − %d) ÷ (%d − %d) = %d." % (y2, y1, x2, x1, m))
def m_dist(g):
    a, b, c = R.choice(TR); m = R.randint(1, 8); x1, y1 = R.randint(-9, 9), R.randint(-9, 9)
    return N("Coordinate geometry", "Find the distance between (%d, %d) and (%d, %d)." % (x1, y1, x1+a*m, y1+b*m), c*m, "", "√((%d)² + (%d)²) = %d." % (a*m, b*m, c*m))
MATH = [(1, 7, m_add), (1, 7, m_sub), (1, 6, m_word), (2, 9, m_mul), (3, 9, m_div), (4, 10, m_frac), (5, 10, m_pct), (6, 10, m_mean), (6, 10, m_med), (6, 10, m_lin),
        (4, 10, m_rect), (5, 10, m_tri), (7, 10, m_circ), (6, 10, m_exp), (5, 10, m_hcf), (7, 10, m_prob), (8, 10, m_pyth), (8, 10, m_ap), (10, 10, m_aps), (9, 10, m_quad), (9, 10, m_slope), (10, 10, m_dist)]

# ---------- Physics (g = 10 m/s²) ----------
def p_speed(g):
    v, t = R.randint(2, 40), R.randint(2, 15); d = v*t; k = R.randint(0, 2)
    if k == 0: return N("Speed, distance, time", "A car travels %d m in %d s. What is its speed?" % (d, t), v, " m/s", "v = d ÷ t = %d ÷ %d = %d m/s." % (d, t, v))
    if k == 1: return N("Speed, distance, time", "A cyclist moves at %d m/s for %d s. How far does she go?" % (v, t), d, " m", "d = v × t = %d × %d = %d m." % (v, t, d))
    return N("Speed, distance, time", "How long does it take to cover %d m at %d m/s?" % (d, v), t, " s", "t = d ÷ v = %d ÷ %d = %d s." % (d, v, t))
def p_dens(g):
    V, r = R.randint(2, 50), R.randint(1, 19)
    if R.random() < .5: return N("Density", "A block of volume %d cm³ has mass %d g. What is its density?" % (V, V*r), r, " g/cm³", "ρ = m ÷ V = %d ÷ %d = %d g/cm³." % (V*r, V, r))
    return N("Density", "A material has density %d g/cm³. What is the mass of %d cm³ of it?" % (r, V), V*r, " g", "m = ρ × V = %d × %d = %d g." % (r, V, V*r))
def p_force(g):
    m, a = R.randint(1, 50), R.randint(1, 20)
    if R.random() < .5: return N("Force and weight", "What force gives a %d kg mass an acceleration of %d m/s²?" % (m, a), m*a, " N", "F = m × a = %d × %d = %d N." % (m, a, m*a))
    return N("Force and weight", "Find the weight of a %d kg object (g = 10 m/s²)." % m, m*10, " N", "W = m × g = %d × 10 = %d N." % (m, m*10))
def p_press(g):
    A, P = R.randint(2, 20), R.randint(5, 200)
    if R.random() < .5: return N("Pressure", "A force of %d N acts on %d m². What is the pressure?" % (A*P, A), P, " Pa", "P = F ÷ A = %d ÷ %d = %d Pa." % (A*P, A, P))
    return N("Pressure", "A pressure of %d Pa acts on %d m². What is the force?" % (P, A), A*P, " N", "F = P × A = %d × %d = %d N." % (P, A, A*P))
def p_work(g):
    F, d, t = R.randint(2, 60), R.randint(2, 40), R.randint(2, 30)
    if R.random() < .5: return N("Work and power", "A force of %d N moves an object %d m. How much work is done?" % (F, d), F*d, " J", "W = F × d = %d × %d = %d J." % (F, d, F*d))
    P = R.randint(5, 100); return N("Work and power", "A machine does %d J of work in %d s. What is its power?" % (P*t, t), P, " W", "P = W ÷ t = %d ÷ %d = %d W." % (P*t, t, P))
def p_ohm(g):
    I, Rr = R.randint(1, 10), R.randint(2, 50); k = R.randint(0, 2)
    if k == 0: return N("Ohm's law", "A current of %d A flows through %d Ω. What is the voltage?" % (I, Rr), I*Rr, " V", "V = I × R = %d × %d = %d V." % (I, Rr, I*Rr))
    if k == 1: return N("Ohm's law", "A %d V supply drives %d A. What is the resistance?" % (I*Rr, I), Rr, " Ω", "R = V ÷ I = %d ÷ %d = %d Ω." % (I*Rr, I, Rr))
    return N("Ohm's law", "A %d V supply is across %d Ω. What current flows?" % (I*Rr, Rr), I, " A", "I = V ÷ R = %d ÷ %d = %d A." % (I*Rr, Rr, I))
def p_mom(g):
    m, v = R.randint(1, 60), R.randint(1, 30)
    return N("Momentum", "Find the momentum of a %d kg body moving at %d m/s." % (m, v), m*v, " kg m/s", "p = m × v = %d × %d = %d." % (m, v, m*v))
def p_suvat(g):
    u, a, t = R.randint(0, 20), R.randint(1, 10), R.randint(1, 10)
    return N("Equations of motion", "A body starts at %d m/s and accelerates at %d m/s² for %d s. What is its final speed?" % (u, a, t), u+a*t, " m/s", "v = u + at = %d + %d × %d = %d m/s." % (u, a, t, u+a*t))
def p_ke(g):
    m, v = 2*R.randint(1, 20), R.randint(1, 20)
    return N("Kinetic energy", "Find the kinetic energy of a %d kg body moving at %d m/s." % (m, v), m*v*v//2, " J", "½ × %d × %d² = %d J." % (m, v, m*v*v//2))
def p_res(g):
    if R.random() < .5:
        a, b, c = R.randint(1, 30), R.randint(1, 30), R.randint(1, 30)
        return N("Circuits", "Resistors of %d Ω, %d Ω and %d Ω are in series. Find the total resistance." % (a, b, c), a+b+c, " Ω", "Series resistances add: %d + %d + %d = %d Ω." % (a, b, c, a+b+c))
    r = 2*R.randint(1, 30); return N("Circuits", "Two identical %d Ω resistors are in parallel. Find the total resistance." % r, r//2, " Ω", "Equal resistors in parallel give R ÷ 2 = %d Ω." % (r//2))
def p_heat(g):
    m, dT = R.randint(1, 10), R.randint(5, 60)
    return N("Heat", "How much heat raises %d kg of water by %d °C (c = 4200 J/kg°C)?" % (m, dT), m*4200*dT, " J", "Q = m c ΔT = %d × 4200 × %d = %d J." % (m, dT, m*4200*dT))
PHYS = [(6, 10, p_speed), (6, 10, p_dens), (7, 10, p_force), (7, 10, p_press), (8, 10, p_work), (9, 10, p_ohm), (9, 10, p_mom), (9, 10, p_suvat), (10, 10, p_ke), (10, 10, p_res), (10, 10, p_heat)]

# ---------- Chemistry ----------
EL = {"H": 1, "C": 12, "N": 14, "O": 16, "F": 19, "Na": 23, "Mg": 24, "Al": 27, "Si": 28, "P": 31, "S": 32, "Cl": 35.5, "K": 39, "Ca": 40, "Fe": 56, "Cu": 63.5, "Zn": 65}
COMP = "H2O CO2 NaCl NH3 CH4 H2SO4 HCl NaOH CaCO3 MgO KOH HNO3 C6H12O6 Na2CO3 CaO Al2O3 Fe2O3 CuSO4 ZnO MgCl2 KCl CaCl2 Na2SO4 NaNO3 KNO3 H2O2 C2H5OH CH3COOH SO2 SO3 NO2 N2O CO CaSO4 K2SO4 MgSO4 NaHCO3 C2H6 C3H8 C4H10 C2H4 C2H2 NH4Cl K2CO3 MgCO3 ZnSO4 CuO FeS ZnS Na2O K2O H3PO4 Na3PO4 CaF2 C12H22O11 C6H6 SiO2 HF".split()
def parse(fm): return [(s, int(n or 1)) for s, n in re.findall(r"([A-Z][a-z]?)(\d*)", fm)]
def mm(fm): return sum(EL[s]*n for s, n in parse(fm))
def sb(fm): return re.sub(r"\d+", lambda m: m.group().translate(str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")), fm)
def masses(fm): return ", ".join("%s = %s" % (s, f(EL[s])) for s in dict.fromkeys(s for s, _ in parse(fm)))
def c_mm(g):
    fm = R.choice(COMP); M = mm(fm)
    if g >= 9 and R.random() < .4:
        n = R.randint(2, 12); return N("Moles", "How many moles are in %s g of %s? (%s)" % (f(M*n), sb(fm), masses(fm)), n, " mol", "n = mass ÷ molar mass = %s ÷ %s = %d mol." % (f(M*n), f(M), n))
    if R.random() < .5:
        n = R.randint(2, 12); return N("Mass from moles", "What is the mass of %d mol of %s? (%s)" % (n, sb(fm), masses(fm)), M*n, " g", "Mass = %d × %s = %s g." % (n, f(M), f(M*n)))
    return N("Molar mass", "Find the molar mass of %s. (%s)" % (sb(fm), masses(fm)), M, " g/mol", "Add the atomic masses: %s g/mol." % f(M))
def c_atoms(g):
    fm = R.choice(COMP); a = sum(n for _, n in parse(fm))
    return N("Atoms in a formula", "How many atoms are in one unit of %s?" % sb(fm), a, "", "Add the subscripts (a missing one means 1): %d atoms." % a)
def c_atom(g):
    k = R.randint(0, 2)
    if k == 0:
        Z = R.randint(1, 30); n = R.randint(0, 40); return N("Atomic structure", "An atom has atomic number %d and mass number %d. How many neutrons does it have?" % (Z, Z+n), n, "", "Neutrons = %d − %d = %d." % (Z+n, Z, n))
    p, q = R.randint(3, 30), R.randint(1, 3)
    if k == 1: return N("Atomic structure", "An ion has %d protons and a charge of +%d. How many electrons does it have?" % (p, q), p-q, "", "A +%d ion has lost %d electrons: %d − %d = %d." % (q, q, p, q, p-q))
    return N("Atomic structure", "An ion has %d protons and a charge of −%d. How many electrons does it have?" % (p, q), p+q, "", "A −%d ion has gained %d electrons: %d + %d = %d." % (q, q, p, q, p+q))
def c_gas(g):
    n = R.randint(1, 40); return N("Gas volume", "What volume do %s mol of gas occupy at STP (22.4 L per mol)?" % f(n/2), round(11.2*n, 1), " L", "V = %s × 22.4 = %s L." % (f(n/2), f(round(11.2*n, 1))))
def c_ph(g):
    k = R.randint(1, 13); v = R.randint(0, 3)
    if v == 0: return N("pH", "What is the pH when [H⁺] = 1 × 10%s mol/L?" % sup(k), k, "", "pH = −log₁₀[H⁺] = %d." % k)
    if v == 1: return N("pH", "A solution has pH %d. What is its pOH?" % k, 14-k, "", "pOH = 14 − %d = %d." % (k, 14-k))
    if v == 2: return N("pH", "What is the pH when [OH⁻] = 1 × 10%s mol/L?" % sup(k), 14-k, "", "pOH = %d, so pH = 14 − %d = %d." % (k, k, 14-k))
    k = R.randint(0, 14); a = "acidic" if k < 7 else "basic" if k > 7 else "neutral"
    return build("pH", "A solution has pH %d. Is it acidic, basic or neutral?" % k, a, [x for x in ["acidic", "basic", "neutral", "cannot be determined"]], "pH below 7 is acidic, 7 is neutral, above 7 is basic.")
CHEM = [(8, 10, c_mm), (8, 10, c_atoms), (8, 10, c_atom), (9, 10, c_gas), (9, 10, c_ph)]

# ---------- Computer Science ----------
WORDS = "python school binary laptop network pixel server keyboard function variable".split()
def s_b2d(g):
    w = R.randint(4, g+1); n = R.randint(2, 2**w-1); b = format(n, "0%db" % w)
    return N("Binary to decimal", "Convert binary %s to decimal." % b, n, "", "Add the place values of each 1 bit: %d." % n)
def s_d2b(g):
    w = R.randint(4, g+1); n = R.randint(2, 2**w-1); b = format(n, "0%db" % w)
    return build("Decimal to binary", "Convert decimal %d to binary using %d bits." % (n, w), b, bw(b), "Subtract powers of 2 from %d: the %d-bit result is %s." % (n, w, b))
def s_h2d(g):
    n = R.randint(16, 16**(2 if g < 9 else 3)-1); return N("Hexadecimal", "Convert hexadecimal %s to decimal." % format(n, "X"), n, "", "Multiply each digit by a power of 16 and add: %d." % n)
def s_d2h(g):
    n = R.randint(16, 16**(2 if g < 10 else 3)-1); c = format(n, "X")
    return build("Hexadecimal", "Convert decimal %d to hexadecimal." % n, c, [format(n+d, "X") for d in (-16, -1, 1, 2, 16, 10, -10)], "Divide by 16 repeatedly and read the remainders upward: %s." % c)
def s_add(g):
    w = R.randint(3, g-1); a, b = R.randint(1, 2**w-1), R.randint(1, 2**w-1); s = format(a+b, "b")
    return build("Binary arithmetic", "Add the binary numbers %s and %s." % (format(a, "b"), format(b, "b")), s, [format(a+b+d, "b") for d in (-2, -1, 1, 2, 4)], "%d + %d = %d, which is %s in binary." % (a, b, a+b, s))
def s_logic(g):
    op = R.choice(["AND", "OR", "XOR"]); w = R.randint(4, g+1); x, y = R.getrandbits(w), R.getrandbits(w)
    r = {"AND": x & y, "OR": x | y, "XOR": x ^ y}[op]; c = format(r, "0%db" % w)
    return build("Logic gates", "What is %s %s %s (bitwise)?" % (format(x, "0%db" % w), op, format(y, "0%db" % w)), c, bw(c), "Apply %s to each pair of bits: %s." % (op, c))
def s_store(g):
    n = R.randint(2, 500); k = R.randint(0, 2)
    if k == 0: return N("Storage units", "How many bits are in %d bytes?" % n, 8*n, "", "1 byte = 8 bits, so %d × 8 = %d." % (n, 8*n))
    if k == 1: return N("Storage units", "How many bytes are in %d KB (1 KB = 1024 bytes)?" % n, 1024*n, "", "%d × 1024 = %d." % (n, 1024*n))
    return N("Storage units", "How many KB are in %d MB (1 MB = 1024 KB)?" % n, 1024*n, "", "%d × 1024 = %d." % (n, 1024*n))
def s_bits(g):
    n = R.randint(3, 16)
    if R.random() < .5: return N("Bit patterns", "How many different values can %d bits represent?" % n, 2**n, "", "2 to the power %d = %d." % (n, 2**n))
    return N("Bit patterns", "What is the largest unsigned number that fits in %d bits?" % n, 2**n-1, "", "2^%d − 1 = %d." % (n, 2**n-1))
def s_loop(g):
    a, c = R.randint(0, 10), R.randint(1, 5); b = R.randint(a+1, a+c*30); n = len(range(a, b, c))
    return N("Loops", "How many times does this loop run?\nfor i in range(%d, %d, %d):\n    print(i)" % (a, b, c), n, "", "range(%d, %d, %d) produces %d values." % (a, b, c, n))
def s_py(g):
    k = R.randint(0, 3); a, b = R.randint(10, 99), R.randint(2, 9)
    if k == 0: w = R.choice(WORDS); return N("Python basics", "What does len('%s') return in Python?" % w, len(w), "", "The string has %d characters." % len(w))
    if k == 1: return N("Python basics", "What is %d // %d in Python?" % (a, b), a//b, "", "// is floor division: %d." % (a//b))
    if k == 2: return N("Python basics", "What is %d %% %d in Python?" % (a, b), a % b, "", "%% gives the remainder: %d." % (a % b))
    b = R.randint(2, 5); return N("Python basics", "What is %d ** %d in Python?" % (a % 10+2, b), (a % 10+2)**b, "", "** is exponentiation.")
def s_bs(g):
    n = R.randint(2, 1000); c = math.ceil(math.log2(n+1)); return N("Algorithms", "A sorted list has %d items. What is the maximum number of steps binary search needs?" % n, c, "", "Worst case = ⌈log₂(%d + 1)⌉ = %d." % (n, c))
def s_net(g):
    p = R.randint(16, 30); return N("Networking", "How many usable host addresses are in an IPv4 network with prefix /%d?" % p, 2**(32-p)-2, "", "2^(32 − %d) − 2 = %d." % (p, 2**(32-p)-2))
CS = [(6, 10, s_b2d), (6, 10, s_d2b), (8, 10, s_h2d), (9, 10, s_d2h), (7, 10, s_add), (7, 10, s_logic), (6, 8, s_store), (6, 10, s_bits), (7, 10, s_loop), (8, 10, s_py), (10, 10, s_bs), (10, 10, s_net)]

def make(key, reg, g, target):
    fns = [fn for lo, hi, fn in reg if lo <= g <= hi]; seen, out, tries = set(), [], 0
    while len(out) < target and tries < target*30:
        tries += 1; it = R.choice(fns)(g)
        if it and it["q"] not in seen: seen.add(it["q"]); out.append(it)
    R.shuffle(out)
    return [dict(id="%s-%d" % (key, i), **x) for i, x in enumerate(out)]

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); total = 0
    for sub, reg, grades, tgt in [("math", MATH, range(1, 11), 4000), ("physics", PHYS, range(6, 11), 2000), ("chemistry", CHEM, range(8, 11), 2000), ("cs", CS, range(6, 11), 2000)]:
        for g in grades:
            key = "%s-%d" % (sub, g); qs = make(key, reg, g, tgt); total += len(qs)
            with open(os.path.join(OUT, key + ".js"), "w", encoding="utf-8") as fh:
                fh.write('window.QB=window.QB||{};\nwindow.QB["%s"]=' % key + json.dumps(qs, indent=2, ensure_ascii=False) + ";\n")
            print(key, len(qs))
    print("total questions", total)
