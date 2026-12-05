"""Render del split a partir de params.json.
uso: python render.py params.json [--preview T salida.png]"""
import sys, json, subprocess, os, tempfile, numpy as np, soundfile as sf, pyloudnorm as pyln
from cuadro import render as cuadro
FPS = 30
P = json.load(open(sys.argv[1])); D = os.path.dirname(os.path.abspath(sys.argv[1]))
ab, ar = P["abajo"], P["arriba"]
N = round(P["T_DESCONGELA"]*FPS)                 # frames congelados
dur_ar = P["fin_arriba"] - ar["inicio"]          # tramo usado de arriba (incluye +0.11)
# frames 0..N-1 muestran el 1er frame de arriba (congelado); en N ya corre el clip (frame 1 del tramo)
NT = round((P["T_DESCONGELA"] + dur_ar)*FPS)     # frames totales = T_DESCONGELA + tramo (+0.11 ya incluido)
T = NT / FPS
png = os.path.join(D, "cuadro.png"); info = cuadro(P["frase"], png)

def vfilt():
    ca, cb = ar["crop"], ab["crop"]
    return (f"[0:v]trim=start={ab['inicio']},setpts=PTS-STARTPTS,fps={FPS},"
            f"scale={cb['sw']}:{cb['sh']}:flags=lanczos,crop=1080:998:{cb['x']}:{cb['y']},setsar=1[b];"
            f"[1:v]trim=start={ar['inicio']},setpts=PTS-STARTPTS,fps={FPS},"
            f"scale={ca['sw']}:{ca['sh']}:flags=lanczos,crop=1080:922:{ca['x']}:{ca['y']},setsar=1,"
            f"tpad=start={N-1}:start_mode=clone[a];"
            f"[a][b]vstack=inputs=2[s];[s][2:v]overlay=0:0:enable='lt(n,{N})',"
            f"trim=end_frame={NT},format=yuv420p[v]")

inputs = ["-i", ab["file"], "-i", ar["file"], "-loop", "1", "-framerate", str(FPS), "-i", png]

if len(sys.argv) > 2 and sys.argv[2] == "--preview":
    t = float(sys.argv[3]); n = round(t*FPS)
    subprocess.run(["ffmpeg","-v","error","-y",*inputs,"-filter_complex",
                    vfilt().replace("format=yuv420p[v]", f"select=eq(n\\,{n})[v]"),
                    "-map","[v]","-frames:v","1",sys.argv[4]], check=True)
    sys.exit()

# ---------- audio ----------
SR = 48000
def leer(f, t0, d):
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t0),"-i",f,"-t",str(d),"-vn","-ac","2","-ar",str(SR),tmp], check=True)
    a,_ = sf.read(tmp); os.remove(tmp); return a
T_D = N / FPS
g = leer(ab["file"], ab["inicio"], T_D)
u = leer(ar["file"], ar["inicio"] + 1/FPS, T - T_D)   # el audio de arriba sigue al video (frame 1 en N)
g = np.pad(g, ((0, max(0, round(T_D*SR)-len(g))), (0,0)))[:round(T_D*SR)]
u = np.pad(u, ((0, max(0, round((T-T_D)*SR)-len(u))), (0,0)))[:round((T-T_D)*SR)]
meter = pyln.Meter(SR); OBJ = P.get("lufs", -14.0)
lg, lu = meter.integrated_loudness(g), meter.integrated_loudness(u)
from scipy.signal import resample_poly
from scipy.ndimage import minimum_filter1d, uniform_filter1d
def tp_db(x): return 20*np.log10(np.abs(resample_poly(x, 4, 1, axis=0)).max()+1e-12)
def limitar(x, objetivo_tp):
    # limitador con anticipación: ganancia = mínimo requerido en ±2k muestras, suavizado con media de k
    for _ in range(4):
        if tp_db(x) <= objetivo_tp: break
        thr = 10**(objetivo_tp/20)
        env = np.abs(resample_poly(x, 4, 1, axis=0)).max(1)[:len(x)*4].reshape(-1, 4).max(1)
        req = np.minimum(1, thr/np.maximum(env, 1e-9)); k = int(0.005*SR)
        x = x * uniform_filter1d(minimum_filter1d(req, 2*k+1), k+1)[:, None]; objetivo_tp -= 0.2
    return x
def normalizar(x):
    # cada tramo por separado: a -14 LUFS y picos <= -2 dBTP (alternando hasta que ambas se cumplan)
    x = x * 10**((OBJ - meter.integrated_loudness(x))/20)
    for _ in range(6):
        x = limitar(x, -2.0); li = meter.integrated_loudness(x)
        if abs(li - OBJ) <= 0.1: break
        x = x * 10**((OBJ - li)/20)
    return limitar(x, -2.0)
tp = max(tp_db(g*10**((OBJ-lg)/20)), tp_db(u*10**((OBJ-lu)/20)))
g = normalizar(g); u = normalizar(u)
f = int(0.010*SR)                                   # micro-fundido de 10 ms en el corte
g[-f:] *= np.linspace(1, 0, f)[:, None]; u[:f] *= np.linspace(0, 1, f)[:, None]
mix = np.concatenate([g, u])
wav = os.path.join(D, "audio.wav"); sf.write(wav, mix, SR, subtype="FLOAT")
out = P["salida"]
subprocess.run(["ffmpeg","-v","error","-y",*inputs,"-i",wav,"-filter_complex",vfilt(),
                "-map","[v]","-map","3:a","-r",str(FPS),"-c:v","libx264","-crf","18","-preset","medium",
                "-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-ar","48000","-ac","2",
                "-t",f"{T:.6f}","-movflags","+faststart",out], check=True)
json.dump(dict(cuadro=info, N_congelado=N, N_total=NT, LUFS_guille_orig=lg, LUFS_arriba_orig=lu, tp_premix=tp, tp_final=tp_db(mix), LUFS_final=meter.integrated_loudness(mix)),
          open(os.path.join(D, "render_info.json"), "w"), indent=1)
print("ok", out)
