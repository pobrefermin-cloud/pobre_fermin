# -*- coding: utf-8 -*-
"""Freno de calidad. Uso: python revisar.py episodios/x.py [video.mp4]
Si algo falla, termina con error y el vídeo NO se publica. Si pasa, escribe publicacion/x.json."""
import sys, os, re, csv, json, glob, difflib, subprocess
from motor_video import cargar, AQUI
MAX_PARECIDO = .10; SIN_REPETIR = 5
norm = lambda s: re.findall(r"\w+", s.lower())
def texto(m): return " ".join(e["voz"] for e in m.ESCENAS)
def grupos(s): w = norm(s); return {tuple(w[i:i+3]) for i in range(len(w)-2)}
def main():
    ruta = sys.argv[1]; m = cargar(ruta); nom = os.path.basename(ruta)[:-3]; F = []
    for c in ("TITULO", "ESTRUCTURA", "DESCRIPCION", "FUENTES", "APORTE"):
        if not getattr(m, c, None): F.append(f"falta {c}")
    if F: return fin(F)
    reg = [r for r in csv.DictReader(open(AQUI+"/registro.csv", encoding="utf-8")) if r["episodio"] != nom]
    if m.ESTRUCTURA in [r["estructura"] for r in reg[-SIN_REPETIR:]]: F.append(f"estructura «{m.ESTRUCTURA}» usada en los últimos {SIN_REPETIR} vídeos")
    if len(m.FUENTES) < 2 or not all(u.startswith("https://") for u in m.FUENTES): F.append("hacen falta al menos 2 fuentes con enlace")
    if "generadas con IA" not in m.DESCRIPCION: F.append("la descripción no avisa de la IA")
    if len(m.TITULO) > 100: F.append("título de más de 100 caracteres")
    A = grupos(texto(m)); dib = {e["dibuja"].__code__.co_code+repr(e["dibuja"].__code__.co_consts).encode() for e in m.ESCENAS}
    for o in sorted(glob.glob(AQUI+"/episodios/*.py")):
        if os.path.abspath(o) == os.path.abspath(ruta): continue
        q = cargar(o); n = os.path.basename(o)
        if not hasattr(q, "ESCENAS"): continue
        B = grupos(texto(q)); p = len(A & B)/max(1, min(len(A), len(B)))
        if p > MAX_PARECIDO: F.append(f"guion parecido a {n} ({p:.0%})")
        if difflib.SequenceMatcher(None, m.TITULO.lower(), getattr(q, "TITULO", "").lower()).ratio() > .75: F.append(f"título parecido a {n}")
        d = {e["dibuja"].__code__.co_code+repr(e["dibuja"].__code__.co_consts).encode() for e in q.ESCENAS}
        if len(dib & d) > 1: F.append(f"{len(dib & d)} escenas dibujadas iguales que en {n}")
    formato = "corto"
    if len(sys.argv) > 2:
        j = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height:format=duration", "-of", "json", sys.argv[2]])); d = float(j["format"]["duration"])
        v = [s for s in j["streams"] if s["codec_type"] == "video"][0]; formato = "largo" if v["width"] > v["height"] else "corto"
        if not any(s["codec_type"] == "audio" for s in j["streams"]): F.append("el vídeo no tiene sonido")
        lo, hi = (300, 720) if formato == "largo" else (25, 60)
        if not lo <= d <= hi: F.append(f"dura {d:.0f} s y debe estar entre {lo} y {hi}")
    if F: return fin(F)
    os.makedirs(AQUI+"/publicacion", exist_ok=True); des = m.DESCRIPCION+"\n\nFuentes:\n"+"\n".join(m.FUENTES)
    json.dump({"episodio": nom, "formato": formato, "estructura": m.ESTRUCTURA, "youtube": {"titulo": m.TITULO, "descripcion": des, "para_ninos": False}, "instagram": None if formato == "largo" else {"texto": m.TITULO+"\n\n"+m.DESCRIPCION},
               "tiktok": None if formato == "largo" else {"texto": m.TITULO+"\n\n"+m.DESCRIPCION, "contenido_ia": True}}, open(f"{AQUI}/publicacion/{nom}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("APTO:", nom, formato)
def fin(F): print("NO APTO:\n- "+"\n- ".join(F)); sys.exit(1)
main()
