# Reporte — split_lo_quiero_pensar.mp4

## Archivos y rol
- ABAJO (Guille): `IMG_0838.MOV`
- ARRIBA: `A24.mp4` (ver nombres originales en split/README.md)

## Tiempos
- Recorte de abajo desde 0.40 s (primera palabra en 0.00–0.05 s).
- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): 3.35 s.
- T_DESCONGELA = T_FIN_FRASE + 1.27 → frame 139 = 4.633 s.
- Tramo de arriba: 0.00 → 49.36 s («…siempre funciona») + 0.11 s; total 1623 frames (54.10 s).

## Frase del cuadro
«Te dicen «lo quiero / PENSAR»? Haz esto» — Montserrat ExtraBold 80 px, líneas de base [774, 868], anchos [806, 832] px.

## Recortes
- Abajo: escala 1.15 (1242x2208), recorte 1080x998 en x=162, y=722; cara ≈ 212 px de ancho.
- Arriba: escala 1.5 (1080x1920), recorte 1080x922 en x=0, y=206 (cara mediana del tramo).

## Criterios medidos (trabajo/verificar.py)
- ✅ **1_formato**: 1080x1920 30/1 h264 yuv420p aac 48000Hz 2ch
- ✅ **1_duracion**: 1623 frames = 54.100s (esperado 54.103s)
- ✅ **2_sin_barras_negras**: luma máxima a lo largo del video de cada borde (arr: sup/inf/izq/der, abj: sup/inf/izq/der) = [227, 106, 202, 207, 168, 88, 176, 122]; mínimo en frames clave 63.7 (bajo 8 solo si el propio clip es oscuro en ese momento)
- ✅ **2_sin_separador**: desv. estándar fila 921 = 52.2 (no es una línea uniforme)
- ✅ **3_congelado**: máx diff frames 0..138 = 0.017; diff media en los 10 frames desde 139 = 2.644 (mín 0.711, máx 7.185; con fuentes de 25 fps 1 de cada 5 frames se repite)
- ✅ **4_T_DESCONGELA**: descongela en frame 139 = 4.633s; fin acústico 3.35s + 1.27 = 4.620s; voz empieza en 0.00s
- ✅ **5_cuadro_posicion**: caja x 26–1047, y 682–905
- ✅ **5_cuadro_presente_ausente**: frame 138: 79% blanco, dif. vs cuadro 0.2; frame 139: 0% blanco, dif. vs cuadro 148.5
- ✅ **5_texto**: 2 líneas, centro x 538 (536), línea más ancha 824px
- ✅ **5_ocr**: OCR «Te dicen «lo quiero PENSAR»? Haz esto» vs «Te dicen «lo quiero PENSAR»? Haz esto»: similitud sin acentos 1.000 (Tesseract confunde acentos en mayúsculas; la exactitud letra por letra la da la comparación de píxeles)
- ✅ **5_pixeles_vs_frase_aprobada**: diferencia media vs PNG de la frase aprobada (con acentos) = 0.24/255
- ✅ **6_loudness**: integrado -14.0 LUFS (ffmpeg) / -14.1 (pyloudnorm); true peak -1.9 dBTP
- ✅ **6_tramos**: Guille -14.0 LUFS, arriba -14.0 LUFS, diferencia 0.01 LU
- ✅ **6_transcripcion_tramos**: antes: «No se pueden perder esto, está increíble.» | después: «Déjeme pensarlo. Lo quiero pensar.  Cuando vuelvas a escuchar eso, te está diciendo no me …ya.  Haz este proceso. Siempre funciona.»
- ✅ **7_cara_guille**: centro x 50.6%, y 30.6% (306px), ancho 212px (n=109)
- ✅ **8_sin_extras**: sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro

## Notas
- La carpeta `spec/` de la referencia no venía en Drive: las capturas de `comparacion/` muestran solo el resultado (1 s, T_DESCONGELA−1, T_DESCONGELA, mitad, último frame).
- Clip de arriba vertical (no 16:9): se escala a 1080 de ancho y se recorta 922 de alto centrado en la cara; los subtítulos quemados del clip pueden quedar fuera o bajo el cuadro.
- Audio: pico real previo a limitar 1.7 dBTP; si pasaba de −1.2 se aplicó limitador de picos suave (5 ms).
