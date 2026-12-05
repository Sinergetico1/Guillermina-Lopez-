"""Analiza en lote: voz y cara de cada toma de Guille, y cara/primer frame de cada clip de arriba.
uso: python analizar_lote.py DIR_ABAJO DIR_ARRIBA salida.json"""
import sys, glob, os, json, numpy as np
sys.argv_backup = sys.argv
from analizar import rms_db, caras   # funciones reutilizadas
import soundfile as sf
da, dr, out = sys.argv[1:4]
R = {"abajo": {}, "arriba": {}}
for f in sorted(glob.glob(da+"/*.MOV")):
    r = rms_db(f); voz = np.where(r > -40)[0]
    if not len(voz): R["abajo"][f] = None; continue
    ini = voz[0]; fin = voz[0]
    for k in voz:
        if (k-fin)*0.05 > 3.0: break
        fin = k
    W,H,c = caras(f, cada=1.0, maxt=40)
    med = lambda i: float(np.median([x[i] for x in c])) if c else None
    R["abajo"][f] = dict(inicio_voz=ini*0.05, fin_voz=(fin+1)*0.05, dur=len(r)*0.05, W=W, H=H, n=len(c), cx=med(1), cy=med(2), w=med(3))
    print(os.path.basename(f)[:8], R["abajo"][f], flush=True)
for f in sorted(glob.glob(dr+"/*.mp4")):
    W,H,c = caras(f, cada=0.5)
    med = lambda i: float(np.median([x[i] for x in c])) if c else None
    R["arriba"][f] = dict(W=W, H=H, n=len(c), cx=med(1), cy=med(2), w=med(3))
    print(os.path.basename(f), R["arriba"][f], flush=True)
json.dump(R, open(out, "w"), indent=1)
