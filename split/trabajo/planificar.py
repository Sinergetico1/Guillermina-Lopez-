"""Genera pares/<id>/params.json a partir de plan.json + análisis (lote.json) + transcripciones.
uso: python planificar.py plan.json lote.json DIR_TRANS DIR_PARES DIR_SALIDA"""
import sys, json, glob, os, re, subprocess, tempfile, unicodedata, numpy as np, soundfile as sf, cv2
from analizar import caras
FPS = 30
TOL = float(os.environ.get("TOL_CARA", "0.04"))   # tolerancia del centro de la cara al planear el recorte de abajo
plan, lote, dtr, dpares, dsal = sys.argv[1:6]
solo = set(sys.argv[6:])   # ids opcionales: regenerar solo esos pares
L = json.load(open(lote))
norm = lambda s: re.sub(r"[^a-zñ0-9 ]", "", unicodedata.normalize("NFC", s.lower()).replace("á","a").replace("é","e").replace("í","i").replace("ó","o").replace("ú","u"))

def palabras(trans):
    return [(norm(w["w"]).strip(), w["s"], w["e"]) for s in json.load(open(trans)) for w in s["words"]]

def buscar(W, txt, desde=0.0, ultimo=True):
    t = norm(txt).split(); hits = []
    for i in range(len(W)-len(t)+1):
        if [w[0] for w in W[i:i+len(t)]] == t and W[i][1] >= desde - 0.01: hits.append((W[i][1], W[i+len(t)-1][2]))
    if not hits: raise SystemExit(f"no encontré «{txt}»")
    return hits[-1] if ultimo else hits[0]

def onset_fino(f, aprox):
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{max(0,aprox-0.3):.3f}","-i",f,"-t","0.6","-ac","1","-ar","48000",tmp],check=True)
    a,sr = sf.read(tmp); os.remove(tmp); w=int(.01*sr); n=len(a)//w
    r = 20*np.log10(np.sqrt((a[:n*w].reshape(n,w)**2).mean(1))+1e-12)
    k = np.where(r > -40)[0][0]
    return max(0, aprox-0.3) + k*0.01

def primer_frame_bueno(f):
    cap = cv2.VideoCapture(f); fps = cap.get(cv2.CAP_PROP_FPS); v=[]
    for i in range(int(fps*2)):
        ok, fr = cap.read()
        if not ok: break
        g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY); v.append((g.mean(), cv2.Laplacian(g, cv2.CV_64F).var()))
    medlap = np.median([x[1] for x in v])
    for i,(m,l) in enumerate(v):
        if m > 25 and l > 0.6*medlap: return i/fps
    return 0.0

def saltar_repetidos(f, t):
    """Si el tramo empieza con frames repetidos (fuente con frames duplicados), empezar en el último
    de ellos para que el primer frame reproducido ya cambie respecto al congelado."""
    cap = cv2.VideoCapture(f); fps = cap.get(cv2.CAP_PROP_FPS); i0 = int(round(t*fps))
    cap.set(cv2.CAP_PROP_POS_FRAMES, i0); ok, prev = cap.read(); k = 0
    while ok and k < 5:
        ok, fr = cap.read()
        if not ok or np.abs(fr.astype(np.float32)-prev.astype(np.float32)).mean() > 0.3: break
        prev = fr; k += 1
    return (i0 + k)/fps

def crop_abajo(a):
    cx, cy = a["cx"], a["cy"]; s = 1.0
    while True:
        sw, sh = round(a["W"]*s/2)*2, round(a["H"]*s/2)*2
        x = int(np.clip(round(cx*s - 0.47*1080), 0, sw-1080)); y = int(np.clip(round(cy*s - 300), 0, sh-998))
        if abs(cx*s - x - 0.47*1080) <= TOL*1080 and abs(cy*s - y - 300) <= TOL*998 or s > 1.6: break
        s += 0.01
    return dict(sw=sw, sh=sh, x=x, y=y, escala=round(s,3), cara_ancho=round(a["w"]*s), cara_px=[round(cx*s-x), round(cy*s-y)])

def crop_arriba(f, a, t0, t1):
    # cara mediana SOLO dentro del tramo usado; centrada en el panel (y=461) salvo que la cara
    # sea tan grande que el cuadro (y>=681) le tape el mentón: entonces se sube lo justo
    W,H,c = caras(f, cada=0.5, maxt=t1, mint=t0)
    s = max(1080/a["W"], 922/a["H"]); sw, sh = round(a["W"]*s/2)*2, round(a["H"]*s/2)*2
    if c:
        cx, cy, w = (float(np.median([x[i] for x in c])) for i in (1,2,3))
    else:
        cx, cy, w = a["W"]/2, a["H"]/2, 0
    objetivo = min(461, 665 - 0.65*w*s)
    return dict(sw=sw, sh=sh, x=int(np.clip(round(cx*s-540),0,sw-1080)), y=int(np.clip(round(cy*s-objetivo),0,sh-922)),
                escala=round(s,3), caras_en_tramo=len(c), cara=[round(cx*s), round(cy*s), round(w*s)])

for p in json.load(open(plan)):
    if solo and p["id"] not in solo: continue
    fab = [k for k in L["abajo"] if os.path.basename(k).startswith(p["abajo"]+"_")][0]
    far = [k for k in L["arriba"] if os.path.basename(k).startswith(p["arriba"])][0]
    a = dict(L["abajo"][fab]); r = L["arriba"][far]
    if a["w"] is None or a["w"] < 0.14*a["W"]:   # detección dudosa: repetir exigiendo caras de >=15 % del ancho
        _,_,c = caras(fab, cada=1.0, maxt=40, minfrac=0.15)
        a.update(cx=float(np.median([x[1] for x in c])), cy=float(np.median([x[2] for x in c])), w=float(np.median([x[3] for x in c])), n=len(c))
    ini_b = round(max(0, onset_fino(fab, a["inicio_voz"]) - 0.01), 3)
    # fin acústico medido sobre el audio YA recortado (ventanas de 50 ms desde ini_b), igual que en verificar.py
    from analizar import rms_db
    rr = rms_db(fab, t0=ini_b, dur=a["fin_voz"] - ini_b + 2.5); voz = np.where(rr > -40)[0]
    k = voz[0]
    for j in voz:
        if (j - k)*0.05 > 3.0: break
        k = j
    t_fin = round((k+1)*0.05, 3)
    t_desc = round((t_fin + 1.27)*FPS)/FPS
    W = palabras(os.path.join(dtr, os.path.basename(far)[:-4]+".json"))
    if isinstance(p.get("inicio"), (int, float)): ini_a = float(p["inicio"])
    elif p.get("inicio") == "auto": ini_a = primer_frame_bueno(far)
    elif "inicio_txt" in p: ini_a = max(0, buscar(W, p["inicio_txt"], ultimo=False)[0] - 0.10)
    else: ini_a = 0.0
    ini_a = round(ini_a*FPS)/FPS
    ini_a = saltar_repetidos(far, ini_a)
    fin_palabra = buscar(W, p["fin_txt"], desde=ini_a)[1]
    fin_ar = round(fin_palabra + 0.11, 3)
    total = t_desc + fin_ar - ini_a
    falta = ini_b + total - a["dur"]
    _,_,cu = caras(fab, cada=1.0, mint=ini_b, maxt=ini_b+total, minfrac=0.15 if a["w"] and a["w"] >= 0.14*a["W"] else 0.15)
    if cu: a.update(cx=float(np.median([x[1] for x in cu])), cy=float(np.median([x[2] for x in cu])), w=float(np.median([x[3] for x in cu])), n=len(cu))
    prm = dict(nombre=p["nombre"], abajo=dict(file=fab, inicio=ini_b, crop=crop_abajo(a)),
               arriba=dict(file=far, inicio=ini_a, crop=crop_arriba(far, r, ini_a, fin_ar)),
               T_FIN_FRASE=t_fin, T_DESCONGELA=round(t_desc,4), frase=p["frase"], fin_arriba=fin_ar,
               fin_palabra=fin_palabra, fin_txt=p["fin_txt"], duracion_total=round(total,3),
               salida=os.path.abspath(os.path.join(dsal, f"split_{p['nombre']}.mp4")))
    d = os.path.join(dpares, p["id"]); os.makedirs(d, exist_ok=True)
    json.dump(prm, open(os.path.join(d,"params.json"),"w"), indent=1, ensure_ascii=False)
    print(p["id"], p["abajo"], p["arriba"], f"ini_b={ini_b} Tfin={t_fin} Tdesc={t_desc:.3f} arriba {ini_a:.2f}->{fin_ar:.2f} ({fin_ar-ini_a:.1f}s) total={total:.1f}s",
          "abajo:",prm["abajo"]["crop"]["escala"],prm["abajo"]["crop"]["cara_ancho"],"| SOBRA abajo %.1fs"%(-falta) if falta<0 else "| ¡¡FALTA abajo %.1fs!!"%falta)
