# Reporte — split_colaboracion_arriba.mp4

## Archivos y rol
- ABAJO (Guille): `IMG_0831.MOV`
- ARRIBA: `A02.mp4` (ver nombres originales en split/README.md)

## Tiempos
- Recorte de abajo desde 0.52 s (primera palabra en 0.00–0.05 s).
- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): 3.50 s.
- T_DESCONGELA = T_FIN_FRASE + 1.27 → frame 143 = 4.767 s.
- Tramo de arriba: 0.00 → 42.44 s («…círculo correcto») + 0.11 s; total 1420 frames (47.33 s).

## Frase del cuadro
«Por qué ARRIBA no / hay COMPETENCIA?» — Montserrat ExtraBold 80 px, líneas de base [774, 868], anchos [821, 850] px.

## Recortes
- Abajo: escala 1.0 (1080x1920), recorte 1080x998 en x=0, y=922; cara ≈ 212 px de ancho.
- Arriba: escala 1.5 (1080x1920), recorte 1080x922 en x=0, y=72 (cara mediana del tramo).

## Criterios medidos (trabajo/verificar.py)
- ✅ **1_formato**: 1080x1920 30/1 h264 yuv420p aac 48000Hz 2ch
- ✅ **1_duracion**: 1420 frames = 47.333s (esperado 47.317s)
- ✅ **2_sin_barras_negras**: luma máxima a lo largo del video de cada borde (arr: sup/inf/izq/der, abj: sup/inf/izq/der) = [79, 213, 91, 121, 179, 44, 142, 128]; mínimo en frames clave 38.4 (bajo 8 solo si el propio clip es oscuro en ese momento)
- ✅ **2_sin_separador**: desv. estándar fila 921 = 71.4 (no es una línea uniforme)
- ✅ **3_congelado**: máx diff frames 0..142 = 0.023; diff media en los 10 frames desde 143 = 2.103 (mín 0.018, máx 4.265; con fuentes de 25 fps 1 de cada 5 frames se repite)
- ✅ **4_T_DESCONGELA**: descongela en frame 143 = 4.767s; fin acústico 3.50s + 1.27 = 4.770s; voz empieza en 0.00s
- ✅ **5_cuadro_posicion**: caja x 26–1047, y 682–905
- ✅ **5_cuadro_presente_ausente**: frame 142: 77% blanco, dif. vs cuadro 0.3; frame 143: 3% blanco, dif. vs cuadro 155.3
- ✅ **5_texto**: 2 líneas, centro x 536 (536), línea más ancha 841px
- ✅ **5_ocr**: OCR «Por qué ARRIBA no hay COMPETENCIA?» vs «Por qué ARRIBA no hay COMPETENCIA?»: similitud sin acentos 1.000 (Tesseract confunde acentos en mayúsculas; la exactitud letra por letra la da la comparación de píxeles)
- ✅ **5_pixeles_vs_frase_aprobada**: diferencia media vs PNG de la frase aprobada (con acentos) = 0.25/255
- ✅ **6_loudness**: integrado -14.1 LUFS (ffmpeg) / -14.1 (pyloudnorm); true peak -1.4 dBTP
- ✅ **6_tramos**: Guille -14.8 LUFS, arriba -14.1 LUFS, diferencia 0.69 LU
- ✅ **6_transcripcion_tramos**: antes: «¿ya escucharon esta reflexión? está buenísima» | después: «La competencia ocurre abajo, porque arriba la gente colabora.  Fíjate en quién compite y e…es que no estás en el círculo  correcto.»
- ✅ **7_cara_guille**: centro x 48.0%, y 32.2% (322px), ancho 212px (n=95)
- ✅ **8_sin_extras**: sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro

## Notas
- La carpeta `spec/` de la referencia no venía en Drive: las capturas de `comparacion/` muestran solo el resultado (1 s, T_DESCONGELA−1, T_DESCONGELA, mitad, último frame).
- Clip de arriba vertical (no 16:9): se escala a 1080 de ancho y se recorta 922 de alto centrado en la cara; los subtítulos quemados del clip pueden quedar fuera o bajo el cuadro.
- Audio: pico real previo a limitar 1.8 dBTP; si pasaba de −1.2 se aplicó limitador de picos suave (5 ms).
