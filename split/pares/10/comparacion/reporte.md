# Reporte — split_encontrar_pasion.mp4

## Archivos y rol
- ABAJO (Guille): `IMG_0796.MOV`
- ARRIBA: `A10.mp4` (ver nombres originales en split/README.md)

## Tiempos
- Recorte de abajo desde 1.17 s (primera palabra en 0.00–0.05 s).
- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): 3.40 s.
- T_DESCONGELA = T_FIN_FRASE + 1.27 → frame 140 = 4.667 s.
- Tramo de arriba: 0.00 → 17.68 s («…tienes que vivir») + 0.11 s; total 674 frames (22.47 s).

## Frase del cuadro
«3 pasos para / encontrar tu PASIÓN» — Montserrat ExtraBold 80 px, líneas de base [774, 868], anchos [528, 885] px.

## Recortes
- Abajo: escala 1.0 (1080x1920), recorte 1080x998 en x=0, y=922; cara ≈ 251 px de ancho.
- Arriba: escala 1.5 (1080x1920), recorte 1080x922 en x=0, y=390 (cara mediana del tramo).

## Criterios medidos (trabajo/verificar.py)
- ✅ **1_formato**: 1080x1920 30/1 h264 yuv420p aac 48000Hz 2ch
- ✅ **1_duracion**: 674 frames = 22.467s (esperado 22.457s)
- ✅ **2_sin_barras_negras**: luma máxima a lo largo del video de cada borde (arr: sup/inf/izq/der, abj: sup/inf/izq/der) = [191, 185, 175, 180, 177, 153, 111, 126]; mínimo en frames clave 73.7 (bajo 8 solo si el propio clip es oscuro en ese momento)
- ✅ **2_sin_separador**: desv. estándar fila 921 = 90.7 (no es una línea uniforme)
- ✅ **3_congelado**: máx diff frames 0..139 = 0.021; diff media en los 10 frames desde 140 = 3.875 (mín 0.038, máx 6.092; con fuentes de 25 fps 1 de cada 5 frames se repite)
- ✅ **4_T_DESCONGELA**: descongela en frame 140 = 4.667s; fin acústico 3.40s + 1.27 = 4.670s; voz empieza en 0.00s
- ✅ **5_cuadro_posicion**: caja x 25–1047, y 682–905
- ✅ **5_cuadro_presente_ausente**: frame 139: 82% blanco, dif. vs cuadro 0.2; frame 140: 20% blanco, dif. vs cuadro 142.5
- ✅ **5_texto**: 2 líneas, centro x 534 (536), línea más ancha 878px
- ✅ **5_ocr**: OCR «3 pasos para ) encontrar tu PASION» vs «3 pasos para encontrar tu PASIÓN»: similitud sin acentos 0.970 (Tesseract confunde acentos en mayúsculas; la exactitud letra por letra la da la comparación de píxeles)
- ✅ **5_pixeles_vs_frase_aprobada**: diferencia media vs PNG de la frase aprobada (con acentos) = 0.21/255
- ✅ **6_loudness**: integrado -14.4 LUFS (ffmpeg) / -14.4 (pyloudnorm); true peak -1.4 dBTP
- ✅ **6_tramos**: Guille -14.2 LUFS, arriba -14.5 LUFS, diferencia 0.31 LU
- ✅ **6_transcripcion_tramos**: antes: «¿Ya vieron esto? Se los tenía que compartir.» | después: «Primero, tienes que buscar algo que se te dé muy bien.  Y es muy raro que se te dé muy bie…r por esto?  Porque tú tienes que vivir.»
- ✅ **7_cara_guille**: centro x 49.3%, y 30.3% (302px), ancho 253px (n=45)
- ✅ **8_sin_extras**: sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro

## Notas
- La carpeta `spec/` de la referencia no venía en Drive: las capturas de `comparacion/` muestran solo el resultado (1 s, T_DESCONGELA−1, T_DESCONGELA, mitad, último frame).
- Clip de arriba vertical (no 16:9): se escala a 1080 de ancho y se recorta 922 de alto centrado en la cara; los subtítulos quemados del clip pueden quedar fuera o bajo el cuadro.
- Audio: pico real previo a limitar 1.5 dBTP; si pasaba de −1.2 se aplicó limitador de picos suave (5 ms).
