"""
hill_model.py - the Hill ODE model used by step 6 and step 8 (not run on its own)
=================================================================================
For every gene g of the model network (x_g = 1 means "as at time 0"):

    dx_g/dt = d_g * ( ACT_g * REP_g - x_g )

    ACT_g = [1 + sum_activators a * s^n / (Ka^n + s^n)] / [1 + sum_activators a / (Ka^n + 1)]
            (normalised SUM: any activator can switch g on)
    REP_g = product_repressors (Kr^n + 1) / (Kr^n + s^n)
            (PRODUCT: any repressor can switch g off)
    s = level of the regulator; n = 2; ACT = REP = 1 when every regulator is at 1.

THE INPUT (drug, hormone, cytokine, environment) changes the ACTIVITY E of the
input genes (INPUT_TARGETS in dataset_config.py); E = 1 before the input:
    dE/dt = kE * ( 1 - (1 - E_on) * u(t) - E )      u = 1 input on, u = 0 off
    E_on = activity while the input is on:
           INPUT_ACTION "lower" -> E_on between 0.01 and 0.99 (e.g. tamoxifen on ESR1)
           INPUT_ACTION "raise" -> E_on between 1.01 and 20   (e.g. TNF on NF-kB)
Every edge leaving an input gene uses  x_input * E  instead of x_input.

Parameters (fitted in step 8, log10 except E_on):
    d_g (speed of each gene), a / Ka per activation edge, Kr per repression edge,
    kE (speed of the input effect), E_on (strength of the input effect)
Time is in MODEL TIME UNITS (dataset_config.MODEL_TIME_UNIT data units each);
fixed Runge-Kutta 4 step DT = 1/40 unit. Many parameter sets are simulated at
once (a "batch"), which makes the fitting fast.
"""

import json
import numpy as np

DT = 1 / 40
NH = 2.0


class HillModel:
    def __init__(self, spec):
        if isinstance(spec, str):
            spec = json.load(open(spec))
        self.spec = spec
        self.genes = list(spec["genes"])
        self.G = {g: i for i, g in enumerate(self.genes)}
        self.NG = len(self.genes)
        self.inputs = [self.G[g] for g in spec["input_genes"] if g in self.G]
        if not self.inputs:
            raise SystemExit("None of the input genes is in the model network; check INPUT_TARGETS.")

        self.A = [(self.G[s], self.G[t]) for t, ss in spec["act"].items() for s in ss]
        self.R = [(self.G[s], self.G[t]) for t, ss in spec["rep"].items() for s in ss]
        self.As = np.array([a for a, b in self.A], int)
        self.Rs = np.array([a for a, b in self.R], int)
        self.MA = np.zeros((len(self.A), self.NG)); self.MA[np.arange(len(self.A)), [b for a, b in self.A]] = 1
        self.MR = np.zeros((len(self.R), self.NG)); self.MR[np.arange(len(self.R)), [b for a, b in self.R]] = 1

        lo, hi, names = [], [], []

        def add(labels, low, high):
            lo.extend([low] * len(labels)); hi.extend([high] * len(labels)); names.extend(labels)
        add([f"log10_d_{g}" for g in self.genes], np.log10(0.05), np.log10(40))
        add([f"log10_a_{self.genes[s]}->{self.genes[t]}" for s, t in self.A], -2, 2)
        add([f"log10_Ka_{self.genes[s]}->{self.genes[t]}" for s, t in self.A], -1, 1.5)
        add([f"log10_Kr_{self.genes[s]}-|{self.genes[t]}" for s, t in self.R], -1, 1)
        add(["log10_kE"], -1.5, 1.5)
        if spec["input_action"] == "lower":
            add(["E_on"], 0.01, 0.99)
        else:
            add(["E_on"], 1.01, 20)
        self.lo, self.hi, self.names = np.array(lo), np.array(hi), names
        self.n_par = len(lo)

    def unpack(self, Z):
        Z = np.atleast_2d(Z)
        i = 0

        def take(n):
            nonlocal i
            v = Z[:, i:i + n]; i += n
            return v
        p = dict(d=10 ** take(self.NG), a=10 ** take(len(self.A)), Ka=10 ** take(len(self.A)),
                 Kr=10 ** take(len(self.R)))
        p["kE"] = 10 ** take(1)[:, 0]
        p["E_on"] = take(1)[:, 0]
        return p

    def rhs(self, x, E, u, p, knockout=None):
        s = x.copy()
        s[:, self.inputs] = x[:, self.inputs] * E[:, None]
        P = np.ones_like(x)
        if len(self.A):
            Kn = p["Ka"] ** NH
            xa = s[:, self.As] ** NH
            P = (1 + (p["a"] * xa / (Kn + xa)) @ self.MA) / (1 + (p["a"] / (Kn + 1)) @ self.MA)
        if len(self.R):
            Kn = p["Kr"] ** NH
            P = P * np.exp(np.log((Kn + 1) / (Kn + s[:, self.Rs] ** NH)) @ self.MR)
        if knockout is not None:
            P[:, self.G[knockout]] = 0.0
        dx = p["d"] * (P - x)
        dE = p["kE"] * ((1 - (1 - p["E_on"]) * u) - E)
        return dx, dE

    def simulate(self, Z, schedule, keep=None, knockout=None):
        """schedule = [(model time units, input_on), ...]. keep = model times to record
        (default: every step). Returns times, X (batch, n_t, genes), E (batch, n_t)."""
        p = self.unpack(Z)
        B = p["d"].shape[0]
        u = np.concatenate([np.full(int(round(w / DT)), float(on)) for w, on in schedule])
        steps = np.arange(len(u) + 1) if keep is None else (np.asarray(keep) / DT).round().astype(int)
        slot = {int(k): i for i, k in enumerate(steps)}
        x, E = np.ones((B, self.NG)), np.ones(B)
        X, EE = np.empty((B, len(steps), self.NG)), np.empty((B, len(steps)))
        if 0 in slot:
            X[:, slot[0]], EE[:, slot[0]] = x, E
        for k in range(len(u)):
            k1x, k1e = self.rhs(x, E, u[k], p, knockout)
            k2x, k2e = self.rhs(x + DT / 2 * k1x, E + DT / 2 * k1e, u[k], p, knockout)
            k3x, k3e = self.rhs(x + DT / 2 * k2x, E + DT / 2 * k2e, u[k], p, knockout)
            k4x, k4e = self.rhs(x + DT * k3x, E + DT * k3e, u[k], p, knockout)
            x = np.clip(x + DT / 6 * (k1x + 2 * k2x + 2 * k3x + k4x), 1e-4, 1e4)
            E = np.clip(E + DT / 6 * (k1e + 2 * k2e + 2 * k3e + k4e), 1e-4, 50)
            if k + 1 in slot:
                X[:, slot[k + 1]], EE[:, slot[k + 1]] = x, E
        return steps * DT, X, EE
