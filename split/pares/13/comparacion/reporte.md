# Reporte — split_formatos_instagram.mp4

## Archivos y rol
- ABAJO (Guille): `IMG_0801.MOV`
- ARRIBA: `A13.mp4` (ver nombres originales en split/README.md)

## Tiempos
- Recorte de abajo desde 0.46 s (primera palabra en 0.00–0.05 s).
- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): 3.90 s.
- T_DESCONGELA = T_FIN_FRASE + 1.27 → frame 155 = 5.167 s.
- Tramo de arriba: 0.00 → 38.40 s («…todos los días») + 0.11 s; total 1310 frames (43.67 s).

## Frase del cuadro
«Lo estás haciendo MAL / en INSTAGRAM?» — Montserrat ExtraBold 80 px, líneas de base [774, 868], anchos [980, 691] px.

## Recortes
- Abajo: escala 1.0 (1080x1920), recorte 1080x998 en x=0, y=836; cara ≈ 251 px de ancho.
- Arriba: escala 1.5 (1080x1920), recorte 1080x922 en x=0, y=347 (cara mediana del tramo).

## Criterios medidos (trabajo/verificar.py)
- ✅ **1_formato**: 1080x1920 30/1 h264 yuv420p aac 48000Hz 2ch
- ✅ **1_duracion**: 1310 frames = 43.667s (esperado 43.677s)
- ✅ **2_sin_barras_negras**: luma máxima a lo largo del video de cada borde (arr: sup/inf/izq/der, abj: sup/inf/izq/der) = [134, 217, 145, 150, 195, 65, 137, 66]; mínimo en frames clave 47.8 (bajo 8 solo si el propio clip es oscuro en ese momento)
- ✅ **2_sin_separador**: desv. estándar fila 921 = 76.4 (no es una línea uniforme)
- ✅ **3_congelado**: máx diff frames 0..154 = 0.023; diff media en los 10 frames desde 155 = 1.085 (mín 0.018, máx 2.605; con fuentes de 25 fps 1 de cada 5 frames se repite)
- ✅ **4_T_DESCONGELA**: descongela en frame 155 = 5.167s; fin acústico 3.90s + 1.27 = 5.170s; voz empieza en 0.00s
- ✅ **5_cuadro_posicion**: caja x 27–1047, y 682–905
- ✅ **5_cuadro_presente_ausente**: frame 154: 78% blanco, dif. vs cuadro 0.3; frame 155: 56% blanco, dif. vs cuadro 96.4
- ✅ **5_texto**: 2 líneas, centro x 538 (536), línea más ancha 973px
- ✅ **5_ocr**: OCR «Lo estás haciendo MAL en INSTAGRAM?» vs «Lo estás haciendo MAL en INSTAGRAM?»: similitud sin acentos 1.000 (Tesseract confunde acentos en mayúsculas; la exactitud letra por letra la da la comparación de píxeles)
- ✅ **5_pixeles_vs_frase_aprobada**: diferencia media vs PNG de la frase aprobada (con acentos) = 0.27/255
- ✅ **6_loudness**: integrado -14.2 LUFS (ffmpeg) / -14.3 (pyloudnorm); true peak -2.4 dBTP
- ✅ **6_tramos**: Guille -14.6 LUFS, arriba -14.3 LUFS, diferencia 0.34 LU
- ✅ **6_transcripcion_tramos**: antes: «¿Ya vieron lo que acabo de encontrar?  ¡Está buenísimo!» | después: «El 90% de las personas que publican en Instagram lo están haciendo mal.  Te voy a contar p…eles al mes  y historias todos los días.»
- ✅ **7_cara_guille**: centro x 45.1%, y 30.1% (300px), ancho 248px (n=80)
- ✅ **8_sin_extras**: sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro

## Notas
- La carpeta `spec/` de la referencia no venía en Drive: las capturas de `comparacion/` muestran solo el resultado (1 s, T_DESCONGELA−1, T_DESCONGELA, mitad, último frame).
- Clip de arriba vertical (no 16:9): se escala a 1080 de ancho y se recorta 922 de alto centrado en la cara; los subtítulos quemados del clip pueden quedar fuera o bajo el cuadro.
- Audio: pico real previo a limitar 1.6 dBTP; si pasaba de −1.2 se aplicó limitador de picos suave (5 ms).
