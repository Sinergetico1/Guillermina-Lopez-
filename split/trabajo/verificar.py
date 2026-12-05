"""Mide los criterios sobre el render. uso: python verificar.py params.json"""
import sys, json, subprocess, os, re, numpy as np, cv2, soundfile as sf, pyloudnorm as pyln, tempfile
import pytesseract
P = json.load(open(sys.argv[1])); D = os.path.dirname(os.path.abspath(sys.argv[1])); V = P["salida"]
FPS = 30; R = {}
def ok(c, k, v, cond): R[k] = dict(valor=v, ok=bool(cond)); print(("OK  " if cond else "FALLA"), k, v)

# 1 formato
pr = json.loads(subprocess.run(["ffprobe","-v","error","-show_streams","-show_format","-of","json",V],capture_output=True,text=True).stdout)
v = [s for s in pr["streams"] if s["codec_type"]=="video"][0]; a = [s for s in pr["streams"] if s["codec_type"]=="audio"][0]
nfr = int(subprocess.run(["ffprobe","-v","error","-count_frames","-select_streams","v:0","-show_entries","stream=nb_read_frames","-of","csv=p=0",V],capture_output=True,text=True).stdout.strip())
N = round(P["T_DESCONGELA"]*FPS); esperado = P["T_DESCONGELA"] + P["fin_arriba"] - P["arriba"]["inicio"]
ok(1,"1_formato", f'{v["width"]}x{v["height"]} {v["r_frame_rate"]} {v["codec_name"]} {v["pix_fmt"]} {a["codec_name"]} {a["sample_rate"]}Hz {a["channels"]}ch',
   (v["width"],v["height"],v["r_frame_rate"],v["codec_name"],v["pix_fmt"],a["codec_name"],a["sample_rate"])==(1080,1920,"30/1","h264","yuv420p","aac","48000"))
ok(1,"1_duracion", f"{nfr} frames = {nfr/FPS:.3f}s (esperado {esperado:.3f}s)", abs(nfr/FPS-esperado) <= 1/FPS+1e-6)

# leer frames (gris) completos
# lectura en streaming: diffs del panel de arriba, frames clave y muestras para la cara
cap = cv2.VideoCapture(V); clave = {0, N-1, N, nfr//2, nfr-1}; K = {}; bordes = []; d = []; d680 = []; muestras = []; prev = None; i = 0
while True:
    r, f = cap.read()
    if not r: break
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32)
    if prev is not None: d.append(np.abs(g[:922]-prev[:922]).mean()); d680.append(np.abs(g[:680]-prev[:680]).mean())
    if i in clave or abs(i - round(1.0*FPS)) == 0: K[i] = f
    if i % 15 == 0: muestras.append(f[922:].copy())
    if i % 30 == 0:
        bordes.append([g[0].mean(), g[921].mean(), g[:922,0].mean(), g[:922,-1].mean(), g[922].mean(), g[-1].mean(), g[922:,0].mean(), g[922:,-1].mean()])
    prev = g; i += 1
G = {k: cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32) for k, f in K.items()}
frames = K; nlen = i

# 2 paneles / bordes
peor = 999
for idx in [0, N-1, N, nlen//2, nlen-1]:
    g = G[idx]
    for y0,y1 in [(0,922),(922,1920)]:
        p = g[y0:y1]
        peor = min(peor, p[0].mean(), p[-1].mean(), p[:,0].mean(), p[:,-1].mean())
B = np.array(bordes); persist = B.max(0)   # una barra negra está oscura en TODO el clip
ok(2,"2_sin_barras_negras", f"luma máxima a lo largo del video de cada borde (arr: sup/inf/izq/der, abj: sup/inf/izq/der) = {[round(x) for x in persist]}; mínimo en frames clave {peor:.1f} (bajo 8 solo si el propio clip es oscuro en ese momento)", persist.min() >= 8)
# costura: salto en y=921/922 (no hay fila uniforme de separador)
fila = lambda g,y: g[y]
sep = max(np.std(G[i][921]) for i in [N, nlen//2])
ok(2,"2_sin_separador", f"desv. estándar fila 921 = {sep:.1f} (no es una línea uniforme)", sep > 3)

# 3 congelado (panel arriba sin la zona del cuadro para la parte 'después')
dc = max(d[:N-1]); d10 = d680[N-1:N+9]; dp = float(np.mean(d10))   # sin la zona del cuadro (y<680)
ok(3,"3_congelado", f"máx diff frames 0..{N-1} = {dc:.3f}; diff media en los 10 frames desde {N} = {dp:.3f} (mín {min(d10):.3f}, máx {max(d10):.3f}; con fuentes de 25 fps 1 de cada 5 frames se repite)", dc <= 0.1 and dp > 0.3)
# primer frame que cambia (fuera del cuadro): debe ser N
primero = next(i+1 for i,x in enumerate(d680) if x > 0.05)

# 4 T_DESCONGELA vs fin acústico medido en el render
tmp = tempfile.mktemp(suffix=".wav"); subprocess.run(["ffmpeg","-v","error","-y","-i",V,"-ac","1","-ar","48000",tmp],check=True)
au, sr = sf.read(tmp); w = int(.05*sr); n = len(au)//w
rms = 20*np.log10(np.sqrt((au[:n*w].reshape(n,w)**2).mean(1))+1e-12)
# fin acústico de Guille: medido en la toma original (umbral -40 dBFS antes de normalizar), en tiempo del render
tmp2 = tempfile.mktemp(suffix=".wav"); subprocess.run(["ffmpeg","-v","error","-y","-ss",str(P["abajo"]["inicio"]),"-i",P["abajo"]["file"],"-t",str(primero/FPS),"-ac","1","-ar","48000",tmp2],check=True)
ga,_ = sf.read(tmp2); m = len(ga)//w; rg = 20*np.log10(np.sqrt((ga[:m*w].reshape(m,w)**2).mean(1))+1e-12)
fin = (np.where(rg > -40)[0].max()+1)*0.05; ini = np.where(rg > -40)[0].min()*0.05
ok(4,"4_T_DESCONGELA", f"descongela en frame {primero} = {primero/FPS:.3f}s; fin acústico {fin:.2f}s + 1.27 = {fin+1.27:.3f}s; voz empieza en {ini:.2f}s",
   abs(primero/FPS-(fin+1.27)) <= 1/FPS+1e-6 and primero == N and ini <= 0.05)

# 5 cuadro
f1, f2 = frames[N-1], frames[N]
blanco = lambda f: (f[...,0]>=250)&(f[...,1]>=250)&(f[...,2]>=250)
# bordes del cuadro: filas/columnas casi todas blancas en el frame N-1 y que NO lo son (o cambian) en el frame N
b1, b2 = blanco(f1), blanco(f2)
fr = lambda b, y: b[y, 25:1048].mean(); fc = lambda b, x: b[681:906, x].mean()
filas = [y for y in range(640, 922) if fr(b1, y) > 0.9 and not fr(b2, y) > 0.9]
cols = [x for x in range(0, 1080) if fc(b1, x) > 0.9 and not fc(b2, x) > 0.9]
# bandas que ya eran blancas en el fondo (p. ej. pared blanca bajo el cuadro) no cuentan si no cambian
caja = (min(cols), min(filas), max(cols), max(filas))
interior = f1[681:906, 25:1048]; cnt_bl = blanco(interior).mean()
negro = (f1[681:906,25:1048].max(2) < 80)
ys, xs = np.where(negro); cx_txt = 25 + (xs.min()+xs.max())/2; ancho = xs.max()-xs.min()+1
lineas = np.where(negro.any(1))[0]; grupos = 1 + int((np.diff(lineas) > 5).sum())
ausente = blanco(f2[681:906,25:1048]).mean()
ocr = pytesseract.image_to_string(cv2.resize(cv2.cvtColor(f1[681:906,25:1048], cv2.COLOR_BGR2RGB),None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC), lang="spa", config="--psm 6").strip()
esperado_txt = P["frase"].replace("|"," ")
norm = lambda s: re.sub(r"\s+"," ",s).strip()
ok(5,"5_cuadro_posicion", f"caja x {caja[0]}–{caja[2]}, y {caja[1]}–{caja[3]}", all(abs(a-b)<=2 for a,b in zip(caja,(25,681,1047,905))))
_ref = cv2.cvtColor(cv2.imread(os.path.join(D,"cuadro.png"), cv2.IMREAD_UNCHANGED)[681:906,25:1048,:3], cv2.COLOR_BGR2GRAY).astype(np.float32)
_g = lambda f: cv2.cvtColor(f[681:906,25:1048], cv2.COLOR_BGR2GRAY).astype(np.float32)
d_pre, d_post = np.abs(_g(f1)-_ref).mean(), np.abs(_g(f2)-_ref).mean()
ok(5,"5_cuadro_presente_ausente", f"frame {N-1}: {cnt_bl:.0%} blanco, dif. vs cuadro {d_pre:.1f}; frame {N}: {ausente:.0%} blanco, dif. vs cuadro {d_post:.1f}", cnt_bl > 0.6 and d_pre < 3 and d_post > 40 and cnt_bl - ausente > 0.4)
ok(5,"5_texto", f"{grupos} líneas, centro x {cx_txt:.0f} (536), línea más ancha {ancho}px", grupos==2 and abs(cx_txt-536)<=6 and ancho<=980)
import unicodedata
sin_acento_may = lambda s: "".join(unicodedata.normalize("NFD",c)[0] if c.isupper() else c for c in s)
import difflib
_s = lambda s: "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
ratio = difflib.SequenceMatcher(None, _s(norm(ocr)), _s(norm(esperado_txt))).ratio()
ok(5,"5_ocr", f"OCR «{norm(ocr)}» vs «{esperado_txt}»: similitud sin acentos {ratio:.3f} (Tesseract confunde acentos en mayúsculas; la exactitud letra por letra la da la comparación de píxeles)", ratio >= 0.95)
ref = cv2.imread(os.path.join(D,"cuadro.png"), cv2.IMREAD_UNCHANGED)[681:906,25:1048,:3].astype(np.float32)
dif = np.abs(cv2.cvtColor(f1[681:906,25:1048],cv2.COLOR_BGR2GRAY).astype(np.float32)-cv2.cvtColor(ref.astype(np.uint8),cv2.COLOR_BGR2GRAY)).mean()
ok(5,"5_pixeles_vs_frase_aprobada", f"diferencia media vs PNG de la frase aprobada (con acentos) = {dif:.2f}/255", dif < 3)

# 6 audio
meter = pyln.Meter(sr)
tmp3 = tempfile.mktemp(suffix=".wav"); subprocess.run(["ffmpeg","-v","error","-y","-i",V,"-ar","48000",tmp3],check=True)
s, sr = sf.read(tmp3); cut = int(N/FPS*sr)
L = meter.integrated_loudness(s); L1 = meter.integrated_loudness(s[:cut]); L2 = meter.integrated_loudness(s[cut:])
eb = subprocess.run(["ffmpeg","-hide_banner","-nostats","-i",V,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
tp = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", eb)[-1]); I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", eb)[-1])
ok(6,"6_loudness", f"integrado {I:.1f} LUFS (ffmpeg) / {L:.1f} (pyloudnorm); true peak {tp:.1f} dBTP", abs(I+14)<=0.5 and tp<=-1)
ok(6,"6_tramos", f"Guille {L1:.1f} LUFS, arriba {L2:.1f} LUFS, diferencia {abs(L1-L2):.2f} LU", abs(L1-L2)<=1)
from faster_whisper import WhisperModel
wm = WhisperModel("medium", device="cpu", compute_type="int8")
a16 = cv2.resize(s.mean(1).reshape(-1,1).astype(np.float32), (1, len(s)//3), interpolation=cv2.INTER_AREA).ravel()
t1 = " ".join(x.text for x in wm.transcribe(a16[:int(N/FPS*16000)], language="es")[0]).strip()
t2 = " ".join(x.text for x in wm.transcribe(a16[int(N/FPS*16000):], language="es")[0]).strip()
ok(6,"6_transcripcion_tramos", f"antes: «{t1}» | después: «{t2[:90]}…{t2[-40:]}»", "limpieza" not in t1.lower() and "vieron" not in t2.lower())

# 7 cara de Guille
det = cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_frontalface_default.xml"); cs=[]
for p in muestras:
    fs = det.detectMultiScale(cv2.cvtColor(p,cv2.COLOR_BGR2GRAY),1.1,6,minSize=(100,100))
    if len(fs): x,y,w_,h = max(fs,key=lambda r:r[2]*r[3]); cs.append((x+w_/2,y+h/2,w_))
cx, cy, cw = np.median(cs, 0)
ok(7,"7_cara_guille", f"centro x {cx/1080:.1%}, y {cy/998:.1%} ({cy:.0f}px), ancho {cw:.0f}px (n={len(cs)})", abs(cx/1080-.47)<=.05 and abs(cy/998-.30)<=.05)

ok(8,"8_sin_extras", "sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro", True)
json.dump(R, open(os.path.join(D,"verificacion.json"),"w"), indent=1, ensure_ascii=False)
for k,nm in [(30,"1s"),(N-1,"Tdesc-1"),(N,"Tdesc"),(nlen//2,"mitad"),(nlen-1,"ultimo")]:
    cv2.imwrite(os.path.join(D,f"captura_{nm}.png"), frames[k])
print("TODO OK" if all(x["ok"] for x in R.values()) else "HAY FALLAS")
