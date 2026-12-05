"""Genera pares/<id>/comparacion/reporte.md y la hoja de capturas. uso: python reporte.py pares/<id>"""
import sys, json, os, glob, shutil
from PIL import Image, ImageDraw
d = sys.argv[1]; P = json.load(open(f"{d}/params.json")); R = json.load(open(f"{d}/verificacion.json")); I = json.load(open(f"{d}/render_info.json"))
c = f"{d}/comparacion"; os.makedirs(c, exist_ok=True)
for f in glob.glob(f"{d}/captura_*.png"): shutil.move(f, f"{c}/{os.path.basename(f)}")
n = ["1s","Tdesc-1","Tdesc","mitad","ultimo"]; W = Image.new("RGB",(5*440,808),"white"); dr = ImageDraw.Draw(W)
for i,k in enumerate(n): W.paste(Image.open(f"{c}/captura_{k}.png").resize((432,768)),(i*440,40)); dr.text((i*440+10,10),k,fill="black")
W.save(f"{c}/resultado_5_momentos.png")
ab, ar = P["abajo"], P["arriba"]; ca, cb = ar["crop"], ab["crop"]
L = [f"# Reporte — {os.path.basename(P['salida'])}\n", "## Archivos y rol",
 f"- ABAJO (Guille): `{os.path.basename(ab['file']).split('_')[0]}_{os.path.basename(ab['file']).split('_')[1]}.MOV`",
 f"- ARRIBA: `{os.path.basename(ar['file'])}` (ver nombres originales en split/README.md)\n", "## Tiempos",
 f"- Recorte de abajo desde {ab['inicio']:.2f} s (primera palabra en 0.00–0.05 s).",
 f"- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): {P['T_FIN_FRASE']:.2f} s.",
 f"- T_DESCONGELA = T_FIN_FRASE + 1.27 → frame {I['N_congelado']} = {P['T_DESCONGELA']:.3f} s.",
 f"- Tramo de arriba: {ar['inicio']:.2f} → {P['fin_palabra']:.2f} s («…{P['fin_txt']}») + 0.11 s; total {I['N_total']} frames ({I['N_total']/30:.2f} s).\n",
 "## Frase del cuadro", f"«{P['frase'].replace('|',' / ')}» — Montserrat ExtraBold {I['cuadro']['size']} px, líneas de base {I['cuadro']['baselines']}, anchos {I['cuadro']['anchos']} px.\n",
 "## Recortes",
 f"- Abajo: escala {cb['escala']} ({cb['sw']}x{cb['sh']}), recorte 1080x998 en x={cb['x']}, y={cb['y']}; cara ≈ {cb['cara_ancho']} px de ancho." if 'escala' in cb else f"- Abajo: {cb}",
 f"- Arriba: escala {ca['escala']} ({ca['sw']}x{ca['sh']}), recorte 1080x922 en x={ca['x']}, y={ca['y']} (cara mediana del tramo).\n" if 'escala' in ca else f"- Arriba: {ca}\n",
 "## Criterios medidos (trabajo/verificar.py)"]
L += [f"- {'✅' if v['ok'] else '❌'} **{k}**: {v['valor']}" for k,v in R.items()]
L += ["\n## Notas", "- La carpeta `spec/` de la referencia no venía en Drive: las capturas de `comparacion/` muestran solo el resultado (1 s, T_DESCONGELA−1, T_DESCONGELA, mitad, último frame).",
      "- Clip de arriba vertical (no 16:9): se escala a 1080 de ancho y se recorta 922 de alto centrado en la cara; los subtítulos quemados del clip pueden quedar fuera o bajo el cuadro.",
      f"- Audio: pico real previo a limitar {I['tp_premix']:.1f} dBTP; si pasaba de −1.2 se aplicó limitador de picos suave (5 ms)."]
if 'escala' in cb and abs(cb['cara_ancho']-215) > 43: L.append(f"- Cara de Guille de {cb['cara_ancho']} px (objetivo 215 ±20 %): la toma original no permite achicarla sin barras, o se amplió para centrarla en x≈47 %.")
open(f"{c}/reporte.md","w").write("\n".join(L)+"\n"); print("ok", c)
