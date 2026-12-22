"""Dibuja los cuadros y arma el Short.
python montaje.py tramo <salida.mp4> <desde> <hasta>     (video sin sonido; se pueden correr varios a la vez)
python montaje.py unir <salida.mp4> <tramo1> <tramo2>... (pega los tramos y suma build/mezcla.wav)"""
import sys, os, subprocess, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ritmo as R
modo, out = sys.argv[1:3]
if modo == "tramo":
    import escenas as E
    q0, q1 = round(float(sys.argv[3]) * R.FPS), round(float(sys.argv[4]) * R.FPS); t = time.time()
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{R.W}x{R.H}", "-r", str(R.FPS), "-i", "-", "-an", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-maxrate", "24M", "-bufsize", "48M", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", out], stdin=subprocess.PIPE)
    for q in range(q0, q1): ff.stdin.write(E.cuadro(q / R.FPS).tobytes())
    ff.stdin.close(); assert ff.wait() == 0; print("listo", q1 - q0, "cuadros en", round(time.time() - t), "s; tomas sin terminar:", sorted(E.PEND))
else:
    lista = out + ".txt"; open(lista, "w").write("".join(f"file '{os.path.abspath(x)}'\n" for x in sys.argv[3:])); aqui = os.path.dirname(os.path.abspath(__file__))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista, "-i", f"{aqui}/../build/mezcla.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-shortest", "-movflags", "+faststart", out], check=True); os.remove(lista)
