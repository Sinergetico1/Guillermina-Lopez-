"""Analiza un par (abajo, arriba): inicio/fin acústico de Guille y caras.
uso: python analizar.py abajo.MOV arriba.mp4 salida.json"""
import sys, json, subprocess, numpy as np, soundfile as sf, cv2, tempfile, os

def rms_db(path, t0=0, dur=None):
    tmp = tempfile.mktemp(suffix=".wav")
    cmd = ["ffmpeg","-v","error","-y","-ss",str(t0),"-i",path]+(["-t",str(dur)] if dur else [])+["-vn","-ac","1","-ar","48000",tmp]
    subprocess.run(cmd, check=True); a,sr = sf.read(tmp); os.remove(tmp)
    w = int(0.05*sr); n = len(a)//w
    return 20*np.log10(np.sqrt((a[:n*w].reshape(n,w)**2).mean(1))+1e-12)

def caras(path, cada=0.5, maxt=None, mint=0.0, minfrac=0.08):
    cap = cv2.VideoCapture(path)  # OpenCV aplica la rotación de metadatos
    fps = cap.get(cv2.CAP_PROP_FPS); n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    det = cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_frontalface_default.xml")
    out=[]; W=H=None
    for i in range(int(mint*fps), n, max(1,int(fps*cada))):
        if maxt and i/fps>maxt: break
        cap.set(cv2.CAP_PROP_POS_FRAMES, i); ok, f = cap.read()
        if not ok: break
        H,W = f.shape[:2]; g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        fs = det.detectMultiScale(g, 1.1, 6, minSize=(int(W*minfrac),)*2)
        if len(fs): x,y,w,h = max(fs, key=lambda r:r[2]*r[3]); out.append([i/fps,x+w/2,y+h/2,w])
    return W,H,out

def _main():
  abajo, arriba, salida = sys.argv[1:4]
  r = rms_db(abajo); voz = np.where(r > -40)[0]
  # primer tramo de voz: desde la 1a ventana > -40 hasta el último instante antes de un silencio >= 3 s
  ini = voz[0]; fin = voz[0]
  for k in voz:
      if (k - fin)*0.05 > 3.0: break
      fin = k
  inicio_voz = ini*0.05; fin_voz = (fin+1)*0.05   # primer instante en que cae < -40 y no vuelve
  Wb,Hb,cb = caras(abajo, maxt=40); Wa,Ha,ca = caras(arriba)
  med = lambda L,i: float(np.median([c[i] for c in L])) if L else None
  res = dict(abajo=dict(file=abajo,W=Wb,H=Hb,inicio_voz=inicio_voz,fin_voz=fin_voz,
                        cara=dict(n=len(cb),cx=med(cb,1),cy=med(cb,2),w=med(cb,3))),
             arriba=dict(file=arriba,W=Wa,H=Ha,cara=dict(n=len(ca),cx=med(ca,1),cy=med(ca,2),w=med(ca,3))))
  json.dump(res, open(salida,"w"), indent=1); print(json.dumps(res, indent=1))

if __name__ == "__main__":
  _main()
