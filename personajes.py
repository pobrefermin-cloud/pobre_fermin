# -*- coding: utf-8 -*-
"""Reparto fijo del canal Pobre Fermín. Importar en cada episodio."""
from motor_video import *
def _bigote(s):
    s.forma([(12, -368), (32, -377), (52, -366), (68, -350), (46, -346), (24, -351), (12, -357), (0, -351), (-22, -346), (-44, -350), (-28, -366), (-8, -377)], TINTA, 4, a=1)
def fermin(L, x, y, e=1, **k): L.nico(x, y, e, pijama=True, calcetin=ROJO, extra=_bigote, **k)
def bocadillo(L, x, y, e=1):
    p = lambda P: [(x+a*e, y+b*e) for a, b in P]
    L.forma(p([(-52, -26), (52, -26), (62, 0), (52, 24), (-52, 24), (-62, 0)]), "#d99a4e", 7); L.linea(p([(-54, 0), (54, 0)]), 11*e, "#f4f1de")
    for q in (-30, 0, 30): L.circ(x+q*e, y, 11*e, "#f6d27a", 5)
