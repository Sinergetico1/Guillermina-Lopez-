# Reporte — split_ya_eres_lider.mp4

## Archivos y rol
- ABAJO (Guille): `IMG_0819.MOV`
- ARRIBA: `A22.mp4` (ver nombres originales en split/README.md)

## Tiempos
- Recorte de abajo desde 0.42 s (primera palabra en 0.00–0.05 s).
- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): 3.70 s.
- T_DESCONGELA = T_FIN_FRASE + 1.27 → frame 149 = 4.967 s.
- Tramo de arriba: 0.00 → 34.64 s («…quien eres») + 0.11 s; total 1192 frames (39.73 s).

## Frase del cuadro
«Ya eres LÍDER, / aunque no lo creas» — Montserrat ExtraBold 80 px, líneas de base [774, 868], anchos [606, 809] px.

## Recortes
- Abajo: escala 1.05 (1134x2016), recorte 1080x998 en x=54, y=706; cara ≈ 286 px de ancho.
- Arriba: escala 2.25 (1080x1922), recorte 1080x922 en x=0, y=534 (cara mediana del tramo).

## Criterios medidos (trabajo/verificar.py)
- ✅ **1_formato**: 1080x1920 30/1 h264 yuv420p aac 48000Hz 2ch
- ✅ **1_duracion**: 1192 frames = 39.733s (esperado 39.717s)
- ✅ **2_sin_barras_negras**: luma máxima a lo largo del video de cada borde (arr: sup/inf/izq/der, abj: sup/inf/izq/der) = [205, 159, 198, 207, 200, 137, 173, 158]; mínimo en frames clave 76.4 (bajo 8 solo si el propio clip es oscuro en ese momento)
- ✅ **2_sin_separador**: desv. estándar fila 921 = 58.9 (no es una línea uniforme)
- ✅ **3_congelado**: máx diff frames 0..148 = 0.017; diff media en los 10 frames desde 149 = 0.374 (mín 0.175, máx 0.570; con fuentes de 25 fps 1 de cada 5 frames se repite)
- ✅ **4_T_DESCONGELA**: descongela en frame 149 = 4.967s; fin acústico 3.70s + 1.27 = 4.970s; voz empieza en 0.00s
- ✅ **5_cuadro_posicion**: caja x 25–1047, y 681–905
- ✅ **5_cuadro_presente_ausente**: frame 148: 83% blanco, dif. vs cuadro 0.2; frame 149: 0% blanco, dif. vs cuadro 101.6
- ✅ **5_texto**: 2 líneas, centro x 536 (536), línea más ancha 804px
- ✅ **5_ocr**: OCR «Ya eres LÍDER, aunque no lo creas» vs «Ya eres LÍDER, aunque no lo creas»: similitud sin acentos 1.000 (Tesseract confunde acentos en mayúsculas; la exactitud letra por letra la da la comparación de píxeles)
- ✅ **5_pixeles_vs_frase_aprobada**: diferencia media vs PNG de la frase aprobada (con acentos) = 0.19/255
- ✅ **6_loudness**: integrado -13.9 LUFS (ffmpeg) / -14.0 (pyloudnorm); true peak -2.1 dBTP
- ✅ **6_tramos**: Guille -14.0 LUFS, arriba -14.0 LUFS, diferencia 0.01 LU
- ✅ **6_transcripcion_tramos**: antes: «Ya vieron este mensaje, está espectacular.» | después: «Uno, por sorprendente que parezca, nace siendo líder.  Lo que pasa es que no se lo cree.  … hacer es vivir de acuerdo a quién eres.»
- ✅ **7_cara_guille**: centro x 50.7%, y 30.3% (302px), ancho 289px (n=78)
- ✅ **8_sin_extras**: sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro

## Notas
- La carpeta `spec/` de la referencia no venía en Drive: las capturas de `comparacion/` muestran solo el resultado (1 s, T_DESCONGELA−1, T_DESCONGELA, mitad, último frame).
- Clip de arriba vertical (no 16:9): se escala a 1080 de ancho y se recorta 922 de alto centrado en la cara; los subtítulos quemados del clip pueden quedar fuera o bajo el cuadro.
- Audio: pico real previo a limitar 3.8 dBTP; si pasaba de −1.2 se aplicó limitador de picos suave (5 ms).
- Cara de Guille de 286 px (objetivo 215 ±20 %): la toma original no permite achicarla sin barras, o se amplió para centrarla en x≈47 %.
