# Reporte — split_edad_emprender.mp4

## Archivos y rol
- ABAJO (Guille): `IMG_0792.MOV`
- ARRIBA: `A12.mp4` (ver nombres originales en split/README.md)

## Tiempos
- Recorte de abajo desde 1.72 s (primera palabra en 0.00–0.05 s).
- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): 3.15 s.
- T_DESCONGELA = T_FIN_FRASE + 1.27 → frame 133 = 4.433 s.
- Tramo de arriba: 0.00 → 44.24 s («…años acumulándolo») + 0.11 s; total 1463 frames (48.77 s).

## Frase del cuadro
«Cuál es la mejor EDAD / para EMPRENDER?» — Montserrat ExtraBold 80 px, líneas de base [774, 868], anchos [949, 803] px.

## Recortes
- Abajo: escala 1.03 (1112x1978), recorte 1080x998 en x=20, y=980; cara ≈ 178 px de ancho.
- Arriba: escala 1.5 (1080x1920), recorte 1080x922 en x=0, y=33 (cara mediana del tramo).

## Criterios medidos (trabajo/verificar.py)
- ✅ **1_formato**: 1080x1920 30/1 h264 yuv420p aac 48000Hz 2ch
- ✅ **1_duracion**: 1463 frames = 48.767s (esperado 48.783s)
- ✅ **2_sin_barras_negras**: luma máxima a lo largo del video de cada borde (arr: sup/inf/izq/der, abj: sup/inf/izq/der) = [162, 162, 151, 208, 215, 55, 176, 130]; mínimo en frames clave 54.2 (bajo 8 solo si el propio clip es oscuro en ese momento)
- ✅ **2_sin_separador**: desv. estándar fila 921 = 48.8 (no es una línea uniforme)
- ✅ **3_congelado**: máx diff frames 0..132 = 0.018; diff media en los 10 frames desde 133 = 1.944 (mín 0.014, máx 3.483; con fuentes de 25 fps 1 de cada 5 frames se repite)
- ✅ **4_T_DESCONGELA**: descongela en frame 133 = 4.433s; fin acústico 3.15s + 1.27 = 4.420s; voz empieza en 0.00s
- ✅ **5_cuadro_posicion**: caja x 26–1047, y 682–905
- ✅ **5_cuadro_presente_ausente**: frame 132: 76% blanco, dif. vs cuadro 0.3; frame 133: 0% blanco, dif. vs cuadro 144.9
- ✅ **5_texto**: 2 líneas, centro x 536 (536), línea más ancha 943px
- ✅ **5_ocr**: OCR «Cuál es la mejor EDAD para EMPRENDER?» vs «Cuál es la mejor EDAD para EMPRENDER?»: similitud sin acentos 1.000 (Tesseract confunde acentos en mayúsculas; la exactitud letra por letra la da la comparación de píxeles)
- ✅ **5_pixeles_vs_frase_aprobada**: diferencia media vs PNG de la frase aprobada (con acentos) = 0.28/255
- ✅ **6_loudness**: integrado -14.2 LUFS (ffmpeg) / -14.2 (pyloudnorm); true peak -1.3 dBTP
- ✅ **6_tramos**: Guille -15.1 LUFS, arriba -14.1 LUFS, diferencia 0.97 LU
- ✅ **6_transcripcion_tramos**: antes: «Ya conocían esto, yo me quedé impresionada.» | después: «¿Sabes quiénes son estadísticamente los mejores emprendedores del mundo?  Te va a sorprend… ya sabes y tú llevas años acumulándolo.»
- ✅ **7_cara_guille**: centro x 47.0%, y 34.1% (340px), ancho 178px (n=98)
- ✅ **8_sin_extras**: sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro

## Notas
- La carpeta `spec/` de la referencia no venía en Drive: las capturas de `comparacion/` muestran solo el resultado (1 s, T_DESCONGELA−1, T_DESCONGELA, mitad, último frame).
- Clip de arriba vertical (no 16:9): se escala a 1080 de ancho y se recorta 922 de alto centrado en la cara; los subtítulos quemados del clip pueden quedar fuera o bajo el cuadro.
- Audio: pico real previo a limitar 3.8 dBTP; si pasaba de −1.2 se aplicó limitador de picos suave (5 ms).
