# Reporte — split_hacer_caso.mp4

## Archivos y rol
- ABAJO (Guille): `IMG_0818.MOV`
- ARRIBA: `A09.mp4` (ver nombres originales en split/README.md)

## Tiempos
- Recorte de abajo desde 0.72 s (primera palabra en 0.00–0.05 s).
- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): 3.05 s.
- T_DESCONGELA = T_FIN_FRASE + 1.27 → frame 130 = 4.333 s.
- Tramo de arriba: 116.50 → 146.96 s («…de lo que le piden») + 0.11 s; total 1047 frames (34.90 s).

## Frase del cuadro
«Lo que de verdad / necesita tu EMPRESA» — Montserrat ExtraBold 80 px, líneas de base [774, 868], anchos [738, 914] px.

## Recortes
- Abajo: escala 1.0 (1080x1920), recorte 1080x998 en x=0, y=671; cara ≈ 290 px de ancho.
- Arriba: escala 1.985 (1080x1922), recorte 1080x922 en x=0, y=443 (cara mediana del tramo).

## Criterios medidos (trabajo/verificar.py)
- ✅ **1_formato**: 1080x1920 30/1 h264 yuv420p aac 48000Hz 2ch
- ✅ **1_duracion**: 1047 frames = 34.900s (esperado 34.903s)
- ✅ **2_sin_barras_negras**: luma máxima a lo largo del video de cada borde (arr: sup/inf/izq/der, abj: sup/inf/izq/der) = [136, 42, 62, 58, 201, 56, 177, 165]; mínimo en frames clave 36.0 (bajo 8 solo si el propio clip es oscuro en ese momento)
- ✅ **2_sin_separador**: desv. estándar fila 921 = 39.4 (no es una línea uniforme)
- ✅ **3_congelado**: máx diff frames 0..129 = 0.020; diff media en los 10 frames desde 130 = 0.747 (mín 0.170, máx 1.482; con fuentes de 25 fps 1 de cada 5 frames se repite)
- ✅ **4_T_DESCONGELA**: descongela en frame 130 = 4.333s; fin acústico 3.05s + 1.27 = 4.320s; voz empieza en 0.00s
- ✅ **5_cuadro_posicion**: caja x 27–1047, y 682–905
- ✅ **5_cuadro_presente_ausente**: frame 129: 78% blanco, dif. vs cuadro 0.2; frame 130: 0% blanco, dif. vs cuadro 157.5
- ✅ **5_texto**: 2 líneas, centro x 538 (536), línea más ancha 910px
- ✅ **5_ocr**: OCR «Lo que de verdad necesita tu EMPRESA» vs «Lo que de verdad necesita tu EMPRESA»: similitud sin acentos 1.000 (Tesseract confunde acentos en mayúsculas; la exactitud letra por letra la da la comparación de píxeles)
- ✅ **5_pixeles_vs_frase_aprobada**: diferencia media vs PNG de la frase aprobada (con acentos) = 0.24/255
- ✅ **6_loudness**: integrado -14.1 LUFS (ffmpeg) / -14.1 (pyloudnorm); true peak -1.3 dBTP
- ✅ **6_tramos**: Guille -14.6 LUFS, arriba -14.0 LUFS, diferencia 0.58 LU
- ✅ **6_transcripcion_tramos**: antes: «No saben lo que acabo de ver. Tienen que verlo.» | después: «Contratado.  Estoy cansado de un personal hasta aquí que sabe mucho, muy profesional, pero…líos porque hace más de lo que le piden.»
- ✅ **7_cara_guille**: centro x 48.1%, y 30.3% (302px), ancho 289px (n=70)
- ✅ **8_sin_extras**: sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro

## Notas
- La carpeta `spec/` de la referencia no venía en Drive: las capturas de `comparacion/` muestran solo el resultado (1 s, T_DESCONGELA−1, T_DESCONGELA, mitad, último frame).
- Clip de arriba vertical (no 16:9): se escala a 1080 de ancho y se recorta 922 de alto centrado en la cara; los subtítulos quemados del clip pueden quedar fuera o bajo el cuadro.
- Audio: pico real previo a limitar 2.7 dBTP; si pasaba de −1.2 se aplicó limitador de picos suave (5 ms).
- Cara de Guille de 290 px (objetivo 215 ±20 %): la toma original no permite achicarla sin barras, o se amplió para centrarla en x≈47 %.
