# -*- coding: utf-8 -*-
from personajes import *
TITULO = "¿Y si quiebra tu banco? Pobre Fermín"
ESTRUCTURA = "enredo"
DESCRIPCION = ("Fermín lee medio mensaje y sale en calcetines a por sus ahorros. ¿Dónde está de verdad tu dinero?\n\n"
 "Fermín es inventado; los datos, no. No es un consejo financiero.\nVoz y animación generadas con IA.")
FUENTES = ["https://www.fgd.es/", "https://www.cnbc.com/2023/03/28/svb-customers-tried-to-pull-nearly-all-deposits-in-two-days-barr-says.html"]
APORTE = "Cálculo propio: 42.000 millones entre 86.400 segundos, unos 486.000 dólares por segundo."
def movil(L, x, y, e=1, enc=True): L.forma([(x-30*e, y-52*e), (x+30*e, y-52*e), (x+30*e, y+52*e), (x-30*e, y+52*e)], "#bfe3f2" if enc else TINTA, 8, recta=True)
def bolsa(L, x, y):
    L.forma([(x-60, y), (x+60, y), (x+75, y+130), (x-75, y+130)], "#d6eef8", 8, recta=True); L.texto("CONGE", x, y+50, 30, AZUL); L.texto("LADOS", x, y+88, 30, AZUL)
def globo(L, x, y, w, h, lin, tam=62, p=1):
    c = L.c; c.save(); c.translate(x, y); c.scale(max(.01, p), max(.01, p)); L.forma([(-w/2, -h/2), (w/2, -h/2), (w/2, h/2), (-w/2+150, h/2), (-w/2+70, h/2+60), (-w/2+80, h/2), (-w/2, h/2)], BLANCO, 10, recta=True)
    for i, s in enumerate(lin): L.texto(s, 0, (i-(len(lin)-1)/2)*tam*1.2, tam)
    c.restore()
def salon(L):
    L.fondo("#f3d9c4"); L.forma([(-40, 1230), (1120, 1230), (1120, 1960), (-40, 1960)], "#a5673f", 9, recta=True)
    L.rect(700, 560, 270, 250, NOCHE); L.circ(880, 640, 36, "#f4f1de", 0); L.linea([(835, 560), (835, 810)], 9)
    L.forma([(110, 900), (150, 850), (800, 850), (840, 900), (840, 1240), (110, 1240)], VERDE, 10)
def e1(L, t, p):
    salon(L); q = tramo(p, .30, .36); x = 440+(5*math.sin(t*50) if .24 < p < .4 else 0)
    fermin(L, 440, 1262, 1.05, cara="susto" if p > .5 else "feliz", brazos=(75, -40), codo=(45, -60), piernas=(66, 48), rod=(-66, -48), mano=lambda s, a, b: bocadillo(s, a+30, b-16))
    movil(L, x-125, 1075, 1.2)
    if q: globo(L, W/2+20, 360, 900, 250, ["El banco de la plaza", "ha quebrado. CORRE."], 78, rebote((p-.30)/.07))
def calle(L, t, col="#26304f"):
    L.fondo(col); L.circ(900, 230, 60, "#f4f1de", 0)
    for i in range(5):
        x = 1400-((i*340+t*620) % 1700); h = 420+(i*137 % 260); L.rect(x-130, 1230-h, 260, h, ("#4a5784", "#5b4a73", "#3f6079")[i % 3])
        for j in range(4): L.rect(x-70+(j % 2)*90, 1230-h+50+(j//2)*130, 50, 64, "#ffcf87" if (i+j) % 3 else NOCHE, 6)
    L.forma([(-40, 1230), (1120, 1230), (1120, 1960), (-40, 1960)], "#6d7488", 9, recta=True)
def e2(L, t, p):
    calle(L, t); s = math.sin(t*13); av = 60*tramo(p, .4, .6)
    for i in range(3):
        if p < .42+i*.06: continue
        q = math.sin(t*13+i*1.7+1); x = -160+(330-i*165+160)*tramo(p, .42+i*.06, .62+i*.06)
        L.nico(x, 1240, .8-.04*i, ("duda", "susto", "feliz")[i], camisa=(ROJO, VERDE, "#c79be0")[i], rot=10, brazos=(60*q, -60*q), codo=(60, 60), piernas=(48*q, -48*q), rod=(-40, -40), viento=30)
    fermin(L, 620+av, 1240+12*abs(s), 1.15, cara="susto", rot=12, brazos=(70, -60*s), codo=(-10, 60), piernas=(52*s, -52*s), rod=(-38, -38), viento=45, mano=lambda m, a, b: bolsa(m, a+20, b-10))
def e3(L, t, p):
    L.fondo("#dfe7ee"); L.forma([(-40, 1230), (1120, 1230), (1120, 1960), (-40, 1960)], "#8d95a5", 9, recta=True)
    L.rect(560, 420, 420, 810, "#5d8fb3"); L.rect(610, 500, 320, 240, NOCHE); L.rect(650, 900, 240, 40, TINTA, 6); L.texto("CAJERO", 770, 455, 50, BLANCO)
    if p < .42: L.texto("14.000 €", 770, 620, 64, "#9be28f")
    else: L.texto("LÍMITE", 770, 585, 72, ROJO, BLANCO, esc=rebote((p-.42)/.06)); L.texto("superado", 770, 670, 50, BLANCO)
    for i in range(12): L.rect(660+(i % 3)*78, 775+(i//3)*28, 56, 18, "#cfd6de", 4)
    fermin(L, 300, 1240, 1.15, cara="feliz" if p < .42 else "triste", brazos=(100, -20), codo=(20, -10))
    if p > .62: L.texto("¿Y el resto?", 400, 320, 100, TINTA, BLANCO, rot=-.06, esc=rebote((p-.62)/.07))
def e4(L, t, p):
    L.fondo("#ffe2b8"); L.forma([(-40, 1230), (1120, 1230), (1120, 1960), (-40, 1960)], "#c98a5a", 9, recta=True)
    q = tramo(p, .02, .10)
    if p < .42:
        L.rect(300, 640, 480, 590, BLANCO); L.forma([(250, 640), (540, 420), (830, 640)], ROJO, 10, recta=True); L.rect(470, 960, 140, 270, "#a5673f"); L.rect(340, 740, 120, 120, "#bfe3f2"); L.rect(620, 740, 120, 120, "#bfe3f2")
        L.texto("La vecina del 3.º", W/2, 300, 96, TINTA, BLANCO, esc=rebote(p/.08))
        for i in range(5): u = (t*.7+i/5) % 1; L.circ(80+u*340, 1100-300*math.sin(u*3.1), 34, AMAR); L.texto("€", 80+u*340, 1100-300*math.sin(u*3.1), 40)
    else:
        L.forma([(180, 1230), (180, 700), (300, 520), (540, 450), (780, 520), (900, 700), (900, 1230)], "#b5543c", 11); L.forma([(330, 1130), (330, 860), (540, 740), (750, 860), (750, 1130)], "#3a2016", 10)
        for i in range(6): x = 370+i*68; L.forma([(x-38, 1130), (x-8, 1030-34*abs(math.sin(t*7+i))), (x+30, 1130)], "#ff9f43", 0)
        for i in range(3):
            y = 1085-14*suave((p-.5)*3); L.circ(430+i*112, y, 62, "#d99a4e", 9, 44+16*tramo(p, .5, .8)); L.texto("€", 430+i*112, y, 56, "#7a4a1c")
        L.texto("Tus ahorros", W/2, 290, 110, TINTA, BLANCO, esc=rebote((p-.42)/.06))
        for i in range(3): L.linea([(430+i*110, 440-((t*60+i*30) % 60)), (445+i*110, 410-((t*60+i*30) % 60)), (430+i*110, 380-((t*60+i*30) % 60))], 9, "#b99673")
def e5(L, t, p):
    L.fondo(NOCHE)
    for i in range(12):
        x = 170+(i % 4)*248; y = 640+(i//4)*230; on = p > .08+i*.03
        L.rect(x-95, y+20, 190, 90, "#4a5784", 7); L.circ(x-50, y+10, 38, BLANCO, 7); L.circ(x-40, y+6, 5, TINTA, 0); movil(L, x+38, y-6, .75, on)
        if on: u = (t*1.6+i*.37) % 1; L.texto("$", x+38, y-60-u*110, 54*(1-u*.5), "#9be28f")
    if p < .58: L.texto("42.000", W/2, 250, 170, AMAR, TINTA, esc=rebote((p-.2)/.06) if p > .2 else .01); L.texto("millones en un día", W/2, 400, 84, BLANCO, TINTA, esc=1 if p > .24 else .01)
    else: n = int(486000*tramo(p, .58, .82)); L.texto(f"{n:,}".replace(",", ".")+" $", W/2, 250, 150, ROJO, BLANCO); L.texto("cada segundo", W/2, 400, 88, BLANCO, TINTA)
def e6(L, t, p):
    L.fondo("#9fb4c7"); L.forma([(-40, 1230), (1120, 1230), (1120, 1960), (-40, 1960)], "#7f9a6a", 9, recta=True)
    for i in range(26):
        R = random.Random(i); x = R.uniform(0, W); y = (R.uniform(0, 1300)+t*1100) % 1300
        if abs(x-W/2) < 360 and y > 520: continue
        L.linea([(x, y), (x-8, y+46)], 7, BLANCO)
    a = rebote(p/.12); c = L.c; c.save(); c.translate(W/2, 720); c.scale(a, a); L.linea([(0, -60), (0, 330)], 14)
    L.forma([(-370, 20), (-300, -130), (-150, -220), (0, -245), (150, -220), (300, -130), (370, 20), (240, -20), (120, 20), (0, -20), (-120, 20), (-240, -20)], ROJO, 11); L.texto("FONDO DE GARANTÍA", 0, -100, 52, BLANCO); c.restore()
    fermin(L, W/2-70, 1240, .98, cara="duda" if p < .75 else "feliz", brazos=(118, -30), codo=(20, -10))
    if p > .42: L.texto("100.000 €", W/2, 250, 150, TINTA, BLANCO, esc=rebote((p-.42)/.06)); L.texto("por persona y banco", W/2, 375, 76, TINTA, BLANCO)
def e7(L, t, p):
    salon(L); fermin(L, 440, 1262, 1.05, cara="feliz" if p < .6 else "duda", brazos=(75, -40), codo=(45+12*math.sin(t*6), -60), piernas=(66, 48), rod=(-66, -48), mano=lambda s, a, b: bocadillo(s, a+30, b-16))
    movil(L, 900, 1010, 2.0)
    if p > .5:
        L.circ(960, 900, 46, ROJO); L.texto("1", 960, 900, 62, BLANCO); globo(L, W/2, 340, 820, 210, ["1 mensaje sin leer"], 86, rebote((p-.5)/.07))
RITMO = 1.08; VOZ = 5; MUSICA = (11, .24, 247)
ESCENAS = [
 dict(voz="Viernes por la noche. Tu cuñado te escribe: el banco de la plaza ha quebrado. Corre.", dibuja=e1, sonidos=[("movil", .24, .9, .3)]),
 dict(voz="Fermín baja en calcetines, con una bolsa de congelados. Y detrás, medio barrio, porque le han visto correr.", dibuja=e2, sonidos=[("zum", .4, 1.2, .3)]),
 dict(voz="El cajero dice que tanto, no. Entonces, ¿dónde está el resto?", dibuja=e3, sonidos=[("error", .42, .6, .3)]),
 dict(voz="Pues en la hipoteca de la vecina, y en el horno de la panadería. Sus ahorros, ahora mismo, están haciendo pan.", dibuja=e4, sonidos=[("pop", .42, .2, .3)]),
 dict(voz="En California, los clientes de un banco sacaron cuarenta y dos mil millones de dólares en un día. Casi medio millón por segundo.", sub="En California, los clientes de un banco sacaron 42.000 millones de dólares en un día. Casi medio millón por segundo.", dibuja=e5, sonidos=[("caja", .2, .7, .25), ("caja", .58, .7, .25)]),
 dict(voz="Aquí, si un banco cae, un fondo cubre hasta cien mil euros por persona y por banco. Fermín tiene catorce mil.", sub="Aquí, si un banco cae, un fondo cubre hasta 100.000 euros por persona y por banco. Fermín tiene 14.000.", dibuja=e6, sonidos=[("pop", .42, .2, .3)]),
 dict(voz="Así que puede volver a su bocadillo. Lo que no ha hecho es leer el segundo mensaje.", dibuja=e7, pausa=.9, sonidos=[("movil", .5, .6, .25)]),
]
