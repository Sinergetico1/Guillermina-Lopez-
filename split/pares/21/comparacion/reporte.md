# Reporte — split_cierre_poderoso.mp4

## Archivos y rol
- ABAJO (Guille): `IMG_0791.MOV`
- ARRIBA: `A21.mp4` (ver nombres originales en split/README.md)

## Tiempos
- Recorte de abajo desde 0.28 s (primera palabra en 0.00–0.05 s).
- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): 3.45 s.
- T_DESCONGELA = T_FIN_FRASE + 1.27 → frame 142 = 4.733 s.
- Tramo de arriba: 0.03 → 38.02 s («…levanta la guardia») + 0.11 s; total 1285 frames (42.83 s).

## Frase del cuadro
«El CIERRE más / PODEROSO en ventas» — Montserrat ExtraBold 80 px, líneas de base [774, 868], anchos [614, 930] px.

## Recortes
- Abajo: escala 1.28 (1382x2458), recorte 1080x998 en x=0, y=1460; cara ≈ 325 px de ancho.
- Arriba: escala 1.5 (1080x1920), recorte 1080x922 en x=0, y=338 (cara mediana del tramo).

## Criterios medidos (trabajo/verificar.py)
- ✅ **1_formato**: 1080x1920 30/1 h264 yuv420p aac 48000Hz 2ch
- ✅ **1_duracion**: 1285 frames = 42.833s (esperado 42.830s)
- ✅ **2_sin_barras_negras**: luma máxima a lo largo del video de cada borde (arr: sup/inf/izq/der, abj: sup/inf/izq/der) = [255, 253, 255, 255, 218, 138, 119, 124]; mínimo en frames clave 25.5 (bajo 8 solo si el propio clip es oscuro en ese momento)
- ✅ **2_sin_separador**: desv. estándar fila 921 = 78.1 (no es una línea uniforme)
- ✅ **3_congelado**: máx diff frames 0..141 = 0.017; diff media en los 10 frames desde 142 = 36.780 (mín 0.056, máx 154.270; con fuentes de 25 fps 1 de cada 5 frames se repite)
- ✅ **4_T_DESCONGELA**: descongela en frame 142 = 4.733s; fin acústico 3.45s + 1.27 = 4.720s; voz empieza en 0.00s
- ✅ **5_cuadro_posicion**: caja x 27–1047, y 682–904
- ✅ **5_cuadro_presente_ausente**: frame 141: 78% blanco, dif. vs cuadro 0.2; frame 142: 1% blanco, dif. vs cuadro 140.8
- ✅ **5_texto**: 2 líneas, centro x 538 (536), línea más ancha 923px
- ✅ **5_ocr**: OCR «El CIERRE más PODEROSO en ventas» vs «El CIERRE más PODEROSO en ventas»: similitud sin acentos 1.000 (Tesseract confunde acentos en mayúsculas; la exactitud letra por letra la da la comparación de píxeles)
- ✅ **5_pixeles_vs_frase_aprobada**: diferencia media vs PNG de la frase aprobada (con acentos) = 0.24/255
- ✅ **6_loudness**: integrado -14.0 LUFS (ffmpeg) / -14.0 (pyloudnorm); true peak -1.9 dBTP
- ✅ **6_tramos**: Guille -14.0 LUFS, arriba -14.0 LUFS, diferencia 0.03 LU
- ✅ **6_transcripcion_tramos**: antes: «Me acabo de encontrar con algo que tienen que ver.» | después: «Y el más poderoso de mis cierres que ha cambiado muchas veces  y que se usa mucho en trans…eje venir y la gente levanta la guardia.»
- ✅ **7_cara_guille**: centro x 45.5%, y 34.1% (340px), ancho 329px (n=85)
- ✅ **8_sin_extras**: sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro

## Notas
- La carpeta `spec/` de la referencia no venía en Drive: las capturas de `comparacion/` muestran solo el resultado (1 s, T_DESCONGELA−1, T_DESCONGELA, mitad, último frame).
- Clip de arriba vertical (no 16:9): se escala a 1080 de ancho y se recorta 922 de alto centrado en la cara; los subtítulos quemados del clip pueden quedar fuera o bajo el cuadro.
- Audio: pico real previo a limitar 1.2 dBTP; si pasaba de −1.2 se aplicó limitador de picos suave (5 ms).
- Cara de Guille de 325 px (objetivo 215 ±20 %): la toma original no permite achicarla sin barras, o se amplió para centrarla en x≈47 %.
