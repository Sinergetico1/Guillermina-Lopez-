# Reporte — split_voz_ventas.mp4

## Archivos y rol
- ABAJO (Guille): `IMG_0832.MOV`
- ARRIBA: `A16.mp4` (ver nombres originales en split/README.md)

## Tiempos
- Recorte de abajo desde 0.44 s (primera palabra en 0.00–0.05 s).
- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): 3.15 s.
- T_DESCONGELA = T_FIN_FRASE + 1.27 → frame 133 = 4.433 s.
- Tramo de arriba: 4.00 → 39.78 s («…emocionar la persona») + 0.11 s; total 1210 frames (40.33 s).

## Frase del cuadro
«Cómo usar tu VOZ / para VENDER más» — Montserrat ExtraBold 80 px, líneas de base [774, 868], anchos [774, 769] px.

## Recortes
- Abajo: escala 1.04 (1124x1996), recorte 1080x998 en x=0, y=998; cara ≈ 242 px de ancho.
- Arriba: escala 1.5 (1080x1920), recorte 1080x922 en x=0, y=141 (cara mediana del tramo).

## Criterios medidos (trabajo/verificar.py)
- ✅ **1_formato**: 1080x1920 30/1 h264 yuv420p aac 48000Hz 2ch
- ✅ **1_duracion**: 1210 frames = 40.333s (esperado 40.323s)
- ✅ **2_sin_barras_negras**: luma máxima a lo largo del video de cada borde (arr: sup/inf/izq/der, abj: sup/inf/izq/der) = [254, 253, 255, 243, 202, 55, 123, 125]; mínimo en frames clave 43.9 (bajo 8 solo si el propio clip es oscuro en ese momento)
- ✅ **2_sin_separador**: desv. estándar fila 921 = 37.9 (no es una línea uniforme)
- ✅ **3_congelado**: máx diff frames 0..132 = 0.033; diff media en los 10 frames desde 133 = 1.989 (mín 0.036, máx 3.866; con fuentes de 25 fps 1 de cada 5 frames se repite)
- ✅ **4_T_DESCONGELA**: descongela en frame 133 = 4.433s; fin acústico 3.15s + 1.27 = 4.420s; voz empieza en 0.00s
- ✅ **5_cuadro_posicion**: caja x 26–1047, y 682–905
- ✅ **5_cuadro_presente_ausente**: frame 132: 80% blanco, dif. vs cuadro 0.2; frame 133: 0% blanco, dif. vs cuadro 103.5
- ✅ **5_texto**: 2 líneas, centro x 536 (536), línea más ancha 770px
- ✅ **5_ocr**: OCR «Cómo usar tu VOZ para VENDER más» vs «Cómo usar tu VOZ para VENDER más»: similitud sin acentos 1.000 (Tesseract confunde acentos en mayúsculas; la exactitud letra por letra la da la comparación de píxeles)
- ✅ **5_pixeles_vs_frase_aprobada**: diferencia media vs PNG de la frase aprobada (con acentos) = 0.23/255
- ✅ **6_loudness**: integrado -14.0 LUFS (ffmpeg) / -14.0 (pyloudnorm); true peak -2.1 dBTP
- ✅ **6_tramos**: Guille -14.0 LUFS, arriba -14.0 LUFS, diferencia 0.02 LU
- ✅ **6_transcripcion_tramos**: antes: «no saben cómo me impactó este vídeo.» | después: «Todo al final se deduce a una sola palabra, la negociación.  Dicen que la mejor negociació…to más alto para emocionar a la persona.»
- ✅ **7_cara_guille**: centro x 46.0%, y 33.7% (336px), ancho 241px (n=81)
- ✅ **8_sin_extras**: sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro

## Notas
- La carpeta `spec/` de la referencia no venía en Drive: las capturas de `comparacion/` muestran solo el resultado (1 s, T_DESCONGELA−1, T_DESCONGELA, mitad, último frame).
- Clip de arriba vertical (no 16:9): se escala a 1080 de ancho y se recorta 922 de alto centrado en la cara; los subtítulos quemados del clip pueden quedar fuera o bajo el cuadro.
- Audio: pico real previo a limitar 1.6 dBTP; si pasaba de −1.2 se aplicó limitador de picos suave (5 ms).
