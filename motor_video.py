# -*- coding: utf-8 -*-
"""Motor de vídeos con monigotes: guion por escenas -> voz, dibujo, subtítulos, sonido y MP4.
Uso: python motor_video.py episodios/x.py salida.mp4 [--fotos carpeta]
Vídeo largo (1920x1080): anteponer FORMATO=largo"""
import sys, os, math, random, subprocess, importlib.util, tempfile
from multiprocessing import Pool
import numpy as np, cairocffi as cairo
LARGO = os.environ.get("FORMATO") == "largo"
W, H, FPS = (1920, 1080, 30) if LARGO else (1080, 1920, 30)
SUBY, SUBC = (985, 44) if LARGO else (1395, 24)
AQUI = os.path.dirname(os.path.abspath(__file__)); DV = os.path.join(AQUI, "voz"); SR = 44100
TINTA = "#22201c"; PAPEL = "#fdf6e3"; AMAR = "#f6b93b"; ROJO = "#e55039"; AZUL = "#3c9dd0"; VERDE = "#78b159"; NOCHE = "#26304f"; BLANCO = "#ffffff"
FUENTE = "Comic Relief"

def rgb(h): return tuple(int(h[i:i+2], 16)/255 for i in (1, 3, 5))
def suave(x): x = min(1, max(0, x)); return x*x*(3-2*x)
def rebote(x): x = min(1, max(0, x)); return 1 + 2.7*(x-1)**3 + 1.7*(x-1)**2
def tramo(t, a, b): return suave((t-a)/(b-a))

class Lapiz:
    """Dibujo con trazo que tiembla un poco, como hecho a mano."""
    def __init__(s, c, t): s.c, s.t, s.k, s.n = c, t, int(t*7), 0
    def _j(s, a=2.2): s.n += 1; return random.Random(s.k*7919 + s.n).uniform(-a, a)
    def _camino(s, pts, cerrar=False, a=2.2):
        P = [(x+s._j(a), y+s._j(a)) for x, y in pts]; c = s.c; n = len(P)
        if n == 2: c.move_to(*P[0]); c.line_to(*P[1]); return
        g = lambda i: P[i % n] if cerrar else P[min(max(i, 0), n-1)]
        c.move_to(*P[0])
        for i in range(n if cerrar else n-1):
            p0, p1, p2, p3 = g(i-1), g(i), g(i+1), g(i+2)
            c.curve_to(p1[0]+(p2[0]-p0[0])/6, p1[1]+(p2[1]-p0[1])/6, p2[0]-(p3[0]-p1[0])/6, p2[1]-(p3[1]-p1[1])/6, *p2)
        if cerrar: c.close_path()
    def linea(s, pts, w=10, col=TINTA, a=2.2):
        c = s.c; c.set_line_cap(1); c.set_line_join(1); s._camino(pts, a=a); c.set_source_rgb(*rgb(col)); c.set_line_width(w); c.stroke()
    def forma(s, pts, fill, w=9, col=TINTA, recta=False, a=2.2):
        c = s.c; c.set_line_join(1); c.set_line_cap(1)
        if recta:
            for i, (x, y) in enumerate(pts): (c.line_to if i else c.move_to)(x+s._j(a), y+s._j(a))
            c.close_path()
        else: s._camino(pts, True, a)
        if fill: c.set_source_rgb(*rgb(fill)); c.fill_preserve()
        if w: c.set_source_rgb(*rgb(col)); c.set_line_width(w); c.stroke()
        else: c.new_path()
    def rect(s, x, y, w, h, fill, lw=9): s.forma([(x, y), (x+w, y), (x+w, y+h), (x, y+h)], fill, lw, recta=True)
    def circ(s, x, y, r, fill, w=9, ry=None, col=TINTA):
        ry = ry or r; s.forma([(x+r*math.cos(i*math.pi/6), y+ry*math.sin(i*math.pi/6)) for i in range(12)], fill, w, col, a=min(2.2, r*.04))
    def texto(s, txt, x, y, tam=90, col=TINTA, borde=None, rot=0, esc=1):
        c = s.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(esc, esc); c.select_font_face(FUENTE, 0, 1); c.set_font_size(tam)
        e = c.text_extents(txt); c.move_to(-e[2]/2-e[0], tam*.35); c.text_path(txt)
        if borde: c.set_line_join(1); c.set_source_rgb(*rgb(borde)); c.set_line_width(tam*.22); c.stroke_preserve()
        c.set_source_rgb(*rgb(col)); c.fill(); c.restore()
    def fondo(s, col): s.c.set_source_rgb(*rgb(col)); s.c.paint()
    def nico(s, x, y, e=1, cara="feliz", rot=0, brazos=(35, -35), piernas=(14, -14), codo=(10, -10), rod=(0, 0), viento=0, extra=None, mira=0, lb=66, camisa=AMAR, bigote=False, calcetin=None, mano=None, pijama=False):
        """Monigote: x,y = pies. Ángulos en grados desde la vertical hacia abajo. mano(L, x, y) dibuja algo en la primera mano."""
        c = s.c; c.save(); c.translate(x, y); c.scale(e, e); c.translate(0, -230); c.rotate(math.radians(rot)); c.translate(0, 230)
        pt = lambda o, ang, l: (o[0]+l*math.sin(math.radians(ang)), o[1]+l*math.cos(math.radians(ang)))
        cad, hom = (0, -150), (0, -262)
        for a, r in zip(piernas, rod):
            k = pt(cad, a, 75); p = pt(k, a+r, 75); s.linea([cad, k, p], 17); s.linea([p, (p[0]+24, p[1]+2)], 17)
            if calcetin: q = pt(k, a+r, 48); s.linea([q, p], 30); s.linea([p, (p[0]+26, p[1]+2)], 30); s.linea([q, p], 18, calcetin); s.linea([p, (p[0]+26, p[1]+2)], 18, calcetin)
        s.linea([hom, cad], 82); s.linea([hom, cad], 64, PAPEL if pijama else camisa)
        if pijama:
            for q, h in ((-22, 10), (0, 0), (22, 10)): s.linea([(q, -284+h), (q, -128-h)], 10, ROJO, a=1)
        else: s.linea([(-26, -205), (26, -205)], 12, ROJO)
        for i, (a, r) in enumerate(zip(brazos, codo)):
            o = (0, -272); k = pt(o, a, lb); m = pt(k, a+r, lb); s.linea([o, k, m], 16)
            if mano and i == 0: mano(s, *m)
            s.circ(*m, 13, BLANCO, 7)
        s.circ(0, -385, 82, BLANCO, 11)
        for i in (-1, 0, 1): s.linea([(i*15, -462), (i*22-viento*.5, -492), (i*30-viento, -512+abs(viento)*.3)], 10)
        dx = 12+mira
        if cara == "susto":
            for q in (-28, 28): s.circ(q+dx, -398, 20, BLANCO, 6); s.circ(q+dx, -398, 7, TINTA, 0)
            s.circ(dx, -340, 15, TINTA, 0, 19)
        elif cara == "pena":            # Fermín resignado, mirando a su nube
            for q in (-1, 1):
                s.circ(q*30+mira, -396, 19, BLANCO, 6)
                s.circ(q*30+3+mira, -402, 8, TINTA, 0); s.linea([(q*50+mira, -416), (q*16+mira, -434)], 8)
            s.linea([(-15+mira, -326), (mira, -333), (15+mira, -326)], 7)
        else:
            ab = .12 if (s.t % 2.7) < .12 else 1
            for q in (-28, 28): s.circ(q+dx, -396, 9, TINTA, 0, max(2, 13*ab))
            m = {"feliz": [(-26, -350), (0, -332), (26, -350)], "duda": [(-22, -338), (0, -346), (22, -336)], "triste": [(-24, -332), (0, -348), (24, -332)]}[cara]
            s.linea([(a+dx, b) for a, b in m], 9)
        if bigote: s.linea([(dx-34, -362), (dx-16, -374), (dx, -366), (dx+16, -374), (dx+34, -362)], 13)
        if extra: extra(s)
        c.restore()

# ---------------------------------------------------------------- voz y sonido
def voz(textos, ritmo=1.05, sid=5, pasos=24):
    """Supertonic 3, en local. Devuelve un audio por escena, sin silencios sobrantes."""
    import sherpa_onnx as so
    f = lambda n: os.path.join(DV, n)
    mc = so.OfflineTtsModelConfig(); mc.num_threads = os.cpu_count()
    mc.supertonic = so.OfflineTtsSupertonicModelConfig(f("duration_predictor.int8.onnx"), f("text_encoder.int8.onnx"), f("vector_estimator.int8.onnx"), f("vocoder.int8.onnx"), f("tts.json"), f("unicode_indexer.bin"), f("voice.bin"))
    cf = so.OfflineTtsConfig(); cf.model = mc; T = so.OfflineTts(cf); out = []
    for tx in textos:
        g = so.GenerationConfig(); g.sid = sid; g.num_steps = pasos; g.speed = ritmo; g.extra = {"lang": "es"}
        r = T.generate(tx, g); assert r.sample_rate == SR, r.sample_rate
        a = np.array(r.samples, np.float32); on = np.where(np.abs(a) > .01)[0]; out.append(a[max(0, on[0]-1200):on[-1]+3000])
    return out
def efecto(nombre, dur):
    n = int(dur*SR); t = np.arange(n)/SR; ru = np.random.default_rng(3).standard_normal(n); f = np.fft.rfftfreq(n, 1/SR)
    banda = lambda a, b: np.fft.irfft(np.fft.rfft(ru)*np.exp(-((f-(a+b)/2)/((b-a)/2))**2), n); norm = lambda x: x/(np.abs(x).max()+1e-9)
    if nombre == "zum": y = norm(banda(300, 2200))*np.sin(np.pi*t/dur)**2
    elif nombre == "viento": y = norm(banda(200, 900))*(.6+.4*np.sin(2*np.pi*.7*t))
    elif nombre == "movil": y = np.sign(np.sin(2*np.pi*150*t))*.3*((t % .32) < .2)
    elif nombre == "error": y = np.sign(np.sin(2*np.pi*190*t))*.25*((t % .3) < .2)
    elif nombre == "caja": y = (np.sin(2*np.pi*1900*t)+np.sin(2*np.pi*2530*t))*.4*np.exp(-7*t)
    else: y = np.sin(2*np.pi*(420+500*t/dur)*t)*np.exp(-9*t/dur)     # pop
    e = np.minimum(1, np.minimum(t/.02, np.maximum(0, dur-t)/.06)); return (y*e).astype(np.float32)
def musica(dur, semilla=5, paso=.27, tono=220):
    out = np.zeros(int(dur*SR)+SR*2, np.float32); esc = [0, 3, 5, 7, 10, 12]; R = random.Random(semilla); patron = [R.choice(esc) for _ in range(16)]; bajo = [0]+[R.choice([-5, -4, -2, 3, 5]) for _ in range(3)]
    t = np.arange(int(.5*SR))/SR
    for i in range(int(dur/paso)):
        for frec, vol in ((tono*2**(patron[i % 16]/12), .5 if i % 4 else .8), (tono/2*2**(bajo[i//16 % 4]/12), .9 if i % 8 == 0 else 0)):
            if not vol: continue
            y = np.sin(2*np.pi*frec*t)*np.exp(-9*t)+.3*np.sin(4*np.pi*frec*t)*np.exp(-16*t); k = int(i*paso*SR); out[k:k+len(y)] += (vol*y*np.minimum(1, t/.004)).astype(np.float32)
    return out[:int(dur*SR)]

def trozos(txt, maxc=None):
    maxc = maxc or SUBC; r, act = [], ""
    for p in txt.split():
        if act and (len(act)+len(p)+1 > maxc or act[-1] in ".?!:" or (act[-1] == "," and len(act) > 6)): r.append(act); act = p
        else: act = (act+" "+p).strip()
    r.append(act)
    for i in range(1, len(r)):          # evita una palabra suelta al final de la frase
        q = r[i-1].split()
        if len(r[i].split()) == 1 and len(q) > 2 and q[-1][-1] not in ".?!:,": r[i-1] = " ".join(q[:-1]); r[i] = q[-1]+" "+r[i]
    return r
def subtitulo(L, partes, t, dur):
    pesos = [len(p)+(7 if p[-1] in ".?!:" else 3 if p[-1] == "," else 0) for p in partes]; tot = sum(pesos); a = 0
    for i, (p, w) in enumerate(zip(partes, pesos)):
        b = a+w/tot*dur
        if a <= t < b or i == len(partes)-1: L.texto(p.rstrip(".,:"), W/2, SUBY, 64 if LARGO else 76, BLANCO, TINTA, esc=.85+.15*rebote((t-a)/.13)); return
        a = b
def cuadro(esc, t, dur, durvoz):
    sup = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(sup); L = Lapiz(c, t)
    c.save(); z = 1.035-.035*tramo(t, 0, .25); c.translate(W/2, H/2); c.scale(z, z); c.translate(-W/2, -H/2)
    esc["dibuja"](L, t, t/dur); c.restore(); subtitulo(L, trozos(esc.get("sub", esc["voz"])), t, durvoz); return sup
def cargar(ruta):
    sys.path.insert(0, AQUI); sp = importlib.util.spec_from_file_location("ep", ruta); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
def render(a):
    ruta, i, n, dv, sal = a; esc = cargar(ruta).ESCENAS[i]
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
        "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-threads", "1", sal], stdin=subprocess.PIPE)
    for k in range(n): p.stdin.write(bytes(cuadro(esc, k/FPS, n/FPS, dv).get_data()))
    p.stdin.close(); assert p.wait() == 0; return sal

def main():
    ruta, sal = sys.argv[1:3]; ep = cargar(ruta); E = ep.ESCENAS; V = voz([e["voz"] for e in E], getattr(ep, "RITMO", 1.05), getattr(ep, "VOZ", 5))
    N = [math.ceil((len(v)/SR+e.get("pausa", .18))*FPS) for v, e in zip(V, E)]; print("duración", round(sum(N)/FPS, 1), "s", [round(n/FPS, 1) for n in N])
    if "--fotos" in sys.argv:
        d = sys.argv[sys.argv.index("--fotos")+1]; os.makedirs(d, exist_ok=True)
        for i, e in enumerate(E):
            for q in (.3, .85): cuadro(e, q*N[i]/FPS, N[i]/FPS, len(V[i])/SR).write_to_png(f"{d}/{i+1:02d}_{int(q*100)}.png")
        return
    tot = sum(N)/FPS; pista = np.zeros(int(tot*SR)+SR, np.float32); m = musica(tot, *getattr(ep, "MUSICA", (5, .27, 220))); pista[:len(m)] += m*.045; k = 0
    for v, n, e in zip(V, N, E):
        p = int(k/FPS*SR); pista[p:p+len(v)] += v/np.abs(v).max()*.8
        for nom, ini, du, vol in e.get("sonidos", []):
            y = efecto(nom, min(du, (1-ini)*n/FPS)); q = p+int(ini*n/FPS*SR); pista[q:q+len(y)] += y[:len(pista)-q]*vol
        k += n
    with tempfile.TemporaryDirectory() as d:
        np.clip(pista[:int(tot*SR)], -1, 1).astype("<f4").tofile(d+"/a.raw")
        with Pool(os.cpu_count()) as P: f = P.map(render, [(ruta, i, n, len(v)/SR, f"{d}/{i:03d}.mp4") for i, (n, v) in enumerate(zip(N, V))], 1)
        open(d+"/l.txt", "w").write("".join(f"file '{x}'\n" for x in f))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", d+"/l.txt", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", d+"/a.raw", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "2", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", sal], check=True)
if __name__ == "__main__": main()
