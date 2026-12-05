# Reporte — split_cierre_amarre.mp4

## Archivos y rol
- ABAJO (Guille): `IMG_0797.MOV`
- ARRIBA: `A15.mp4` (ver nombres originales en split/README.md)

## Tiempos
- Recorte de abajo desde 0.56 s (primera palabra en 0.00–0.05 s).
- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): 2.80 s.
- T_DESCONGELA = T_FIN_FRASE + 1.27 → frame 122 = 4.067 s.
- Tramo de arriba: 0.00 → 39.86 s («…negocio es tuyo») + 0.11 s; total 1321 frames (44.03 s).

## Frase del cuadro
«El CIERRE para que / siempre te digan SÍ» — Montserrat ExtraBold 80 px, líneas de base [774, 868], anchos [810, 823] px.

## Recortes
- Abajo: escala 1.1 (1188x2112), recorte 1080x998 en x=108, y=950; cara ≈ 287 px de ancho.
- Arriba: escala 1.5 (1080x1920), recorte 1080x922 en x=0, y=185 (cara mediana del tramo).

## Criterios medidos (trabajo/verificar.py)
- ✅ **1_formato**: 1080x1920 30/1 h264 yuv420p aac 48000Hz 2ch
- ✅ **1_duracion**: 1321 frames = 44.033s (esperado 44.037s)
- ✅ **2_sin_barras_negras**: luma máxima a lo largo del video de cada borde (arr: sup/inf/izq/der, abj: sup/inf/izq/der) = [131, 190, 142, 146, 175, 99, 168, 174]; mínimo en frames clave 55.7 (bajo 8 solo si el propio clip es oscuro en ese momento)
- ✅ **2_sin_separador**: desv. estándar fila 921 = 65.6 (no es una línea uniforme)
- ✅ **3_congelado**: máx diff frames 0..121 = 0.025; diff media en los 10 frames desde 122 = 7.954 (mín 2.573, máx 11.485; con fuentes de 25 fps 1 de cada 5 frames se repite)
- ✅ **4_T_DESCONGELA**: descongela en frame 122 = 4.067s; fin acústico 2.80s + 1.27 = 4.070s; voz empieza en 0.00s
- ✅ **5_cuadro_posicion**: caja x 25–1047, y 682–905
- ✅ **5_cuadro_presente_ausente**: frame 121: 78% blanco, dif. vs cuadro 0.2; frame 122: 0% blanco, dif. vs cuadro 94.0
- ✅ **5_texto**: 2 líneas, centro x 538 (536), línea más ancha 825px
- ✅ **5_ocr**: OCR «El CIERRE para que siempre te digan SI» vs «El CIERRE para que siempre te digan SÍ»: similitud sin acentos 1.000 (Tesseract confunde acentos en mayúsculas; la exactitud letra por letra la da la comparación de píxeles)
- ✅ **5_pixeles_vs_frase_aprobada**: diferencia media vs PNG de la frase aprobada (con acentos) = 0.23/255
- ✅ **6_loudness**: integrado -14.4 LUFS (ffmpeg) / -14.5 (pyloudnorm); true peak -2.3 dBTP
- ✅ **6_tramos**: Guille -15.1 LUFS, arriba -14.4 LUFS, diferencia 0.70 LU
- ✅ **6_transcripcion_tramos**: antes: «Esto está buenísimo y necesito que lo vean.» | después: «hay un cierre que viene siendo poner una pregunta al final de cualquier frase  para que la…mo lo quiere pagar y el negocio es tuyo.»
- ✅ **7_cara_guille**: centro x 50.8%, y 30.5% (304px), ancho 289px (n=89)
- ✅ **8_sin_extras**: sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro

## Notas
- La carpeta `spec/` de la referencia no venía en Drive: las capturas de `comparacion/` muestran solo el resultado (1 s, T_DESCONGELA−1, T_DESCONGELA, mitad, último frame).
- Clip de arriba vertical (no 16:9): se escala a 1080 de ancho y se recorta 922 de alto centrado en la cara; los subtítulos quemados del clip pueden quedar fuera o bajo el cuadro.
- Audio: pico real previo a limitar 3.2 dBTP; si pasaba de −1.2 se aplicó limitador de picos suave (5 ms).
- Cara de Guille de 287 px (objetivo 215 ±20 %): la toma original no permite achicarla sin barras, o se amplió para centrarla en x≈47 %.
