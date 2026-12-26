# Canal Pobre Fermín (@pobrefermin): qué hace la tarea semanal

Objetivo: 3 cortos y 1 largo por semana, distintos de verdad entre sí. Prioridad absoluta: no perder la monetización por contenido repetitivo. Ante la duda, no se publica.

1. `bash preparar.sh`
2. Elige los temas pendientes de `temas.csv`. Comprueba cada dato en dos fuentes fiables, abriendo las páginas. Lo que no se confirme no entra.
3. Escribe `episodios/<nombre>.py`. `fermin_y_el_banco.py` enseña cómo se usa el motor; NO es una plantilla.
   - Obligatorio: TITULO, ESTRUCTURA, DESCRIPCION, FUENTES, APORTE (la idea o cuenta propia), ESCENAS. Cambia también MUSICA.
   - Tono: hablado, frases cortas, detalles cotidianos, humor. Con historia y giro. Como lo contaría un amigo.
   - Fermín es el protagonista: bigote, pijama de rayas, calcetines rojos y un bocadillo de calamares que nunca termina (`personajes.py`). Secundarios, sin abusar: la tía Puri, el alcalde Rotondo, Kevin Cripto, Don Sobre. Nada de croquetas ni cuñado fijo: los usa el canal «Y si la liamos».
   - Personas reales: solo hechos documentados y si el vídeo va de ellas. Nunca diálogos ni escenas inventadas, ni su nombre como gancho.
   - El narrador no finge ser una persona, no cuenta vivencias suyas y no da consejos de dinero, salud, leyes ni política.
   - Nada de clips, música o personajes ajenos.
4. Fotos de prueba: `python3 motor_video.py episodios/x.py x.mp4 --fotos /tmp/f` (largos: `FORMATO=largo` delante). Míralas TODAS y corrige rótulos que se pisan, manos u objetos tapados y textos cortados.
5. `bash producir.sh nombre` (o `bash producir.sh nombre largo`). Si sale NO APTO, reescribe el guion. No subas los límites de `revisar.py`.
6. Sube el MP4 al repositorio y prográmalo con Metricool con los textos de `publicacion/<nombre>.json`. Redes activas ahora: YouTube y TikTok (Instagram, más adelante). Cortos: todas las activas. Largos: solo YouTube. Comprueba que quedan programados.
7. Apunta el vídeo en `registro.csv`, marca el tema como hecho y añade temas si quedan menos de 6.
8. Si falla un dato, un montaje o una programación, no publiques ese vídeo y avisa. Termina con un resumen corto: qué sale, qué día y qué ha fallado.
