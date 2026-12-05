# Reporte — split_yokoi_limpieza.mp4

## Archivos y rol
- ABAJO: `IMG_0783.MOV` (carpeta Guille hablando) — 1080x1920 (iPhone, rotado), 60 fps, 56.5 s. Frase: «¿Ya vieron este video? Está buenísimo.»
- ARRIBA: `Aprender a hacernos responsables de nuestros errores - Yokoi Kenji….mp4` (A01) — 720x1280, 30 fps, 22.4 s.

## Tiempos
- Recorte de abajo: desde 0.95 s (voz arranca en 0.96 s del original → ~0.01–0.05 s en el render).
- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): 3.30 s. Whisper daba 3.53 s; se usa el acústico.
- T_DESCONGELA = 3.30 + 1.27 = 4.57 → frame 137 = 4.567 s.
- Tramo de arriba: 0.00 → 22.16 s («…voy a limpiarlo, no evadirlo») + 0.11 s = 22.27 s. Total 805 frames.

## Frase del cuadro
«Por qué LIMPIAR te / hace más PRÓSPERO?» — Montserrat ExtraBold 80 px, líneas de base [774, 868], anchos [824, 951] px.

## Recortes
- Abajo: escala 1.0 (1080x1920), recorte 1080x998 en x=0, y=752 (cara mediana en 495,1052 del original).
- Arriba: escala 1.5 (1080x1920), recorte 1080x922 en x=0, y=116 (centrado en la cara mediana, y=577).

## Criterios medidos (trabajo/verificar.py)
- ✅ **1_formato**: 1080x1920 30/1 h264 yuv420p aac 48000Hz 2ch
- ✅ **1_duracion**: 805 frames = 26.833s (esperado 26.837s)
- ✅ **2_sin_barras_negras**: luma media mínima de filas/columnas de borde = 13.2
- ✅ **2_sin_separador**: desv. estándar fila 921 = 52.1 (no es una línea uniforme)
- ✅ **3_congelado**: máx diff frames 0..136 = 0.026; mín diff en los 10 frames desde 137 = 8.261
- ✅ **4_T_DESCONGELA**: descongela en frame 137 = 4.567s; fin acústico 3.30s + 1.27 = 4.570s; voz empieza en 0.05s
- ✅ **5_cuadro_posicion**: caja x 25–1047, y 681–905
- ✅ **5_cuadro_presente_ausente**: frame 136: 76% blanco en la caja; frame 137: 0%
- ✅ **5_texto**: 2 líneas, centro x 536 (536), línea más ancha 942px
- ✅ **5_ocr**: OCR «Por qué LIMPIAR te hace más PROSPERO?» vs «Por qué LIMPIAR te hace más PRÓSPERO?» (Tesseract no lee acentos en mayúscula; se comparan sin ellos)
- ✅ **5_pixeles_vs_frase_aprobada**: diferencia media vs PNG de la frase aprobada (con acentos) = 0.27/255
- ✅ **6_loudness**: integrado -14.0 LUFS (ffmpeg) / -14.1 (pyloudnorm); true peak -1.5 dBTP
- ✅ **6_tramos**: Guille -14.3 LUFS, arriba -14.0 LUFS, diferencia 0.27 LU
- ✅ **6_transcripcion_tramos**: antes: «¿Ya vieron este video?  Está buenísimo» | después: «te voy a decir por qué hay una conexión entre la prosperidad y la limpieza  una persona qu…yo lo hice, voy a limpiarlo, no evadirlo»
- ✅ **7_cara_guille**: centro x 46.1%, y 30.2% (302px), ancho 256px (n=54)
- ✅ **8_sin_extras**: sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro

## Lo que no se pudo igualar
- **Comparación lado a lado con la referencia**: la carpeta `spec/` (spec.md, frames, palabras_whisper.json) no venía en Drive. En `comparacion/` están las capturas del resultado en 1.0 s, T_DESCONGELA−1, T_DESCONGELA, mitad y último frame, sin la referencia al lado.
- **Ancho de cara de Guille**: 256 px (objetivo 215, +19 %, dentro de ±20 %). Para achicarla habría que escalar por debajo de 1080 de ancho y quedarían barras.
- **Clip de arriba vertical**: la guía asume 16:9. Este se escala a 1080 de ancho (cubrir) y se recorta centrado en la cara, así que **los subtítulos amarillos quemados del clip quedan fuera** (están en y≈1460 del clip escalado).
- **Pico real del audio de Yokoi**: venía en +1.0 dBTP después de normalizar. Se aplicó un limitador de picos suave (5 ms) para dejarlo en −1.5 dBTP.
- **OCR**: Tesseract no lee acentos en mayúsculas («PROSPERO»). El texto se confirmó también comparando los píxeles con el PNG de la frase aprobada (diferencia 0.27/255).
- **Entrega**: no hay acceso al Escritorio de Tony desde la nube. El archivo está en `split/salida/split_yokoi_limpieza.mp4` del repositorio.
