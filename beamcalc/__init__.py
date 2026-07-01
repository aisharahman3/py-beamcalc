from dataclasses import dataclass, field

@dataclass
class _Point:
    P: float
    a: float  # distance from left support

@dataclass
class Beam:
    """Simply supported prismatic beam.  Deflections by superposition of
    standard cases (Roark's Formulas, Table 8.1)."""
    length: float
    E: float
    I: float
    point_loads: list = field(default_factory=list)
    udl: float = 0.0

    def add_point_load(self, P, a):
        if not 0 <= a <= self.length:
            raise ValueError("load position outside span")
        self.point_loads.append(_Point(P, a))

    def add_udl(self, w):
        self.udl += w

    def reactions(self):
        L = self.length
        R_b = sum(p.P * p.a for p in self.point_loads) / L + self.udl * L / 2
        R_a = sum(p.P for p in self.point_loads) + self.udl * L - R_b
        return R_a, R_b

    def deflection_at(self, x):
        L, E, I = self.length, self.E, self.I
        d = 0.0
        for p in self.point_loads:
            a, b, P = p.a, L - p.a, p.P
            if x <= a:
                d += P * b * x * (L * L - b * b - x * x) / (6 * L * E * I)
            else:
                d += P * a * (L - x) * (2 * L * x - a * a - x * x) / (6 * L * E * I)
        if self.udl:
            w = self.udl
            d += w * x * (L ** 3 - 2 * L * x * x + x ** 3) / (24 * E * I)
        return d

    def max_deflection(self, samples=400):
        step = self.length / samples
        return max(self.deflection_at(i * step) for i in range(samples + 1))


def section_modulus_rect(b, h):
    return b * h * h / 6.0

def inertia_rect(b, h):
    return b * h ** 3 / 12.0

def bending_stress(M, c, I):
    return M * c / I
