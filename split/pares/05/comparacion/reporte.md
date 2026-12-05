# Reporte — split_taqueria_palazuelos.mp4

## Archivos y rol
- ABAJO (Guille): `IMG_0793.MOV`
- ARRIBA: `A05.mp4` (ver nombres originales en split/README.md)

## Tiempos
- Recorte de abajo desde 0.82 s (primera palabra en 0.00–0.05 s).
- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): 3.00 s.
- T_DESCONGELA = T_FIN_FRASE + 1.27 → frame 128 = 4.267 s.
- Tramo de arriba: 34.60 → 64.70 s («…en un día») + 0.11 s; total 1034 frames (34.47 s).

## Frase del cuadro
«Lo que hizo VENDER / más a su TAQUERÍA» — Montserrat ExtraBold 80 px, líneas de base [774, 868], anchos [869, 840] px.

## Recortes
- Abajo: escala 1.05 (1134x2016), recorte 1080x998 en x=0, y=825; cara ≈ 309 px de ancho.
- Arriba: escala 1.5 (1080x1920), recorte 1080x922 en x=0, y=63 (cara mediana del tramo).

## Criterios medidos (trabajo/verificar.py)
- ✅ **1_formato**: 1080x1920 30/1 h264 yuv420p aac 48000Hz 2ch
- ✅ **1_duracion**: 1034 frames = 34.467s (esperado 34.477s)
- ✅ **2_sin_barras_negras**: luma máxima a lo largo del video de cada borde (arr: sup/inf/izq/der, abj: sup/inf/izq/der) = [167, 145, 168, 104, 200, 156, 168, 110]; mínimo en frames clave 3.9 (bajo 8 solo si el propio clip es oscuro en ese momento)
- ✅ **2_sin_separador**: desv. estándar fila 921 = 80.2 (no es una línea uniforme)
- ✅ **3_congelado**: máx diff frames 0..127 = 0.024; diff media en los 10 frames desde 128 = 8.751 (mín 0.053, máx 61.402; con fuentes de 25 fps 1 de cada 5 frames se repite)
- ✅ **4_T_DESCONGELA**: descongela en frame 128 = 4.267s; fin acústico 3.00s + 1.27 = 4.270s; voz empieza en 0.00s
- ✅ **5_cuadro_posicion**: caja x 25–1047, y 682–905
- ✅ **5_cuadro_presente_ausente**: frame 127: 77% blanco, dif. vs cuadro 0.3; frame 128: 0% blanco, dif. vs cuadro 179.8
- ✅ **5_texto**: 2 líneas, centro x 537 (536), línea más ancha 861px
- ✅ **5_ocr**: OCR «Lo que hizo VENDER más a su TAQUERIÍIA» vs «Lo que hizo VENDER más a su TAQUERÍA»: similitud sin acentos 0.973 (Tesseract confunde acentos en mayúsculas; la exactitud letra por letra la da la comparación de píxeles)
- ✅ **5_pixeles_vs_frase_aprobada**: diferencia media vs PNG de la frase aprobada (con acentos) = 0.26/255
- ✅ **6_loudness**: integrado -14.0 LUFS (ffmpeg) / -14.1 (pyloudnorm); true peak -1.5 dBTP
- ✅ **6_tramos**: Guille -14.4 LUFS, arriba -14.0 LUFS, diferencia 0.34 LU
- ✅ **6_transcripcion_tramos**: antes: «Esto que te voy a enseñar, está a otro nivel.» | después: «Pero un día venían pasándonos mariachis y agarré y los vi y les dije a ver muchachos  véng…il, 100 mil, 140 mil, 150 mil en un día.»
- ✅ **7_cara_guille**: centro x 43.5%, y 30.3% (302px), ancho 310px (n=69)
- ✅ **8_sin_extras**: sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro

## Notas
- La carpeta `spec/` de la referencia no venía en Drive: las capturas de `comparacion/` muestran solo el resultado (1 s, T_DESCONGELA−1, T_DESCONGELA, mitad, último frame).
- Clip de arriba vertical (no 16:9): se escala a 1080 de ancho y se recorta 922 de alto centrado en la cara; los subtítulos quemados del clip pueden quedar fuera o bajo el cuadro.
- Audio: pico real previo a limitar 3.8 dBTP; si pasaba de −1.2 se aplicó limitador de picos suave (5 ms).
- Cara de Guille de 309 px (objetivo 215 ±20 %): la toma original no permite achicarla sin barras, o se amplió para centrarla en x≈47 %.
