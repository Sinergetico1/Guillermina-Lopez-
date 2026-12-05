# Reporte — split_liderazgo_iluminar.mp4

## Archivos y rol
- ABAJO (Guille): `IMG_0795.MOV`
- ARRIBA: `A04.mp4` (ver nombres originales en split/README.md)

## Tiempos
- Recorte de abajo desde 0.75 s (primera palabra en 0.00–0.05 s).
- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): 3.85 s.
- T_DESCONGELA = T_FIN_FRASE + 1.27 → frame 154 = 5.133 s.
- Tramo de arriba: 0.00 → 20.90 s («…es reconocimiento») + 0.11 s; total 784 frames (26.13 s).

## Frase del cuadro
«Lideras para BRILLAR / o para ILUMINAR?» — Montserrat ExtraBold 80 px, líneas de base [774, 868], anchos [910, 763] px.

## Recortes
- Abajo: escala 1.06 (1144x2036), recorte 1080x998 en x=64, y=914; cara ≈ 314 px de ancho.
- Arriba: escala 1.5 (1080x1920), recorte 1080x922 en x=0, y=234 (cara mediana del tramo).

## Criterios medidos (trabajo/verificar.py)
- ✅ **1_formato**: 1080x1920 30/1 h264 yuv420p aac 48000Hz 2ch
- ✅ **1_duracion**: 784 frames = 26.133s (esperado 26.143s)
- ✅ **2_sin_barras_negras**: luma máxima a lo largo del video de cada borde (arr: sup/inf/izq/der, abj: sup/inf/izq/der) = [111, 64, 92, 118, 184, 166, 158, 122]; mínimo en frames clave 26.1 (bajo 8 solo si el propio clip es oscuro en ese momento)
- ✅ **2_sin_separador**: desv. estándar fila 921 = 34.3 (no es una línea uniforme)
- ✅ **3_congelado**: máx diff frames 0..153 = 0.018; diff media en los 10 frames desde 154 = 0.397 (mín 0.122, máx 0.551; con fuentes de 25 fps 1 de cada 5 frames se repite)
- ✅ **4_T_DESCONGELA**: descongela en frame 154 = 5.133s; fin acústico 3.85s + 1.27 = 5.120s; voz empieza en 0.00s
- ✅ **5_cuadro_posicion**: caja x 26–1047, y 682–905
- ✅ **5_cuadro_presente_ausente**: frame 153: 77% blanco, dif. vs cuadro 0.2; frame 154: 24% blanco, dif. vs cuadro 149.0
- ✅ **5_texto**: 2 líneas, centro x 538 (536), línea más ancha 902px
- ✅ **5_ocr**: OCR «Lideras para BRILLAR o para ILUMINAR?» vs «Lideras para BRILLAR o para ILUMINAR?»: similitud sin acentos 1.000 (Tesseract confunde acentos en mayúsculas; la exactitud letra por letra la da la comparación de píxeles)
- ✅ **5_pixeles_vs_frase_aprobada**: diferencia media vs PNG de la frase aprobada (con acentos) = 0.24/255
- ✅ **6_loudness**: integrado -14.2 LUFS (ffmpeg) / -14.2 (pyloudnorm); true peak -1.4 dBTP
- ✅ **6_tramos**: Guille -14.2 LUFS, arriba -14.1 LUFS, diferencia 0.13 LU
- ✅ **6_transcripcion_tramos**: antes: «no saben lo mucho que me hizo pensar este vídeo» | después: «Recordemos la gran diferencia, la arrogancia es la propia de aquella persona que quiere  s…í no hay arrogancia, hay reconocimiento.»
- ✅ **7_cara_guille**: centro x 51.7%, y 32.5% (324px), ancho 316px (n=50)
- ✅ **8_sin_extras**: sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro

## Notas
- La carpeta `spec/` de la referencia no venía en Drive: las capturas de `comparacion/` muestran solo el resultado (1 s, T_DESCONGELA−1, T_DESCONGELA, mitad, último frame).
- Clip de arriba vertical (no 16:9): se escala a 1080 de ancho y se recorta 922 de alto centrado en la cara; los subtítulos quemados del clip pueden quedar fuera o bajo el cuadro.
- Audio: pico real previo a limitar 1.5 dBTP; si pasaba de −1.2 se aplicó limitador de picos suave (5 ms).
- Cara de Guille de 314 px (objetivo 215 ±20 %): la toma original no permite achicarla sin barras, o se amplió para centrarla en x≈47 %.
