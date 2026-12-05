# Reporte — split_tres_amigos.mp4

## Archivos y rol
- ABAJO (Guille): `IMG_0837.MOV`
- ARRIBA: `A08.mp4` (ver nombres originales en split/README.md)

## Tiempos
- Recorte de abajo desde 0.25 s (primera palabra en 0.00–0.05 s).
- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): 4.65 s.
- T_DESCONGELA = T_FIN_FRASE + 1.27 → frame 178 = 5.933 s.
- Tramo de arriba: 0.00 → 44.86 s («…a la cara») + 0.11 s; total 1527 frames (50.90 s).

## Frase del cuadro
«Solo necesitas estos / 3 tipos de AMIGOS» — Montserrat ExtraBold 80 px, líneas de base [774, 868], anchos [861, 786] px.

## Recortes
- Abajo: escala 1.37 (1480x2630), recorte 1080x998 en x=400, y=891; cara ≈ 229 px de ancho.
- Arriba: escala 1.5 (1080x1920), recorte 1080x922 en x=0, y=22 (cara mediana del tramo).

## Criterios medidos (trabajo/verificar.py)
- ✅ **1_formato**: 1080x1920 30/1 h264 yuv420p aac 48000Hz 2ch
- ✅ **1_duracion**: 1527 frames = 50.900s (esperado 50.903s)
- ✅ **2_sin_barras_negras**: luma máxima a lo largo del video de cada borde (arr: sup/inf/izq/der, abj: sup/inf/izq/der) = [138, 117, 121, 153, 163, 140, 168, 107]; mínimo en frames clave 103.0 (bajo 8 solo si el propio clip es oscuro en ese momento)
- ✅ **2_sin_separador**: desv. estándar fila 921 = 57.5 (no es una línea uniforme)
- ✅ **3_congelado**: máx diff frames 0..177 = 0.020; diff media en los 10 frames desde 178 = 2.016 (mín 0.111, máx 2.927; con fuentes de 25 fps 1 de cada 5 frames se repite)
- ✅ **4_T_DESCONGELA**: descongela en frame 178 = 5.933s; fin acústico 4.65s + 1.27 = 5.920s; voz empieza en 0.00s
- ✅ **5_cuadro_posicion**: caja x 26–1047, y 682–905
- ✅ **5_cuadro_presente_ausente**: frame 177: 78% blanco, dif. vs cuadro 0.3; frame 178: 0% blanco, dif. vs cuadro 135.1
- ✅ **5_texto**: 2 líneas, centro x 536 (536), línea más ancha 857px
- ✅ **5_ocr**: OCR «Solo necesitas estos 3 tipos de AMIGOS» vs «Solo necesitas estos 3 tipos de AMIGOS»: similitud sin acentos 1.000 (Tesseract confunde acentos en mayúsculas; la exactitud letra por letra la da la comparación de píxeles)
- ✅ **5_pixeles_vs_frase_aprobada**: diferencia media vs PNG de la frase aprobada (con acentos) = 0.32/255
- ✅ **6_loudness**: integrado -14.1 LUFS (ffmpeg) / -14.1 (pyloudnorm); true peak -1.3 dBTP
- ✅ **6_tramos**: Guille -14.4 LUFS, arriba -14.1 LUFS, diferencia 0.25 LU
- ✅ **6_transcripcion_tramos**: antes: «Ya vieron este mensaje, me llevó directo al corazón.» | después: «Sólo necesitas estos tres tipos de amigos para conseguir lo que quieras en esta vida,  el …ico que se atreve a decírtelo a la cara.»
- ✅ **7_cara_guille**: centro x 50.4%, y 29.9% (298px), ancho 228px (n=102)
- ✅ **8_sin_extras**: sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro

## Notas
- La carpeta `spec/` de la referencia no venía en Drive: las capturas de `comparacion/` muestran solo el resultado (1 s, T_DESCONGELA−1, T_DESCONGELA, mitad, último frame).
- Clip de arriba vertical (no 16:9): se escala a 1080 de ancho y se recorta 922 de alto centrado en la cara; los subtítulos quemados del clip pueden quedar fuera o bajo el cuadro.
- Audio: pico real previo a limitar 3.2 dBTP; si pasaba de −1.2 se aplicó limitador de picos suave (5 ms).
